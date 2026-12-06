#!/usr/bin/env python3
"""Write the CSV files the benchmark dashboard reads, from the results in bench/v2/results.

    python3 bench/v2/dashboard.py [results dir] [out dir]

Defaults: bench/v2/results and bench/v2/results/dashboard. The collect job of the "Benchmarks
(manual)" workflow runs this before it commits a run's results, so every results pull request
carries the dashboard files that match it. Refreshing the dashboard is then: upload these files
to it (see bench/v2/results/dashboard/README.md).

Files (plain CSV, no quoted fields):
  summary.csv            Sparqloscope: dataset,engine,geomean_ms,load_s,answered,timed_out,failed,wrong;
                         wrong = queries whose answer differs from the majority, not in the mean
  categories.csv         Sparqloscope: dataset,category,engine,ms
  bsbm_qmph.csv          BSBM: scale,usecase,engine,qmph,note,wrong (templates with wrong result counts)
  bsbm_aqet.csv          BSBM: scale,usecase,query,engine,ms
  trainmarks_load.csv    Trainmarks: scale,engine,load_s
  trainmarks_queries.csv Trainmarks: scale,query,engine,warm_ms,cold_ms,check ("wrong": rows differ from the majority)
  spatial_load.csv       bench v2: dataset,engine,load_s,disk_gib,triples
  spatial_queries.csv    bench v2: dataset,family,query,engine,status,cold_ms,p50_ms,p95_ms,check,check_note,
                         timeout_s; check is compare.py's verdict (ok, mismatch, unchecked); a mismatch has
                         the status "wrong answer", so it counts as not answered everywhere (#96);
                         timeout_s is the query's timeout (workload.py), whose double the headline means
                         count for a query not answered (#98)
  rinfshapes_queries.csv RINF query shapes: dataset,shape,query,control_of,engine,status,rows_ms,count_ms,rows,title
  shacl.csv              SHACL validation: dataset,profile,engine,status,wall_s,validate_s,peak_mib,results,
                         agrees; status is ok, wrong (its results' hash differs from the majority's, majority.py),
                         timed out, failed or skipped; agrees is yes, no, "no majority" (the engines that
                         finished differ and none has a majority) or empty (only one finished); kept for
                         older readers, shacl_validation.csv has its rows and more
  shacl_validation.csv   SHACL validation (#30): shacl.csv's columns and cold_s, cold_validate_s (the cold run;
                         wall_s and validate_s are the warm runs' medians), validate_source (engine log, or
                         time minus a load-only run), peak_source (cgroup memory.peak, container cgroup or
                         ru_maxrss), violations, warnings, same_as_topbraid and same_as_pyshacl (yes or no:
                         the sorted result keys hash as that engine's do)
  geographica.csv        Geographica 2: engine,queries,answered,partial,timeout,error,fastest, counted as
                         run_geographica.py's report counts them
  updates.csv            update suite: dataset,engine,op,size,us_per_triple,failed (batches that failed)
  provenance.csv         suite,dataset,machine,cpus,commit,date,engines,budget,run,extract,hardware,inference: where and when each
                         result ran, and the memory and cores every engine got (env.json's budget, #94); run
                         is the run manifest's id (empty for results without one), so that comparisons stay
                         within one run (#95); extract is the start of the SHA-256 of a scale job's OSM file
                         (empty before it was kept), and engines are compared only on the same one;
                         hardware is the CPU, cores and RAM of env.json, inference what the engines
                         inferred ("none" unless a suite turned a reasoner on, #175)
  scale.csv              the scale suite (#75): dataset,engine,family,item,warm,cold,unit,status,triples,
                         other_extract,run,run_url,commit; per OSM dataset at scale and engine the load
                         (item load, s), the store on disk (disk, GiB), the memory after start
                         (rss_after_start, GiB) and each query (its id, the warm median and the cold run in
                         ms); other_extract is "yes" when the engine loaded another extract than most did;
                         run, run_url and commit name the run that measured it (latest_runs)
  engine_versions.csv    suite,dataset,engine,version,image: the version of each engine whose results a suite
                         and dataset show, from the run that measured them (as provenance.csv); image is the
                         container image (with its id or digest when the run recorded one)
"""
import csv
import glob
import json
import math
import os
import re
import sys

try:
    import yaml
