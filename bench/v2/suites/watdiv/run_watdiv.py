#!/usr/bin/env python3
"""WatDiv basic testing on the SPARQL engines of benchmark v2 (tripletrail-bench#186).

WatDiv (the Waterloo SPARQL Diversity Test Suite, https://dsg.uwaterloo.ca/watdiv/) generates
an e-commerce graph of any size and instantiates query templates of four join shapes: linear
(L1-L5), star (S1-S7), snowflake (F1-F5) and complex (C1-C3), the 20 templates of its basic
testing. Its site lets anyone download and use the generator provided they cite the WatDiv
paper (Aluç, Hartig, Özsu, Daugherty: "Diversified Stress Testing of RDF Data Management
Systems", ISWC 2014); there is no license file. So no code, template or query of it is copied
here: `fetch` downloads the v0.6 source (md5-checked) at run time and builds it in a container,
and the templates are read from that download.

The generator seeds its random numbers with the time; the build replaces that seed with a fixed
one (WATDIV_SEED), so that every run makes the same data and the same queries.

  run_watdiv.py fetch                    download and build the generator (docker image)
  run_watdiv.py generate --dataset 10M   -> $BENCH_WORK/data/watdiv-10M.nt and its queries
      10M is scale factor 100 (about 11 M triples), 100M scale factor 1000; queries: --instances
      per template (default 5) in $BENCH_WORK/watdiv/watdiv-10M.queries.json
  run_watdiv.py run --dataset 10M --engine E [--skip-load] [--warm 3]
      load the data (engines/E.sh load), start the engine, then for every query one cold run,
      one warm-up and --warm timed runs (median).
      -> results/watdiv/<dataset>/<engine>.json
  run_watdiv.py report                   -> results/watdiv/report.md

Times are wall-clock at the client over HTTP, all rows fetched. A template's time is the
geometric mean of its instances' medians; an instance whose row count differs from the majority
of the engines (majority.py) is counted as wrong and left out.
"""
import argparse
import glob
import hashlib
import json
import os
import shutil
import statistics
import subprocess
import sys
import tarfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, V2)
from majority import wrong as off_majority  # noqa: E402
from run import Sparql  # noqa: E402

WORK = os.environ.get("BENCH_WORK", os.path.join(V2, "work"))
OUT = os.path.join(V2, "results", "watdiv")
DIR = os.path.join(WORK, "watdiv")
URL = "https://dsg.uwaterloo.ca/watdiv/watdiv_v06.tar"
MD5 = "9eac247dfdec044d7fa0141ea3ad361f"
IMAGE = "tripletrail-bench-watdiv:v06"
BASE_IMAGE = os.environ.get("WATDIV_BASE_IMAGE", "mirror.gcr.io/library/debian:bookworm-slim")
SEED = 42
# Dataset name -> WatDiv scale factor (1 is about 110,000 triples).
SCALES = {"10M": 100, "100M": 1000}
SHAPES = {"linear": ["L1", "L2", "L3", "L4", "L5"],
          "star": ["S1", "S2", "S3", "S4", "S5", "S6", "S7"],
          "snowflake": ["F1", "F2", "F3", "F4", "F5"],
          "complex": ["C1", "C2", "C3"]}
TEMPLATES = [t for ts in SHAPES.values() for t in ts]
ENGINES = ["tripletrail", "oxigraph", "qlever", "jena", "graphdb", "maplib"]
TIMEOUT = 300

DOCKERFILE = f"""FROM {BASE_IMAGE}
RUN apt-get update && apt-get install -y --no-install-recommends g++ make libboost-dev \\
    libboost-date-time-dev wamerican && rm -rf /var/lib/apt/lists/*
COPY watdiv /watdiv
WORKDIR /watdiv
# A fixed seed instead of the time, so that every run makes the same data and queries.
RUN sed -i 's/time(0)/WATDIV_SEED/; s/time(NULL)/WATDIV_SEED/' src/model.cpp \\
    && make CFLAGS="-std=c++0x -O2 -w -DWATDIV_SEED={SEED}u" && test -x bin/Release/watdiv
WORKDIR /watdiv/bin/Release
"""


def sh(*cmd, capture=True, **kw):
    r = subprocess.run(cmd, capture_output=capture, text=True, **kw)
    if r.returncode != 0:
        raise RuntimeError(f"{' '.join(cmd)} failed:\n{(r.stderr or '')[-3000:]}")
    return (r.stdout or "").strip()


def engine(e, *args):
    return sh(os.path.join(V2, "engines", f"{e}.sh"), *args)


def have_image():
    return subprocess.run(["docker", "image", "inspect", IMAGE], capture_output=True).returncode == 0


