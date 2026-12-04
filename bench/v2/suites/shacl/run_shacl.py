#!/usr/bin/env python3
"""SHACL validation suite: the ERA RINF shapes, in three profiles, on a RINF dataset, with each
engine's own validator (tracker: #30; phase 0 and the engine commands: run_phase0.py).

  run_shacl.py setup                       engines into $BENCH_WORK/shacl-engines (downloads, a
                                           Python venv, the RDF4J jar built in a Maven container)
  run_shacl.py run --dataset D [--engine E ...]
                                           D = rinf-<graph code> (rinf-0076 Norway, rinf-0080
                                           Germany) or rinf-all; fetches data and shapes on first use
  run_shacl.py inject --dataset D [--engine E ...]
                                           seeded violations (inject.py) in D, validated with the
                                           era-local profile before and after: recall and precision
  run_shacl.py update --dataset D [--engine E ...]
                                           the cost of validating a write of 1,000 triples in the
                                           store engines (updates.py)
  run_shacl.py report                      results/shacl/report.md from every results/shacl/<D>/

Profiles, all made at run time from ERA's ERA-RINF-shapes.ttl (fetch_shapes.sh):
  core       the SHACL Core part: every sh:sparql constraint and every SPARQL target removed
  era-local  the shapes as published minus those ERA marks era:scope "global" (5 SPARQL
             constraints and 2 property shapes), so a country graph can be validated on its own
  era        the shapes as published

Each engine validates <D> plus the ERA ontology and code lists (one N-Triples file) with each
profile, and results/shacl/<D>/<profile>/<engine>.json gets: every run's wall time (the whole
command: start, parsing, validation, report), the cold run's and the median of three warm runs
(made when the cold run is under SHACL_REPEAT_BELOW seconds, 300), the validation time without
loading (logged by the engine, or the time minus a load-only run's), peak memory (the cgroup's
memory.peak where possible), the results by severity and the SHA-256 of the sorted result keys
(focus node, path, constraint component, severity). Where engines' keys differ, results/shacl/<D>/<profile>/differences.json
counts the keys only one of them gives, by path, constraint component and severity, against
TopBraid's keys (or Jena's when TopBraid has none): it names no focus node (the key files stay
in $BENCH_WORK, for the engines run_suite.sh runs one at a time). A timeout (SHACL_TIMEOUT, 3600 s) or a crash is recorded as the result,
and an engine that times out skips the dataset's later profiles; an engine that timed out or
failed on a profile of a smaller dataset (one already in results/shacl/) skips it on this one. Reports hold RINF values, so
they stay in $BENCH_WORK; only the JSON is committed.
"""
import argparse
import glob
import json
import os
import re
import shutil
import statistics
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, V2)
import inject  # noqa: E402
import updates  # noqa: E402
from check_versions import read as read_versions  # noqa: E402
import run_phase0  # noqa: E402

W = os.environ.get("BENCH_WORK", os.path.join(V2, "work"))
ENG = os.path.join(W, "shacl-engines")
RESULTS = os.path.join(V2, "results", "shacl")
ENGINES = ["tripletrail", "jena", "topbraid", "graphdb", "rdf4j", "pyshacl"]
PROFILES = ["core", "era-local", "era"]
REPEAT_BELOW = float(os.environ.get("SHACL_REPEAT_BELOW", "300"))
INJECT_SEED = int(os.environ.get("SHACL_INJECT_SEED", "31"))
INJECT_RATE = float(os.environ.get("SHACL_INJECT_RATE", "0.01"))
INJECT_PROFILE = "era-local"

# Pinned downloads, checked against their digest: Jena's version and Apache's SHA-512 of it come
# from versions.env (the latest release, tripletrail-bench#140), TopBraid's SHA-256 is pinned here.
_V = {**read_versions(), **{k: v for k, v in os.environ.items() if k in ("JENA_VERSION", "JENA_DIST_SHA512")}}
JENA = (f"apache-jena-{_V['JENA_VERSION']}",
        f"https://archive.apache.org/dist/jena/binaries/apache-jena-{_V['JENA_VERSION']}.tar.gz",
        _V["JENA_DIST_SHA512"])
TOPBRAID = ("shacl-1.5.0", "https://repo1.maven.org/maven2/org/topbraid/shacl/1.5.0/shacl-1.5.0-bin.zip",
            "d09f945c1108cca20aca6110089c3078e762e0c45acaf3c9cd6ac2b08830da71")
PIP = ["rdflib==7.6.0", "pyshacl==0.30.1", "requests"]
MAVEN_IMAGE = "mirror.gcr.io/library/maven:3.9-eclipse-temurin-21"


def sh(cmd, **kw):
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True, **kw)


def fetch(url, sha, out):
    if not os.path.exists(out):
        sh(["curl", "-sSfL", "--retry", "4", "-o", out + ".part", url])
        os.replace(out + ".part", out)
    algo = "sha512" if len(sha) == 128 else "sha256"
    got = subprocess.run([algo + "sum", out], capture_output=True, text=True).stdout.split()[0]
    if got != sha:
        sys.exit(f"{out}: {algo.upper()} {got}, expected {sha}")