except ImportError:  # Sparqloscope's files are YAML; without PyYAML its two CSVs are left as they are
    yaml = None

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from compare import verdicts  # noqa: E402
from majority import sparqloscope_answer, sparqloscope_failed, wrong as off_majority  # noqa: E402
from workload import QUERIES as V2_QUERIES  # noqa: E402
OURS_ENGINE = "tripletrail"
ENGINES = ["tripletrail", "oxigraph", "qlever", "jena", "graphdb", "maplib", "postgis"]
# bench v2 datasets in the order the dashboard shows them; any other dataset folder follows.
V2_DATASETS = ["small", "large", "osm_norway", "osm_benelux", "osm_europe", "osm_planet"]
# Same categories as suites/sparqloscope/run_sparqloscope.py (first match wins).
CATEGORIES = [
    ("join", r"^(join|multicolumn-join)"), ("optional", r"^optional"), ("minus", r"^minus"),
    ("exists", r"^exists"), ("union", r"^union"), ("group by / distinct", r"^(group-by|distinct)"),
    ("property path", r"^transitive-path"), ("regex / string", r"^(regex|str)"),
    ("result size", r"^result-size"), ("numeric", r"^numeric"), ("filter / language", r"^filter"),
    ("date", r"^date"), ("count", r"^number-of"),
]


def category(qid):
    for name, pat in CATEGORIES:
        if re.search(pat, qid):
            return name
    return "other"


def gmean(xs):
    return math.exp(sum(math.log(max(x, 1e-4)) for x in xs) / len(xs)) if xs else None


def num(x, digits=3):
    if x is None:
        return ""
    s = f"{x:.{digits}f}".rstrip("0").rstrip(".")
    return s or "0"


def clean(s):
    return str(s).replace(",", ";").replace("\n", " ")


def write(out, name, cols, rows):
    with open(os.path.join(out, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(cols)
        w.writerows(rows)


def ordered(names):
    return [e for e in ENGINES if e in names] + sorted(set(names) - set(ENGINES))


def sparqloscope(res):
    """Per dataset and engine the geometric mean over the queries (failures and timeouts count as
    2 x the timeout); a query whose answer differs from the majority (row count, or the value of
    a one-row answer: suites/sparqloscope's report) is counted under wrong and left out (#96)."""
    summary, cats = [], []
    for d in sorted(glob.glob(os.path.join(res, "sparqloscope", "*", ""))):
        ds = os.path.basename(os.path.dirname(d))
        docs = {}
        for f in glob.glob(os.path.join(d, f"{ds}.*.results.yaml")):
            doc = yaml.safe_load(open(f))
            docs[doc.get("engine") or f.split(".")[-3]] = doc
        answers = {}
        for e, doc in docs.items():
            for r in doc["queries"]:
                if not sparqloscope_failed(r):
                    answers.setdefault(r["query"], {})[e] = sparqloscope_answer(r)
        bad = {q: off_majority(a) for q, a in answers.items()}
        for e in ordered(docs):
            doc = docs[e]
            to = doc.get("timeout", 180)
            times, ok, fail, tout, wrong, bycat = [], 0, 0, 0, 0, {}
            for r in doc["queries"]:
                t = r.get("runtime_info", {}).get("client_time", 0)
                res_ = r.get("results")
                if e in bad.get(r["query"], ()):
                    wrong += 1
                    continue
                if isinstance(res_, str) and res_.startswith("Exception"):
                    msg = res_.lower()
                    if "timeout" in msg or "timed out" in msg or "cancel" in msg:
                        tout += 1
                    else:
                        fail += 1
                    t = 2 * to
                else:
                    ok += 1
                times.append(t)
                bycat.setdefault(category(r["query"]), []).append(t)
            load = doc.get("load", {}).get("load_s")
            summary.append([ds, e, num(gmean(times) * 1000), num(load), ok, tout, fail, wrong])
            for c, _ in CATEGORIES + [("other", "")]:
                if c in bycat:
                    cats.append([ds, c, e, num(gmean(bycat[c]) * 1000)])
    return summary, cats


def bsbm(res):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "suites", "bsbm"))
    from run_bsbm import WRONG_CAUSE, note_of, restart_note, wrong_counts
    # An engine with wrong result counts in a use case has them in its QMpH: the mix cannot be
    # split, so the row says which templates (column wrong) and summary.py leaves it out; their
    # average times are left out of bsbm_aqet.csv (#96).
    qmph, aqet = [], []
    for d in sorted(glob.glob(os.path.join(res, "bsbm", "bsbm-*", "")), key=lambda p: int(p.rstrip("/").split("-")[-1])):
        scale = os.path.basename(os.path.dirname(d))
        recs = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(d, "*.json"))}
        recs_by_engine = {r.get("engine", k): r for k, r in recs.items()}
        for uc in ["explore", "bi", "update"]:
            wrong = wrong_counts(recs_by_engine, uc) if uc != "update" else {}
            for e in ordered(recs):
                u = recs[e].get("usecases", {}).get(uc)
                note = note_of(recs[e].get("engine", e), uc, u)
                # A use case left out of the run, and the restarts after timed-out queries (#149).
                if u and u.get("status") == "skipped":
                    note = "; ".join(filter(None, [note, f"skipped: {u.get('reason', '')}"]))
                note = "; ".join(filter(None, [note, restart_note(u)]))
                if e in wrong:
                    note = "; ".join(filter(None, [note, f"wrong result counts on {' '.join(wrong[e])}"
                                                         + (f" ({WRONG_CAUSE[e]})" if e in WRONG_CAUSE else "")]))
                qmph.append([scale, uc, e, num(u.get("qmph"), 2) if u else "", clean(note), " ".join(wrong.get(e, []))])
                if not u or uc == "update":
                    continue
                for q, s in sorted(u.get("queries", {}).items(), key=lambda kv: int(kv[0])):
                    # Explore Q9 and Q12 (DESCRIBE, CONSTRUCT) are left out: QLever skips them.
                    if uc == "explore" and q in ("9", "12"):
                        continue
                    if f"Q{q}" in wrong.get(e, []):
                        continue
                    if s.get("aqet"):
                        aqet.append([scale, uc, f"Q{q}", e, num(s["aqet"] * 1000)])
    return qmph, aqet


