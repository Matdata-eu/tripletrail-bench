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
  shapes        poly.nq        measures, buffers, overlays and unions of many small geometries and
                               of a few with thousands of vertices
  long          bsbm.nt        long query texts, large sorts, groups and joins, full-text search,
                               answers in several formats, SHACL validation
  routing       grid.nq        pgRouting functions on a street grid of 90,000 crossings (made here)
  imports       grid.nq        uploads in several formats, large updates (made here)

bsbm.nt and td_data come from bsbmtools' generator (`-pc 100000 -s nt -fn DIR/data/bsbm -dir
DIR/data/td_data`: 35M triples), rinf.nq from ../suites/data/fetch_rinf.py or `tripletrail dump`
of a store with that data, oltp.nq from `oltp gen`. With three starts per build the whole run
takes about three hours on 4 cores; measure what it flags again with --only, --starts and a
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
    bad = [x for x in a if x[:4] not in ("200 ", "201 ", "204 ")]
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


def wavy(n, x, y, size, waves=40, closed=False):
    """A line of `n` vertices, or a ring, that goes up and down: no two parts of it cross."""
    pts = []
    for i in range(n):
        t = i / (n if closed else n - 1)
        if closed:
            r = size * (1 + 0.2 * math.sin(waves * 2 * math.pi * t))
            pts.append((x + r * math.cos(2 * math.pi * t), y + r * math.sin(2 * math.pi * t)))
        else:
            pts.append((x + size * t, y + size * 0.05 * math.sin(waves * 2 * math.pi * t)))
    text = ", ".join(f"{a:.6f} {b:.6f}" for a, b in (pts + pts[:1] if closed else pts))
    return f'"{"POLYGON((" if closed else "LINESTRING("}{text}{"))" if closed else ")"}"^^geo:wktLiteral'


def shapes(_):
    some = "GRAPH <http://e/g> { ?s <http://e/n> 5 ; geo:asWKT ?w } "  # 1,000 polygons
    more = "GRAPH <http://e/g> { ?s a <http://e/C1> ; geo:asWKT ?w } "  # 50,000 polygons
    total = lambda what, of=more: f"SELECT (SUM(?m) AS ?n) WHERE {{ {of} BIND({what} AS ?m) }}"  # noqa: E731
    size = lambda what, of=more: f"SELECT (SUM(STRLEN(STR(?m))) AS ?n) WHERE {{ {of} BIND({what} AS ?m) }}"  # noqa: E731
    line, line2 = wavy(20_000, 5, 50, 1.0, 400), wavy(20_000, 5.01, 50.001, 1.0, 390)
    ring, ring2 = wavy(20_000, 5, 50, 0.5, 200, True), wavy(20_000, 5.1, 50.05, 0.5, 210, True)
    ask = lambda a, b="": f"SELECT ?r WHERE {{ BIND({a} AS ?a) {'BIND(' + b + ' AS ?b)' if b else ''} "  # noqa: E731
    pairs = [
        ("area", total("geof:area(?w, uom:squareMetre)")),
        ("perimeter", total("geof:perimeter(?w, uom:metre)")),
        ("distance", total(f'geof:distance(?w, "POINT(5 50)"^^geo:wktLiteral, uom:metre)')),
        ("envelope", size("geof:envelope(?w)")),
        ("centroid", size("geof:centroid(?w)")),
        ("convex-hull", size("geof:convexHull(?w)")),
        ("transform", size("geof:transform(?w, <http://www.opengis.net/def/crs/EPSG/0/3035>)")),
        ("geojson", size("geof:asGeoJSON(?w)")),
        ("buffer-metre", total("geof:area(geof:buffer(?w, 100, uom:metre), uom:squareMetre)", some)),
        ("buffer-degree", total("geof:area(geof:buffer(?w, 0.01, uom:degree), uom:squareMetre)", some)),
        ("overlay-box", total(f"geof:area(geof:intersection(?w, {box(10, 50, 5)}), uom:squareMetre)")),
        ("overlay-ring", total(f"geof:area(geof:difference(?w, {wavy(2000, 5, 50, 0.5, 40, True)}), uom:squareMetre)", some)),
        ("relate-ring", f"SELECT (COUNT(*) AS ?n) WHERE {{ {more} FILTER(geof:sfIntersects(?w, {ring})) }}"),
        ("agg-union-1000", f"SELECT (geof:area(geof:aggUnion(?w), uom:squareMetre) AS ?n) WHERE {{ {some} }}"),
        ("agg-union-50000", f"SELECT (geof:area(geof:aggUnion(?w), uom:squareMetre) AS ?n) WHERE {{ {more} }}"),
        ("agg-hull", f"SELECT (geof:aggConvexHull(?w) AS ?n) WHERE {{ {more} }}"),
        ("long-line-buffer", ask(line) + "BIND(geof:area(geof:buffer(?a, 200, uom:metre), uom:squareMetre) AS ?r) }"),
        ("long-line-crossing", ask(line, line2) + "BIND(geof:sfIntersects(?a, ?b) AS ?r) }"),
        ("long-line-distance", ask(wavy(2000, 5, 50, 1.0), wavy(2000, 5, 51, 1.0)) + "BIND(geof:distance(?a, ?b, uom:metre) AS ?r) }"),
        ("long-ring-union", ask(ring, ring2) + "BIND(geof:area(geof:union(?a, ?b), uom:squareMetre) AS ?r) }"),
        ("long-ring-difference", ask(ring, ring2) + "BIND(geof:area(geof:difference(?a, ?b), uom:squareMetre) AS ?r) }"),
        ("long-ring-buffer", ask(ring) + "BIND(geof:area(geof:buffer(?a, 200, uom:metre), uom:squareMetre) AS ?r) }"),
        ("long-ring-inside", ask(ring) + "BIND(geof:buffer(?a, -200, uom:metre) AS ?b) BIND(geof:area(?b, uom:squareMetre) AS ?r) }"),
        ("long-ring-relate", ask(ring, ring2) + "BIND(geof:sfOverlaps(?a, ?b) AS ?r) }"),
        ("long-ring-hull", ask(ring) + "BIND(geof:area(geof:convexHull(?a), uom:squareMetre) AS ?r) }"),
    ]
    return queries([(k, GEO + q) for k, q in pairs], reps=5)


V = "http://www4.wiwiss.fu-berlin.de/bizer/bsbm/v01/vocabulary/"
SHAPES = f"""@prefix sh: <http://www.w3.org/ns/shacl#> . @prefix v: <{V}> . @prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> . @prefix e: <http://e/> .
"""
PRODUCT = SHAPES + """e:P a sh:NodeShape ; sh:targetClass v:Product ;
  sh:property [ sh:path rdfs:label ; sh:minCount 1 ; sh:maxCount 1 ; sh:datatype xsd:string ; sh:minLength 3 ] ,
    [ sh:path v:producer ; sh:minCount 1 ; sh:class v:Producer ] , [ sh:path v:productFeature ; sh:minCount 1 ; sh:nodeKind sh:IRI ] ,
    [ sh:path v:productPropertyNumeric1 ; sh:minInclusive 1 ; sh:maxInclusive 1999 ; sh:datatype xsd:integer ] ,
    [ sh:path v:productPropertyTextual1 ; sh:pattern "^[a-z]" ] ."""
OFFER = SHAPES + """e:O a sh:NodeShape ; sh:targetClass v:Offer ;
  sh:property [ sh:path v:deliveryDays ; sh:maxInclusive 6 ; sh:minCount 1 ] , [ sh:path v:validFrom ; sh:lessThan v:validTo ; sh:minCount 1 ] ,
    [ sh:path v:vendor ; sh:minCount 1 ; sh:maxCount 1 ] ."""
RULE = SHAPES + f"""e:S a sh:NodeShape ; sh:targetClass v:Product ; sh:sparql [ sh:select
  "SELECT $this WHERE {{ $this <{V}productPropertyNumeric1> ?a ; <{V}productPropertyNumeric2> ?b FILTER(?a > ?b + 1900) }}" ] ."""


def long(_):
    p = f"PREFIX v: <{V}> PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#> PREFIX tt: <http://w3id.org/tripletrail/fn#> "
    inst = "http://www4.wiwiss.fu-berlin.de/bizer/bsbm/v01/instances/"
    feature = [f"<{inst}ProductFeature{i}>" for i in range(1, 20_001)]
    n = "SELECT (COUNT(*) AS ?n) WHERE { "
    chain = "".join(f"OPTIONAL {{ ?p v:productPropertyNumeric{i} ?n{i} }} OPTIONAL {{ ?p v:productPropertyTextual{i} ?t{i} }} " for i in range(1, 6))
    pairs = [
        ("union-500", n + " UNION ".join(f"{{ ?p v:productFeature {f} }}" for f in feature[:500]) + " }"),
        ("values-20000", n + "VALUES ?f { " + " ".join(feature) + " } ?p v:productFeature ?f }"),
        ("in-5000", n + "?p v:productFeature ?f FILTER(?f IN (" + ", ".join(feature[:5000]) + ")) }"),
        ("or-500", n + "?p v:productPropertyNumeric1 ?x FILTER(" + " || ".join(f"?x = {i}" for i in range(500)) + ") }"),
        ("optional-10", "SELECT * WHERE { ?p a v:Product . " + chain + "}"),
        ("sort-all", "SELECT ?o ?x WHERE { ?o v:price ?x } ORDER BY ?x ?o LIMIT 100000"),
        ("sort-top", "SELECT ?o ?x WHERE { ?o v:price ?x } ORDER BY DESC(?x) ?o LIMIT 10"),
        ("group-large", "SELECT (COUNT(*) AS ?k) WHERE { SELECT ?p (AVG(?d) AS ?a) (COUNT(?o) AS ?c) WHERE { ?o v:product ?p ; v:deliveryDays ?d } GROUP BY ?p }"),
        ("distinct-large", "SELECT (COUNT(*) AS ?k) WHERE { SELECT DISTINCT ?v ?d ?p WHERE { ?o v:vendor ?v ; v:deliveryDays ?d ; v:product ?p } }"),
        ("text-functions", n + "?p v:productPropertyTextual1 ?t FILTER(STRLEN(REPLACE(UCASE(?t), 'A', 'bb')) > 90) }"),
        ("path-star", n + "?p a ?t . ?t rdfs:subClassOf+ <" + inst + "ProductType1> }"),
        ("search-word", 'SELECT ?s ?l WHERE { ?s tt:search ("gene*" ?score ?l 100) }'),
        ("search-words", 'SELECT ?s ?l WHERE { ?s tt:search ("+gene* +hon*" ?score ?l 100) }'),
    ]
    cases = queries([(k, p + q) for k, q in pairs], reps=5)
    some = f"{p} CONSTRUCT {{ ?p ?q ?o }} WHERE {{ {{ SELECT ?p WHERE {{ ?p a v:Product }} ORDER BY ?p LIMIT 5000 }} ?p ?q ?o }}"
    for name, mime in (("turtle", "text/turtle"), ("rdfxml", "application/rdf+xml"), ("nt", "application/n-triples")):
        cases.append(Case(f"construct-{name}", [[lambda s, m=mime: s.request("POST", "/ds/query", some.encode(), {"Content-Type": "application/sparql-query", "Accept": m})]] * 5))
    for name, mime in (("json", "application/sparql-results+json"), ("xml", "application/sparql-results+xml"), ("csv", "text/csv")):
        q = f"{p} SELECT ?o ?x ?d WHERE {{ ?o v:price ?x ; v:deliveryDays ?d }} LIMIT 300000"
        cases.append(Case(f"select-{name}", [[lambda s, m=mime, q=q: s.request("POST", "/ds/query", q.encode(), {"Content-Type": "application/sparql-query", "Accept": m})]] * 5))
    for name, body in (("products", PRODUCT), ("offers", OFFER), ("sparql", RULE)):
        cases.append(Case(f"validate-{name}", [[lambda s, b=body: counted(s.request("POST", "/ds/shacl", b.encode(), {"Content-Type": "text/turtle", "Accept": "application/n-triples"}))]] * 3, 20))
    return cases


def counted(reply):
    """A validation report by its number of results: its blank nodes have other labels each time."""
    status, body = reply
    return status, body if status != 200 else str(body.count(b"#resultPath>") + body.count(b"#sourceConstraintComponent>")).encode()


def routing(_):
    node = lambda x, y: f"<http://e/v{x}_{y}>"  # noqa: E731
    edges = "{ SELECT ?id ?source ?target ?cost ?reverse_cost WHERE { ?id <http://e/from> ?source ; <http://e/to> ?target ; <http://e/len> ?cost BIND(?cost AS ?reverse_cost) } }"
    ways = "{ SELECT ?id ?source ?target ?cost WHERE { ?id <http://e/from> ?source ; <http://e/to> ?target ; <http://e/len> ?cost } }"
    call = lambda out, f, args, e=edges: f"PREFIX pgr: <http://w3id.org/tripletrail/pgr#> SELECT {out} WHERE {{ SERVICE <http://w3id.org/tripletrail/pgr> {{ [] pgr:function pgr:{f} ; {args} . {e} }} }}"  # noqa: E731
    cost = "(SUM(?c) AS ?n) (COUNT(*) AS ?k)"
    at = lambda name, spots: " ; ".join(f"pgr:{name} {node(*v)}" for v in spots)  # noqa: E731
    spots = [(i * 37 % 300, i * 91 % 300) for i in range(40)]
    a, b = at("start_vid", [(0, 0)]), at("end_vid", [(299, 299)])
    pairs = [
        ("dijkstra", call(cost, "pgr_dijkstra", f"{a} ; {b} ; pgr:cost ?c")),
        ("dijkstra-directed", call(cost, "pgr_dijkstra", f"{a} ; {b} ; pgr:cost ?c", ways)),
        ("cost-40x40", call(cost, "pgr_dijkstraCost", f"{at('start_vid', spots)} ; {at('end_vid', spots)} ; pgr:agg_cost ?c")),
        ("bidirectional", call(cost, "pgr_bdDijkstra", f"{a} ; {b} ; pgr:cost ?c")),
        ("driving-distance", call(cost, "pgr_drivingDistance", f"{at('start_vid', [(150, 150)])} ; pgr:distance 8000 ; pgr:agg_cost ?c")),
        ("k-shortest", call(cost, "pgr_KSP", f"{at('start_vid', [(100, 100)])} ; {at('end_vid', [(130, 130)])} ; pgr:K 10 ; pgr:cost ?c")),
        ("components", call("(COUNT(DISTINCT ?c) AS ?n)", "pgr_connectedComponents", "pgr:component ?c")),
        ("bridges", call("(COUNT(*) AS ?n)", "pgr_bridges", "pgr:edge ?c")),
        ("spanning-tree", call(cost, "pgr_kruskal", "pgr:cost ?c")),
    ]
    cases = queries(pairs)
    route = pairs[0][1]
    # A write to the network, then a route: the network is read again.
    cases.append(Case("after-a-write", [[lambda s, i=i: s.update(f"INSERT DATA {{ <http://e/x{i}> <http://e/from> {node(0, 0)} ; <http://e/to> <http://e/y{i}> ; <http://e/len> 1 }}"),
                                         lambda s: s.query(route)] for i in range(6)]))
    return cases


def imports(_):
    rnd = random.Random(11)
    n = 60_000  # subjects of 5 triples
    rows = [(i, rnd.randrange(1000), rnd.uniform(-10, 30), rnd.uniform(36, 68)) for i in range(n)]
    wkt = "http://www.opengis.net/ont/geosparql#"
    ttl = f"@prefix e: <http://i/> . @prefix geo: <{wkt}> .\n" + "".join(
        f'e:s{i} a e:C{v % 9} ; e:name "Name {i}" ; e:v {v} ; e:next e:s{(i * 7) % n} ; geo:asWKT "POINT({x:.5f} {y:.5f})"^^geo:wktLiteral .\n' for i, v, x, y in rows)
    nt = "".join(f'<http://i/s{i}> <http://www.w3.org/1999/02/22-rdf-syntax-ns#type> <http://i/C{v % 9}> .\n<http://i/s{i}> <http://i/name> "Name {i}" .\n'
                 f'<http://i/s{i}> <http://i/v> "{v}"^^<http://www.w3.org/2001/XMLSchema#integer> .\n<http://i/s{i}> <http://i/next> <http://i/s{(i * 7) % n}> .\n'
                 f'<http://i/s{i}> <{wkt}asWKT> "POINT({x:.5f} {y:.5f})"^^<{wkt}wktLiteral> .\n' for i, v, x, y in rows)
    doc = json.dumps({"@context": {"@vocab": "http://i/", "geo": wkt, "next": {"@type": "@id"}, "at": {"@id": "geo:asWKT", "@type": "geo:wktLiteral"}},
                      "@graph": [{"@id": f"http://i/s{i}", "@type": f"C{v % 9}", "name": f"Name {i}", "v": v, "next": f"http://i/s{(i * 7) % n}", "at": f"POINT({x:.5f} {y:.5f})"} for i, v, x, y in rows]})
    xml = (f'<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns:e="http://i/" xmlns:geo="{wkt}">' + "".join(
        f'<e:C{v % 9} rdf:about="http://i/s{i}"><e:name>Name {i}</e:name><e:v rdf:datatype="http://www.w3.org/2001/XMLSchema#integer">{v}</e:v><e:next rdf:resource="http://i/s{(i * 7) % n}"/>'
        f'<geo:asWKT rdf:datatype="{wkt}wktLiteral">POINT({x:.5f} {y:.5f})</geo:asWKT></e:C{v % 9}>' for i, v, x, y in rows) + "</rdf:RDF>")
    put = lambda body, mime: [[lambda s: s.request("PUT", "/ds/data?graph=http://e/up", body, {"Content-Type": mime})]] * 4  # noqa: E731
    count = lambda s: s.query("SELECT (COUNT(*) AS ?n) WHERE { GRAPH <http://e/up> { ?s ?p ?o } }")  # noqa: E731
    cases = []
    for name, body, mime in (("turtle", ttl, "text/turtle"), ("nt", nt, "application/n-triples"), ("jsonld", doc, "application/ld+json"), ("rdfxml", xml, "application/rdf+xml")):
        cases += [Case(f"put-{name}", put(body.encode(), mime), 60), Case(f"put-{name}/check", [[count]])]
    head = "".join(nt.splitlines(True)[:100_000])
    insert = f"INSERT DATA {{ GRAPH <http://e/ins> {{ {head} }} }}"
    delete = f"DELETE DATA {{ GRAPH <http://e/ins> {{ {head} }} }}"
    cases.append(Case("insert-data-100000", [[lambda s: s.update(insert)], [lambda s: s.update(delete + ' ; ' + insert)]] * 2, 60))
    many = " ; ".join(f"INSERT DATA {{ GRAPH <http://e/m> {{ <http://i/m{i}> <http://i/v> {i} }} }}" for i in range(2000))
    cases.append(Case("update-of-2000", [[lambda s: s.update(many)]] * 4, 60))
    cases.append(Case("get-graph", [[lambda s: s.request("GET", "/ds/data?graph=http://e/up", headers={"Accept": "application/n-triples"})]] * 5))
    return cases


#              data file, writes to its store, extra arguments, cases
ALL = {
    "sparqloscope": ("bsbm.nt", False, [], sparqloscope),
    "bsbm": ("bsbm.nt", False, [], bsbm),
    "network": ("rinf.nq", False, ["--union-default-graph", "ds"], network),
    "map": ("rinf.nq", False, ["--union-default-graph", "ds"], map_),
    "squares": ("squares.nq", False, [], squares),
    "graphs": ("poly.nq", True, [], graphs),
    "clients": ("oltp.nq", True, [], clients),
    "shapes": ("poly.nq", False, [], shapes),
    "long": ("bsbm.nt", False, [], long),
    "routing": ("grid.nq", True, [], routing),
    "imports": ("grid.nq", True, [], imports),
}


def make(path):
    """The generated files."""
    rnd = random.Random(7)
    if path.endswith("grid.nq"):
        with open(path + ".part", "w") as out:
            for x in range(300):
                for y in range(300):
                    for a, b in ((x + 1, y), (x, y + 1)):
                        if a < 300 and b < 300:
                            e = f"<http://e/e{x}_{y}_{a}_{b}>"
                            out.write(f"{e} <http://e/from> <http://e/v{x}_{y}> .\n{e} <http://e/to> <http://e/v{a}_{b}> .\n"
                                      f'{e} <http://e/len> "{rnd.uniform(80, 200):.1f}"^^<http://www.w3.org/2001/XMLSchema#double> .\n')
        return os.rename(path + ".part", path)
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
        if not os.path.exists(path) and data in ("poly.nq", "squares.nq", "grid.nq"):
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