def setup():
    os.makedirs(ENG, exist_ok=True)
    name, url, sha = JENA
    if not os.path.isdir(os.path.join(ENG, name)):
        fetch(url, sha, os.path.join(ENG, name + ".tar.gz"))
        sh(["tar", "xzf", os.path.join(ENG, name + ".tar.gz"), "-C", ENG])
    name, url, sha = TOPBRAID
    if not os.path.isdir(os.path.join(ENG, name)):
        fetch(url, sha, os.path.join(ENG, name + ".zip"))
        sh(["unzip", "-q", "-o", os.path.join(ENG, name + ".zip"), "-d", ENG])
    venv = os.path.join(ENG, "py")
    if not os.path.exists(os.path.join(venv, "bin", "pyshacl")):
        sh([sys.executable, "-m", "venv", venv])
        sh([os.path.join(venv, "bin", "pip"), "install", "-q"] + PIP)
    jar = os.path.join(ENG, "rdf4j-shacl-validate.jar")
    if not os.path.exists(jar):
        # Java 21 has no Maven on the bench server: build the jar in a Maven container.
        build = os.path.join(ENG, "rdf4j-build")
        shutil.rmtree(build, ignore_errors=True)
        shutil.copytree(os.path.join(HERE, "rdf4j"), build, ignore=shutil.ignore_patterns("target"))
        sh(["docker", "run", "--rm", "-u", f"{os.getuid()}:{os.getgid()}", "-e", "HOME=/tmp",
            "-v", f"{build}:/src", "-w", "/src", MAVEN_IMAGE,
            "mvn", "-q", "-B", "-Dmaven.repo.local=/tmp/m2", "package", "-DskipTests"])
        shutil.copy(os.path.join(build, "target", "rdf4j-shacl-validate.jar"), jar)
    print("engines ready in", ENG)


# Exception messages that cannot hold data. Any other message is left out: Java and Python
# messages quote the literal or IRI they failed on, and the results are public.
SAFE_MESSAGES = ("java.lang.OutOfMemoryError: Java heap space",)


def error_line(log, code):
    """What a failed engine's log says went wrong, without data: the class of its first exception
    or error (as `Exception in thread "main" X`, `Caused by: X` or a line starting with X), or our
    own scripts' `graphdb: ...` line, else the exit code."""
    cls = re.compile(r"^(?:Exception in thread \"[^\"]*\" |Caused by: )?([\w.$]+(?:Exception|Error))\b")
    for line in open(log, errors="replace").read().splitlines():
        line = line.strip()
        if line.startswith("graphdb: ") and "container peak memory" not in line:
            return line[:120]
        m = cls.match(line)
        if m:
            return next((s for s in SAFE_MESSAGES if s in line), m.group(1))
    return f"exit {code}"


def engine_env():
    """The environment run_phase0's commands read, pointing at the engines of setup()."""
    heap = os.environ.get("JAVA_HEAP", "48g")
    stack = os.environ.get("JAVA_STACK", "1g")
    env = {
        "JENA_HOME": os.path.join(ENG, JENA[0]),
        "TOPBRAID_HOME": os.path.join(ENG, TOPBRAID[0]),
        "RDF4J_JAR": os.path.join(ENG, "rdf4j-shacl-validate.jar"),
        "JAVA_HEAP": heap,
        # A deep thread stack: java.util.regex recurses once per repetition, so a sh:pattern on a
        # long literal (all of RINF has some) overflows the default 1 MB stack.
        "JAVA_STACK": stack,
        "JVM_ARGS": f"-Xmx{heap} -Xss{stack}",
        "GRAPHDB_HEAP": os.environ.get("GRAPHDB_HEAP", heap),
        "PATH": os.path.join(ENG, "py", "bin") + os.pathsep + os.environ["PATH"],
    }
    if "TRIPLETRAIL_BIN" not in os.environ:
        core = os.path.join(V2, "..", "..", "core", "target", "release", "tripletrail")
        env["TRIPLETRAIL_BIN"] = os.path.abspath(core) if os.path.exists(core) else "tripletrail"
    return env


def profiles(shapes_ttl, out_dir):
    """Writes core.ttl, era-local.ttl and era.ttl into out_dir (rdflib; the shapes are small)."""
    import rdflib
    from rdflib.namespace import RDF
    SH = rdflib.Namespace("http://www.w3.org/ns/shacl#")
    SCOPE = rdflib.URIRef("http://data.europa.eu/949/scope")
    os.makedirs(out_dir, exist_ok=True)
    era = rdflib.Graph().parse(shapes_ttl)
    shutil.copy(shapes_ttl, os.path.join(out_dir, "era.ttl"))

    local = rdflib.Graph()
    for t in era:
        local.add(t)
    for node in set(era.subjects(SCOPE, rdflib.Literal("global"))):
        # Unlinked from every shape, a global constraint or property shape is never checked.
        for s, p in list(local.subject_predicates(node)):
            local.remove((s, p, node))
    local.serialize(os.path.join(out_dir, "era-local.ttl"), format="turtle")

    core = rdflib.Graph()
    for t in era:
        core.add(t)
    for s, c in list(core.subject_objects(SH.sparql)):
        core.remove((s, SH.sparql, c))
    for s, t in list(core.subject_objects(SH.target)):
        if (t, RDF.type, SH.SPARQLTarget) in core:
            core.remove((s, SH.target, t))
    core.serialize(os.path.join(out_dir, "core.ttl"), format="turtle")
    return {p: os.path.join(out_dir, f"{p}.ttl") for p in PROFILES}