def trainmarks(res):
    """Load times, and per query the warm median; check is "wrong" when the engine's row count
    differs from the majority's, and the dashboard leaves that time out (#96)."""
    load, queries = [], []
    for scale in ["medium", "large", "xlarge"]:
        d = os.path.join(res, "trainmarks", scale)
        recs = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(os.path.join(d, "*.json"))}
        rows = {}
        for e, r in recs.items():
            for q, s in r.get("queries", {}).items():
                if s.get("status") == "ok" and "rows" in s:
                    rows.setdefault(q, {})[e] = s["rows"]
        bad = {q: off_majority(a) for q, a in rows.items()}
        for e in ordered(recs):
            r = recs[e]
            if r.get("load", {}).get("load_s") is not None:
                load.append([scale, e, num(r["load"]["load_s"])])
            for q, s in r.get("queries", {}).items():
                if s.get("status") != "ok":
                    continue
                warm = (s.get("warm") or {}).get("median_ms")
                if warm is None and s.get("runs"):
                    warm = s["runs"][0]
                if warm is None:  # the update query (q6) runs once and records only "ms"
                    warm = s.get("ms")
                cold = s.get("cold_ms") if s.get("warm") else None
                queries.append([scale, q, e, num(warm), num(cold), "wrong" if e in bad.get(q, ()) else ""])
    return load, queries


def v2(res):
    """bench v2 (spatial and routing): per dataset and engine the load record (load.json) and
    one row per query record (<qid>.json), from results/<dataset>/<engine>/."""
    found = {os.path.basename(os.path.dirname(os.path.dirname(f)))
             for f in glob.glob(os.path.join(res, "*", "*", "load.json"))}
    load, queries = [], []
    for ds in [d for d in V2_DATASETS if d in found] + sorted(found - set(V2_DATASETS)):
        engines = [os.path.basename(os.path.dirname(f)) for f in glob.glob(os.path.join(res, ds, "*", "load.json"))]
        checks = verdicts(os.path.join(res, ds))
        for e in ordered(engines):
            for f in sorted(glob.glob(os.path.join(res, ds, e, "*.json"))):
                try:
                    r = json.load(open(f))
                except ValueError:
                    continue
                if os.path.basename(f) == "load.json":
                    disk = r.get("disk_bytes")
                    load.append([ds, e, num(r.get("load_s")), num(disk / 2**30 if disk else None), r.get("triples", "")])
                elif "qid" in r:
                    w = r.get("warm") or {}
                    status = r.get("status", "")
                    check, note = checks.get((r["qid"], e), ("", ""))
                    if check == "mismatch" and status.startswith("ok"):
                        # A fast wrong answer is no answer: left out of every mean and speedup.
                        status = "wrong answer"
                    queries.append([ds, clean(r.get("family", "")), r["qid"], e, status,
                                    num(r.get("cold_ms")), num(w.get("p50_ms")), num(w.get("p95_ms")),
                                    check, clean(note), V2_QUERIES.get(r["qid"], {}).get("timeout", "")])
    return load, queries


