#!/usr/bin/env python3
"""The cost of validating a write, for the store engines of the SHACL suite (tracker #30):
`run_shacl.py update --dataset D [--engine E ...]` (TripleTrail, GraphDB and RDF4J).

UPDATE_TRIPLES (1,000) triples are drawn from the RINF part of the dataset (seed
SHACL_UPDATE_SEED, 30; no blank nodes, as an inserted blank node is a new one). The engine starts
from the rest (base.nt) with the shapes, then one write inserts the sample and one
deletes it, each validated, with the core and era-local profiles (SHACL_UPDATE_PROFILES):

  tripletrail  load base.nt into a store, validate it, then per write `tripletrail update` (INSERT
               DATA, DELETE DATA) and `tripletrail validate --location`: TripleTrail validates the
               whole dataset again, so the validation after a write is a full one
  rdf4j        `Validate update`: ShaclSail with the shapes, base.nt added without validation, and
               each write one transaction whose commit validates what it changed
  graphdb      graphdb_update.sh: the same over GraphDB's REST API, in a SHACL repository

results/shacl/<D>/update/<profile>/<engine>.json gets per step its time and its results; for
TripleTrail, whether the validation after the insert gives the results of the suite's run on the
whole dataset (same_as_full_run), as it should. The sample and
the base hold RINF values and stay in $BENCH_WORK.
"""
import json
import os
import random
import re

import run_phase0

N = int(os.environ.get("UPDATE_TRIPLES", "1000"))
SEED = int(os.environ.get("SHACL_UPDATE_SEED", "30"))
# core is the profile every store engine can run (RDF4J's transactional validation refuses the
# SPARQL constraints of the ERA shapes that use $PATH); era-local the realistic one.
PROFILES = os.environ.get("SHACL_UPDATE_PROFILES", "core era-local").split()
ENGINES = ["tripletrail", "graphdb", "rdf4j"]
SHAPES_GRAPH = "urn:x-bench:shapes"


def split(data, rinf_lines, work):
    """base.nt (data without the sample) and sample.nt (N lines of the first rinf_lines, the RINF
    part, without blank nodes), made once per seed and size."""
    base, sample, meta = (os.path.join(work, f) for f in ("base.nt", "sample.nt", "sample.json"))
    want = {"seed": SEED, "triples": N, "data_bytes": os.path.getsize(data)}
    if os.path.exists(meta) and json.load(open(meta)) == want:
        return base, sample
    with open(data, "rb") as f:
        candidates = [i for i, line in enumerate(f) if i < rinf_lines and b"_:" not in line and line.strip()]
    chosen = set(random.Random(SEED).sample(candidates, min(N, len(candidates))))
    with open(data, "rb") as f, open(base, "wb") as b, open(sample, "wb") as s:
        for i, line in enumerate(f):
            (s if i in chosen else b).write(line)
    json.dump(want, open(meta, "w"))
    return base, sample


def step(engine, cmd, out, name, report=None):
    """One timed command of an engine's sequence, with its report's results when it writes one."""
    if report and os.path.exists(report):
        os.remove(report)
    r = run_phase0.run(engine, cmd, None, out)
    rec = {"step": name, "wall_s": r["wall_s"], "exit": r["exit"], "timed_out": r["timed_out"],
           "peak_memory_bytes": r["peak_memory_bytes"], "peak_source": r["peak_source"]}
    if report and os.path.exists(report) and os.path.getsize(report):
        rec.update({k: v for k, v in run_phase0.count_report(report).items()
                    if k in ("results", "results_sha256", "report_parse_error")})
        os.remove(report)
    os.replace(os.path.join(out, f"{engine}.log"), os.path.join(out, f"{engine}.{name}.log"))
    return rec


def data_block(sample):
    with open(sample, encoding="utf-8") as f:
        return "".join(line for line in f if line.strip())


