#!/usr/bin/env python3
"""Tests of a BSBM run's settings (tripletrail-bench#149): runs, warm-up and timeout from the
environment, use cases left out per engine, the restart after a timed-out query
(suites/bsbm/restart_proxy.py), and how the report shows them.

    python3 bench/v2/test_bsbm_settings.py
"""
import http.server
import json
import os
import sys
import tempfile
import threading
import time
import unittest
import urllib.error
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "suites", "bsbm"))
import restart_proxy  # noqa: E402
import run_bsbm  # noqa: E402


class Settings(unittest.TestCase):
    def test_an_empty_setting_is_the_default(self):
        os.environ["BSBM_TEST_X"] = ""
        self.assertEqual(run_bsbm.env_int("BSBM_TEST_X", 50), 50)
        os.environ["BSBM_TEST_X"] = " 7 "
        self.assertEqual(run_bsbm.env_int("BSBM_TEST_X", 50), 7)
        del os.environ["BSBM_TEST_X"]
        self.assertEqual(run_bsbm.env_int("BSBM_TEST_X", 10), 10)

    def test_use_cases_are_left_out_per_engine(self):
        text = "oxigraph:bi jena:bi,update"
        self.assertEqual(run_bsbm.skipped_usecases(text, "oxigraph"), {"bi"})
        self.assertEqual(run_bsbm.skipped_usecases(text, "jena"), {"bi", "update"})
        self.assertEqual(run_bsbm.skipped_usecases(text, "tripletrail"), set())
        self.assertEqual(run_bsbm.skipped_usecases("", "jena"), set())
        with self.assertRaises(SystemExit):
            run_bsbm.skipped_usecases("jena:bl", "jena")

    def test_the_proxy_takes_the_endpoints_host_and_port(self):
        self.assertEqual(run_bsbm.through("http://localhost:7878/query", 9000), "http://127.0.0.1:9000/query")
        self.assertEqual(run_bsbm.through("http://127.0.0.1:7001/ds/sparql?x=1", 9000),
                         "http://127.0.0.1:9000/ds/sparql?x=1")


def rec(engine, **kw):
    r = {"engine": engine, "dataset": "bsbm-10", "products": 10, "triples": 3000, "runs": 50, "warmup": 10,
         "clients": 1, "usecases": {"explore": {"status": "ok", "qmph": 1000.0, "queries": {}}}}
    r.update(kw)
    return r


class Report(unittest.TestCase):
    def report(self, *recs):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "bsbm-10"))
            for r in recs:
                json.dump(r, open(os.path.join(d, "bsbm-10", f"{r['engine']}.json"), "w"))
            out, run_bsbm.OUT = run_bsbm.OUT, d
            try:
                run_bsbm.cmd_report(None)
            finally:
                run_bsbm.OUT = out
            return open(os.path.join(d, "report.md")).read()

    def test_results_from_before_say_what_they_always_said(self):
        self.assertIn("\n50 timed query mixes after 10 warm-up mixes.\n", self.report(rec("tripletrail")))

    def test_the_timeout_and_the_restart_are_shown(self):
        md = self.report(rec("tripletrail", timeout_ms=30000, restart_after_timeout=True),
                         rec("oxigraph", timeout_ms=30000, restart_after_timeout=True))
        self.assertIn("\n50 timed query mixes after 10 warm-up mixes, a timeout of 30 s per query, the engine "
                      "restarted after a timed-out query.\n", md)

    def test_engines_with_different_settings_each_get_theirs(self):
        md = self.report(rec("tripletrail", timeout_ms=60000), rec("oxigraph", runs=5, warmup=1, timeout_ms=60000))
        self.assertIn("tripletrail: 50 timed query mixes after 10 warm-up mixes, a timeout of 60 s per query; "
                      "oxigraph: 5 timed query mixes after 1 warm-up mixes, a timeout of 60 s per query.", md)

    def test_a_skipped_use_case_and_the_restarts_are_shown(self):
        ox = rec("oxigraph", timeout_ms=1000, restart_after_timeout=True)
        ox["usecases"]["explore"]["restarts"] = [{"time": 1, "path": "/query", "restart_s": 2.0}] * 2
        ox["usecases"]["explore"]["not_sent"] = 3
        ox["usecases"]["bi"] = {"status": "skipped", "reason": "left out of this run (BSBM_SKIP_USECASES)"}
        md = self.report(rec("tripletrail", timeout_ms=1000, restart_after_timeout=True), ox)
        self.assertIn("| QMpH explore | 1,000 | 1,000 ‡ |", md)
        self.assertIn("| QMpH bi |  | skipped |", md)
        self.assertIn("‡ oxigraph: explore: the engine was restarted 2 times after a timed-out query; the query "
                      "after each restart includes the restart's time, and 3 queries that waited for a restart "
                      "past the timeout were not sent", md)


