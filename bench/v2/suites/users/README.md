# Users suite: many simultaneous users with inference

How many people can use one store at the same time, with RDFS or OWL 2 RL entailment on
(tripletrail-bench#174)? The question comes from the W3C wiki page
[LargeTripleStores](https://www.w3.org/wiki/LargeTripleStores): "which store can handle
simultaneous queries of about 10,000 users using RDFS inferencing?" Load results on that page
mostly do not say what inference ran; here every result names its level.

```sh
bench/v2/bench.sh users medium tripletrail     # through the harness, with a run manifest
USERS=10,100,1000 DUR=10s bench/v2/suites/users/run_users.sh small   # by hand
```

## Data and schema

The OLTP suite's data (`../oltp`, `oltp gen -schema`): assets of 10 triples (type, label,
status, owner, km, next asset, modified, version, a WKT point) and documents of 10 triples in
named graphs, plus a schema and a part-of tree:

- `Signal`, `Balise` ⊑ `SignallingAsset`; `Switch` ⊑ `TrackAsset`; `SignallingAsset`,
  `TrackAsset`, `Sign` ⊑ `Asset` (`rdfs:subClassOf`);
- `owner` ⊑ `responsible` (`rdfs:subPropertyOf`);
- `next` `owl:inverseOf` `previous`;
- `partOf` is an `owl:TransitiveProperty`: asset → section (100 assets) → line (20 sections) →
  network.

| size | assets | documents | triples |
|---|---:|---:|---:|
| small | 20,000 | 1,000 | about 0.23 M |
| medium | 200,000 | 10,000 | about 2.3 M |
| large | 2,000,000 | 100,000 | about 23 M |

## Workloads

The OLTP suite's `point`, `lookup`, `hop`, `edit` and `insert`, and four that need entailment.
Their answers are checked: a level that does not infer what the query asks gets another row
count, counted as wrong, not as fast.

| name | request | rows: none / rdfs / owl-rl |
|---|---|---|
| typed | asset by its label, typed `Asset` | 0 / 1 / 1 |
| class | 10 `Asset`s a team is `responsible` for | 0 / 10 / 10 |
| inverse | an asset's `previous` asset | 0 / 0 / 1 |
| partof | what an asset is `partOf` | 1 / 1 / 3 |

| mix | requests |
|---|---|
| users-ro | 30% point, 15% lookup, 15% hop, 20% typed, 5% class, 5% inverse, 10% partof |
| users | 30% point, 15% lookup, 15% hop, 15% typed, 5% class, 5% inverse, 10% partof, 3% edit, 2% insert |

## Users

Each user waits a think time before each request (exponential, mean `THINK`, 1 s by default),
on its own keep-alive connection (`POOL=N` shares N connections instead, as an application
server's pool would). Users arrive spread over one think time. With 1 s, 10,000 users ask about
10,000 requests a second at most; fewer when answers are slow, since a user waits for its
answer before thinking again. Latency is wall-clock at the client, HTTP included.

The load generator runs on the same machine as the store and takes some of its cores; the
report says so. 10,000 connections need as many file descriptors on both sides (TripleTrail
takes two per connection, tripletrail#1035): `run_users.sh` raises the soft limit to the hard
one, and prints it.

## Inference levels

One level at a time, each from a freshly loaded store (the `users` mix writes):

| engine | none | rdfs | owl-rl |
|---|---|---|---|
| TripleTrail | `serve` | `serve --rdfs ds` | `serve --owl-rl ds` |

TripleTrail entails once at start into `urn:tripletrail:inferred` and keeps it up to date with
every write; `--union-default-graph ds` lets queries read it with the data. Under OWL 2 RL a
removal (the `edit` requests) entails the whole dataset again (docs/validation-and-reasoning.md
in the core repository), which the `users` mix shows. `levels.json` records each level's
server options, entailed triples, memory and load time.

A first smoke test in a 4-core container (not a tagged run, not published) found three things
to fix in the core before a paid run: tripletrail#1035 (out of file descriptors, the server stops
accepting), #1036 (with kept entailment a few writes hold up reads) and #1037 (a thread per
keep-alive connection).

Jena (its RDFS rule reasoner) and GraphDB (rulesets `rdfs-plus-optimized` and
`owl2-rl-optimized`) are the next step of #174.

## Results

`results/users/<size>/`: `results.jsonl` (one line per workload, level and number of users),
`levels.json`, `env.json` (the machine and versions) and `report.md`, which also gives the most
users each level served with p95 within `SLO_MS` (1,000 ms by default), no errors and no wrong
answers. Only results of a tagged run in this repository are quoted elsewhere.
