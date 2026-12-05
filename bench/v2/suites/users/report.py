#!/usr/bin/env python3
"""Writes report.md of a users run (tripletrail-bench#174) from the folder's results.jsonl,
levels.json and env.json: per workload, the requests per second and p50 / p95 / p99 latency
at each number of users and inference level, and the most users each level served within the
p95 target.
    report.py <results/users/<size>>   SLO_MS: the p95 target, default 1000"""
import json
import os
import sys


def load(d):
    rows = [json.loads(line) for line in open(os.path.join(d, "results.jsonl")) if line.strip()]
    levels = json.load(open(os.path.join(d, "levels.json"))) if os.path.exists(os.path.join(d, "levels.json")) else []
    env = json.load(open(os.path.join(d, "env.json"))) if os.path.exists(os.path.join(d, "env.json")) else {}
    return rows, levels, env


def ok(r, slo):
    """A point is served when nothing failed, every checked answer was right, and p95 is within slo."""
    a = r["all"]
    return a["errors"] == 0 and not a.get("wrong") and a["n"] > 0 and a.get("p95_ms", a["p99_ms"]) <= slo


def served(rows, slo):
    """(engine, level, workload) -> the most users served within the target (0: none)."""
    best = {}
    for r in rows:
        k = (r["engine"], r.get("inference", ""), r["workload"])
        best.setdefault(k, 0)
        if ok(r, slo):
            best[k] = max(best[k], r["clients"])
    return best


def hardware(env):
    mem = env.get("memory", "")
    try:
        mem = f"{int(mem.split()[0]) / 1048576:.0f} GB RAM"
    except (ValueError, IndexError):
        pass
    return f"{env.get('cpu', '?')}, {env.get('cpus', '?')} cores, {mem}"


def report(d, slo):
    rows, levels, env = load(d)
    cfgs = []
    for r in rows:
        k = (r["engine"], r.get("inference", ""))
        if k not in cfgs:
            cfgs.append(k)
    by = {(r["engine"], r.get("inference", ""), r["workload"], r["clients"]): r for r in rows}
    workloads = list(dict.fromkeys(r["workload"] for r in rows))
    think = sorted({r.get("think_ms", 0) for r in rows})
    pool = sorted({r.get("pool", 0) for r in rows})
    out = ["# Simultaneous users with inference", "",
           f"Hardware: {hardware(env)}; the load generator ran on the same machine. "
           f"TripleTrail {env.get('tripletrail_commit', '?')[:8]}, harness {env.get('bench_commit', '?')[:8]}.", "",
           f"Each user waits a think time (exponential, mean {', '.join(f'{t} ms' for t in think)}) before each "
           f"request, on {'its own keep-alive connection' if pool == [0] else f'{pool} shared connections'}. "
           "Cells: requests per second, p50 / p95 / p99 in ms at the client. Answers of the workloads "
           "that need entailment are checked against what the level implies; a wrong count is listed. "
           "See `suites/users/README.md`.", ""]
    if levels:
        out += ["| engine | inference | inferred triples | memory after start | load s |", "|---|---|---:|---|---:|"]
        for lv in levels:
            ld = lv.get("load") or {}
            n = lv.get("inferred_triples")
            out.append(f"| {lv['engine']} | {lv['inference']} | {n:,} | {lv.get('rss_after_start', '')} | "
                       f"{ld.get('load_s', 0) + ld.get('start_s', 0):.1f} |" if isinstance(n, int) else
                       f"| {lv['engine']} | {lv['inference']} | ? | {lv.get('rss_after_start', '')} | |")
        out.append("")
    best = served(rows, slo)
    out += [f"## Most users served with p95 ≤ {slo:g} ms, no errors and no wrong answers", "",
            "| workload | " + " | ".join(f"{e} ({lv})" for e, lv in cfgs) + " |", "|---" * (len(cfgs) + 1) + "|"]
    for w in workloads:
        out.append(f"| {w} | " + " | ".join(f"{best.get((e, lv, w), 0):,}" for e, lv in cfgs) + " |")
    out.append("")
    for w in workloads:
        out += [f"## {w}", "", "| users | " + " | ".join(f"{e} ({lv})" for e, lv in cfgs) + " |",
                "|---" * (len(cfgs) + 1) + "|"]
        for c in sorted({r["clients"] for r in rows if r["workload"] == w}):
            cells = []
            for e, lv in cfgs:
                r = by.get((e, lv, w, c))
                if not r:
                    cells.append("")
                    continue
                a = r["all"]
                bad = "".join([f", {a['errors']:,} errors" if a["errors"] else "",
                               f", {a['wrong']:,} wrong" if a.get("wrong") else ""])
                cells.append(f"{r['ops_per_s']:,.0f} ({a['p50_ms']:.1f} / {a.get('p95_ms', 0):.1f} / {a['p99_ms']:.1f}{bad})")
            out.append(f"| {c:,} | " + " | ".join(cells) + " |")
        out.append("")
        firsts = [(e, lv, r) for (e, lv, ww, _), r in by.items() if ww == w and (r.get("first_error") or r.get("first_wrong"))]
        for e, lv, r in firsts[:6]:
            out.append(f"- {e} ({lv}), {r['clients']:,} users: {r.get('first_error') or r.get('first_wrong')}")
        if firsts:
            out.append("")
    return "\n".join(out)


if __name__ == "__main__":
    d = sys.argv[1]
    md = report(d, float(os.environ.get("SLO_MS", "1000")))
    open(os.path.join(d, "report.md"), "w").write(md)
    print(os.path.join(d, "report.md"))
