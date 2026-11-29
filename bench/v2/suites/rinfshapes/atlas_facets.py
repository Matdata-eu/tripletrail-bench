#!/usr/bin/env python3
"""RINF Atlas's map requests against one TripleTrail build (tripletrail#470).

  atlas_facets.py --bin BIN --location DIR --pack DIR --put FILE --out DIR [--label NAME]

Starts `BIN serve` on a loaded store (`--location DIR`, dataset `prod`, one named graph per
infrastructure manager, `--union-default-graph prod`) with the shapes of `shapes import-atlas`
(`--pack DIR`), waits for the map's warm-up, and times the requests that RINF Atlas sends,
each the first of its kind (a cache miss):

- the facets of every collection for three new boxes (#436: Brussels, Ghent, Lyon);
- the facets of every collection with `graph=` for three infrastructure managers (#437);
- the unfiltered facets before and right after a graph `PUT` of `--put` (#438, graph 0088),
  a second time, and once the build's warm-up after the write has ended (when it logs one).

Writes each answer to `--out` as JSON, so two builds' answers can be compared, and the times
to `--out/times.json`. Numbers from a cloud container are not for quoting.

Make the store and pack with the same build:

  BIN load --location DIR --dataset prod data.nq      (N-Quads, one graph per IM)
  BIN shapes import-atlas --out PACK rinf-atlas/shapes
"""
import argparse
import json
import os
import socket
import subprocess
import sys
import time
import urllib.parse
import urllib.request

G = "http://data.europa.eu/949/graph/"
BOXES = {
    "Brussels": "4.25,50.80,4.45,50.90",
    "Ghent": "3.6,51.0,3.8,51.1",
    "Lyon": "4.75,45.7,4.95,45.8",
}
GRAPHS = ["0088", "0084", "0081"]
PUT_GRAPH = G + "0088"


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


def get(url, timeout=600):
    start = time.monotonic()
    with urllib.request.urlopen(url, timeout=timeout) as r:
        body = r.read()
    return time.monotonic() - start, json.loads(body)


def wait_for(log, text, since, limit):
    """Waits until the server's log has a line holding `text` after byte `since`."""
    deadline = time.monotonic() + limit
    while time.monotonic() < deadline:
        with open(log, "rb") as f:
            f.seek(since)
            for line in f.read().decode(errors="replace").splitlines():
                if text in line:
                    return line
        time.sleep(0.5)
    return None


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--bin", required=True)
    p.add_argument("--location", required=True)
    p.add_argument("--pack", required=True)
    p.add_argument("--put", required=True, help="N-Triples of graph 0088, to PUT")
    p.add_argument("--out", required=True)
    p.add_argument("--label", default="")
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    port = free_port()
    base = f"http://127.0.0.1:{port}"
    log = os.path.join(a.out, "serve.log")
    server = subprocess.Popen(
        [a.bin, "serve", "--location", a.location, "--dataset", "prod", "--pack", a.pack,
         "--union-default-graph", "prod", "--timeout", "600", "--bind", f"127.0.0.1:{port}"],
        stdout=open(log, "wb"), stderr=subprocess.STDOUT)
    try:
        ready = wait_for(log, "map ready", 0, 1800)
        if not ready:
            sys.exit("no warm-up line in the log after 30 minutes")
        style = get(f"{base}/prod/tiles/style.json")[1]
        collections = sorted({l["source-layer"] for l in style["layers"] if "source-layer" in l})
        all_of = "&".join("collection=" + urllib.parse.quote(c) for c in collections)
        facets = f"{base}/prod/tiles/facets?{all_of}"
        times = {"label": a.label, "version": subprocess.run([a.bin, "--version"],
                 capture_output=True, text=True).stdout.strip(), "warm_up": ready.strip(),
                 "collections": len(collections), "rows": []}

        def measure(name, url):
            took, answer = get(url)
            json.dump(answer, open(os.path.join(a.out, name + ".json"), "w"), sort_keys=True)
            row = {"request": name, "s": round(took, 3), "features": answer.get("features"),
                   "stale": answer.get("stale", False)}
            times["rows"].append(row)
            print(f"{a.label} {name}: {took:.3f} s, {row['features']} features"
                  + (" (stale)" if row["stale"] else ""), flush=True)

        for name, box in BOXES.items():
            measure(f"bbox-{name}", f"{facets}&bbox={box}")
        for code in GRAPHS:
            measure(f"graph-{code}", f"{facets}&graph=" + urllib.parse.quote(G + code, safe=""))
        measure("unfiltered-before-put", facets)
        since = os.path.getsize(log)
        start = time.monotonic()
        req = urllib.request.Request(
            f"{base}/prod/data?graph=" + urllib.parse.quote(PUT_GRAPH, safe=""),
            data=open(a.put, "rb").read(), method="PUT",
            headers={"Content-Type": "application/n-triples"})
        urllib.request.urlopen(req, timeout=1800).read()
        times["put_s"] = round(time.monotonic() - start, 3)
        print(f"{a.label} PUT {os.path.getsize(a.put) / 1e6:.0f} MB: {times['put_s']} s", flush=True)
        measure("unfiltered-after-put-first", facets)
        measure("unfiltered-after-put-second", facets)
        # Builds that warm the map up again after a write log it (#258, #438).
        again = wait_for(log, "after a change, map ready", since, 600)
        if again:
            times["rewarm"] = again.strip()
            measure("unfiltered-after-rewarm", facets)
        json.dump(times, open(os.path.join(a.out, "times.json"), "w"), indent=1)
    finally:
        server.terminate()
        server.wait(60)


if __name__ == "__main__":
    main()