def rinfshapes(res):
    """RINF query-shape suite: one row per dataset, query and engine, in the order of the
    suite's queries (suites/rinfshapes/queries.py, which gives each query's shape and title);
    queries it no longer lists follow. rows_ms and count_ms are the warm medians of the rows
    and the count form, rows the rows the rows form returned."""
    try:
        sys.path.insert(0, os.path.join(HERE, "suites", "rinfshapes"))
        from queries import QUERIES
    except ImportError:
        QUERIES = []
    known = {q.id: q for q in QUERIES}
    rows = []
    for d in sorted(glob.glob(os.path.join(res, "rinfshapes", "*", ""))):
        ds = os.path.basename(os.path.dirname(d))
        recs = {}
        for f in glob.glob(os.path.join(d, "*.json")):
            try:
                r = json.load(open(f))
            except ValueError:
                continue
            recs[r.get("engine") or os.path.basename(f)[:-5]] = r
        ids = list(known) + sorted({q for r in recs.values() for q in r.get("queries", {})} - set(known))
        for qid in ids:
            q = known.get(qid)
            for e in ordered(recs):
                r = recs[e].get("queries", {}).get(qid)
                if r is None:
                    continue
                answered = r.get("status") in ("ok", "forms differ")
                rows.append([ds, q.shape if q else "", qid, (q.control_of or "") if q else "", e,
                             clean(r.get("status", "")),
                             num(r["rows"]["median_ms"]) if answered else "",
                             num(r["count"]["median_ms"]) if answered else "",
                             r["rows"].get("n", "") if answered else "",
                             clean(q.title) if q else ""])
    return rows


SHACL_PROFILES = ["core", "era-local", "era"]


SHACL_VALIDATION = ["dataset", "profile", "engine", "status", "wall_s", "cold_s", "validate_s", "cold_validate_s",
                    "validate_source", "peak_mib", "peak_source", "results", "violations", "warnings",
                    "same_as_topbraid", "same_as_pyshacl", "agrees"]


def shacl_validation(res):
    """SHACL validation suite: one row per dataset, profile and engine, as SHACL_VALIDATION names
    the columns (the injected-violations run is the suite's report's business). wall_s and
    validate_s are the medians of the warm runs (cold_s and cold_validate_s the cold run's);
    validate_s leaves loading out, as validate_source says; peak_mib is the cgroup's peak where the
    run had one (peak_source). same_as_topbraid and same_as_pyshacl compare the sorted result keys'
    hash with that engine's. An engine whose hash differs from the majority's is "wrong" and left
    out of the dashboard's means."""
    rows = []
    for d in sorted(glob.glob(os.path.join(res, "shacl", "*", ""))):
        ds = os.path.basename(os.path.dirname(d))
        for profile in SHACL_PROFILES:
            recs = {}
            for f in glob.glob(os.path.join(d, profile, "*.json")):
                try:
                    r = json.load(open(f))
                except ValueError:
                    continue
                if isinstance(r, dict) and r.get("engine"):
                    recs[r["engine"]] = r
            done = {e: r.get("results_sha256") for e, r in recs.items()
                    if "results" in r and not r.get("timed_out") and r.get("results_sha256")}
            bad = off_majority(done) if len(done) > 1 else set()
            agreed = len(done) > 1 and (bad or len(set(done.values())) == 1)
            for e in ordered(recs):
                r = recs[e]
                if r.get("skipped"):
                    status = "skipped"
                elif r.get("timed_out") or r.get("error") == "timed out":
                    status = "timed out"
                elif "results" not in r:
                    status = "failed"
                else:
                    status = "wrong" if e in bad else "ok"
                peak = r.get("peak_memory_bytes", r.get("peak_rss_bytes"))
                cold = r.get("cold", {}) if r.get("warm_runs") else {}
                sev = r.get("by_severity", {})

                def same(ref):
                    return ("yes" if done[e] == done[ref] else "no") if e in done and ref in done and e != ref else ""
                rows.append({
                    "dataset": ds, "profile": profile, "engine": e, "status": status,
                    "wall_s": num(r.get("wall_s")), "cold_s": num(cold.get("wall_s")),
                    "validate_s": num(r.get("validate_s")), "cold_validate_s": num(cold.get("validate_s")),
                    "validate_source": r.get("validate_source", "engine log" if r.get("validate_s") is not None else ""),
                    "peak_mib": num(peak / 2**20, 0) if peak else "",
                    "peak_source": r.get("peak_source", "ru_maxrss" if peak else ""),
                    "results": r.get("results", ""), "violations": sev.get("Violation", 0) if "results" in r else "",
                    "warnings": sev.get("Warning", 0) if "results" in r else "",
                    "same_as_topbraid": same("topbraid"), "same_as_pyshacl": same("pyshacl"),
                    "agrees": (("no" if e in bad else "yes") if agreed else "no majority") if e in done and len(done) > 1 else ""})
    return rows


