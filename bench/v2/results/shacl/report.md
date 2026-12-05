# SHACL validation suite

The ERA RINF shapes on RINF data, in three profiles (`suites/shacl/run_shacl.py`): `core` is SHACL Core only, `era-local` leaves out the shapes ERA marks as global, `era` is the shapes as published. Time is the whole command: the median of 3 warm runs after a cold one when the cold run is under 300 s, with the cold run in brackets, else the cold run alone. Validation excludes loading: the engine's own validation time where it logs one, else (†) the time minus that of a load-only run (the same command with a shapes graph that has no shape). Peak memory is the engine's cgroup `memory.peak` (GraphDB: its container's) where the run could make one, else the largest process's resident memory (`peak_source` in the JSON). Same results compares the sorted result keys (focus node, path, constraint component, severity) with TopBraid's, pySHACL's and the majority's; results shows the distinct keys too when an engine gives several results with one key. The slowest shapes are listed where an engine reports a time per shape: only RDF4J does (its performance log, summed per shape over its plans, which can run in parallel); the other engines do not report one.

## rinf-0076 (1,700,545 triples with the ontology and code lists)

### core

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 3.2 | 2.4 | 979 | 1,701 | 4 | 1,697 | yes | yes | yes |
| jena | 21.6 |  | 4,631 | 1,701 | 4 | 1,697 | yes | yes | yes |
| topbraid | 30.0 |  | 5,283 | 1,701 | 4 | 1,697 |  | yes | yes |
| graphdb | 73.6 | 33.9 | 26,541 | 1,701 | 4 | 1,697 | yes | yes | yes |
| rdf4j | 3,601.1 (timed out) | | 10,715 | | | | | | |
| pyshacl | 200.7 |  | 2,299 | 1,701 | 4 | 1,697 | yes |  | yes |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 10.2 | 9.4 | 1,663 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes |  | yes |
| jena | 42.8 |  | 4,226 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes |  | yes |
| topbraid | 51.0 |  | 5,236 | 31,783 (31,180 distinct) | 28,884 | 2,899 |  |  | yes |
| graphdb | 38.0 (graphdb: container peak memory 6583541760 bytes) | | 6,279 | | | | | | |
| rdf4j | skipped: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | 121.1 (pyparsing.exceptions.ParseException) | | 2,334 | | | | | | |

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 10.4 | 9.6 | 1,653 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes |  | yes |
| jena | 42.6 |  | 3,756 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes |  | yes |
| topbraid | 52.2 |  | 4,446 | 31,783 (31,180 distinct) | 28,884 | 2,899 |  |  | yes |
| graphdb | 38.0 (graphdb: container peak memory 6897348608 bytes) | | 6,578 | | | | | | |
| rdf4j | skipped: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | 1,641.7 (pyparsing.exceptions.ParseException) | | 2,798 | | | | | | |

### injected violations

2,606 violations injected (seed 31, 1% of 312,342 focus nodes drawn: datatype 1,093, missing 727, code-list 418, pattern 3, duplicate 365; `suites/shacl/inject.py`), validated with the era-local profile before and after. Recall is the share of injected violations reported; precision the share of new results on one of the 44,925 nodes the mutations touched (the mutated nodes, the objects of removed triples and up to three hops upstream).

| engine | recall | precision | found | new results | missed (by component) |
|---|---:|---:|---:|---:|---|
| tripletrail | 100.0% | 100.0% | 2,606 of 2,606 | 3,309 | none |
| jena | 100.0% | 100.0% | 2,606 of 2,606 | 3,309 | none |
| topbraid | 100.0% | 100.0% | 2,606 of 2,606 | 3,309 | none |
| graphdb | no era-local result on rinf-0076 | | | | |
| rdf4j | no era-local result on rinf-0076 | | | | |
| pyshacl | no era-local result on rinf-0076 | | | | |

## rinf-0080 (11,830,200 triples with the ontology and code lists)

### core

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 21.4 (21.4) | 18.2 (18.0) | 1,548 | 281,387 | 96 | 281,291 | yes | yes | yes |
| jena | 69.8 (68.0) | 47.4 † (40.0) | 13,291 | 281,387 | 96 | 281,291 | yes | yes | yes |
| topbraid | 242.6 (243.5) | 202.3 † (203.1) | 14,827 | 281,387 | 96 | 281,291 |  | yes | yes |
| graphdb | 3,603.2 (timed out) | | 55 | | | | | | |
| rdf4j | skipped: timed out on rinf-0076 | | | | | | | | |
| pyshacl | 2,632.7 | 2,413.5 † | 15,413 | 281,387 | 96 | 281,291 | yes |  | yes |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 216.3 (217.8) | 212.8 (214.5) | 11,887 | 894,300 | 297,578 | 596,722 | yes |  | yes |
| jena | 754.4 | 731.9 † | 13,061 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes |  | yes |
| topbraid | 1,095.5 | 1,055.2 † | 12,732 | 947,629 (894,300 distinct) | 297,578 | 650,051 |  |  | yes |
| graphdb | skipped: timed out on an earlier profile of this dataset | | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | skipped: failed on rinf-0076 | | | | | | | | |

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 222.5 (223.0) | 219.4 (220.0) | 13,005 | 894,300 | 297,578 | 596,722 | yes |  | yes |
| jena | 784.1 | 761.7 † | 13,206 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes |  | yes |
| topbraid | 1,171.9 | 1,131.6 † | 12,868 | 947,629 (894,300 distinct) | 297,578 | 650,051 |  |  | yes |
| graphdb | skipped: timed out on an earlier profile of this dataset | | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | skipped: failed on rinf-0076 | | | | | | | | |

## rinf-all (43,032,750 triples with the ontology and code lists)

### core

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 110.9 | 95.6 | 4,627 | 928,963 (925,335 distinct) | 134,981 | 793,982 |  |  | yes |
| jena | 348.0 |  | 24,212 | 928,963 (925,335 distinct) | 134,981 | 793,982 |  |  | yes |
| topbraid | 1,003.6 (exit 1) | | 28,523 | | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/bsbm100m-shacl.txt) | | | | | | | | |
| rdf4j | skipped: timed out on rinf-0076 | | | | | | | | |
| pyshacl | 3,604.1 (timed out) | | 41,793 | | | | | | |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 691.7 | 676.5 | 36,187 | 3,630,919 (3,584,139 distinct) | 269,912 | 3,361,007 |  |  |  |
| jena | 2,408.6 |  | 34,763 | 3,809,202 (3,584,071 distinct) | 270,304 | 3,538,898 |  |  |  |
| topbraid | 3,600.3 (timed out) | | 101 | | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/bsbm100m-shacl.txt) | | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | skipped: timed out on an earlier profile of this dataset | | | | | | | | |

