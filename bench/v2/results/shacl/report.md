# SHACL validation suite

The ERA RINF shapes on RINF data, in three profiles (`suites/shacl/run_shacl.py`): `core` is SHACL Core only, `era-local` leaves out the shapes ERA marks as global, `era` is the shapes as published. Time is the whole command (median of 3 runs when under 300 s), validation is the engine's own validation time where it logs one. Same results compares the sorted result keys (focus node, path, constraint component, severity) with TopBraid's and with the majority's; results shows the distinct keys too when an engine gives several results with one key.

## rinf-0076 (1,700,545 triples with the ontology and code lists)

### core

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 3.2 | 2.4 | 979 | 1,701 | 4 | 1,697 | yes | yes |
| jena | 21.6 |  | 4,631 | 1,701 | 4 | 1,697 | yes | yes |
| topbraid | 30.0 |  | 5,283 | 1,701 | 4 | 1,697 | yes | yes |
| graphdb | 73.6 | 33.9 | 26,541 | 1,701 | 4 | 1,697 | yes | yes |
| rdf4j | 3,601.1 (timed out) | | 10,715 | | | | | |
| pyshacl | 200.7 |  | 2,299 | 1,701 | 4 | 1,697 | yes | yes |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 10.2 | 9.4 | 1,663 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| jena | 42.8 |  | 4,226 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| topbraid | 51.0 |  | 5,236 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| graphdb | 38.0 (graphdb: container peak memory 6583541760 bytes) | | 6,279 | | | | | |
| rdf4j | skipped: timed out on an earlier profile of this dataset | | | | | | | |
| pyshacl | 121.1 (pyparsing.exceptions.ParseException) | | 2,334 | | | | | |

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 10.4 | 9.6 | 1,653 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| jena | 42.6 |  | 3,756 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| topbraid | 52.2 |  | 4,446 | 31,783 (31,180 distinct) | 28,884 | 2,899 | yes | yes |
| graphdb | 38.0 (graphdb: container peak memory 6897348608 bytes) | | 6,578 | | | | | |
| rdf4j | skipped: timed out on an earlier profile of this dataset | | | | | | | |
| pyshacl | 1,641.7 (pyparsing.exceptions.ParseException) | | 2,798 | | | | | |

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

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 30.6 | 27.4 | 1,388 | 281,387 | 96 | 281,291 | yes | yes |
| jena | 73.8 |  | 11,541 | 281,387 | 96 | 281,291 | yes | yes |
| topbraid | 277.8 |  | 13,807 | 281,387 | 96 | 281,291 | yes | yes |
| graphdb | 3,603.5 (timed out) | | 54 | | | | | |
| rdf4j | skipped: timed out on rinf-0076 | | | | | | | |
| pyshacl | 2,813.3 |  | 15,223 | 281,387 | 96 | 281,291 | yes | yes |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 205.3 | 202.4 | 10,935 | 894,300 | 297,578 | 596,722 | yes | yes |
| jena | 776.1 |  | 11,871 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes | yes |
| topbraid | 1,269.5 |  | 15,290 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes | yes |
| graphdb | skipped: timed out on an earlier profile of this dataset | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | |
| pyshacl | skipped: failed on rinf-0076 | | | | | | | |

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 258.4 | 255.1 | 11,633 | 894,300 | 297,578 | 596,722 | yes | yes |
| jena | 820.7 |  | 12,470 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes | yes |
| topbraid | 1,385.2 |  | 12,421 | 947,629 (894,300 distinct) | 297,578 | 650,051 | yes | yes |
| graphdb | skipped: timed out on an earlier profile of this dataset | | | | | | | |
| rdf4j | skipped: skipped on rinf-0076: timed out on an earlier profile of this dataset | | | | | | | |
| pyshacl | skipped: failed on rinf-0076 | | | | | | | |

## rinf-all (43,003,520 triples with the ontology and code lists)

### core

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 125.0 | 102.9 | 4,786 | 923,615 (919,987 distinct) | 131,086 | 792,529 |  | yes |
| jena | 357.4 |  | 24,662 | 923,615 (919,987 distinct) | 131,086 | 792,529 |  | yes |
| topbraid | 977.5 (exit 1) | | 28,745 | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/shacl-ml.txt) | | | | | | | |
| rdf4j | 2,459.8 | 2,454.3 | 50,310 | 15,058 (14,655 distinct) | 11,179 | 3,879 |  | no |
| pyshacl | 3,603.8 (timed out) | | 41,767 | | | | | |

### era-local

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 601.4 | 578.6 | 36,112 | 3,626,416 (3,579,628 distinct) | 265,853 | 3,360,563 |  |  |
| jena | 2,661.2 |  | 32,444 | 3,804,723 (3,579,560 distinct) | 266,245 | 3,538,478 |  |  |
| topbraid | 3,600.2 (timed out) | | 101 | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/shacl-ml.txt) | | | | | | | |
| rdf4j | skipped: failed on rinf-0076 | | | | | | | |
| pyshacl | skipped: timed out on an earlier profile of this dataset | | | | | | | |

- tripletrail against jena: 68 keys only in tripletrail, 0 only in jena. SPARQLConstraintComponent on http://www.opengis.net/ont/geosparql#asWKT (Violation): 59 only here, 0 only in jena; SPARQLConstraintComponent on http://www.w3.org/2000/01/rdf-schema#label (Violation): 8 only here, 0 only in jena; SPARQLConstraintComponent on http://data.europa.eu/949/typeOfTraffic (Violation): 1 only here, 0 only in jena.

### era

| engine | time (s) | validation (s) | peak memory (MB) | results | violations | warnings | same as TopBraid | same as majority |
|---|---:|---:|---:|---:|---:|---:|---|---|
| tripletrail | 662.0 | 639.4 | 36,122 | 3,626,762 (3,579,669 distinct) | 266,199 | 3,360,563 |  |  |
| jena | 2,777.6 |  | 35,978 | 3,805,069 (3,579,601 distinct) | 266,591 | 3,538,478 |  |  |
| topbraid | skipped: timed out on an earlier profile of this dataset | | | | | | | |
| graphdb | skipped: left out of this dataset by the benchmark profile (bench/v2/profiles/shacl-ml.txt) | | | | | | | |
| rdf4j | skipped: failed on rinf-0076 | | | | | | | |
| pyshacl | skipped: timed out on an earlier profile of this dataset | | | | | | | |

- tripletrail against jena: 68 keys only in tripletrail, 0 only in jena. SPARQLConstraintComponent on http://www.opengis.net/ont/geosparql#asWKT (Violation): 59 only here, 0 only in jena; SPARQLConstraintComponent on http://www.w3.org/2000/01/rdf-schema#label (Violation): 8 only here, 0 only in jena; SPARQLConstraintComponent on http://data.europa.eu/949/typeOfTraffic (Violation): 1 only here, 0 only in jena.
