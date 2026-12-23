# TripleTrail benchmarks

The benchmark harness of [TripleTrail](https://github.com/Matdata-eu/tripletrail), its results
and the [dashboard](https://matdata-eu.github.io/tripletrail-bench/) that shows them.

TripleTrail is measured against PostGIS + pgRouting, QLever, Apache Jena (Fuseki +
jena-geosparql), GraphDB, Oxigraph and maplib, on spatial and routing workloads (benchmark v2,
Geographica 2, OSM at scale) and on the standard RDF suites (BSBM, Sparqloscope, Trainmarks,
updates). Every result comes from a run of the [Benchmarks](.github/workflows/bench.yml)
workflow on a Hetzner server rented for that run: the run's page has its logs, its manifest
(`bench/v2/results/runs/<run>.json`) names the TripleTrail commit, the harness commit and the
machine, and the raw results are next to it in `bench/v2/results/`.

| Where | What |
|---|---|
| [`bench/v2/`](bench/v2) | The harness: `bench.sh` (one entry point), `run_all.sh` and `run.py` (benchmark v2), the engines' settings (`engines/`), the queries per engine (`queries/`), the data generators (`data/`), the profiles (`profiles/`) |
| [`bench/v2/suites/`](bench/v2/suites) | BSBM, Sparqloscope, Trainmarks, updates, scale, OLTP, users (simultaneous users with inference) |
| [`bench/v2/geographica/`](bench/v2/geographica) | Geographica 2 |
| [`bench/v2/release/`](bench/v2/release) | `release_check.py`: two builds of TripleTrail side by side before a release, on a machine of your own (times, peak memory, equal answers); its numbers are never published |
| [`bench/v2/cloud/`](bench/v2/cloud) | How a run rents, uses and deletes a server |
| [`bench/rml/`](bench/rml) | RML lifting against Morph-KGC |
| [`bench/facadex/`](bench/facadex) | Facade-X lifting (CSV, JSON, XML) against SPARQL Anything |
| [`crates/tripletrail-bench/`](crates/tripletrail-bench) | Micro-benchmarks in Rust on a generated ERA-shaped network and on real RINF files (`cargo run --release -p tripletrail-bench`, `--bin store`, `--bin cost`, `--bin rinf`, `--bin access`), built against TripleTrail in `core/` |
| [`bench/v2/results/`](bench/v2/results) | Results, run manifests, and the files the dashboard reads |
| [`site/`](site) | The dashboard (GitHub Pages) and `summary.py`, the headline numbers as JSON |

The results start empty: the first complete run measures the first public release.

## Datasets

| Dataset | Triples | Content |
|---|---:|---|
| `small` (synthetic RINF) | 805,538 | 24 × 24 grid of lines, 20 elements between crossings: 26,304 linear elements, 30,864 net relations, 1,201 tracks, 24,000 signals, 4,176 operational points, 48 national lines, 9 regions |
| `large` (synthetic RINF) | 10,539,890 | 88 × 88 grid: 344,256 linear elements, 406,032 net relations, 15,665 tracks, 313,280 signals, 54,736 operational points, 25 regions |
| `osm_norway` | 1,458,029 | From `norway-rail-landuse-admin.osm.pbf` (OSM as of 2026-11-05): 13,108 `railway=rail` ways, 1,123 stations, 275,718 landuse areas, 390 administrative areas (levels 2-7) |
| `geographica` | 2,065,148 | The Geographica 2 real-world datasets used by the micro and macro workloads: CORINE land cover, DBpedia, GAG, GeoNames, hotspots, LinkedGeoData, each in its own named graph |

**Synthetic RINF** (`gen_rinf_synth.py --h 24 --v 24 --k 20 --regions 3 --seed 42` for small,
`--h 88 --v 88 --k 20 --regions 5` for large). It uses the ERA vocabulary as published:
`era:LinearElement` with `geo:hasGeometry/geo:asWKT` (CRS84) and `era:length`,
`era:NetRelation` with `era:elementA/elementB`, `era:isOnOriginOfElementA/B` and
`era:navigability` (Both / None), `era:Track` with `era:wheelSetGauge` (1435 or 1520 mm),
`era:contactLineSystem` (overhead or not electrified) and `era:maximumPermittedSpeed`,
`era:OperationalPoint` and `era:Signal` with POINT geometries, `era:lineReference` /
`era:kilometer`, and topological coordinates (`era:netReference` / `era:hasTopoCoordinate` /
`era:onLinearElement` / `era:offsetFromOrigin`). Lines cross on a grid. Every crossing has four
switch-connected link elements, one per turn, so routing is edge-based (the ERA micro profile:
graph vertices are element ends). Two differences from real RINF data matter for the results:
the geometry is a regular grid with short, straight elements (real track is longer and
curved, so per-geometry costs are lower here), and the regions are 9 or 25 jittered
rectangles (real admin units have many more vertices). The generator is deterministic, so the
same arguments give the same file on every machine.

**OSM Norway.** `bench/v2/data/osm_extract.py` builds the dataset from the pbf with osmium
(`tags-filter` + `export`, which assembles multipolygons). It writes N-Triples with osm2rdf's
IRIs (`https://www.openstreetmap.org/{node,way,relation}/<id>`) and `geo:hasGeometry/geo:asWKT`,
and loads the same WKT strings into PostGIS, so every engine sees identical geometries. An area
gets the IRI of the way or relation osmium made it from (`bench/v2/data/osm_ids.py`), and each
OSM object one class: data version 2 (#160), in the meta file as `data_version`. Before it, an
area's osmium id was taken as a way id, and on the Norway extract 3 land-use areas shared the IRI
of another way.

**Geographica 2.** `bench/v2/geographica/run_geographica.py prepare` unpacks the six
real-world tarballs into one N-Quads file, each dataset in the named graph the query lists use
(`http://geographica.di.uoa.gr/dataset/{clc,dbpedia,gag,geonames,hotspots,lgd}`).

## Method and engine settings

- **One engine at a time.** `run_all.sh` stops every engine before it starts the next, and
  calls `sync`. Nothing else ran while an engine was timed.
- **Warm and cold.** Each query family starts with a restart of the engine. The first run of
  each query is the *cold* run: for the first query of a family the engine's caches are empty.
  The OS page cache stays warm, because dropping it needs root on the host. Then 2 untimed
  warm-up runs, then N timed *warm* runs. Each run has its own parameters (bounding box,
  point, route pair...), drawn from a seed per query and run index, so run *i* uses the same
  parameters on every engine. The tables give the warm p50 / p95 and the cold run.
- **After a failure.** A run that times out or fails is followed by a restart of the engine (and
  the family's setup again) before the next run, so a query the engine did not cancel cannot
  share the machine with the next one. The query's result file lists those runs under
  `restarted_after`.
- **N.** `small`: 30 runs for selections, KNN and LR, 1,000 route pairs, 200 constrained pairs,
  50 driving-distance / KSP / mixed runs, 10 cost matrices, 5 joins and aggregates. `large`: the
  same counts × 0.2 (`WARM_SCALE=0.2`, so 200 route pairs and one warm run for the joins).
- **Timing.** Wall clock at the client, including the protocol (HTTP + SPARQL JSON results for
  the RDF engines, libpq for PostGIS) and fetching all rows. Timeout 300 s (600 s for
  joins and aggregates). QLever's result cache is cleared before every run.
- **Correctness.** `compare.py` checks every engine's answers against a reference, run by run,
  and writes `correctness.csv` next to the results (tripletrail-bench#96).
  - The reference is PostGIS/pgRouting where it ran. Elsewhere (the scale suite, `route_ch`, OSM
    runs without PostGIS), it is the answer a strict majority of the engines gave, at least two of
    them, on the extract most of them loaded. One engine is never the reference on its own, and
    TripleTrail is no exception.
  - A run without such a majority counts as "no reference" for every engine, not as a mismatch.
  - Some answers differ from PostGIS/pgRouting because of the reference's own method, and count
    as "method" in `correctness.csv` (agreeing, with the reason in the note), not as wrong
    (tripletrail-bench#113):
    - `route_bddijkstra`: pgRouting's `pgr_bdDijkstra` sometimes returns a costlier path than its
      own `pgr_dijkstra` on the same pair. An answer with `pgr_dijkstra`'s cost is the shortest.
    - Cases traced by hand are recorded with their source in `reference_notes.json` in the
      dataset folder:
      - `small`/`knn_ops` run 32: PostGIS's index KNN took the 10th neighbour by sphere
        distance. Since #113, the PostGIS KNN queries take 50 candidates and keep the 10 nearest
        on the spheroid.
      - `osm_norway`/`osm_track_track_5m`: one pair lies 0.05 mm from 5 m, so a count within
        those 2 rows of PostGIS's agrees. A rerun on another extract needs this note checked
        again.
  - The other engines' differences were traced the same way (tripletrail-bench#118). The rule
    is the same for every engine: `reference_notes.json` gives the answer the same query has
    under another earth model or projection, worked out by hand from the data, and an answer
    equal to one of them (or a count between the reference and the furthest of them) is
    "method". The rules look at answers only, never at the engine.
    - `sel_distance`, small and large: one signal lies 3-4 m beyond 2 km on the spheroid but
      within it on a sphere. Answers measured on a sphere include it.
    - `agg_total_length`: the sum of the lengths on a sphere of radius 6378137 m is 0.16-0.18 %
      below the spheroid's, exactly the answer that differs.
    - `join_signal_ne_20m` large, and `osm_track_track_5m`: counts between the spheroid's and
      a sphere's, the pairs that differ lying within a few centimetres of the threshold.
    - `join_op_region` large: two operational points 0.2 m and 0.8 m from a shared border change
      region when polygon edges are straight in Web Mercator instead of in longitude and
      latitude.
    - Answers traced to a real error are listed under `errors` and stay mismatches, with the
      reason as their note: a line distance measured from the point nearest in degrees rather
      than in metres overstates it, and misses pairs within the threshold on every earth model
      (`join_signal_ne_20m` small, `osm_track_track_5m`).
  - A query an engine answered differently from the reference in any run is a wrong answer.
    `report.md` strikes its time out, and the dashboard counts it as not answered and lists it
    with its note.
  - Times that could not be checked (another extract, no majority) stay in, marked "unchecked"
    in `report.md`.
  - Sparqloscope, BSBM and Trainmarks compare result sizes by the same majority rule
    (`bench/v2/majority.py`).
    - Sparqloscope compares the row count, and for a one-row answer its values. A query whose
      answer differs from the majority is "wrong": its time is left out of that engine's
      geometric means and counted in a "wrong" row of its report and column of the dashboard.
    - Trainmarks compares row counts, and leaves a wrong query out of the engine's geometric mean.
    - BSBM's mixes cannot be split. A use case with wrong result counts keeps its QMpH, marked †,
      but that QMpH is left out of `summary.json` and of the dashboard's comparison. The wrong
      templates' average times are left out of the per-template times.
- **Failures in the headline means.** The spatial means of `summary.json` and the dashboard's
  pairwise comparison (TripleTrail against each engine) are over the queries both engines were
  asked. A query an engine failed or timed out on counts as twice its timeout (`timeout_s` in
  `spatial_queries.csv`, from `workload.py`), the penalty Sparqloscope's means use, so a failure
  counts against the engine instead of dropping out (#98). A query either engine answered
  wrongly is left out of that pair's mean, as above (#96): a wrong answer is often a small
  method difference, and twice the timeout would weigh it as a failure. Each mean comes with
  how many of those queries each engine answered right (`answered`, `tripletrail_answered`,
  `total`), so a wrong answer still shows there. The Spatial tab's "every engine answered" mean is still over the queries all
  engines answered, and says how many.
- **Same run only.** TripleTrail is compared only with engines measured in the same run
  (tripletrail-bench#95). A later run of some engines replaces only their results, so one
  dataset's results can come from several runs, on other commits, machines or extracts.
  `provenance.csv` gives each run manifest's `run` id and engines. An engine from another run
  than TripleTrail's is listed in `summary.json` under `other_runs`, with its value and its run's
  date but no speedup. The dashboard leaves it out of the leads, the overview's counts and
  means, and shows its cell as "other run" with the date. Its own numbers still show in the
  tab's tables and charts. Results with no run manifest (from before manifests) are compared as
  before.
- **Same OSM extract only.** The scale suite downloads the newest OSM file, and does not keep it
  (35 GB for Europe, more than a GitHub release holds). `run_scale.sh` records which file it was
  instead: its URL, SHA-256 and the time of its data (`osmium fileinfo`'s replication
  timestamp) go into the dataset's `data.json` and each engine's `load.json`, and `bench.sh`
  copies them into the run manifest's job as `extract`. `provenance.csv` shows the start of the
  SHA-256, and a run on another extract counts as another run, so its engines are never compared
  with TripleTrail. `compare.py` takes an engine whose SHA-256 differs from the reference's as
  being on another extract (`other_extract`), and falls back to the triple counts for results
  from before the SHA-256 was kept.
- **Query forms.** Each engine runs its own fastest correct form of the same question, in
  `bench/v2/queries/<engine>/`. TripleTrail and GraphDB use standard GeoSPARQL `FILTER` functions
  (GraphDB uses its indexed `geo:sfWithin` property form for the box and polygon selections).
  Jena uses `spatial:withinBox`, `spatial:nearby` and `spatial:nearbyGeom` from its spatial
  index; a `FILTER` was faster than its property functions for the region join. QLever uses its
  `spatialSearch` service: libspatialjoin for the selections (the box, polygon or point as a
  one-row side, since tripletrail-bench#100) and the distance joins, S2 for KNN, and
  `geof:metricDistance` elsewhere. PostGIS uses `ST_Intersects` / `ST_DWithin` on `geography`,
  `<->` KNN and pgRouting functions on a `micro_edges` table built from the same N-Triples.
  Where an engine's form does not use its spatial index, the query file says why: Jena has no
  nearest-neighbour search, and GraphDB indexes no distance for WKT data.
  - **Reviewed by each engine's maintainers.** None of these forms has been reviewed by
    QLever's, Jena's or Ontotext's maintainers yet. Their answers will be linked here.

    | Engine | Files | Reviewed |
    |---|---|---|
    | QLever | `queries/qlever/`, `engines/qlever.sh` | not yet |
    | Jena | `queries/jena/`, `engines/jena.sh` | not yet |
    | GraphDB | `queries/graphdb/`, `engines/graphdb.sh`, `engines/graphdb-repo.ttl` | not yet |

  - The QLever selection times in the committed results come from runs before
    tripletrail-bench#100, with `FILTER` forms that scanned every signal. The new forms give the same answers on v2 small
    and large; the next full run measures them.
- **Spatial indexes.** TripleTrail's `serve` builds its R-tree in the background once a dataset is
  open, and makes each dataset's map (profile, shapes, facet counts) after that. The bench waits until
  `/$/ready` answers 200 (the index is built) and the map's line is in the server log ("map
  ready") before it times anything, so neither is in the query times. PostGIS has GiST indexes on `geom` and on `geom::geography`, then `VACUUM ANALYZE`.
  GraphDB has its GeoSPARQL plugin enabled after loading (the time is in "index"). Jena builds
  its spatial index file at first start. QLever builds with
  `--vocabulary-type on-disk-compressed-geo-split`.
- **Inference and hardware.** Every result states both (tripletrail-bench#175): the dashboard
  under each table's heading and in "Where each result comes from", `provenance.csv` in its
  `hardware` and `inference` columns, and each table of `summary.json` in its `runs`.
  - Inference is `none` for every suite but [users](bench/v2/suites/users): no engine infers
    anything. GraphDB's repositories use ruleset `empty` (`engines/graphdb-repo.ttl`,
    `suites/shacl/graphdb-repo.ttl`), TripleTrail runs without `--rdfs` or `--owl-rl`, and
    Jena, QLever, Oxigraph, maplib and PostGIS have no reasoner on. Loading, too, is loading
    only, with no forward chaining. This holds for the results from before `env.json` recorded
    it, which are labelled `none` the same way.
  - The users suite measures each level (none, RDFS, OWL 2 RL) on its own, and its
    `levels.json` gives each level's server options and the triples it entailed.
  - Hardware is the CPU model, cores and RAM that `env.py` read on the machine (`env.json`,
    and each run manifest's `env`). Runs of the workflow are on a Hetzner ccx43: 16 dedicated
    vCPUs (AMD EPYC), 64 GB RAM, local SSD.
- **Memory and cores.** Every engine of a run gets the same budget, and runs as the only process
  ([`engines/budget.sh`](bench/v2/engines/budget.sh), tripletrail-bench#94).
  - `BENCH_MEMORY` is the memory for each engine. It defaults to half the machine's RAM: 32G on
    a 64 GB ccx43. The other half is left to the OS page cache and the client.
  - `BENCH_CORES` is the cores one query may use. It defaults to all of them, since TripleTrail
    uses them all.
  - How each engine gets the budget:

    | Engine | Memory | Cores per query |
    |---|---|---|
    | TripleTrail | `--memory-limit` | all |
    | Jena | `-Xms`/`-Xmx` | one (Fuseki's design) |
    | GraphDB | `-Xms`/`-Xmx` | one |
    | QLever | `-m` for queries and for the index build, with `-c 2G` of it for the cache | its own |
    | PostgreSQL | `shared_buffers` 25 % and `effective_cache_size` 75 % of the budget | `max_parallel_workers_per_gather` and `max_parallel_workers` = `BENCH_CORES` |

    PostgreSQL also gets `work_mem=256MB`, `random_page_cost=1.1` and `jit=off`
    (`engines/postgis.conf`). Oxigraph and maplib have no such settings.
  - `env.json` (and each run's manifest) records the budget under `budget`, with what each engine
    was given. The dashboard's provenance table shows it.
  - An engine's own variable (`JENA_HEAP`, `GRAPHDB_HEAP`, `QLEVER_MEMORY`,
    `QLEVER_INDEX_MEMORY`, `TRIPLETRAIL_MEMORY_LIMIT`, `PG_SHARED_BUFFERS`,
    `PG_EFFECTIVE_CACHE`) still overrides it.
  - Results from before #94 ran with unequal budgets: Jena, GraphDB and QLever had 8 GB,
    TripleTrail had no limit, and PostgreSQL had 4 parallel workers.
- **Engine versions.** Every engine runs the latest release, pinned, and every run records the
  one it ran (tripletrail-bench#99, #140).
  - The pins are in [`bench/v2/versions.env`](bench/v2/versions.env), the one place the engine
    scripts, `env.py` and the Benchmarks workflow read them from (an environment variable of the
    same name overrides one for a single run). QLever publishes no releases, so its pin is the
    newest `commit-<id>` build, the one `latest` points at, rather than `latest` itself, which
    changes daily.
  - `python3 bench/v2/check_versions.py` compares the pins with PyPI, Maven Central, ghcr.io and
    Docker Hub, and `--write` updates them. The Engine versions workflow runs the check every
    Monday and opens an issue when a pin is behind; the Benchmarks workflow refuses to start a
    run on a stale pin unless `stale_versions_ok` is set. Run a new version's suites locally
    before a paid run: a major release can need changes in its wrapper (PostgreSQL 18 images
    want their volume one level up, at `/var/lib/postgresql`).
  - A `# hold` line in `versions.env` keeps an engine on an older major version when the newest
    cannot run here, with the reason; the check lists the newer release next to it.
  - GraphDB 11 answers every query with "No license was set" unless it is given a licence file,
    the free edition included. `GRAPHDB_LICENSE` names that file for `engines/graphdb.sh` and
    the SHACL suite; the Benchmarks workflow writes it from the repository secret
    `GRAPHDB_LICENSE` (the file in base64). The free licence caps GraphDB at one CPU core (four
    concurrent queries run one after the other) while every other engine gets all cores;
    Mathias chose GraphDB 11 at one core over 10.x (2026-12-01). `GRAPHDB_NOTE` in
    `versions.env` records that in each run's `env.json`, and the dashboard shows it next to
    GraphDB's version.
  - Results up to 1 December 2026 ran older pins: GraphDB 10.8.0 (all cores), Jena 6.2.0, maplib 0.22.0,
    PostGIS 3.4 with pgRouting 3.6.1 on PostgreSQL 16, and QLever `commit-ba7b74ccb0` (the
    2026-11-21 build). Each result's `env.json` names its own.
  - `env.json` names each engine image with its id, tags and registry digest (`*_image`), and
    the PostgreSQL, PostGIS and pgRouting versions the server offers (`postgis_server`). Each
    suite writes it twice: before the engines run, and again after them, once their images are
    pulled. The run manifest is captured again at the end the same way. An image of an engine
    that was not in the run says `"id": "not pulled"`. `env.py` reads the plain JSON of
    `docker image inspect`, not a `--format` template.
  - Results up to 29 November 2026 (bench#131 included) name no image id: the Docker CLI on
    the ccx43 runners failed the template `env.py` used then, and the id reads
    `n/a (template parsing error …)` (#133). Their `ref` still names the tag that was pulled.
  - Results from before #99 often name no image (they were captured before the pull), and
    QLever ran whatever `latest` was that day.
- **Memory after start.** "RSS after start" is taken once the engine is ready to be timed: for
  TripleTrail, after the R-tree and the map warm-up above. The figure "when it first answered" is
  TripleTrail's RSS as soon as the dataset answers `ASK {}`, before that start-up work. Runs from
  before tripletrail-bench#39 took RSS after start at that moment, so compare those with the
  "when it first answered" figure.
- **Routing graph.** TripleTrail builds named networks from the ERA micro profile edge query
  (`queries/tripletrail/setup_routing.ru`; `bench:microc` adds gauge and electrification columns for
  the constrained route). PostGIS gets the same edges, computed in Python by
  `data/export_postgis.py`. Vertices are element ends (`E#fwd`, `E#bwd`), cost is the element
  length in metres, and route pairs are drawn from all vertices, so some pairs have no path.

## Running it

The workflow is the way results get here (see [`bench/v2/cloud/README.md`](bench/v2/cloud/README.md)).
To run something on your own machine:

```sh
git clone https://github.com/Matdata-eu/tripletrail-bench && cd tripletrail-bench
git clone https://github.com/Matdata-eu/tripletrail core
(cd core && cargo build --release -p tripletrail-server)        # core/target/release/tripletrail
export BENCH_WORK=$PWD/bench/v2/work                            # stores and data; gitignored
. bench/v2/versions.env                                         # the engine versions
mkdir -p $BENCH_WORK/jena && curl -o $BENCH_WORK/jena/jena-fuseki-geosparql-$JENA_VERSION.jar \
  https://repo1.maven.org/maven2/org/apache/jena/jena-fuseki-geosparql/$JENA_VERSION/jena-fuseki-geosparql-$JENA_VERSION.jar

bench/v2/bench.sh v2 small                       # benchmark v2 on the small synthetic set, all engines
bench/v2/bench.sh bsbm 2785 tripletrail qlever   # one suite, some engines
bench/v2/bench.sh all full                       # everything of profiles/full.txt (a 64 GB machine)
bench/v2/bench.sh all threads tripletrail tripletrail-1t  # all cores against one (profiles/threads.txt)
bench/v2/bench.sh all sparqloscope              # Sparqloscope on both datasets of the full profile (profiles/sparqloscope.txt)
```

Requirements: Linux, Docker (QLever, GraphDB, Oxigraph and the suites' tools run in
containers), Java 21 for Jena, Python 3 with `requests`, `pyyaml` and `psycopg2`, `osmium-tool`
for OSM, `bc` and GNU `time`, and either a local PostgreSQL 16 with PostGIS and pgRouting or the
compose service (`docker compose -f bench/v2/docker-compose.yml up -d postgis`). Environment
variables: `BENCH_WORK`, `BENCH_MEMORY`, `BENCH_CORES`, `WARM_SCALE`, `ONLY` (queries or families, e.g. `ONLY=6,mixed_*`),
`SKIP_LOAD=1`, `DROP_AFTER=1`, `TRIPLETRAIL_BIN`, `TRIPLETRAIL_WARM_WAIT`, `JENA_JAR`, `JENA_HEAP`, `GRAPHDB_IMAGE`,
`GRAPHDB_HEAP`, `QLEVER_IMAGE`, `QLEVER_MEMORY`, `QLEVER_INDEX_MEMORY`, `QLEVER_CACHE`, `PG_DSN_BASE`, `PG_CONTAINER`,
`GEOGRAPHICA_TIMEOUT`, `PERF_QUERIES` (query ids to profile on TripleTrail with `perf` during their warm runs: `perf-<qid>.txt` beside their results).

For engines whose script has a `pid` command (TripleTrail's), each query's result records what
its cold run read and how memory grew (tripletrail#341): `runs[0].io` holds the growth of the
server's `read_bytes` (bytes fetched from disk, page faults of mapped store files included),
`rchar` and major page faults (`majflt`) over the cold run, with resident and anonymous KB
before and after it, and `after_start` holds the same counters of the server just after its
restart for the query's family.

## Licence

The harness is under the Apache License 2.0 ([LICENSE](LICENSE)). The suites' own tools and
data keep their licences (listed in [`bench/v2/suites/README.md`](bench/v2/suites/README.md));
nothing under a copyleft licence is copied into this repository, it is fetched at run time.
