#!/usr/bin/env python3
"""An HTTP proxy between the BSBM test driver and an engine that restarts the engine after a query
times out (tripletrail-bench#149).

Some engines (Oxigraph) go on executing a query after the test driver gave up on it, so every
query after a timeout ran next to it and was slowed down. With BSBM_RESTART_AFTER_TIMEOUT=1,
run_bsbm.py sends the test driver's requests through this proxy. It forwards each request to the
engine. When the engine has not answered BSBM_TIMEOUT_MS after the request came in (the test
driver has given up by then), the proxy answers 504 and restarts the engine (engines/<e>.sh stop,
then start <dataset>) before it forwards the next request. Each restart is a JSON line in --log:
when, the request's path, and how long the restart took. The next query's time, as the test
driver measures it, includes that restart if it comes before the restart ends; a request that
waited for a restart past the timeout is not sent at all (the test driver gave up on it), and
is logged as not sent.

The proxy adds a local hop to every query, so it is only used when asked for, and it handles
one client (BSBM_CLIENTS=1).

  restart_proxy.py --port P --upstream http://host:port --timeout-ms T --engine E --dataset D --log F
"""
import argparse
import http.client
import http.server
import json
import os
import subprocess
import threading
import time
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(os.path.dirname(HERE))
# The path that answers once the proxy is idle.
IDLE = "/.restart-proxy/idle"
# Headers that belong to one connection, not passed on (RFC 9110, 7.6.1).
HOP = {"connection", "keep-alive", "proxy-connection", "transfer-encoding", "te", "trailer", "upgrade",
       "host", "content-length"}


def restart(engine, dataset):
    """Stops the engine and starts it again on the dataset; the seconds it took."""
    t0 = time.monotonic()
    script = os.path.join(V2, "engines", f"{engine}.sh")
    subprocess.run([script, "stop"], check=False, capture_output=True)
    r = subprocess.run([script, "start", dataset], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{engine}.sh start {dataset} failed: {(r.stderr or r.stdout)[-300:]}")
    return time.monotonic() - t0


class Proxy:
    def __init__(self, upstream, timeout_ms, on_timeout, log):
        u = urllib.parse.urlsplit(upstream)
        self.host, self.port = u.hostname, u.port or 80
        self.timeout = timeout_ms / 1000
        self.on_timeout = on_timeout  # () -> seconds the restart took
        self.log = log
        self.lock = threading.Lock()  # one request at a time, as one client sends them

    def forward(self, method, path, headers, body):
        """(status, headers, body) of the engine's answer, or None when it took longer than the
        timeout: then the engine has been restarted."""
        result = {}

        def call():
            try:
                c = http.client.HTTPConnection(self.host, self.port)
                c.request(method, path, body=body, headers=headers)
                r = c.getresponse()
                result["answer"] = (r.status, r.getheaders(), r.read())
                c.close()
            except OSError as e:  # the engine went away (restarted)
                result["error"] = e

        t = threading.Thread(target=call, daemon=True)
        t.start()
        t.join(self.timeout)
        if t.is_alive():
            try:
                took = self.on_timeout()
            except Exception as e:  # noqa: BLE001 - logged; run_bsbm.py marks the use case failed
                self.log({"time": time.time(), "path": path[:200], "restart_failed": str(e)[-500:]})
                return None
            self.log({"time": time.time(), "path": path[:200], "restart_s": round(took, 3)})
            return None
        if "error" in result:
            raise result["error"]
        return result["answer"]


def handler(proxy):
    class Handler(http.server.BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *args):
            pass

        def _do(self):
            arrived = time.monotonic()
            n = int(self.headers.get("Content-Length") or 0)
            body = self.rfile.read(n) if n else None
            headers = {k: v for k, v in self.headers.items() if k.lower() not in HOP}
            with proxy.lock:
                if self.path == IDLE:
                    # Answered once no request or restart is under way (run_bsbm.py asks after
                    # each use case, so that every restart is done and logged).
                    answer = (200, [], b"idle")
                elif time.monotonic() - arrived > proxy.timeout:
                    # It waited for a restart past the timeout: the test driver has given up on
                    # it, so it is not sent (sending it would only time out and restart again).
                    proxy.log({"time": time.time(), "path": self.path[:200], "not_sent": True})
                    answer = (504, [], b"not sent: timed out while the engine restarted")
                else:
                    try:
                        answer = proxy.forward(self.command, self.path, headers, body)
                    except OSError as e:
                        answer = (502, [], f"engine: {e}".encode())
            status, rheaders, rbody = answer if answer else (504, [], b"timed out; engine restarted")
            try:
                self.send_response(status)
                for k, v in rheaders:
                    if k.lower() not in HOP:
                        self.send_header(k, v)
                self.send_header("Content-Length", str(len(rbody)))
                self.end_headers()
                self.wfile.write(rbody)
            except OSError:
                pass  # the test driver gave up on it

        do_GET = do_POST = do_PUT = do_DELETE = _do

    return Handler


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--port", type=int, required=True)
    p.add_argument("--upstream", required=True)
    p.add_argument("--timeout-ms", type=int, required=True)
    p.add_argument("--engine", required=True)
    p.add_argument("--dataset", required=True)
    p.add_argument("--log", required=True)
    a = p.parse_args()

    def log(rec):
        with open(a.log, "a") as f:
            f.write(json.dumps(rec) + "\n")

    proxy = Proxy(a.upstream, a.timeout_ms, lambda: restart(a.engine, a.dataset), log)
    http.server.ThreadingHTTPServer(("127.0.0.1", a.port), handler(proxy)).serve_forever()


if __name__ == "__main__":
    main()