def shacl(res):
    """The rows of shacl.csv: shacl_validation()'s first columns, for dashboards that read the old
    name (the site reads shacl_validation.csv)."""
    cols = ["dataset", "profile", "engine", "status", "wall_s", "validate_s", "peak_mib", "results", "agrees"]
    return [[r[c] for c in cols] for r in shacl_validation(res)]


def image_ref(v):
    """The image reference in an env entry, in any of the forms env.py has written: {ref, id},
    "<id> <ref>", "Error ...: No such image: <ref>" or the bare reference; "" when none."""
    if isinstance(v, dict):
        return v.get("ref", "")
    if not isinstance(v, str) or not v.strip() or v.startswith("n/a"):
        return ""
    return v.split()[-1]


def image_id(v):
    """The image's digest or id where the run recorded one, else ""."""
    if isinstance(v, dict):
        if v.get("digests"):
            return v["digests"][0].split("@")[-1]
        return v["id"] if str(v.get("id", "")).startswith("sha256:") else ""
    if isinstance(v, str) and v.startswith("sha256:"):
        return v.split()[0]
    return ""


def tag(ref):
    t = ref.rsplit("/", 1)[-1]
    return t.split(":", 1)[1] if ":" in t else t


def engine_version(engine, env, commit=""):
    """(version, image) of an engine in a run's env, "" for what the run did not record."""
    if engine == "tripletrail":
        c = commit or env.get("tripletrail_commit", "")
        return (f"commit {c[:7]}" if c and not c.startswith("n/a") else ""), ""
    if engine == "jena":
        m = re.search(r"(\d+(?:\.\d+)+)", env.get("jena_jar", ""))
        return (f"{m.group(1)} (Fuseki GeoSPARQL)" if m else ""), ""
    if engine == "postgis":
        server = env.get("postgis_server", "")
        img = env.get("postgis_image")
        ref = image_ref(img)
        m = re.search(r"PostgreSQL ([\d.]+).*pgrouting ([\d.]+), postgis ([\d.]+)", server or "")
        if m:
            return f"{m.group(3)} (PostgreSQL {m.group(1)}; pgRouting {m.group(2)})", ref
        m = re.fullmatch(r"(\d+)-([\d.]+)-([\d.]+)", tag(ref)) if ref else None
        if m:
            return f"{m.group(2)} (PostgreSQL {m.group(1)}; pgRouting {m.group(3)})", ref
        return "", ref
    v = env.get(f"{engine}_image")
    ref = image_ref(v)
    if not ref:
        return "", ""
    t = tag(ref)
    if t == "latest":
        t = "latest (build not recorded)"
    elif t.startswith("commit-"):
        t = f"build {t[len('commit-'):]}"
    ident = image_id(v)
    note = env.get(f"{engine}_note")
    return (f"{t} ({note})" if note else t), f"{ref} {ident}".strip()


# The OSM datasets of the scale suite, smallest first.
SCALE_DATASETS = ["osm_benelux", "osm_europe", "osm_planet"]
SCALE = ["dataset", "engine", "family", "item", "warm", "cold", "unit", "status", "triples", "other_extract",
         "run", "run_url", "commit"]


def gib(text):
    """GiB from a memory reading as the engines' records write it: '45700 MiB (heap 9841 MiB)',
    '24.57GiB / 61.31GiB' (docker stats: the first number), or a number of bytes."""
    if isinstance(text, (int, float)):
        return text / 2**30
    m = re.match(r"\s*([\d.]+)\s*([KMGT]?)i?B", str(text or ""))
    if not m:
        return None
    return float(m.group(1)) * {"": 1, "K": 2**10, "M": 2**20, "G": 2**30, "T": 2**40}[m.group(2)] / 2**30