- tripletrail against jena: 68 keys only in tripletrail, 0 only in jena. SPARQLConstraintComponent on http://www.opengis.net/ont/geosparql#asWKT (Violation): 59 only here, 0 only in jena; SPARQLConstraintComponent on http://www.w3.org/2000/01/rdf-schema#label (Violation): 8 only here, 0 only in jena; SPARQLConstraintComponent on http://data.europa.eu/949/typeOfTraffic (Violation): 1 only here, 0 only in jena.

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as pySHACL | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|---|
| tripletrail | 681.6 | 669.2 | 36,239 | 3,631,265 (3,584,180 distinct) | 270,258 | 3,361,007 |  |  |  |
| jena | 2,443.4 |  | 37,433 | 3,809,548 (3,584,112 distinct) | 270,650 | 3,538,898 |  |  |  |
| topbraid | skipped: timed out on an earlier profile of this dataset | | | | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/bsbm100m-shacl.txt) | | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | | |
| pyshacl | skipped: timed out on an earlier profile of this dataset | | | | | | | | |

- tripletrail against jena: 68 keys only in tripletrail, 0 only in jena. SPARQLConstraintComponent on http://www.opengis.net/ont/geosparql#asWKT (Violation): 59 only here, 0 only in jena; SPARQLConstraintComponent on http://www.w3.org/2000/01/rdf-schema#label (Violation): 8 only here, 0 only in jena; SPARQLConstraintComponent on http://data.europa.eu/949/typeOfTraffic (Violation): 1 only here, 0 only in jena.