def prepare(ds):
    """The dataset's data file (RINF + lookup) and the three profiles."""
    data_dir = os.path.join(W, "data")
    shacl_dir = os.path.join(data_dir, "shacl")
    env = dict(os.environ, **engine_env())
    rinf = os.path.join(data_dir, f"{ds}.nt")
    if not os.path.exists(rinf):
        sh([sys.executable, os.path.join(V2, "suites", "data", "fetch_rinf.py"), ds.removeprefix("rinf-")], env=env)
    if not os.path.exists(os.path.join(shacl_dir, "lookup.nt")):
        sh([os.path.join(HERE, "fetch_shapes.sh")], env=env)
    data = os.path.join(shacl_dir, f"{ds}.nt")
    if not os.path.exists(data):
        with open(data + ".part", "wb") as out:
            for f in (rinf, os.path.join(shacl_dir, "lookup.nt")):
                with open(f, "rb") as src:
                    shutil.copyfileobj(src, out, 1 << 24)
        os.replace(data + ".part", data)
    return data, profiles(os.path.join(shacl_dir, "era-rinf-shapes.ttl"), os.path.join(shacl_dir, "profiles"))


def validation_seconds(engine, log):
    """The validation time an engine logs apart from loading, where it does."""
    import re
    pats = {"tripletrail": r"(?:does not conform|conforms) in ([\d.]+) s",
            "graphdb": r"validated in ([\d.]+) s",
            "rdf4j": r"(?:does not conform|conforms) in ([\d.]+) s"}
    m = re.search(pats[engine], log) if engine in pats else None
    return float(m.group(1)) if m else None


PLAN_TIME = re.compile(r"Execution of plan took (\d+) ms for:\n(<[^>\s]*>|\S+)")


def slowest_shapes(engine, log, n=10):
    """The n shapes with the longest plan execution, as RDF4J's performance log gives them
    (summed over a shape's plans, from the data's transaction on: the shapes' own comes first),
    or None for an engine that reports no time per shape. A shape is its IRI, or "blank" for a
    blank node. RDF4J may run plans in parallel, so the times can add up to more than the
    validation's."""
    if engine != "rdf4j":
        return None
    log = log[log.find("loaded the shapes in"):] if "loaded the shapes in" in log else log
    ms = {}
    for t, shape in PLAN_TIME.findall(log):
        shape = shape[1:-1] if shape.startswith("<") else "blank"
        ms[shape] = ms.get(shape, 0) + int(t)
    return [{"shape": s, "ms": t} for s, t in sorted(ms.items(), key=lambda kv: (-kv[1], kv[0]))[:n]]


# Engines that log no validation time of their own: it is their time minus that of a load-only run.
NO_VALIDATION_LOG = ("jena", "topbraid", "pyshacl")


