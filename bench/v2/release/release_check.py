#!/usr/bin/env python3
"""Two builds of TripleTrail side by side, before a release (tripletrail #1609): times, peak
memory and answers of queries, map requests, writes and many clients at once.

  release_check.py load   --bin old=PATH --bin new=PATH --work DIR [--suite S ...]
      bulk-loads the data of the suites with each build, to a store of its own
      (DIR/stores/<build>/<data>), --starts times in turn
  release_check.py run    --bin old=PATH --bin new=PATH --work DIR [--suite S ...] [--only RE]
      runs the suites' cases, one server at a time: --starts server starts per build, the order
      of the builds turned around on every other start
  release_check.py report --work DIR
      the table: median time and peak memory per case and build. `slower` / `memory` flag what
      is more than 10 % (and --floor ms / 64 MB) worse, `slower?` when the starts of both builds
      overlap, `ANSWERS` a different answer. A case that failed is named, also when both failed.
      The time is that of the warm rounds. The results file also has the `first` round (for
      `clients` the p99, for `load` the MB of the store)

Suites and the file in DIR/data each reads:
  sparqloscope  bsbm.nt        the committed Sparqloscope queries for BSBM
  bsbm          bsbm.nt        BSBM's explore and BI mixes, 1 to 64 clients, by its test driver:
                               --bsbm DIR (bsbmtools-0.2) and the parameters in DIR/data/td_data
  network       rinf.nq        the query shapes of ../suites/rinfshapes, and spatial queries
  map           rinf.nq        tiles, facets and feature lists of the map, with --pack DIR
  squares       squares.nq     spatial selections and joins over 20,000 squares (made here)
  graphs        poly.nq        COPY, MOVE, ADD and DROP of a graph of a million polygons, and big
                               updates (made here)
  clients       oltp.nq        `oltp` (../suites/oltp) from 1 to 64 clients; --oltp PATH

bsbm.nt and td_data come from bsbmtools' generator (`-pc 100000 -s nt -fn DIR/data/bsbm -dir
DIR/data/td_data`: 35M triples), rinf.nq from ../suites/data/fetch_rinf.py or `tripletrail dump`
of a store with that data, oltp.nq from `oltp gen`. With three starts per build the whole run
takes about two hours on 4 cores; measure what it flags again with --only, --starts and a
--results file of its own, and look for the commit with `git bisect`. The clients of a faster
build write more in the same time, so a read workload after a write workload reads other data:
measure a flagged one alone. The same holds for `memory`: a case starts with what the process
kept from the cases before it.

The result cache is off (--result-cache-mb 0) and every map request of a case asks for another
tile or box, so nothing is answered from a cache of answers. Memory is the peak of RssAnon,
sampled every 10 ms: what the process holds, without the store's mapped files. A request may
take 120 s.
Only the standard library is used. Numbers from a laptop or a container are for comparing two
builds, never for publishing.
"""
import argparse
import hashlib
import json
import math
import os
import random
import re
import shutil
import socket
import statistics
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SUITES = os.path.join(os.path.dirname(HERE), "suites")
GEO = "PREFIX geo: <http://www.opengis.net/ont/geosparql#> PREFIX geof: <http://www.opengis.net/def/function/geosparql/> PREFIX uom: <http://www.opengis.net/def/uom/OGC/1.0/> "
ERA = "PREFIX era: <http://data.europa.eu/949/> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> "
COUNTRY = "http://publications.europa.eu/resource/authority/country/"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