def scale(res):
    """The scale suite's table (#75): per OSM dataset at scale and engine, its load, store on
    disk, memory after start and queries, each with the run that measured it."""
    rows = []
    runs = latest_runs(res)
    _, queries = v2(res)
    for ds in [d for d in SCALE_DATASETS if os.path.isdir(os.path.join(res, d))]:
        loads = {}
        for f in glob.glob(os.path.join(res, ds, "*", "load.json")):
            try:
                loads[os.path.basename(os.path.dirname(f))] = json.load(open(f))
            except ValueError:
                continue
        # The extract most engines loaded (by its triples), TripleTrail's on a tie.
        counts = {}
        for e, r in loads.items():
            counts.setdefault(r.get("triples"), []).append(e)
        common = max(counts.items(), key=lambda kv: (len(kv[1]), OURS_ENGINE in kv[1]))[0] if counts else None
        for e in ordered(loads):
            r = loads[e]
            m, _ = runs.get(("scale", ds), {}).get(e, ({}, ""))
            run = [m.get("run", ""), m.get("workflow_run", ""), m.get("commit", "")[:7]]
            other = "yes" if r.get("triples") != common else ""
            base = [r.get("triples", ""), other] + run
            rows.append([ds, e, "", "load", num(r.get("load_s")), "", "s", "ok"] + base)
            disk = r.get("disk_bytes")
            rows.append([ds, e, "", "disk", num(disk / 2**30 if disk else None), "", "GiB", "ok"] + base)
            rows.append([ds, e, "", "rss_after_start", num(gib(r.get("rss_after_start"))), "", "GiB", "ok"] + base)
            for q in queries:
                if q[0] == ds and q[3] == e:
                    rows.append([ds, e, q[1], q[2], q[6], q[5], "ms", clean(q[4])] + base)
    return rows


def latest_runs(res):
    """(suite, dataset) -> engine -> (manifest, extract): the latest ok run that measured it."""
    latest = {}
    for f in glob.glob(os.path.join(res, "runs", "*.json")):
        try:
            m = json.load(open(f))
        except ValueError:
            continue
        for j in m.get("jobs", []):
            if j.get("status") != "ok":
                continue
            per = latest.setdefault((j["suite"], j["dataset"]), {})
            x = j.get("extract") or {}
            extract = x.get("sha256", "")[:12]
            # The N-Triples' version (#160), past the first.
            if extract and x.get("data_version", 1) != 1:
                extract += f" data v{x['data_version']}"
            for e in j.get("engines", []):
                if e not in per or m.get("started", "") > per[e][0].get("started", ""):
                    per[e] = (m, extract)
    return latest


def engine_versions(res):
    """Per suite, dataset and engine the version its results were measured with. The SHACL suite
    records each engine's version in its results (its Jena is the plain distribution, not the
    Fuseki jar); otherwise the run manifest that measured the engine (provenance.csv's run), else
    the suite's env file."""
    rows, seen = [], set()
    for f in sorted(glob.glob(os.path.join(res, "shacl", "*", "*", "*.json"))):
        ds = os.path.basename(os.path.dirname(os.path.dirname(f)))
        try:
            r = json.load(open(f))
        except ValueError:
            continue
        e = r.get("engine") if isinstance(r, dict) else None
        # TripleTrail's is a cargo version, not the commit the run measured: the manifest says that.
        if not e or e == "tripletrail" or not r.get("version") or ("shacl", ds, e) in seen:
            continue
        seen.add(("shacl", ds, e))
        n = re.search(r"(\d+(?:\.\d+)+)$", r["version"])
        v = n.group(1) if n else r["version"]
        rows.append(["shacl", ds, e, clean(f"{v} (SHACL API)" if e == "topbraid" else v), ""])
    for (suite, ds), per in sorted(latest_runs(res).items()):
        for e in ordered(per):
            if (suite, ds, e) in seen:
                continue
            m = per[e][0]
            v, img = engine_version(e, m.get("env", {}), m.get("commit", ""))
            seen.add((suite, ds, e))
            if v:
                rows.append([suite, ds, e, clean(v), clean(img)])
    # Results without a run manifest: the suite's env file, for the engines whose results are there.
    for suite, pattern in [("sparqloscope", "env-*.json"), ("bsbm", "env-*.json"), ("trainmarks", "env-*.json"),
                           ("rinfshapes", "env-*.json"), ("shacl", "env-*.json"), ("v2", "*/env.json")]:
        for f in sorted(glob.glob(os.path.join(res, suite if suite != "v2" else "", pattern))):
            if suite == "v2":
                ds = os.path.basename(os.path.dirname(f))
                folder = os.path.join(res, ds)
                if ds in ("sparqloscope", "bsbm", "trainmarks", "rinfshapes", "shacl", "geographica", "runs", "updates"):
                    continue
            else:
                ds = os.path.basename(f)[len("env-"):-5]
                folder = os.path.join(res, suite, f"bsbm-{ds}" if suite == "bsbm" else ds)
                if ".only-" in ds:
                    continue
            # The scale jobs measure bench v2's OSM datasets: their manifests stand for v2's env.
            if any(k[:2] in ((suite, ds), ("scale" if suite == "v2" else suite, ds)) and (suite != "shacl" or k[2] == "tripletrail")
                   for k in seen):
                continue
            names = " ".join(n for _, dirs, files in os.walk(folder) for n in dirs + files)
            try:
                env = json.load(open(f))
            except ValueError:
                continue
            for e in ["tripletrail"] if suite == "shacl" else ENGINES:
                v, img = engine_version(e, env)
                if v and e in names:
                    rows.append([suite, ds, e, clean(v), clean(img)])
    return sorted(rows, key=lambda r: (r[0], r[1], ENGINES.index(r[2]) if r[2] in ENGINES else 99, r[2]))