def tripletrail(base, sample, shapes, out):
    tt = os.environ.get("TRIPLETRAIL_BIN", "tripletrail")
    store = os.path.join(out, "tripletrail-store")
    report = os.path.join(out, "tripletrail.report.ttl")
    ru = {}
    for op in ("insert", "delete"):
        ru[op] = os.path.join(out, f"{op}.ru")
        with open(ru[op], "w", encoding="utf-8") as f:
            f.write(f"{op.upper()} DATA {{\n{data_block(sample)}}}\n")
    validate = [tt, "validate", "--location", store, "--shapes-graph", SHAPES_GRAPH, "--report", report]
    plan = [("load", [tt, "load", "--location", store, base], None),
            ("load the shapes", [tt, "load", "--location", store, "--graph", SHAPES_GRAPH, shapes], None),
            ("validate", validate, report),
            ("insert", [tt, "update", "--location", store, "--update", ru["insert"]], None),
            ("validate after insert", validate, report),
            ("delete", [tt, "update", "--location", store, "--update", ru["delete"]], None),
            ("validate after delete", validate, report)]
    steps = []
    for name, cmd, rep in plan:
        steps.append(step("tripletrail", cmd, out, name.replace(" ", "-"), rep))
        steps[-1]["step"] = name
        # Exit 1 is "does not conform" only when there is a report: else it is an error.
        if steps[-1]["timed_out"] or steps[-1]["exit"] not in (0, 1) or (rep and "results" not in steps[-1]):
            steps[-1]["error"] = "timed out" if steps[-1]["timed_out"] else f"exit {steps[-1]['exit']}"
            break
    run_phase0.subprocess.run(["rm", "-rf", store], check=False)
    return {"steps": steps, "validation": "the whole dataset again after each write",
            "peak_memory_bytes": max(st["peak_memory_bytes"] for st in steps),
            "peak_source": steps[0]["peak_source"]}


WRITE = re.compile(r"^(insert|delete) (conforms|does not conform) in ([\d.]+) s(?: with (\d+) results)?", re.M)


def transactions(engine, cmd, out):
    """RDF4J's `Validate update` or graphdb_update.sh: one command, whose log times the load and
    each validated transaction."""
    r = run_phase0.run(engine, cmd, None, out)
    log = open(os.path.join(out, f"{engine}.log"), errors="replace").read()
    steps = [{"step": "load", "wall_s": None}]
    m = re.search(r"loaded the data without validation in ([\d.]+) s", log)
    if m:
        steps[0]["wall_s"] = float(m.group(1))
    for op, verdict, s, n in WRITE.findall(log):
        st = {"step": op, "wall_s": float(s), "results": int(n) if n else 0, "conforms": verdict == "conforms"}
        # graphdb_update.sh leaves a refused write's report to count here (and to delete).
        report = os.path.join(out, f"{engine}.{op}.report.ttl")
        if os.path.exists(report):
            st["results"] = run_phase0.count_report(report).get("results")
            os.remove(report)
        steps.append(st)
    rec = {"steps": steps, "wall_s": r["wall_s"], "exit": r["exit"], "timed_out": r["timed_out"],
           "validation": "what each transaction changed"}
    run_phase0.peak_from_log(r, log)
    rec.update(peak_memory_bytes=r["peak_memory_bytes"], peak_source=r["peak_source"])
    if r["timed_out"] or r["exit"] != 0:
        import run_shacl
        rec["error"] = "timed out" if r["timed_out"] else run_shacl.error_line(os.path.join(out, f"{engine}.log"), r["exit"])
    return rec


def rdf4j(base, sample, shapes, out):
    cmd, _ = run_phase0.commands(base, shapes, "")["rdf4j"]
    return transactions("rdf4j", cmd[:cmd.index("-jar") + 2] + ["update", base, sample, shapes], out)


def graphdb(base, sample, shapes, out):
    here = os.path.dirname(os.path.abspath(__file__))
    rec = transactions("graphdb", ["bash", os.path.join(here, "graphdb_update.sh"), base, sample, shapes, out], out)
    # A container left running holds tens of GB (run_phase0.run removes it after a validation).
    run_phase0.subprocess.run(["docker", "rm", "-f", "shacl-graphdb"], stdout=run_phase0.subprocess.DEVNULL,
                              stderr=run_phase0.subprocess.DEVNULL, check=False)
    return rec


def run(engine, profile, data, rinf_lines, shapes, work):
    """One engine's record for results/shacl/<D>/update/<profile>/<engine>.json."""
    out = os.path.join(work, "update")
    os.makedirs(out, exist_ok=True)
    base, sample = split(data, rinf_lines, out)
    rec = {"engine": engine, "version": run_phase0.version(engine), "profile": profile,
           "triples": sum(1 for _ in open(sample, "rb")), "seed": SEED, "timeout_s": run_phase0.TIMEOUT}
    rec.update({"tripletrail": tripletrail, "rdf4j": rdf4j, "graphdb": graphdb}[engine](base, sample, shapes, out))
    return rec