class Server:
    def __init__(self, binary, store, extra=()):
        self.log = open(os.path.join(os.path.dirname(store), "serve.log"), "a+")
        with socket.socket() as s:  # a free port, chosen by the system
            s.bind(("127.0.0.1", 0))
            port = s.getsockname()[1]
        self.base = f"http://127.0.0.1:{port}"
        started = time.perf_counter()
        self.proc = subprocess.Popen(
            [binary, "serve", "--bind", f"127.0.0.1:{port}", "--location", store, "--dataset", "ds",
             "--result-cache-mb", "0", "--timeout", "120", *extra], stdout=self.log, stderr=subprocess.STDOUT)
        self.peak, self.done = 0, False
        threading.Thread(target=self.sample, daemon=True).start()
        while True:
            if self.proc.poll() is not None:
                raise SystemExit(f"{binary} stopped: see {self.log.name}")
            try:
                if self.get("/$/ready")[0] == 200:
                    break
            except OSError:
                pass
            time.sleep(0.05)
        self.ready_ms = (time.perf_counter() - started) * 1e3
        self.settle()

    def rss(self):
        try:
            with open(f"/proc/{self.proc.pid}/status") as f:
                return int(re.search(r"RssAnon:\s+(\d+)", f.read())[1]) / 1024
        except (OSError, TypeError):
            return 0

    def sample(self):
        while not self.done:
            self.peak = max(self.peak, self.rss())
            time.sleep(0.01)

    def cpu(self):
        with open(f"/proc/{self.proc.pid}/stat") as f:
            v = f.read().rsplit(")", 1)[1].split()
        return (int(v[11]) + int(v[12])) / os.sysconf("SC_CLK_TCK")

    def settle(self):
        """Waits until the background work after a start or a write is over (3 quiet seconds)."""
        quiet = 0
        while quiet < 3:
            c = self.cpu()
            time.sleep(1)
            quiet = quiet + 1 if self.cpu() - c < 0.05 else 0

    def request(self, method, path, body=None, headers=None):
        r = urllib.request.Request(self.base + path, data=body, method=method, headers=headers or {})
        try:
            with OPENER.open(r, timeout=900) as x:
                return x.status, x.read()
        except urllib.error.HTTPError as e:
            return e.code, e.read()

    def get(self, path):
        return self.request("GET", path)

    def query(self, q):
        return self.request("POST", "/ds/query", q.encode(),
                            {"Content-Type": "application/sparql-query", "Accept": "text/tab-separated-values"})

    def update(self, u):
        return self.request("POST", "/ds/update", u.encode(), {"Content-Type": "application/sparql-update"})

    def stop(self):
        self.done = True
        self.proc.terminate()
        self.proc.wait()
        self.log.close()


def answer(status, body, ordered=False):
    """The answer in short, without the order of its lines unless it is `ordered`."""
    if status != 200 and status != 204:
        return f"{status} {body[:200].decode(errors='replace')}"
    if body[:1] == b"{":
        body = json.dumps(scrub(json.loads(body)), sort_keys=True).encode()
    lines = body.split(b"\n")
    if not ordered:
        lines.sort()
    digest = hashlib.sha256(b"\n".join(lines)).hexdigest()[:16]
    return f"{status} {len(lines)} lines {digest}"


def scrub(v):
    """JSON without what names the data version or a server start."""
    if isinstance(v, dict):
        return {k: scrub(x) for k, x in v.items() if k not in ("tileVersion", "dataVersion", "query", "links")}
    return [scrub(x) for x in v] if isinstance(v, list) else v


class Case:
    """Requests timed together: `rounds` lists of calls. One round is a warm-up."""

    def __init__(self, name, rounds, budget=8.0, ordered=False):
        self.name, self.rounds, self.budget, self.ordered = name, rounds, budget, ordered

    def run(self, server):
        server.peak = server.rss()
        times, answers, began = [], [], time.perf_counter()
        for i, calls in enumerate(self.rounds):
            took = 0
            for call in calls:
                t = time.perf_counter()
                status, body = call(server)
                took += time.perf_counter() - t
                answers.append(answer(status, body, self.ordered))
            times.append(took * 1e3)
            spent = time.perf_counter() - began
            if spent > self.budget and (i >= 2 or spent > 5 * self.budget):
                break
        return {"case": self.name, "first": times[0], "rounds": len(times), "ms": statistics.median(times[1:] or times),
                "peak": round(server.peak), "answers": answers}


def ends_ordered(q):
    """Whether the query's own answer has an order: an ORDER BY outside every group."""
    return "ORDER BY" in q.rsplit("}", 1)[-1].upper()


def failed(row):
    """What went wrong in a case, whatever the other build did; empty when nothing did."""
    a = row["answers"]
    if row["suite"] == "load":
        return "" if a == ["0"] else f"load failed ({a[0]})"
    if row["suite"] == "clients":
        return "" if a[:1] == ["0 errors, 0 wrong "] or not a else a[0].strip()
    if row["suite"] == "bsbm":
        return "" if not a or a[0].startswith("0 timeouts") else a[0].split(",")[0]
    bad = [x for x in a if x[:4] not in ("200 ", "204 ")]
    if not bad:
        return ""
    return "timed out" if all(x.startswith("503") and "timeout" in x for x in bad) else f"failed ({bad[0][:60].strip()})"