def cmd_fetch(_a=None):
    if have_image():
        return
    os.makedirs(DIR, exist_ok=True)
    tar = os.path.join(DIR, "watdiv_v06.tar")
    if not os.path.exists(tar):
        urllib.request.urlretrieve(URL, tar + ".part")
        os.replace(tar + ".part", tar)
    got = hashlib.md5(open(tar, "rb").read()).hexdigest()
    if got != MD5:
        sys.exit(f"{tar}: md5 {got}, expected {MD5}")
    ctx = os.path.join(DIR, "build")
    shutil.rmtree(ctx, ignore_errors=True)
    os.makedirs(ctx)
    with tarfile.open(tar) as t:
        t.extractall(ctx, filter="data")
    open(os.path.join(ctx, "Dockerfile"), "w").write(DOCKERFILE)
    sh("docker", "build", "-q", "-t", IMAGE, ctx, capture=False)


def queries_path(ds):
    return os.path.join(DIR, f"watdiv-{ds}.queries.json")


def watdiv(out, *args, stdout=None):
    """Runs the generator in its image, with `out` (its saved model) as the working files."""
    cmd = ["docker", "run", "--rm", "--network", "none", "-u", f"{os.getuid()}:{os.getgid()}",
           "-v", f"{out}:/out", IMAGE, "sh", "-c",
           # The generator reads ../../files and writes saved.txt where it runs.
           "cp /out/saved.txt . 2>/dev/null; ./watdiv " + " ".join(args)
           + "; rc=$?; [ -f saved.txt ] && cp saved.txt /out/; exit $rc"]
    r = subprocess.run(cmd, stdout=stdout, stderr=subprocess.PIPE, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"watdiv {' '.join(args)} failed:\n{r.stderr[-3000:]}")


def split_queries(text):
    """The queries the generator wrote, one after another, each starting with SELECT."""
    out, cur = [], []
    for line in text.splitlines():
        if line.startswith("SELECT") and cur:
            out.append("\n".join(cur).strip())
            cur = []
        if line.strip() or cur:
            cur.append(line)
    if cur:
        out.append("\n".join(cur).strip())
    return out


def cmd_generate(a):
    cmd_fetch()
    ds = a.dataset
    model = os.path.join(DIR, f"model-{ds}")
    os.makedirs(model, exist_ok=True)
    os.makedirs(os.path.join(WORK, "data"), exist_ok=True)
    dst = os.path.join(WORK, "data", f"watdiv-{ds}.nt")
    if not os.path.exists(dst):
        with open(dst + ".part", "w") as f:
            watdiv(model, "-d", "../../model/wsdbm-data-model.txt", str(SCALES[ds]), stdout=f)
        os.replace(dst + ".part", dst)
        n = sum(1 for line in open(dst, "rb") if line.strip())
        json.dump({"dataset": f"watdiv-{ds}", "scale_factor": SCALES[ds], "triples": n},
                  open(dst[:-3] + ".meta.json", "w"))
        print(f"{dst}: {n} triples")
    queries = {}
    for t in TEMPLATES:
        with open(os.path.join(model, f"{t}.txt"), "w") as f:
            watdiv(model, "-q", "../../model/wsdbm-data-model.txt", f"../../testsuite/{t}.txt",
                   str(a.instances), "1", stdout=f)
        qs = split_queries(open(os.path.join(model, f"{t}.txt")).read())
        if len(qs) != a.instances:
            sys.exit(f"{t}: {len(qs)} queries, expected {a.instances}")
        queries[t] = qs
    json.dump({"dataset": f"watdiv-{ds}", "seed": SEED, "instances": a.instances,
               "queries": queries}, open(queries_path(ds), "w"), indent=1)
    print(queries_path(ds))


def summary(ts):
    return {"n": len(ts), "median_ms": round(statistics.median(ts) * 1000, 3),
            "min_ms": round(min(ts) * 1000, 3), "max_ms": round(max(ts) * 1000, 3)} if ts else {}


def cmd_run(a):
    ds = f"watdiv-{a.dataset}"
    meta = json.load(open(os.path.join(WORK, "data", f"{ds}.meta.json")))
    qs = json.load(open(queries_path(a.dataset)))
    os.makedirs(os.path.join(OUT, a.dataset), exist_ok=True)
    path = os.path.join(OUT, a.dataset, f"{a.engine}.json")
    rec = {"engine": a.engine, "dataset": ds, "triples": meta["triples"], "seed": qs["seed"],
           "instances": qs["instances"], "warm_runs": a.warm, "timeout_s": TIMEOUT, "queries": {}}
    if not a.skip_load:
        print(f"loading {ds} into {a.engine}", flush=True)
        rec["load"] = json.loads(engine(a.engine, "load", ds).splitlines()[-1])
    engine(a.engine, "start", ds)
    cl = Sparql(a.engine, engine(a.engine, "endpoint"))
    try:
        for t in TEMPLATES:
            runs = []
            for i, text in enumerate(qs["queries"][t]):
                r = {"runs": []}
                try:
                    for _ in range(2 + a.warm):
                        cl.before_run()
                        dt, rows = cl.query(text, TIMEOUT)
                        r["runs"].append(round(dt * 1000, 3))
                        r["rows"] = len(rows)
                    r["status"] = "ok"
                    r["cold_ms"] = r["runs"][0]
                    r["warm"] = summary([x / 1000 for x in r["runs"][2:]])
                except Exception as e:  # noqa: BLE001 - recorded, not hidden
                    timed_out = "timeout" in str(e).lower() or "timed out" in str(e).lower()
                    r.update(status="timeout" if timed_out else "failed", reason=str(e)[:600])
                    # A query an engine gave up on may still run: start it again for the next.
                    engine(a.engine, "stop")
                    engine(a.engine, "start", ds)
                    cl = Sparql(a.engine, engine(a.engine, "endpoint"))
                runs.append(r)
                print(f"{a.engine} {ds} {t}#{i}: {r.get('warm', {}).get('median_ms', r.get('status'))} ms"
                      f" ({r.get('rows', '-')} rows)", flush=True)
            rec["queries"][t] = runs
    finally:
        engine(a.engine, "stop")
    json.dump(rec, open(path, "w"), indent=1)
    print(path)