def run_one(engine, data, shapes, out, keys_out=None, once=False, load=None):
    """One engine on one profile: a cold run (the first, as the engine starts from nothing; the
    OS page cache stays warm, dropping it needs root), then three warm runs when the cold one
    took under SHACL_REPEAT_BELOW seconds and succeeded (once: the cold run only). wall_s and
    validate_s are the warm runs' medians, or the cold run's without warm runs; cold holds the
    cold run's. With load (load_only()'s record), an engine of NO_VALIDATION_LOG gets validate_s
    as its time minus the load-only run's. With keys_out, the report's distinct result keys are
    written there (a work file)."""
    report = os.path.join(out, f"{engine}.report.ttl")
    cmd, stdout_to = run_phase0.commands(data, shapes, report)[engine]
    runs = []
    while True:
        if os.path.exists(report):
            os.remove(report)
        r = run_phase0.run(engine, cmd, stdout_to, out)
        log = open(os.path.join(out, f"{engine}.log")).read()
        run_phase0.peak_from_log(r, log)
        r["validate_s"] = validation_seconds(engine, log)
        shapes_ms = slowest_shapes(engine, log)
        if shapes_ms is not None:
            r["slowest_shapes"] = shapes_ms
        r["phase"] = "warm" if runs else "cold"
        runs.append(r)
        if once or r["timed_out"] or r["exit"] not in (0, 1) or runs[0]["wall_s"] >= REPEAT_BELOW or len(runs) == 4:
            break
    warm = [r for r in runs if r["phase"] == "warm"] or runs
    rec = {"engine": engine, "version": run_phase0.version(engine), "timeout_s": run_phase0.TIMEOUT,
           "runs": runs, "wall_s": statistics.median(r["wall_s"] for r in warm),
           "cold": {"wall_s": runs[0]["wall_s"]}, "warm_runs": len(runs) - 1,
           "peak_rss_bytes": max(r["peak_rss_bytes"] for r in runs),
           "peak_memory_bytes": max(r["peak_memory_bytes"] for r in runs),
           "peak_source": runs[0]["peak_source"],
           "timed_out": runs[-1]["timed_out"], "exit": runs[-1]["exit"]}
    # The slowest shapes of the run whose time is the median's (or the cold run's): even a run
    # that timed out keeps the shapes it finished, marked partial.
    if "slowest_shapes" in runs[0]:
        mid = min(warm, key=lambda r: abs(r["wall_s"] - rec["wall_s"]))
        rec["slowest_shapes"] = {"shapes": mid["slowest_shapes"], "partial": mid["timed_out"] or mid["exit"] not in (0, 1)}
        for r in runs:
            r.pop("slowest_shapes", None)
    v = [r["validate_s"] for r in warm if r["validate_s"] is not None]
    if v:
        rec["validate_s"] = statistics.median(v)
        rec["validate_source"] = "engine log"
        if runs[0]["validate_s"] is not None:
            rec["cold"]["validate_s"] = runs[0]["validate_s"]
    elif load and "wall_s" in load and engine in NO_VALIDATION_LOG and not rec["timed_out"] and rec["exit"] in (0, 1):
        rec["load_s"] = load["wall_s"]
        rec["validate_s"] = round(max(rec["wall_s"] - load["wall_s"], 0), 3)
        rec["cold"]["validate_s"] = round(max(runs[0]["wall_s"] - load["cold"]["wall_s"], 0), 3)
        rec["validate_source"] = "time minus a load-only run"
    if os.path.exists(report) and os.path.getsize(report) and not rec["timed_out"]:
        rec["report_bytes"] = os.path.getsize(report)
        rec.update(run_phase0.count_report(report, keys_out))
    if "results" not in rec:
        rec["error"] = "timed out" if rec["timed_out"] else error_line(os.path.join(out, f"{engine}.log"), rec["exit"])
    # The report holds RINF values: it is not kept once counted.
    if os.path.exists(report):
        os.remove(report)
    return rec


EMPTY_SHAPES = "@prefix sh: <http://www.w3.org/ns/shacl#> .\n"


def load_only(engine, data, work):
    """The engine's command with a shapes graph that has no shape: start, parsing the data, an
    empty validation and an empty report, cold and warm as run_one() times them. Only for the
    engines of NO_VALIDATION_LOG; None for the others, or when the run fails; {"timed_out": True}
    when it times out, as the engine cannot even load the dataset then."""
    if engine not in NO_VALIDATION_LOG:
        return None
    out = os.path.join(work, "load-only")
    os.makedirs(out, exist_ok=True)
    empty = os.path.join(out, "empty-shapes.ttl")
    with open(empty, "w") as f:
        f.write(EMPTY_SHAPES)
    print(f"=== shacl load-only on {engine}", flush=True)
    rec = run_one(engine, data, empty, out)
    if rec["timed_out"]:
        print(f"!!! shacl load-only timed out on {engine}", flush=True)
        return {"timed_out": True}
    if "results" not in rec:
        print(f"!!! shacl load-only failed on {engine}: {rec['error']}", flush=True)
        return None
    return {k: rec[k] for k in ("wall_s", "cold", "warm_runs")}


def left_out_reason(profile):
    """Why an engine of SHACL_SKIP was not run: the profile file the run read (BENCH_PROFILE, set by
    `bench.sh all <profile>`), or no file name when the job did not come from a profile."""
    if profile:
        return f"left out of this dataset by the benchmark profile ({profile})"
    return "left out of this dataset by the benchmark profile"


def run(ds, engines):
    run_phase0.need_rdflib()
    env = engine_env()
    os.environ.update(env)
    data, shapes = prepare(ds)
    work = os.path.join(W, "shacl", ds)
    timed_out = set()
    triples = sum(1 for _ in open(data, "rb"))
    # Engines the benchmark profile leaves out of this dataset (SHACL_SKIP, bench/v2/profiles):
    # shown in the report as not run, with the reason.
    left_out = os.environ.get("SHACL_SKIP", "").split()
    loads = {}
    for profile in PROFILES:
        res = os.path.join(RESULTS, ds, profile)
        os.makedirs(res, exist_ok=True)
        for engine in left_out:
            json.dump({"engine": engine, "skipped": left_out_reason(os.environ.get("BENCH_PROFILE"))},
                      open(os.path.join(res, f"{engine}.json"), "w"), indent=1)
        keys_dir = os.path.join(work, profile, "keys")
        os.makedirs(keys_dir, exist_ok=True)
        for engine in engines:
            smaller = failed_on_smaller(ds, triples, profile, engine)
            if engine in timed_out:
                rec = {"engine": engine, "skipped": "timed out on an earlier profile of this dataset"}
            elif smaller:
                rec = {"engine": engine, "skipped": smaller}
            else:
                if engine not in loads:
                    loads[engine] = load_only(engine, data, work)
                if (loads[engine] or {}).get("timed_out"):
                    # It cannot load the data within the timeout: no profile would do better.
                    rec = {"engine": engine, "skipped": "its load-only run (no shapes) timed out"}
                else:
                    print(f"=== shacl {ds} {profile} on {engine}", flush=True)
                    rec = run_one(engine, data, shapes[profile], os.path.join(work, profile),
                                  os.path.join(keys_dir, f"{engine}.keys"), load=loads[engine])
                if rec.get("timed_out"):
                    timed_out.add(engine)
                if "error" in rec:
                    print(f"!!! shacl {ds} {profile} failed on {engine}: {rec['error']}", flush=True)
            json.dump(rec, open(os.path.join(res, f"{engine}.json"), "w"), indent=1)
            print(json.dumps({k: v for k, v in rec.items() if k != "runs"}), flush=True)
        differences(keys_dir, res)
    meta = {"dataset": ds, "data_triples": triples,
            "shapes_sha256": subprocess.run(["sha256sum", shapes["era"]], capture_output=True,
                                            text=True).stdout.split()[0],
            "profiles": {p: sum(1 for line in open(f) if line.strip()) for p, f in shapes.items()}}
    json.dump(meta, open(os.path.join(RESULTS, ds, "data.json"), "w"), indent=1)
    report()