def geographica(res):
    """Per engine of Geographica 2: how many of its queries it answered completely, answered
    with some values unbound, timed out on or failed, and on how many its complete answer was
    the fastest (best warm run), as run_geographica.py's report counts them."""
    folder = os.path.join(res, "geographica")
    runs = {os.path.basename(p)[:-5]: json.load(open(p)) for p in glob.glob(os.path.join(folder, "*.json"))}

    def timed_out(r, limit):
        # As run_geographica.py's is_timeout (which needs requests to import).
        err = str(r.get("error", "")).lower()
        return bool(r.get("timeout")) or r.get("ms", 0) >= limit * 1000 or any(
            w in err for w in ("timeout", "too long", "cancel", "timed out"))

    def status(q, limit):
        r = q["runs"][0]
        if not r["ok"]:
            return "timeout" if timed_out(r, limit) else "error"
        return "partial" if r.get("rows_with_unbound") else "answered"

    def best(q):
        warm = [x["ms"] for x in q["runs"][1:] if x["ok"]]
        return min(warm) if warm else q["runs"][0]["ms"]

    get = {e: {(x["workload"], x["n"]): x for x in r.get("queries", [])} for e, r in runs.items()}
    limit = {e: r.get("timeout_s", 300) for e, r in runs.items()}
    wins = {e: 0 for e in get}
    for k in {k for g in get.values() for k in g}:
        done = [(best(g[k]), e) for e, g in get.items() if k in g and status(g[k], limit[e]) == "answered"]
        if done:
            wins[min(done)[1]] += 1
    rows = []
    for e in ordered(get):
        st = [status(q, limit[e]) for q in get[e].values()]
        rows.append([e, len(st), st.count("answered"), st.count("partial"), st.count("timeout"), st.count("error"),
                     wins[e]])
    return rows


def updates(res):
    """Per dataset, engine, operation and batch size of the update suite: microseconds per
    triple over all batches, and how many batches failed."""
    rows = []
    for p in sorted(glob.glob(os.path.join(res, "updates", "*", "*.json"))):
        ds, engine = os.path.basename(os.path.dirname(p)), os.path.basename(p)[:-5]
        r = json.load(open(p))
        for size, by in sorted(r.get("sizes", {}).items(), key=lambda x: int(x[0])):
            for op in ("insert", "delete"):
                x = by.get(op) or {}
                if "us_per_triple" in x or x.get("failed"):
                    rows.append([ds, engine, op, int(size), num(x.get("us_per_triple")), x.get("failed", 0)])
    return rows


def budget(env):
    """The run's budget as one cell ("32G / 16 cores": no comma, as site/build.py writes the CSV
    as is); empty for runs from before #94, whose engines had unequal budgets."""
    b = env.get("budget")
    if not isinstance(b, dict):
        return ""
    return f"{b.get('memory', '?')} / {b.get('cores', '?')} cores"


PROVENANCE = ["suite", "dataset", "machine", "cpus", "commit", "date", "engines", "budget", "run", "extract",
              "hardware", "inference"]


def hardware(env):
    """The machine as one cell, from env.json: "16 × AMD EPYC-Milan Processor / 61 GiB RAM" (no
    comma, as site/build.py writes the CSV as is); empty when the env file has no CPU."""
    if not env.get("cpu"):
        return ""
    try:
        mem = f" / {int(str(env.get('memory', '')).split()[0]) / 1048576:.0f} GiB RAM"
    except (ValueError, IndexError):
        mem = ""
    return clean(f"{env.get('cpus', '?')} × {env['cpu']}{mem}")


def inference(env):
    """What the engines inferred (#175). Results from before env.json recorded it ran without
    inference: GraphDB's repositories have always used ruleset "empty", TripleTrail ran without
    --rdfs or --owl-rl, and no other engine had a reasoner on."""
    return clean(env.get("inference") or "none")