def queries(pairs, reps=7):
    return [Case(name, [[lambda s, q=q: s.query(q)]] * reps, ordered=ends_ordered(q)) for name, q in pairs]


# ---- suites -------------------------------------------------------------------------------

def sparqloscope(_):
    path = os.path.join(SUITES, "sparqloscope", "benchmarks", "bsbm-2785.benchmark.tsv")
    with open(path) as f:
        rows = [line.rstrip("\n").split("\t") for line in f if "\t" in line]
    return queries([(name.split(" ")[0], q) for name, q in rows])


# Main stations, so that the small tiles and boxes have tracks in them.
CITIES = {"berlin": (13.369, 52.525), "frankfurt": (8.663, 50.107), "koeln": (6.958, 50.943), "muenchen": (11.558, 48.14),
          "paris": (2.355, 48.881), "lyon": (4.859, 45.76), "bruxelles": (4.336, 50.836), "antwerpen": (4.421, 51.217)}


def box(x, y, d):
    return f'"POLYGON(({x-d} {y-d}, {x+d} {y-d}, {x+d} {y+d}, {x-d} {y+d}, {x-d} {y-d}))"^^geo:wktLiteral'


def network(_):
    sys.path.insert(0, os.path.join(SUITES, "rinfshapes"))
    from queries import QUERIES
    pairs = [(f"{q.id}/{form}", getattr(q, form)) for q in QUERIES for form in ("rows", "count")]
    located = "?f a era:%s ; era:netReference/geo:hasGeometry/geo:asWKT ?w ."
    for d in (0.05, 0.5, 3):
        for city in ("frankfurt", "lyon"):
            b = box(*CITIES[city], d)
            pairs.append((f"select-{city}-{d}", f"{GEO}SELECT ?g WHERE {{ ?g geo:asWKT ?w FILTER(geof:sfIntersects(?w, {b})) }}"))
            pairs.append((f"select-class-{city}-{d}", f"{GEO}{ERA}SELECT ?f ?l WHERE {{ {located % 'OperationalPoint'} ?f rdfs:label ?l FILTER(geof:sfIntersects(?w, {b})) }}"))
            pairs.append((f"facet-class-{city}-{d}", f"{GEO}{ERA}SELECT ?m (COUNT(DISTINCT ?f) AS ?n) WHERE {{ {located % 'OperationalPoint'} ?f era:infrastructureManager ?m FILTER(geof:sfWithin(?w, {b})) }} GROUP BY ?m"))
    x, y = CITIES["koeln"]
    pairs += [
        ("nearest", f'{GEO}SELECT ?g ?d WHERE {{ ?g geo:asWKT ?w BIND(geof:distance(?w, "POINT({x} {y})"^^geo:wktLiteral, uom:metre) AS ?d) }} ORDER BY ?d LIMIT 10'),
        ("within-distance", f'{GEO}SELECT ?g WHERE {{ ?g geo:asWKT ?w FILTER(geof:distance(?w, "POINT({x} {y})"^^geo:wktLiteral, uom:metre) < 5000) }}'),
        ("join-op-section", f"{GEO}{ERA}SELECT (COUNT(*) AS ?n) WHERE {{ {located % 'OperationalPoint'} ?f era:inCountry <{COUNTRY}BEL> . ?s a era:SectionOfLine ; era:netReference/geo:hasGeometry/geo:asWKT ?v FILTER(geof:sfIntersects(?w, ?v)) }}"),
    ]
    return queries(pairs)


def tile(lon, lat, z, dx=0, dy=0):
    n = 2 ** z
    r = math.radians(lat)
    return int((lon + 180) / 360 * n) + dx, int((1 - math.asinh(math.tan(r)) / math.pi) / 2 * n) + dy


COLLECTIONS = ["operational-point", "section-of-line", "running-track", "siding", "platform-edge", "switch", "signal", "tunnel"]


