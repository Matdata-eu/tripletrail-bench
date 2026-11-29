#!/usr/bin/env python3
"""RINF Atlas's map facets on TripleTrail and on the atlas's own PostGIS API, side by side
(core #439, #490).

Both stacks must already be up, warmed and loaded with the same RINF data:

  TripleTrail: `tripletrail serve ... --pack <import-atlas pack>`, dataset at --tt
               (e.g. http://127.0.0.1:7899/ds); facets of all collections in one request.
  RINF Atlas:  its API (`uvicorn app.main:app`) at --atlas (e.g. http://127.0.0.1:8000),
               reading its PostGIS index. Asked twice per box: as the web app asks with no
               class panel open (`ui`: the shared facets), and for every facet of every class
               (`all`: the same work as TripleTrail's request).

Cases: the unfiltered facets, five named city boxes, --boxes seeded random new boxes
(0.2 x 0.1 degrees), --graph-boxes more with graph=--graph, and with --put FILE the first
request after the graph is written again (TripleTrail: PUT of FILE; the atlas: `atlas
load-file`, run by the --atlas-load command). Each request is a new box, so neither stack
answers it from its result cache. Prints p50, p95 and max per case and stack and the ratio,
then the count differences per collection between TripleTrail and the atlas (`all`).
Answers go to --out for a later look.
"""
from __future__ import annotations

import argparse
import json
import random
import statistics
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

CITIES = {
    "brussels": (4.25, 50.80, 4.45, 50.90),
    "ghent": (3.6, 51.0, 3.8, 51.1),
    "lyon": (4.75, 45.7, 4.95, 45.8),
    "oslo": (10.6, 59.85, 10.9, 59.98),
    "vienna": (16.25, 48.15, 16.5, 48.27),
}


def fetch(url: str, body: dict | None = None) -> tuple[float, dict]:
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"} if data else {})
    t = time.perf_counter()
    with urllib.request.urlopen(req, timeout=600) as r:
        raw = r.read()
    return time.perf_counter() - t, json.loads(raw)


class Stacks:
    def __init__(self, a: argparse.Namespace):
        self.tt, self.atlas, self.env, self.out = a.tt.rstrip("/"), a.atlas.rstrip("/"), a.env, Path(a.out)
        self.out.mkdir(parents=True, exist_ok=True)
        _, meta = fetch(f"{self.atlas}/api/meta?env={self.env}")
        self.classes = [c["class"] for c in meta["classes"]]
        self.shared_keys = sorted({f["key"] for f in meta["facets"] if f["class"] == "*"})
        self.all_keys = sorted({f["key"] if f["class"] == "*" else f"{f['class']}/{f['key']}" for f in meta["facets"]})
        self.cols = "&".join("collection=" + urllib.parse.quote(c) for c in self.classes)

    def ask(self, case: str, bbox=None, graph=None) -> dict[str, float]:
        q = self.cols
        if bbox:
            q += "&bbox=" + ",".join(f"{x:.3f}" for x in bbox)
        if graph:
            q += "&graph=" + urllib.parse.quote(graph, safe="")
        state = {"env": self.env, "classes": self.classes}
        if bbox:
            state["bbox"] = list(bbox)
        if graph:
            state["graphs"] = [graph]
        times = {}
        for stack, call in (
            ("tt", lambda: fetch(f"{self.tt}/tiles/facets?{q}")),
            ("ui", lambda: fetch(f"{self.atlas}/api/facets", {**state, "facets": self.shared_keys})),
            ("all", lambda: fetch(f"{self.atlas}/api/facets", {**state, "facets": self.all_keys})),
        ):
            t, answer = call()
            times[stack] = t
            (self.out / f"{case}.{stack}.json").write_text(json.dumps(answer))
        return times


def norm(v) -> str:
    """A facet value as text: the atlas answers booleans and numbers as JSON, TripleTrail as text."""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(float(v))
    try:
        return repr(float(v))
    except (TypeError, ValueError):
        return str(v)


def differences(out: Path, case: str) -> list[str]:
    """Count differences, per collection, between TripleTrail and the atlas (`all`)."""
    tt = json.loads((out / f"{case}.tt.json").read_text())
    ra = json.loads((out / f"{case}.all.json").read_text())
    # the atlas's by_class counts features without a geometry too; TripleTrail's `features` does not
    unlocated = ra.get("unlocated_by_class") or {}
    by_class = {c: n - unlocated.get(c, 0) for c, n in ra.get("by_class", {}).items()}
    facets = ra.get("facets", {})
    diffs = []
    for c in tt["collections"]:
        name, n = c["collection"], c["features"]
        if n != by_class.get(name, 0):
            diffs.append(f"{case}\t{name}\tfeatures\ttt={n}\tatlas={by_class.get(name, 0)}")
        if not n:
            continue
        for f in c["facets"]:
            if f.get("text"):
                continue
            theirs = facets.get(f"{name}/{f['key']}")
            if theirs is None:
                continue  # a shared facet: the atlas only sums it over the classes
            if f.get("range"):
                a = (f.get("min"), f.get("max"), f.get("count"))
                b = (theirs.get("min"), theirs.get("max"), theirs.get("count"))
                if a[2] != b[2] or (a[2] and (float(a[0]) != float(b[0]) or float(a[1]) != float(b[1]))):
                    diffs.append(f"{case}\t{name}\t{f['key']}\ttt={a}\tatlas={b}")
                continue
            mine = {norm(v["value"]): v["count"] for v in f.get("values", [])}
            other = {norm(v["value"]): v["count"] for v in theirs.get("values", [])}
            if not f.get("more"):
                # TripleTrail lists every value: the atlas's must be the same, as far as it lists
                other = dict(list(other.items())[: max(len(mine), 50)])
            else:
                other = {k: v for k, v in other.items() if k in mine}
            bad = {k for k in mine.keys() | other.keys() if mine.get(k) != other.get(k)}
            if bad:
                ex = sorted(bad)[:3]
                diffs.append(f"{case}\t{name}\t{f['key']}\t{len(bad)} values differ, e.g. "
                             + "; ".join(f"{k}: tt={mine.get(k)} atlas={other.get(k)}" for k in ex))
    return diffs