def provenance(res):
    """Per suite and dataset, the run manifests the results come from: for each engine, the
    latest ok run that measured it (a later run of one engine overwrites only that engine's
    results), one row per run with the engines it stands for. The run that measured the most
    engines comes first. For results without a manifest, their env file (no date, no engines)."""
    rows, seen = [], set()
    latest = latest_runs(res)
    for (suite, ds), per in sorted(latest.items()):
        seen.add((suite, ds))
        by_run = {}
        for e, (m, extract) in per.items():
            by_run.setdefault((m.get("run"), extract), (m, extract, []))[2].append(e)
        for m, extract, engines in sorted(by_run.values(), key=lambda x: (-len(x[2]), x[0].get("started", ""))):
            env = m.get("env", {})
            rows.append([suite, ds, clean(m.get("machine", "")), env.get("cpus", ""),
                         m.get("commit", "")[:7], m.get("started", "")[:10], " ".join(sorted(engines)),
                         budget(env), m.get("run", ""), extract, hardware(env), inference(env)])

    for suite, pattern, strip in [("sparqloscope", "env-*.json", "env-"), ("bsbm", "env-*.json", "env-"),
                                  ("trainmarks", "env-*.json", "env-"), ("rinfshapes", "env-*.json", "env-"),
                                  ("shacl", "env-*.json", "env-"), ("v2", "*/env.json", None)]:
        for f in sorted(glob.glob(os.path.join(res, suite if suite != "v2" else "", pattern))):
            if strip:
                ds = os.path.basename(f)[len(strip):-5]
                if ".only-" in ds:  # a run of some engines only (suites/run_suite.sh)
                    continue
            else:
                ds = os.path.basename(os.path.dirname(f))
                if ds in ("sparqloscope", "bsbm", "trainmarks", "rinfshapes", "shacl", "geographica", "runs"):
                    continue
            if (suite, ds) in seen:
                continue
            seen.add((suite, ds))
            env = json.load(open(f))
            machine = "ccx43" if env.get("cpus") == 16 and "EPYC" in env.get("cpu", "") else f"{env.get('cpus', '?')} vCPU container"
            rows.append([suite, ds, machine, env.get("cpus", ""), env.get("tripletrail_commit", "")[:7], "", "",
                         budget(env), "", "", hardware(env), inference(env)])
    return sorted(rows, key=lambda r: (r[0], r[1]))  # stable: the widest run stays first


def main():
    res = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "results")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(res, "dashboard")
    os.makedirs(out, exist_ok=True)
    if yaml:
        summary, cats = sparqloscope(res)
        write(out, "summary.csv", ["dataset", "engine", "geomean_ms", "load_s", "answered", "timed_out", "failed", "wrong"],
              summary)
        write(out, "categories.csv", ["dataset", "category", "engine", "ms"], cats)
    else:
        print("PyYAML missing: summary.csv and categories.csv (Sparqloscope) not rewritten", file=sys.stderr)
    qmph, aqet = bsbm(res)
    write(out, "bsbm_qmph.csv", ["scale", "usecase", "engine", "qmph", "note", "wrong"], qmph)
    write(out, "bsbm_aqet.csv", ["scale", "usecase", "query", "engine", "ms"], aqet)
    load, queries = trainmarks(res)
    write(out, "trainmarks_load.csv", ["scale", "engine", "load_s"], load)
    write(out, "trainmarks_queries.csv", ["scale", "query", "engine", "warm_ms", "cold_ms", "check"], queries)
    load, queries = v2(res)
    write(out, "spatial_load.csv", ["dataset", "engine", "load_s", "disk_gib", "triples"], load)
    write(out, "spatial_queries.csv", ["dataset", "family", "query", "engine", "status", "cold_ms", "p50_ms", "p95_ms",
                                       "check", "check_note", "timeout_s"], queries)
    write(out, "rinfshapes_queries.csv",
          ["dataset", "shape", "query", "control_of", "engine", "status", "rows_ms", "count_ms", "rows", "title"],
          rinfshapes(res))
    write(out, "shacl.csv", ["dataset", "profile", "engine", "status", "wall_s", "validate_s", "peak_mib", "results",
                             "agrees"], shacl(res))
    write(out, "shacl_validation.csv", SHACL_VALIDATION,
          [[r[c] for c in SHACL_VALIDATION] for r in shacl_validation(res)])
    write(out, "geographica.csv", ["engine", "queries", "answered", "partial", "timeout", "error", "fastest"],
          geographica(res))
    write(out, "updates.csv", ["dataset", "engine", "op", "size", "us_per_triple", "failed"], updates(res))
    write(out, "provenance.csv", PROVENANCE,
          provenance(res))
    write(out, "engine_versions.csv", ["suite", "dataset", "engine", "version", "image"], engine_versions(res))
    write(out, "scale.csv", SCALE, scale(res))
    print(f"dashboard files written to {out}")


if __name__ == "__main__":
    main()