def map_(a):
    filters = {"": "", "-country": "country=" + urllib.parse.quote(COUNTRY + "DEU", safe="")}
    cols = "&".join("collection=" + c for c in COLLECTIONS)
    spots = list(CITIES.values())
    get = lambda path: lambda s: s.get(path)  # noqa: E731
    cases = []
    for what, f in filters.items():
        for z in (9, 12, 15):
            for layer in ("all", "running-track"):
                rounds = []
                for i in range(5):  # another tile next to each city per round
                    dx, dy = [(0, 0), (1, 0), (0, 1), (-1, 0), (0, -1)][i]
                    rounds.append([get("/ds/tiles/%s/%d/%d/%d.mvt?%s" % (layer, z, *tile(*c, z, dx, dy), f)) for c in spots])
                cases.append(Case(f"tile-z{z}-{layer}{what}", rounds, 30))
        for name, d in (("city", 0.1), ("region", 1.0), ("country", 4.0)):
            for path in ("facets", "features"):
                rounds = []
                for i in range(5):
                    x, y = spots[i][0] + i * 0.013, spots[i][1]
                    rounds.append([get(f"/ds/tiles/{path}?{cols}&bbox={x-d:.4f},{y-d:.4f},{x+d:.4f},{y+d:.4f}&{f}")])
                cases.append(Case(f"{path}-{name}{what}", rounds, 30))
        cases.append(Case(f"facets-all{what}", [[get(f"/ds/tiles/facets?{cols}&{f}&bins={b}")] for b in range(5, 10)], 30))
    return cases


def squares(_):
    s = "VALUES ?a { " + " ".join(f"<http://e/s{i}>" for i in range(10)) + " } "
    g = lambda v: f"?{v} geo:asWKT ?w{v} . "  # noqa: E731
    i = lambda a, b: f"FILTER(geof:sfIntersects(?w{a}, ?w{b})) "  # noqa: E731
    n = "SELECT (COUNT(*) AS ?n) WHERE { "
    q = {
        "one-relation": n + "?a geo:sfIntersects ?b }",
        "seeded-relation": n + s + "?a geo:sfIntersects ?b }",
        "seeded-filter": n + s + g("a") + g("b") + i("a", "b") + "}",
        "seeded-chain": n + s + g("a") + g("b") + g("c") + i("a", "b") + i("b", "c") + "}",
        "join-filter": n + g("a") + g("b") + i("a", "b") + "}",
        "join-rows": "SELECT ?a ?b WHERE { " + g("a") + g("b") + i("a", "b") + "}",
        "join-class": n + "?a a <http://e/C1> . ?b a <http://e/C2> . " + g("a") + g("b") + i("a", "b") + "}",
        "join-within-distance": n + "?a a <http://e/C1> . ?b a <http://e/C2> . " + g("a") + g("b") + "FILTER(geof:distance(?wa, ?wb, uom:metre) < 20000) }",
        "chain": n + "?a a <http://e/C1> . " + g("a") + g("b") + g("c") + i("a", "b") + i("b", "c") + "}",
        "equal-values": n + "?a <http://e/n> ?x . ?b <http://e/n> ?y FILTER(?x = ?y) }",
        "not-exists": n + "?a a <http://e/C1> . " + g("a") + "FILTER NOT EXISTS { ?b a <http://e/C2> ; geo:asWKT ?wb " + i("a", "b") + "} }",
        "area-sum": "SELECT ?c (SUM(geof:area(?wa, uom:squareMetre)) AS ?s) WHERE { ?a a ?c . " + g("a") + "} GROUP BY ?c",
    }
    return queries([(k, GEO + v) for k, v in q.items()])