def summary(name: str, rows: list[dict[str, float]]) -> str:
    def stat(xs):
        xs = sorted(xs)
        p95 = statistics.quantiles(xs, n=20)[18] if len(xs) >= 2 else xs[0]
        return statistics.median(xs) * 1000, p95 * 1000, xs[-1] * 1000
    s = {k: stat([r[k] for r in rows]) for k in ("tt", "ui", "all")}
    cells = "\t".join("%.0f/%.0f/%.0f" % s[k] for k in ("tt", "ui", "all"))
    return (f"{name}\t{len(rows)}\t{cells}\t"
            f"{s['tt'][0] / s['all'][0]:.2f}x / {s['tt'][1] / s['all'][1]:.2f}x\t"
            f"{s['tt'][0] / s['ui'][0]:.2f}x / {s['tt'][1] / s['ui'][1]:.2f}x")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tt", required=True, help="TripleTrail dataset URL, e.g. http://127.0.0.1:7899/ds")
    ap.add_argument("--atlas", required=True, help="RINF Atlas API URL, e.g. http://127.0.0.1:8000")
    ap.add_argument("--env", default="prod")
    ap.add_argument("--graph", default="http://data.europa.eu/949/graph/0088")
    ap.add_argument("--boxes", type=int, default=40)
    ap.add_argument("--graph-boxes", type=int, default=20)
    ap.add_argument("--seed", type=int, default=490)
    ap.add_argument("--put", help="N-Triples of --graph to write again for the after-write case")
    ap.add_argument("--atlas-load", help="shell command that writes --put into the atlas (atlas load-file ...)")
    ap.add_argument("--out", default="atlas-facets-out")
    a = ap.parse_args()
    s = Stacks(a)
    cases: list[tuple[str, list[dict[str, float]]]] = []
    names: list[str] = []

    def run(group: str, case: str, **kw):
        t = s.ask(case, **kw)
        names.append(case)
        print(f"{case}\t" + "\t".join(f"{k}={v * 1000:.0f} ms" for k, v in t.items()), file=sys.stderr)
        for g, rows in cases:
            if g == group:
                rows.append(t)
                return
        cases.append((group, [t]))

    run("unfiltered", "unfiltered")
    for city, b in CITIES.items():
        run("city boxes", f"box-{city}", bbox=b)
    r = random.Random(a.seed)
    boxes = []
    for _ in range(a.boxes + a.graph_boxes):
        x, y = r.uniform(-1, 20), r.uniform(43, 60)
        boxes.append((x, y, x + 0.2, y + 0.1))
    for i, b in enumerate(boxes[: a.boxes]):
        run("new boxes", f"box-{i}", bbox=b)
    for i, b in enumerate(boxes[a.boxes:]):
        run("new boxes + graph", f"box-graph-{i}", bbox=b, graph=a.graph)
    if a.put:
        # One triple more, so that the write changes the data: the same triples back leave
        # TripleTrail's data version, and so its counts, as they were.
        body = Path(a.put).read_bytes().rstrip(b"\n") + (
            b'\n<urn:x-bench:atlas-facets> <http://www.w3.org/2000/01/rdf-schema#label> "changed" .\n'
        )
        req = urllib.request.Request(f"{s.tt}/data?graph={urllib.parse.quote(a.graph, safe='')}", data=body,
                                     method="PUT", headers={"Content-Type": "application/n-triples"})
        t = time.perf_counter()
        urllib.request.urlopen(req, timeout=3600).read()
        print(f"PUT on TripleTrail\t{time.perf_counter() - t:.1f} s", file=sys.stderr)
        if a.atlas_load:
            t = time.perf_counter()
            subprocess.run(a.atlas_load, shell=True, check=True)
            print(f"load on the atlas\t{time.perf_counter() - t:.1f} s", file=sys.stderr)
        run("first after a write", "after-put")
        x, y = r.uniform(3, 6), r.uniform(50, 52)
        run("new box after a write", "after-put-box", bbox=(x, y, x + 0.2, y + 0.1))
    print("case\tn\tTripleTrail p50/p95/max ms\tatlas ui\tatlas all\tTT/all p50 / p95\tTT/ui p50 / p95")
    for g, rows in cases:
        print(summary(g, rows))
    diffs = [d for c in names for d in differences(s.out, c)]
    print(f"\n{len(diffs)} count differences (TripleTrail vs the atlas, all facets)")
    for d in diffs:
        print(d)


if __name__ == "__main__":
    main()