def read_keys(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")


def key_diff(a, b):
    """The keys of sorted key files a and b that only one gives: (key, side), side "a" or "b"."""
    ia, ib = read_keys(a), read_keys(b)
    x, y = next(ia, None), next(ib, None)
    while x is not None or y is not None:
        if y is None or (x is not None and x < y):
            yield x, "a"
            x = next(ia, None)
        elif x is None or y < x:
            yield y, "b"
            y = next(ib, None)
        else:
            x, y = next(ia, None), next(ib, None)


def short(iri):
    """A SHACL IRI by its local name (sh:MinCountConstraintComponent as MinCountConstraintComponent)."""
    return iri.removeprefix("http://www.w3.org/ns/shacl#")


def keys_sha256(path):
    """The SHA-256 summary() gives the keys of a key file (joined by newlines, none at the end)."""
    import hashlib
    h = hashlib.sha256()
    for i, k in enumerate(read_keys(path)):
        h.update(("\n" if i else "").encode() + k.encode())
    return h.hexdigest()


def differences(keys_dir, res):
    """Compares each engine's result keys with the reference engine's (TopBraid, else Jena) and
    writes res/differences.json: per engine, the keys only it gives and those only the reference
    gives, counted by path, constraint component and severity. run_suite.sh runs one engine at a
    time, so the key files stay in the work directory (beside the RINF data they come from) for
    the next engine's run, and a key file counts only while its hash is the one in the engine's
    res/<engine>.json. The JSON holds no focus node."""
    files = {}
    for f in glob.glob(os.path.join(keys_dir, "*.keys")):
        engine = os.path.basename(f)[:-5]
        rec = os.path.join(res, f"{engine}.json")
        h = json.load(open(rec)).get("results_sha256") if os.path.exists(rec) else None
        if h and h == keys_sha256(f):
            files[engine] = f
        else:
            os.remove(f)
    ref = next((e for e in ("topbraid", "jena") if e in files), None)
    out = os.path.join(res, "differences.json")
    if os.path.exists(out):
        os.remove(out)
    found = {}
    for engine, f in sorted(files.items()):
        if ref is None or engine == ref:
            continue
        groups, totals = {}, {"a": 0, "b": 0}
        for key, side in key_diff(f, files[ref]):
            _, path, comp, sev = (key.split("\t") + [None] * 4)[:4]
            g = groups.setdefault((path, short(comp or "None"), short(sev or "None")), {"a": 0, "b": 0})
            g[side] += 1
            totals[side] += 1
        if groups:
            found[engine] = {"only_here": totals["a"], "only_in_reference": totals["b"], "by_path": [
                {"path": p, "component": c, "severity": s, "only_here": n["a"], "only_in_reference": n["b"]}
                for (p, c, s), n in sorted(groups.items(), key=lambda kv: -(kv[1]["a"] + kv[1]["b"]))]}
    if found:
        json.dump({"reference": ref, "engines": found}, open(out, "w"), indent=1)


def differences_lines(path):
    """The report's lines for a differences.json: per engine, the keys only it or only the
    reference gives, and the ten largest groups."""
    d = json.load(open(path))
    lines = []
    for e, r in d["engines"].items():
        groups = "; ".join(f"{g['component']} on {g['path']} ({g['severity']}): {g['only_here']:,} only here, "
                           f"{g['only_in_reference']:,} only in {d['reference']}" for g in r["by_path"][:10])
        more = f"; and {len(r['by_path']) - 10} more" if len(r["by_path"]) > 10 else ""
        lines.append(f"- {e} against {d['reference']}: {r['only_here']:,} keys only in {e}, "
                     f"{r['only_in_reference']:,} only in {d['reference']}. {groups}{more}.")
    return lines + [""] if lines else []


def run_inject(ds, engines):
    """Seeded violations in the dataset (inject.py), and each engine's recall and precision on
    them with the era-local profile: it validates the data before and after the mutations, and
    their result keys are compared with the expected ones. An engine that failed, timed out or
    was skipped on era-local in the suite's run of this dataset is skipped here too."""
    run_phase0.need_rdflib()
    os.environ.update(engine_env())
    data, shapes = prepare(ds)
    work = os.path.join(W, "shacl", ds, "injected")
    os.makedirs(work, exist_ok=True)
    manifest_file = os.path.join(work, "manifest.json")
    want = {"seed": INJECT_SEED, "rate": INJECT_RATE}
    if not os.path.exists(manifest_file) or any(json.load(open(manifest_file)).get(k) != v for k, v in want.items()):
        sh([sys.executable, os.path.join(HERE, "inject.py"), data, shapes[INJECT_PROFILE], work,
            "--seed", str(INJECT_SEED), "--rate", str(INJECT_RATE)])
    manifest = json.load(open(manifest_file))
    res = os.path.join(RESULTS, ds, "injected")
    os.makedirs(res, exist_ok=True)
    json.dump(dict(manifest, profile=INJECT_PROFILE), open(os.path.join(res, "manifest.json"), "w"), indent=1)
    for engine in engines:
        suite = os.path.join(RESULTS, ds, INJECT_PROFILE, f"{engine}.json")
        prior = json.load(open(suite)) if os.path.exists(suite) else {}
        if "skipped" in prior or "error" in prior or prior.get("timed_out"):
            rec = {"engine": engine, "skipped": f"no {INJECT_PROFILE} result on {ds}"}
        else:
            print(f"=== shacl {ds} injected on {engine}", flush=True)
            keys = {x: os.path.join(work, f"{engine}.{x}.keys") for x in ("before", "after")}
            before = run_one(engine, data, shapes[INJECT_PROFILE], work, keys["before"], once=True)
            after = run_one(engine, os.path.join(work, "mutated.nt"), shapes[INJECT_PROFILE], work,
                            keys["after"], once=True)
            rec = {"engine": engine, "version": before.get("version")}
            failed = [r for r in (before, after) if "results" not in r]
            if failed:
                rec["error"] = failed[0].get("error", "no report")
            else:
                rec.update(inject.score(work, keys["before"], keys["after"]))
                rec["wall_s"] = {"before": before["wall_s"], "after": after["wall_s"]}
            # The keys hold RINF values: not kept once scored.
            for k in keys.values():
                if os.path.exists(k):
                    os.remove(k)
        json.dump(rec, open(os.path.join(res, f"{engine}.json"), "w"), indent=1)
        print(json.dumps(rec), flush=True)
    report()


def run_update(ds, engines):
    """The cost of validating a write (updates.py): results/shacl/<D>/update/<profile>/<engine>.json."""
    run_phase0.need_rdflib()
    os.environ.update(engine_env())
    data, shapes = prepare(ds)
    rinf_lines = sum(1 for _ in open(os.path.join(W, "data", f"{ds}.nt"), "rb"))
    for engine in engines:
        if engine not in updates.ENGINES:
            print(f"--- shacl update: {engine} is not a store engine here, left out", flush=True)
            continue
        for profile in updates.PROFILES:
            res = os.path.join(RESULTS, ds, "update", profile)
            os.makedirs(res, exist_ok=True)
            print(f"=== shacl {ds} update {profile} on {engine}", flush=True)
            rec = updates.run(engine, profile, data, rinf_lines, shapes[profile], os.path.join(W, "shacl", ds))
            # A full validation after the insert has the data of the suite's run again: same results.
            f = os.path.join(RESULTS, ds, profile, f"{engine}.json")
            full = json.load(open(f)) if os.path.exists(f) else {}
            for st in rec["steps"]:
                if st["step"] == "validate after insert" and full.get("results_sha256") and st.get("results_sha256"):
                    st["same_as_full_run"] = st["results_sha256"] == full["results_sha256"]
            json.dump(rec, open(os.path.join(res, f"{engine}.json"), "w"), indent=1)
            print(json.dumps(rec), flush=True)
    report()


def failed_on_smaller(ds, triples, profile, engine):
    """Why to skip: the engine timed out or failed on this profile of a smaller dataset."""
    for d in glob.glob(os.path.join(RESULTS, "*", "data.json")):
        meta = json.load(open(d))
        if meta["dataset"] == ds or meta["data_triples"] >= triples:
            continue
        f = os.path.join(os.path.dirname(d), profile, f"{engine}.json")
        if not os.path.exists(f):
            continue
        r = json.load(open(f))
        if r.get("timed_out") or ("error" in r and "skipped" not in r):
            return f"{'timed out' if r.get('timed_out') else 'failed'} on {meta['dataset']}"
        if "skipped" in r:
            # Skipped there (after a timeout on an earlier profile, or on a smaller dataset still).
            return f"skipped on {meta['dataset']}: {r['skipped']}"
    return None


def agreement(recs):
    """Per engine: same keys as TopBraid's, as pySHACL's and as the majority's (most engines with
    one hash): "yes", "no", or "" when there is nothing to compare with."""
    hashes = {e: r.get("results_sha256") for e, r in recs.items() if r.get("results_sha256")}
    counts = {}
    for h in hashes.values():
        counts[h] = counts.get(h, 0) + 1
    major = max(counts, key=counts.get) if counts and max(counts.values()) > 1 else None

    def same(e, ref):
        return "" if not ref or e == ref.get("engine") else "yes" if hashes[e] == ref["hash"] else "no"
    refs = [{"engine": r, "hash": hashes[r]} if r in hashes else None for r in ("topbraid", "pyshacl")]
    return {e: (same(e, refs[0]), same(e, refs[1]), "yes" if major and h == major else "no" if major else "")
            for e, h in hashes.items()}


def fmt(x, d=1):
    return "" if x is None else f"{x:,.{d}f}"


def peak_mb(r):
    """Peak memory in MB: the cgroup's (or container's) peak, or ru_maxrss in older results."""
    return fmt(r.get("peak_memory_bytes", r.get("peak_rss_bytes")) / 2**20, 0)


def time_cell(r, key):
    """A time of run_one()'s record: the warm runs' median, the cold run's in brackets when there
    were warm runs, and a dagger when it is the time minus a load-only run's."""
    v = r.get(key)
    if v is None:
        return ""
    cold = r.get("cold", {}).get(key)
    dagger = " †" if key == "validate_s" and r.get("validate_source") == "time minus a load-only run" else ""
    return fmt(v) + dagger + (f" ({fmt(cold)})" if r.get("warm_runs") and cold is not None else "")


def results_cell(r):
    """Results, and the distinct result keys when fewer: an engine can give several results with
    the same key (another value or message of one focus node and path)."""
    d = r.get("distinct_results")
    return f"{r['results']:,}" + (f" ({d:,} distinct)" if d is not None and d != r["results"] else "")


def slowest_lines(recs):
    """The report's lines for the engines that report a time per shape: their ten slowest."""
    lines = []
    for e in ENGINES:
        s = recs.get(e, {}).get("slowest_shapes")
        if not s or not s["shapes"]:
            continue
        shapes = "; ".join(f"`{re.split(r'[/#]', x['shape'])[-1]}` {x['ms']:,} ms" for x in s["shapes"])
        lines.append(f"- {e}'s slowest shapes{' (before it stopped)' if s['partial'] else ''}: {shapes}.")
    return lines + [""] if lines else []


def write_cell(steps, op):
    """A write's time with its validation: TripleTrail's update plus its full validation after it
    (both shown), RDF4J's validated transaction; and the results that validation gave."""
    by = {st["step"]: st for st in steps}
    w, v = by.get(op), by.get(f"validate after {op}")
    if not w or w.get("wall_s") is None or w.get("error"):
        return "", ""
    if v is None:
        return fmt(w["wall_s"], 2), f"{w.get('results', 0):,}"
    if "results" not in v:
        return "", ""
    same = " (as the full run)" if v.get("same_as_full_run") else ""
    return f"{fmt(w['wall_s'] + v['wall_s'], 2)} ({fmt(w['wall_s'], 2)} + {fmt(v['wall_s'], 2)})", f"{v['results']:,}{same}"


def update_lines(ds_dir):
    """The report's table of the cost of validating a write (updates.py)."""
    recs = [json.load(open(f)) for f in sorted(glob.glob(os.path.join(ds_dir, "update", "*", "*.json")))]
    if not recs:
        return []
    n = recs[0].get("triples", 0)
    out = ["### validating a write", "",
           f"{n:,} triples drawn from the data (seed {recs[0].get('seed')}; no blank nodes) are left out of a "
           "store, then one write inserts them and one deletes them (`suites/shacl/updates.py`). The time is the "
           "write with its validation: TripleTrail validates the whole dataset again after a write (update + "
           "validation), GraphDB and RDF4J (ShaclSail) validate what the transaction changed when it commits, so "
           "their results are those of the changed nodes only; GraphDB's time includes sending the triples "
           "over HTTP.", "",
           "| profile | engine | insert (s) | results after insert | delete (s) | results after delete |",
           "|---|---|---:|---:|---:|---:|"]
    for profile in PROFILES:
        for e in ENGINES:
            r = next((x for x in recs if x["engine"] == e and x["profile"] == profile), None)
            if not r:
                continue
            ins, dele = write_cell(r["steps"], "insert"), write_cell(r["steps"], "delete")
            # A failed step shows the error, and the steps after it nothing.
            if r.get("error") and not ins[0]:
                ins = (r["error"], "")
            elif r.get("error") and not dele[0]:
                dele = (r["error"], "")
            out.append(f"| {profile} | {e} | {ins[0]} | {ins[1]} | {dele[0]} | {dele[1]} |")
    return out + [""]


def report():
    out = ["# SHACL validation suite", "",
           "The ERA RINF shapes on RINF data, in three profiles (`suites/shacl/run_shacl.py`): `core` is "
           "SHACL Core only, `era-local` leaves out the shapes ERA marks as global, `era` is the shapes as "
           "published. Time is the whole command: the median of 3 warm runs after a cold one when the cold run "
           f"is under {REPEAT_BELOW:.0f} s, with the cold run in brackets, else the cold run alone. Validation "
           "excludes loading: the engine's own validation time where it logs one, else (†) the time minus that "
           "of a load-only run (the same command with a shapes graph that has no shape). Peak memory is the "
           "engine's cgroup `memory.peak` (GraphDB: its container's) where the run could make one, else the "
           "largest process's resident memory (`peak_source` in the JSON). Same "
           "results compares the sorted result keys (focus node, path, constraint component, severity) with "
           "TopBraid's, pySHACL's and the majority's; results shows the distinct keys too when an engine gives "
           "several results with one key. The slowest shapes are listed where an engine reports a time per "
           "shape: only RDF4J does (its performance log, summed per shape over its plans, which can run in "
           "parallel); the other engines do not report one.", ""]
    for d in sorted(glob.glob(os.path.join(RESULTS, "*", "data.json"))):
        ds_dir = os.path.dirname(d)
        meta = json.load(open(d))
        out += [f"## {meta['dataset']} ({meta['data_triples']:,} triples with the ontology and code lists)", ""]
        for profile in PROFILES:
            recs = {os.path.basename(p)[:-5]: json.load(open(p))
                    for p in sorted(glob.glob(os.path.join(ds_dir, profile, "*.json")))
                    if not p.endswith("differences.json")}
            if not recs:
                continue
            agree = agreement(recs)
            out += [f"### {profile}", "",
                    "| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |",
                    "|---|---:|---:|---:|---:|---:|---:|---|---|---|"]
            for e in ENGINES:
                r = recs.get(e)
                if not r:
                    continue
                if "skipped" in r:
                    out.append(f"| {e} | skipped: {r['skipped']} | | | | | | | | |")
                    continue
                if "results" not in r:
                    out.append(f"| {e} | {fmt(r['wall_s'])} ({r.get('error', '')}) | | {peak_mb(r)} | | | | | | |")
                    continue
                sev = r.get("by_severity", {})
                a = agree.get(e, ("", "", ""))
                out.append(f"| {e} | {time_cell(r, 'wall_s')} | {time_cell(r, 'validate_s')} | "
                           f"{peak_mb(r)} | {results_cell(r)} | {sev.get('Violation', 0):,} | "
                           f"{sev.get('Warning', 0):,} | {a[0]} | {a[1]} | {a[2]} |")
            out.append("")
            out += slowest_lines(recs)
            diff = os.path.join(ds_dir, profile, "differences.json")
            if os.path.exists(diff):
                out += differences_lines(diff)
        inj = os.path.join(ds_dir, "injected", "manifest.json")
        if os.path.exists(inj):
            m = json.load(open(inj))
            kinds = ", ".join(f"{k} {n:,}" for k, n in m["by_kind"].items())
            out += ["### injected violations", "",
                    f"{m['mutated']:,} violations injected (seed {m['seed']}, {m['rate']:.0%} of "
                    f"{m['focus_nodes']:,} focus nodes drawn: {kinds}; `suites/shacl/inject.py`), "
                    f"validated with the {m.get('profile', INJECT_PROFILE)} profile before and after. "
                    "Recall is the share of injected violations reported; precision the share of new "
                    f"results on one of the {m['touched_nodes']:,} nodes the mutations touched (the "
                    "mutated nodes, the objects of removed triples and up to three hops upstream).", "",
                    "| engine | recall | precision | found | new results | missed (by component) |",
                    "|---|---:|---:|---:|---:|---|"]
            for e in ENGINES:
                f = os.path.join(ds_dir, "injected", f"{e}.json")
                if not os.path.exists(f):
                    continue
                r = json.load(open(f))
                if "skipped" in r or "error" in r:
                    out.append(f"| {e} | {r.get('skipped') or r.get('error')} | | | | |")
                    continue
                missed = ", ".join(f"{c} {n:,}" for c, n in r["missed_by_component"].items()) or "none"
                out.append(f"| {e} | {r['recall']:.1%} | {'' if r['precision'] is None else format(r['precision'], '.1%')} | "
                           f"{r['found']:,} of {r['expected']:,} | {r['new_results']:,} | {missed} |")
            out.append("")
        out += update_lines(ds_dir)
    notes = os.path.join(RESULTS, "notes.md")
    if os.path.exists(notes):
        out += [open(notes).read().strip(), ""]
    os.makedirs(RESULTS, exist_ok=True)
    open(os.path.join(RESULTS, "report.md"), "w").write("\n".join(out))


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("setup")
    r = sub.add_parser("run")
    r.add_argument("--dataset", required=True)
    r.add_argument("--engine", action="append")
    i = sub.add_parser("inject")
    i.add_argument("--dataset", required=True)
    i.add_argument("--engine", action="append")
    u = sub.add_parser("update")
    u.add_argument("--dataset", required=True)
    u.add_argument("--engine", action="append")
    sub.add_parser("report")
    a = ap.parse_args()
    if a.cmd == "setup":
        setup()
    elif a.cmd == "run":
        run(a.dataset, a.engine or ENGINES)
    elif a.cmd == "inject":
        run_inject(a.dataset, a.engine or ENGINES)
    elif a.cmd == "update":
        run_update(a.dataset, a.engine or updates.ENGINES)
    else:
        report()


if __name__ == "__main__":
    main()