def graphs(_):
    wkt = "<http://www.opengis.net/ont/geosparql#asWKT>"
    count = lambda s: s.query("SELECT ?g (COUNT(*) AS ?n) WHERE { GRAPH ?g { ?s ?p ?o } } GROUP BY ?g")  # noqa: E731
    found = lambda s: s.query(f"{GEO}SELECT ?g ?f WHERE {{ GRAPH ?g {{ ?f geo:asWKT ?w }} FILTER(geof:sfIntersects(?w, {box(5, 50, .3)})) }}")  # noqa: E731
    steps = [
        ("warm-spatial-index", None),
        ("copy", "COPY <http://e/g> TO <http://e/h>"),
        ("drop", "DROP GRAPH <http://e/h>"),
        ("move", "MOVE <http://e/g> TO <http://e/h>"),
        ("add", "ADD <http://e/h> TO <http://e/g>"),
        ("clear", "CLEAR GRAPH <http://e/h>"),
        ("insert-where-numbers", "INSERT { GRAPH <http://e/m> { ?s <http://e/n2> ?m } } WHERE { GRAPH <http://e/g> { ?s <http://e/n> ?n } BIND(?n + 1 AS ?m) }"),
        ("replace-numbers", "DELETE { GRAPH <http://e/g> { ?s <http://e/n> ?n } } INSERT { GRAPH <http://e/g> { ?s <http://e/n> ?m } } WHERE { GRAPH <http://e/g> { ?s <http://e/n> ?n } BIND(?n + 1000 AS ?m) }"),
        ("delete-class", f"DELETE {{ GRAPH <http://e/g> {{ ?s {wkt} ?w }} }} WHERE {{ GRAPH <http://e/g> {{ ?s a <http://e/C1> ; {wkt} ?w }} }}"),
    ]
    cases = []
    for name, u in steps:
        cases.append(Case(name, [[found if u is None else lambda s, u=u: s.update(u)]]))
        cases.append(Case(f"{name}/check", [[count, found]]))
    # Small writes, one after another: 200 of each.
    ins = [lambda s, i=i: s.update(f'INSERT DATA {{ GRAPH <http://e/w> {{ <http://e/w{i}> <http://e/n> {i} ; {wkt} "POINT({5 + i * 1e-4:.4f} 50)"^^<http://www.opengis.net/ont/geosparql#wktLiteral> }} }}') for i in range(200)]
    rep = [lambda s, i=i: s.update(f"DELETE {{ GRAPH <http://e/w> {{ ?s <http://e/n> ?n }} }} INSERT {{ GRAPH <http://e/w> {{ ?s <http://e/n> {i + 1000} }} }} WHERE {{ GRAPH <http://e/w> {{ ?s <http://e/n> ?n FILTER(?n = {i}) }} }}") for i in range(200)]
    cases += [Case("small-inserts-200", [ins]), Case("small-replaces-200", [rep]), Case("small/check", [[count, found]])]
    return cases


