#!/usr/bin/env python3
"""Writes summary.json, the headline numbers of the benchmark results, next to the dashboard's
CSV files (bench/v2/results/dashboard). The website reads it from a tag of this repository:

    https://raw.githubusercontent.com/Matdata-eu/tripletrail-bench/<tag>/bench/v2/results/dashboard/summary.json

    python3 site/summary.py bench/v2/results/dashboard

For each dataset of each suite: TripleTrail's number, every other engine's, and how many times
faster TripleTrail is (`speedup` > 1) or slower (< 1). Lower is better for times, higher for
query mixes per hour. A BSBM mix with wrong result counts (the dashboard's CSV files mark them,
#96) is no headline number. The spatial means count a query an engine failed or timed out on as
twice its timeout, as Sparqloscope's means do (#98), leave out a query either engine answered
wrongly (#96), and give how many of the queries each engine answered.
Standard library only.
"""

import csv
import json
import math
import os
import sys

ENGINE = "tripletrail"


def rows(d, name):
    path = os.path.join(d, name)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) and v > 0 else None


def compare(groups, metric, lower_is_better=True):
    """groups: {key: {engine: value}} -> [{key, unit, tripletrail, others: {engine: {value, speedup}}}]"""
    out = []
    for key, by_engine in sorted(groups.items()):
        ours = by_engine.get(ENGINE)
        if ours is None:
            continue
        others = {}
        for engine, v in sorted(by_engine.items()):
            if engine == ENGINE:
                continue
            speedup = v / ours if lower_is_better else ours / v
            others[engine] = {"value": v, "speedup": round(speedup, 2)}
        out.append({"dataset": key, "metric": metric, "tripletrail": ours, "others": others})
    return out


def gmean(xs):
    xs = [x for x in xs if x]
    return math.exp(sum(math.log(x) for x in xs) / len(xs)) if xs else None


# The statuses of a query an engine was asked but did not answer: it failed (an error or a
# timeout) or answered wrongly (#96). "n/a" (not run on that engine) is not one of them.
NOT_ANSWERED = ("failed", "wrong answer")


def spatial_time(r):
    """The time a spatial query counts for in a mean (#98): its p50 when answered; when it
    failed or timed out, twice its timeout (Sparqloscope's penalty, as QLever's evaluation
    scores it). None when it was answered wrongly (#96 leaves those out of the means), not asked,
    or its timeout is unknown."""
    status = r.get("status") or "ok"
    if status == "ok":
        return num(r.get("p50_ms"))
    if status == "failed":
        t = num(r.get("timeout_s"))
        return 2 * t * 1000 if t else None
    return None


def spatial_means(qrows):
    """Spatial queries per dataset: TripleTrail against each engine, the geometric mean of
    spatial_time over the queries both were asked, so a query one of them failed counts against
    it rather than dropping out. A query either answered wrongly is left out of that pair's mean,
    but counted in `total` and as not answered. `answered`, `tripletrail_answered`: how many
    each answered (right)."""
    per = {}
    for r in qrows:
        status = r.get("status") or "ok"
        if status != "ok" and status not in NOT_ANSWERED:
            continue
        per.setdefault(r["dataset"], {}).setdefault(r["query"], {})[r["engine"]] = (spatial_time(r), status == "ok")
    out = []
    for ds, queries in sorted(per.items()):
        engines = sorted({e for q in queries.values() for e in q} - {ENGINE})
        others = {}
        for e in engines:
            both = [q for q in queries.values() if ENGINE in q and e in q]
            timed = [q for q in both if q[ENGINE][0] and q[e][0]]
            if not timed:
                continue
            ours, theirs = gmean([q[ENGINE][0] for q in timed]), gmean([q[e][0] for q in timed])
            others[e] = {"value": round(theirs, 3), "tripletrail": round(ours, 3), "speedup": round(theirs / ours, 2),
                         "total": len(both), "answered": sum(q[e][1] for q in both),
                         "tripletrail_answered": sum(q[ENGINE][1] for q in both)}
        if others:
            out.append({"dataset": ds, "metric": "geometric mean p50 over the queries both were asked, "
                        "one failed or timed out counted as 2 x its timeout, one answered wrongly left out (ms)",
                        "others": others})
    return out


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "bench/v2/results/dashboard"
    suites = {}

    g = {}
    for r in rows(d, "summary.csv"):
        v = num(r["geomean_ms"])
        if v:
            g.setdefault(r["dataset"], {})[r["engine"]] = v
    suites["sparqloscope_geomean_ms"] = compare(g, "geometric mean query time (ms)")

    g = {}
    for r in rows(d, "bsbm_qmph.csv"):
        v = num(r["qmph"])
        # A mix with wrong result counts is no headline number (#96).
        if v and not r.get("wrong"):
            g.setdefault(f"{r['scale']} {r['usecase']}", {})[r["engine"]] = v
    suites["bsbm_qmph"] = compare(g, "query mixes per hour", lower_is_better=False)

    g = {}
    for r in rows(d, "trainmarks_load.csv"):
        v = num(r["load_s"])
        if v:
            g.setdefault(r["scale"], {})[r["engine"]] = v
    suites["trainmarks_load_s"] = compare(g, "load time (s)")

    g = {}
    for r in rows(d, "spatial_load.csv"):
        v = num(r["load_s"])
        if v:
            g.setdefault(r["dataset"], {})[r["engine"]] = v
    suites["spatial_load_s"] = compare(g, "load time (s)")

    suites["spatial_queries_p50_ms"] = spatial_means(rows(d, "spatial_queries.csv"))

    prov = rows(d, "provenance.csv")
    out = {"engine": ENGINE, "provenance": prov, "suites": suites}
    with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"summary.json: {sum(len(v) for v in suites.values())} comparisons")


if __name__ == "__main__":
    main()