class FailedRestart(unittest.TestCase):
    def test_a_restart_that_fails_is_logged_and_nothing_counts_as_a_restart(self):
        logged = []

        def restart():
            raise RuntimeError("oxigraph.sh start bsbm-1000 failed: no space left")

        engine = http.server.ThreadingHTTPServer(("127.0.0.1", 0), SlowEngine)
        threading.Thread(target=engine.serve_forever, daemon=True).start()
        proxy = restart_proxy.Proxy(f"http://127.0.0.1:{engine.server_address[1]}", 200, restart, logged.append)
        try:
            self.assertIsNone(proxy.forward("GET", "/slow?q=1", {}, None))
            self.assertIn("no space left", logged[0]["restart_failed"])
            self.assertEqual(run_bsbm.restarts_in(logged), [])
        finally:
            engine.shutdown()


class SlowEngine(http.server.BaseHTTPRequestHandler):
    """Answers /slow after 2 s and anything else at once."""
    protocol_version = "HTTP/1.1"

    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path.startswith("/slow"):
            time.sleep(2)
        body = f"answer {self.path}".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class RestartProxy(unittest.TestCase):
    def test_a_request_that_waited_past_the_timeout_for_a_restart_is_not_sent(self):
        engine = http.server.ThreadingHTTPServer(("127.0.0.1", 0), SlowEngine)
        threading.Thread(target=engine.serve_forever, daemon=True).start()
        logged = []

        def restart():
            time.sleep(1)  # longer than the timeout
            return 1.0

        proxy = restart_proxy.Proxy(f"http://127.0.0.1:{engine.server_address[1]}", 300, restart, logged.append)
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), restart_proxy.handler(proxy))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        codes = {}

        def get(path):
            try:
                codes[path] = urllib.request.urlopen(base + path).status
            except urllib.error.HTTPError as e:
                codes[path] = e.code

        try:
            slow = threading.Thread(target=get, args=("/slow?q=1",))
            slow.start()
            time.sleep(0.5)  # timed out, restarting
            get("/query?q=2")  # waits for the restart, past the timeout
            slow.join()
            self.assertEqual(codes, {"/slow?q=1": 504, "/query?q=2": 504})
            self.assertEqual([l.get("not_sent", False) for l in logged], [False, True])
            self.assertEqual(run_bsbm.restarts_in(logged), logged[:1])
        finally:
            server.shutdown()
            engine.shutdown()

    def test_a_query_past_the_timeout_restarts_the_engine_before_the_next(self):
        engine = http.server.ThreadingHTTPServer(("127.0.0.1", 0), SlowEngine)
        threading.Thread(target=engine.serve_forever, daemon=True).start()
        restarts, logged = [], []

        def restart():
            restarts.append(time.monotonic())
            return 0.5

        proxy = restart_proxy.Proxy(f"http://127.0.0.1:{engine.server_address[1]}", 500, restart, logged.append)
        server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), restart_proxy.handler(proxy))
        threading.Thread(target=server.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{server.server_address[1]}"
        try:
            self.assertEqual(urllib.request.urlopen(base + "/query?q=1").read(), b"answer /query?q=1")
            self.assertEqual(restarts, [])
            with self.assertRaises(urllib.error.HTTPError) as e:
                urllib.request.urlopen(base + "/slow?q=2")
            self.assertEqual(e.exception.code, 504)
            self.assertEqual(len(restarts), 1)
            self.assertEqual(logged[0]["path"], "/slow?q=2")
            self.assertEqual(logged[0]["restart_s"], 0.5)
            self.assertEqual(urllib.request.urlopen(base + "/query?q=3").read(), b"answer /query?q=3")
            self.assertEqual(len(restarts), 1)
            self.assertEqual(urllib.request.urlopen(base + restart_proxy.IDLE).read(), b"idle")
        finally:
            server.shutdown()
            engine.shutdown()


if __name__ == "__main__":
    unittest.main()