def bsbm(a):
    class Mix(Case):
        """BSBM's own test driver: the time of a query mix. Its queries are the same in each run."""

        def run(self, server):
            server.peak = server.rss()
            usecase, n, runs = self.rounds
            out = os.path.join(os.path.abspath(a.work), "bsbm.xml")
            jars = ":".join(f"lib/{j}.jar" for j in ("bsbm", "jdom", "log4j-1.2.12", "ssj"))
            subprocess.run(["java", "-Xmx1g", "-cp", jars, "benchmark.testdriver.TestDriver", "-idir", os.path.join(os.path.abspath(a.work), "data", "td_data"),
                            "-ucf", f"usecases/{usecase}/sparql.txt", "-runs", str(runs), "-w", str(max(n, 5)), "-mt", str(n), "-t", "300000",
                            "-o", out, server.base + "/ds/query"], cwd=a.bsbm, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            with open(out) as f:
                xml = f.read()
            slow = sum(int(x) for x in re.findall(r"<timeoutcount>(\d+)<", xml))
            rows = re.findall(r"<avgresults>([\d.]+)<", xml)  # rounded sums: with threads their order moves the last digit
            qmph = float(re.search(r"<qmph>([\d.]+)<", xml)[1])
            return {"case": self.name, "first": 0, "ms": 3.6e6 / qmph, "peak": round(server.peak), "answers": [f"{slow} timeouts" + (f", rows {rows}" if n == 1 else "")]}
    return [Mix("explore-1", ("explore", 1, 300)), Mix("explore-8", ("explore", 8, 2000)), Mix("explore-64", ("explore", 64, 2000)),
            Mix("bi-1", ("businessIntelligence", 1, 15)), Mix("bi-8", ("businessIntelligence", 8, 64))]


def clients(a):
    class Load(Case):
        def run(self, server):
            server.peak = server.rss()
            out = os.path.join(a.work, "oltp.jsonl")
            if os.path.exists(out):
                os.remove(out)
            b = server.base + "/ds"
            subprocess.run([a.oltp, "run", "-engine", "tt", "-query", b + "/query", "-update", b + "/update", "-gsp", b + "/data",
                            "-workloads", self.rounds[0], "-clients", str(self.rounds[1]), "-duration", a.seconds, "-warmup", "1s", "-out", out],
                           check=True, stdout=subprocess.DEVNULL)
            with open(out) as f:
                r = json.loads(f.read())
            # ms: the time of 10,000 requests, so that lower is better as everywhere else.
            return {"case": self.name, "first": r["all"]["p99_ms"], "ms": 1e7 / r["ops_per_s"], "peak": round(server.peak),
                    "answers": [f"{r['all']['errors']} errors, {r['all'].get('wrong', 0)} wrong {r.get('first_error', '')}"]}
    return [Load(f"{w}-{n}", (w, n)) for w in ("point", "hop", "insert", "edit", "gsp", "read90", "rw50") for n in (1, 8, 64)]


#              data file, writes to its store, extra arguments, cases
ALL = {
    "sparqloscope": ("bsbm.nt", False, [], sparqloscope),
    "bsbm": ("bsbm.nt", False, [], bsbm),
    "network": ("rinf.nq", False, ["--union-default-graph", "ds"], network),
    "map": ("rinf.nq", False, ["--union-default-graph", "ds"], map_),
    "squares": ("squares.nq", False, [], squares),
    "graphs": ("poly.nq", True, [], graphs),
    "clients": ("oltp.nq", True, [], clients),
}


def make(path):
    """The two generated files."""
    rnd = random.Random(7)
    n, size = (1_000_000, None) if path.endswith("poly.nq") else (20_000, 0.5)
    with open(path + ".part", "w") as out:
        for i in range(n):
            x, y = rnd.uniform(-10, 30), rnd.uniform(36, 68)
            if size:
                p, s, g = [(x, y), (x + size, y), (x + size, y + size), (x, y + size)], f"<http://e/s{i}>", ""
            else:
                r = rnd.uniform(0.001, 0.02)
                p = [(x + r * math.cos(k * math.pi / 6), y + r * math.sin(k * math.pi / 6)) for k in range(12)]
                s, g = f"<http://e/f{i}>", "<http://e/g> "
            ring = ", ".join(f"{a:.6f} {b:.6f}" for a, b in p + p[:1])
            out.write(f'{s} <http://www.opengis.net/ont/geosparql#asWKT> "POLYGON(({ring}))"^^<http://www.opengis.net/ont/geosparql#wktLiteral> {g}.\n'
                      f"{s} <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://e/C{i % 20}> {g}.\n"
                      f'{s} <http://e/n> "{i % 1000}"^^<http://www.w3.org/2001/XMLSchema#integer> {g}.\n')
    os.rename(path + ".part", path)


def turns(a):
    """(start, build, binary): the order of the builds turns around on every other start."""
    bins = [b.split("=", 1) for b in a.bin]
    for start in range(a.starts):
        for name, path in bins if start % 2 == 0 else bins[::-1]:
            yield start, name, path


def store_of(a, build, data):
    return os.path.join(a.work, "stores", build, data.split(".")[0])


def write(a, row):
    with open(os.path.join(a.work, a.results), "a") as f:
        f.write(json.dumps(row) + "\n")


def load(a):
    for data in dict.fromkeys(ALL[s][0] for s in a.suite):
        path = os.path.join(a.work, "data", data)
        if not os.path.exists(path) and data in ("poly.nq", "squares.nq"):
            make(path)
        for start, build, binary in turns(a):
            store = store_of(a, build, data)
            shutil.rmtree(store, ignore_errors=True)
            os.makedirs(store)
            with open(path, "rb") as f:  # both builds read the file from memory
                while f.read(1 << 24):
                    pass
            t = time.perf_counter()
            p = subprocess.Popen([binary, "load", "--location", store, "--dataset", "ds", path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            peak = 0
            while p.poll() is None:
                try:
                    with open(f"/proc/{p.pid}/status") as f:
                        m = re.search(r"RssAnon:\s+(\d+)", f.read())
                        peak = max(peak, int(m[1]) / 1024 if m else 0)
                except OSError:
                    pass
                time.sleep(0.01)
            ms = (time.perf_counter() - t) * 1e3
            size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(store) for f in fs)
            write(a, {"suite": "load", "case": data, "build": build, "start": start, "first": size / 2 ** 20, "ms": ms,
                      "peak": round(peak), "answers": [str(p.returncode)]})
            print(f"load {data} {build} {ms / 1e3:.1f} s, {peak:.0f} MB, store {size / 2 ** 20:.0f} MB", flush=True)


def run(a):
    for suite in a.suite:
        data, writes, extra, cases = ALL[suite]
        if suite == "map":
            extra = extra + ["--pack", a.pack]
        for start, build, binary in turns(a):
            store = store_of(a, build, data)
            if writes:
                fresh = store
                store = os.path.join(a.work, "stores", build, "scratch")
                shutil.rmtree(store, ignore_errors=True)
                shutil.copytree(fresh, store)
            s = Server(binary, store, extra)
            row = {"suite": suite, "build": build, "start": start}
            write(a, {**row, "case": "(ready)", "first": 0, "ms": s.ready_ms, "peak": round(s.peak), "answers": []})
            for case in cases(a):
                if a.only and not re.search(a.only, case.name):
                    continue
                write(a, {**row, **case.run(s)})
            s.stop()
            print(f"{suite} start {start} {build} done {time.strftime('%T')}", flush=True)


def report(a):
    rows, builds = {}, []
    with open(os.path.join(a.work, a.results)) as f:
        for line in f:
            r = json.loads(line)
            rows.setdefault((r["suite"], r["case"]), {}).setdefault(r["build"], []).append(r)
            if r["build"] not in builds:
                builds.append(r["build"])
    old, new = a.compare.split(",") if a.compare else builds[:2]
    print(f"| Suite | Case | {old} ms | {new} ms | ratio | {old} MB | {new} MB | |\n|---|---|--:|--:|--:|--:|--:|---|")
    for (suite, case), by in rows.items():
        if old not in by or new not in by:
            continue
        # A build that had time for one round only has a cold time: then the other's is too.
        time_of = "first" if any(r.get("rounds", 2) == 1 for b in (old, new) for r in by[b]) else "ms"
        t = [statistics.median(r[time_of] for r in by[b]) for b in (old, new)]
        m = [statistics.median(r["peak"] for r in by[b]) for b in (old, new)]
        flags = []
        if t[1] > t[0] * 1.1 and t[1] - t[0] > a.floor:
            low = min(r[time_of] for r in by[new]) > max(r[time_of] for r in by[old])
            flags.append("slower" if low else "slower?")
        if m[1] > m[0] * 1.1 and m[1] - m[0] > 64:
            flags.append("memory")
        if suite == "load" and statistics.median(r["first"] for r in by[new]) > 1.1 * statistics.median(r["first"] for r in by[old]):
            flags.append("larger store")
        # Fewer rounds may fit the budget in one build: only the rounds both have are compared.
        seen = [r["answers"] for b in (old, new) for r in by[b]]
        wrong = [next((f for f in map(failed, by[b]) if f), "") for b in (old, new)]
        if any(wrong):  # also when both do: nothing was compared then
            flags += [f"{b} {w}" for b, w in zip((old, new), wrong) if w]
        elif any(len(set(x)) > 1 for x in zip(*seen)):
            flags.append("ANSWERS")
        if a.flagged and not flags:
            continue
        print(f"| {suite} | {case} | {t[0]:.1f} | {t[1]:.1f} | {t[1] / t[0]:.2f} | {m[0]:.0f} | {m[1]:.0f} | {', '.join(flags)} |")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("do", choices=["load", "run", "report"])
    p.add_argument("--bin", action="append", default=[], metavar="NAME=PATH")
    p.add_argument("--work", required=True)
    p.add_argument("--suite", action="append", choices=list(ALL))
    p.add_argument("--starts", type=int, default=3)
    p.add_argument("--only", help="cases whose name matches this pattern")
    p.add_argument("--pack", help="shape pack of the map suite")
    p.add_argument("--oltp", help="the oltp load generator (go build in ../suites/oltp)")
    p.add_argument("--bsbm", help="the folder of bsbmtools-0.2 (../suites/bsbm/bsbm.sh fetch)")
    p.add_argument("--seconds", default="5s", help="measured time per point of the clients suite")
    p.add_argument("--results", default="results.jsonl", help="file in --work the rows are added to")
    p.add_argument("--compare", metavar="OLD,NEW", help="report: the builds to compare (default: the first two)")
    p.add_argument("--flagged", action="store_true", help="report: only the flagged cases")
    p.add_argument("--floor", type=float, default=1.0, help="report: ms below which a slower case is not flagged")
    a = p.parse_args()
    a.suite = a.suite or list(ALL)
    if a.do == "run" and "map" in a.suite and not a.pack:
        p.error("the map suite needs --pack")
    if a.do == "run" and "bsbm" in a.suite and not a.bsbm:
        p.error("the bsbm suite needs --bsbm")
    if a.do == "run" and "clients" in a.suite and not a.oltp:
        p.error("the clients suite needs --oltp")
    {"load": load, "run": run, "report": report}[a.do](a)


if __name__ == "__main__":
    main()