def fmt(ms):
    if ms is None:
        return ""
    return f"{ms:.1f}" if ms < 100 else f"{ms:,.0f}"


def template_times(recs, es):
    """{engine: {template: (geometric mean of the right instances' medians, wrong, failed)}}."""
    out = {e: {} for e in es}
    for t in TEMPLATES:
        n = max(len(recs[e]["queries"].get(t, [])) for e in es)
        bad = []
        for i in range(n):
            rows = {e: recs[e]["queries"][t][i]["rows"] for e in es
                    if i < len(recs[e]["queries"].get(t, []))
                    and recs[e]["queries"][t][i].get("status") == "ok"}
            bad.append(off_majority(rows))
        for e in es:
            ms, wrong, failed = [], 0, 0
            for i, r in enumerate(recs[e]["queries"].get(t, [])):
                if r.get("status") != "ok":
                    failed += 1
                elif e in bad[i]:
                    wrong += 1
                else:
                    ms.append(max(r["warm"]["median_ms"], 0.001))
            out[e][t] = (statistics.geometric_mean(ms) if ms else None, wrong, failed)
    return out


def cmd_report(_a):
    lines = ["# WatDiv basic testing", "",
             "Data and queries from the WatDiv v0.6 generator (https://dsg.uwaterloo.ca/watdiv/, "
             "downloaded and built at run time, its seed fixed), the 20 basic testing templates "
             "in four join shapes, a few instances each, run over HTTP against each engine's "
             "SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). "
             "Query times in ms: per template, the geometric mean over its instances of the "
             "median of the warm runs. An instance whose row count differs from the majority of "
             "the engines (at least two, more than half of those that answered) is wrong and left "
             "out; wrong (w) and failed or timed-out (f) instances are counted after the time. "
             "Geometric means per shape and overall are over the templates with a time.", ""]
    for ds in SCALES:
        recs = {}
        for f in glob.glob(os.path.join(OUT, ds, "*.json")):
            r = json.load(open(f))
            recs[r["engine"]] = r
        if not recs:
            continue
        es = [e for e in ENGINES if e in recs] + sorted(set(recs) - set(ENGINES))
        times = template_times(recs, es)
        first = next(iter(recs.values()))
        lines += [f"## watdiv-{ds} ({first['triples']:,} triples, {first['instances']} instances "
                  f"per template, seed {first['seed']})", "",
                  "| | " + " | ".join(es) + " |", "|---|" + "---:|" * len(es),
                  "| load (s) | " + " | ".join(str(recs[e].get("load", {}).get("load_s", "")) for e in es) + " |"]
        for t in TEMPLATES:
            cells = []
            for e in es:
                g, w, f = times[e][t]
                c = fmt(g) if g is not None else "-"
                marks = (f" {w}w" if w else "") + (f" {f}f" if f else "")
                cells.append(c + marks)
            lines.append(f"| {t} | " + " | ".join(cells) + " |")
        for shape, ts in list(SHAPES.items()) + [("all", TEMPLATES)]:
            cells = []
            for e in es:
                ms = [times[e][t][0] for t in ts if times[e][t][0] is not None]
                g = fmt(statistics.geometric_mean(ms)) if ms else ""
                cells.append(g if len(ms) == len(ts) or not ms else f"{g} ({len(ms)} of {len(ts)})")
            lines.append(f"| geometric mean {shape} | " + " | ".join(cells) + " |")
        lines.append("")
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "report.md"), "w").write("\n".join(lines))
    print(os.path.join(OUT, "report.md"))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    sp.add_parser("fetch")
    g = sp.add_parser("generate")
    g.add_argument("--dataset", choices=list(SCALES), default="10M")
    g.add_argument("--instances", type=int, default=5)
    r = sp.add_parser("run")
    r.add_argument("--dataset", choices=list(SCALES), default="10M")
    r.add_argument("--engine", required=True)
    r.add_argument("--skip-load", action="store_true")
    r.add_argument("--warm", type=int, default=3)
    sp.add_parser("report")
    a = p.parse_args()
    {"fetch": cmd_fetch, "generate": cmd_generate, "run": cmd_run, "report": cmd_report}[a.cmd](a)


if __name__ == "__main__":
    sys.exit(main())
