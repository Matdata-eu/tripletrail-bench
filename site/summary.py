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
wrongly (#96), and give how many of the queries each engine answered. TripleTrail is compared
only with engines measured in the same run (provenance.csv's run, #95): an engine from another
run is listed under `other_runs`, with its value and the date of its run but no speedup.

`tables` holds the numbers of the website's benchmark tables (tripletrail-website#21), so the site
builds them from this one file at a named commit of this repository: per table, one row per
measured thing with a cell per engine (`value`, or a `status` of failed, timeout, wrong, n/a; and
`other_run`, the date, when it comes from another run than TripleTrail's), and `runs`, the
runs the table's numbers come from (date, machine, TripleTrail commit, engines).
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


class Runs:
    """Which run measured each engine of a suite's dataset, from provenance.csv (#95). A later
    run of some engines only replaces their results, so one dataset can hold several runs.
    TripleTrail is compared only with engines of its own run."""

    def __init__(self, prov):
        self.by = {}
        for r in prov:
            engines = (r.get("engines") or "").split()
            # Another OSM extract is another run, whatever the manifest (#95).
            key = (r.get("run") or f"{r.get('commit', '')} {r.get('date', '')}") + "|" + (r.get("extract") or "")
            for e in engines:
                self.by.setdefault((r["suite"], r["dataset"]), {})[e] = (key, r.get("date", ""))

    def of(self, suites, ds, engine):
        """(run, date) of the engine's results on ds, the first of suites that lists the dataset
        with engines; None when no manifest says (results from before run manifests)."""
        for s in suites:
            per = self.by.get((s, ds))
            if per:
                return per.get(engine)
        return None

    def other(self, suites, ds, engine):
        """The date of the other run, when engine's results on ds come from another run than
        TripleTrail's; None when they come from the same run or it is not known."""
        ours, theirs = self.of(suites, ds, ENGINE), self.of(suites, ds, engine)
        if ours and theirs and ours[0] != theirs[0]:
            return theirs[1] or "an unrecorded date"
        return None


NO_RUNS = Runs([])


def compare(groups, metric, lower_is_better=True, runs=NO_RUNS, where=lambda key: ((), key)):
    """groups: {key: {engine: value}} -> [{key, unit, tripletrail, others: {engine: {value, speedup}},
    other_runs: {engine: {value, date}}}]. where(key) gives the provenance suites and dataset of
    a key; an engine measured in another run than TripleTrail goes to other_runs, with no speedup
    (#95)."""
    out = []
    for key, by_engine in sorted(groups.items()):
        ours = by_engine.get(ENGINE)
        if ours is None:
            continue
        others, other_runs = {}, {}
        suites, ds = where(key)
        for engine, v in sorted(by_engine.items()):
            if engine == ENGINE:
                continue
            date = runs.other(suites, ds, engine)
            if date:
                other_runs[engine] = {"value": v, "date": date}
                continue
            speedup = v / ours if lower_is_better else ours / v
            others[engine] = {"value": v, "speedup": round(speedup, 2)}
        item = {"dataset": key, "metric": metric, "tripletrail": ours, "others": others}
        if other_runs:
            item["other_runs"] = other_runs
        out.append(item)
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


# The provenance suites of a spatial dataset: benchmark v2, or for OSM at scale its own suite.
SPATIAL_SUITES = ("v2", "scale")


def spatial_means(qrows, runs=NO_RUNS):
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
        other_runs = {}
        for e in engines:
            both = [q for q in queries.values() if ENGINE in q and e in q]
            date = runs.other(SPATIAL_SUITES, ds, e)
            if date and both:
                other_runs[e] = {"date": date, "total": len(both)}
                continue
            timed = [q for q in both if q[ENGINE][0] and q[e][0]]
            if not timed:
                continue
            ours, theirs = gmean([q[ENGINE][0] for q in timed]), gmean([q[e][0] for q in timed])
            others[e] = {"value": round(theirs, 3), "tripletrail": round(ours, 3), "speedup": round(theirs / ours, 2),
                         "total": len(both), "answered": sum(q[e][1] for q in both),
                         "tripletrail_answered": sum(q[ENGINE][1] for q in both)}
        if others or other_runs:
            out.append({"dataset": ds, "metric": "geometric mean p50 over the queries both were asked, "
                        "one failed or timed out counted as 2 x its timeout, one answered wrongly left out (ms)",
                        "others": others,
                        **({"other_runs": other_runs} if other_runs else {})})
    return out


# The update query of Trainmarks, left out of its mean as the dashboard does.
TRAINMARKS_UPDATE = "q6_delete_insert"


def table_runs(prov, suites, datasets):
    """The runs that measured a table's datasets: date, machine, hardware, inference level,
    TripleTrail commit, engines and which of the datasets."""
    out, seen = [], set()
    for r in prov:
        if r["suite"] in suites and r["dataset"] in datasets and (r.get("engines") or "").strip():
            key = (r.get("run"), r.get("commit"), r.get("date"))
            if key in seen:
                # The same run on several datasets: one entry with all their engines.
                for x in out:
                    if (x["run"], x["commit"], x["date"]) == key:
                        x["engines"] = sorted(set(x["engines"]) | set(r["engines"].split()))
                        x["datasets"] = sorted(set(x["datasets"]) | {r["dataset"]})
                continue
            seen.add(key)
            # Hardware and inference level (#175): a table quotes no number without them. Snapshots
            # from before #175 have neither; their results ran without inference.
            out.append({"run": r.get("run", ""), "date": r.get("date", ""), "machine": r.get("machine", ""),
                        "hardware": r.get("hardware") or "", "inference": r.get("inference") or "none",
                        "commit": r.get("commit", ""), "engines": sorted(r["engines"].split()),
                        "datasets": [r["dataset"]]})
    return sorted(out, key=lambda x: (x["date"], x["run"]))


def cell(value=None, status="ok", **more):
    c = {"value": round(value, 3) if value is not None else None, "status": status}
    c.update({k: v for k, v in more.items() if v})
    return c


def with_runs(rows_, runs, where):
    """Marks each cell measured in another run than TripleTrail's (#95) with that run's date."""
    for row in rows_:
        suites, ds = where(row["key"])
        for e, c in row["cells"].items():
            if e != ENGINE:
                date = runs.other(suites, ds, e)
                if date:
                    c["other_run"] = date
    return rows_


def tables(d, prov, runs):
    """The website's tables (see the module's doc)."""
    out = {}

    by = {}
    for r in rows(d, "bsbm_qmph.csv"):
        key = f"{r['scale']} {r['usecase']}"
        v = num(r["qmph"])
        # No QMpH: the engine has no result for the workload (QLever has no update workload).
        by.setdefault(key, {})[r["engine"]] = cell(v, "wrong" if r.get("wrong") else ("ok" if v else "n/a"),
                                                   note=r.get("note"))
    bsbm_where = lambda k: (("bsbm",), k.split()[0].removeprefix("bsbm-"))  # noqa: E731
    out["bsbm_qmph"] = {"metric": "query mixes per hour", "higher_is_better": True,
                        "rows": with_runs([{"key": k, "cells": c} for k, c in sorted(by.items())], runs, bsbm_where),
                        "runs": table_runs(prov, ("bsbm",), {k.split()[0].removeprefix("bsbm-") for k in by})}

    by = {}
    for r in rows(d, "summary.csv"):
        by.setdefault(r["dataset"], {})[r["engine"]] = cell(
            num(r["geomean_ms"]), answered=int(r.get("answered") or 0), timed_out=int(r.get("timed_out") or 0),
            failed=int(r.get("failed") or 0), wrong=int(r.get("wrong") or 0))
    out["sparqloscope_geomean_ms"] = {
        "metric": "geometric mean query time (ms)",
        "rows": with_runs([{"key": k, "cells": c} for k, c in sorted(by.items())], runs, lambda k: (("sparqloscope",), k)),
        "runs": table_runs(prov, ("sparqloscope",), set(by))}

    times = {}
    for r in rows(d, "trainmarks_queries.csv"):
        if r["query"] != TRAINMARKS_UPDATE:
            times.setdefault(r["scale"], {}).setdefault(r["engine"], {})[r["query"]] = num(r["warm_ms"])
    by = {}
    for scale, per in times.items():
        queries = {q for e in per.values() for q in e}
        for e, qs in per.items():
            ok = len(qs) == len(queries) and all(qs.values())
            by.setdefault(f"{scale} queries", {})[e] = cell(gmean(qs.values()) if ok else None, "ok" if ok else "failed")
    for r in rows(d, "trainmarks_load.csv"):
        v = num(r["load_s"])
        by.setdefault(f"{r['scale']} load", {})[r["engine"]] = cell(v, "ok" if v else "failed")
    out["trainmarks"] = {"metric": "geometric mean of the warm medians of the read queries (ms); load in s",
                         "rows": with_runs([{"key": k, "cells": c} for k, c in sorted(by.items())], runs,
                                           lambda k: (("trainmarks",), k.split()[0])),
                         "runs": table_runs(prov, ("trainmarks",), set(times))}

    by = {}
    for r in rows(d, "spatial_queries.csv"):
        status = r.get("status") or "ok"
        status = {"wrong answer": "wrong"}.get(status, status)
        by.setdefault(f"{r['dataset']} {r['query']}", {})[r["engine"]] = cell(
            num(r.get("p50_ms")) if status == "ok" else None, status, family=r.get("family"))
    for r in rows(d, "spatial_load.csv"):
        by.setdefault(f"{r['dataset']} load", {})[r["engine"]] = cell(num(r["load_s"]))
        by.setdefault(f"{r['dataset']} disk", {})[r["engine"]] = cell(num(r["disk_gib"]))
    out["spatial"] = {"metric": "warm median (p50) per query in ms; load in s; disk in GiB",
                      "rows": with_runs([{"key": k, "cells": c} for k, c in sorted(by.items())], runs,
                                        lambda k: (SPATIAL_SUITES, k.split()[0])),
                      "runs": table_runs(prov, SPATIAL_SUITES, {k.split()[0] for k in by})}

    by = {}
    for r in rows(d, "geographica.csv"):
        for k in ("queries", "answered", "partial", "timeout", "error", "fastest"):
            by.setdefault(k, {})[r["engine"]] = {"value": int(r[k]), "status": "ok"}
    out["geographica"] = {"metric": "queries answered, answered with some values unbound, timed out, failed, "
                                    "and fastest complete answer",
                          "rows": with_runs([{"key": k, "cells": c} for k, c in by.items()], runs,
                                            lambda k: (("geographica",), "all")),
                          "runs": table_runs(prov, ("geographica",), {"all"})}

    by = {}
    for r in rows(d, "updates.csv"):
        failed = int(r.get("failed") or 0)
        v = num(r.get("us_per_triple"))
        by.setdefault(f"{r['dataset']} {r['op']} {r['size']}", {})[r["engine"]] = cell(
            v if not failed else None, "failed" if failed or not v else "ok")
    out["updates_us_per_triple"] = {
        "metric": "microseconds per triple over all batches of a size",
        "rows": with_runs([{"key": k, "cells": c} for k, c in sorted(by.items(), key=lambda x: (
            x[0].split()[0], x[0].split()[1], int(x[0].split()[2])))], runs,
            lambda k: (("updates",), k.split()[0])),
        "runs": table_runs(prov, ("updates",), {k.split()[0] for k in by})}
    return out


def main():
    d = sys.argv[1] if len(sys.argv) > 1 else "bench/v2/results/dashboard"
    suites = {}
    prov = rows(d, "provenance.csv")
    runs = Runs(prov)

    g = {}
    for r in rows(d, "summary.csv"):
        v = num(r["geomean_ms"])
        if v:
            g.setdefault(r["dataset"], {})[r["engine"]] = v
    suites["sparqloscope_geomean_ms"] = compare(g, "geometric mean query time (ms)", runs=runs,
                                                where=lambda k: (("sparqloscope",), k))

    g = {}
    for r in rows(d, "bsbm_qmph.csv"):
        v = num(r["qmph"])
        # A mix with wrong result counts is no headline number (#96).
        if v and not r.get("wrong"):
            g.setdefault(f"{r['scale']} {r['usecase']}", {})[r["engine"]] = v
    suites["bsbm_qmph"] = compare(g, "query mixes per hour", lower_is_better=False, runs=runs,
                                  where=lambda k: (("bsbm",), k.split()[0].removeprefix("bsbm-")))

    g = {}
    for r in rows(d, "trainmarks_load.csv"):
        v = num(r["load_s"])
        if v:
            g.setdefault(r["scale"], {})[r["engine"]] = v
    suites["trainmarks_load_s"] = compare(g, "load time (s)", runs=runs, where=lambda k: (("trainmarks",), k))

    g = {}
    for r in rows(d, "spatial_load.csv"):
        v = num(r["load_s"])
        if v:
            g.setdefault(r["dataset"], {})[r["engine"]] = v
    suites["spatial_load_s"] = compare(g, "load time (s)", runs=runs, where=lambda k: (SPATIAL_SUITES, k))

    suites["spatial_queries_p50_ms"] = spatial_means(rows(d, "spatial_queries.csv"), runs)

    out = {"engine": ENGINE, "provenance": prov, "suites": suites, "tables": tables(d, prov, runs)}
    with open(os.path.join(d, "summary.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
        f.write("\n")
    print(f"summary.json: {sum(len(v) for v in suites.values())} comparisons")


if __name__ == "__main__":
    main()
