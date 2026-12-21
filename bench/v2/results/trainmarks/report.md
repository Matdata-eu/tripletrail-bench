# Trainmarks-style results

Synthetic e-commerce data and queries from Trainmarks (seed 42), run over HTTP against each engine's SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). Query times in ms: median of the warm runs (cold run in brackets); q6 is the DELETE/INSERT update, run once. Row counts that differ between engines are flagged; an engine whose row count differs from the majority (at least two engines, more than half of those that answered) answered wrongly: its time is struck out and left out of its geometric mean. Geometric mean: of the warm medians of the five read queries q1-q5 (not the update), over the queries the engine answered correctly; fewer than 5 is marked. maplib keeps its data in memory only: its load is reading the file into RAM, behind a small HTTP wrapper (engines/maplib_server.py).

## medium (98,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.608 | 0.837 | 0.94 | 2.285 | 7.185 | 0.079 | |
| q1_count | 2.5 (4.7) | 25.6 (62.6) | 5.2 (9.9) | 60.9 (168) | 35.1 (159) | 2.8 (9.1) | 1 |
| q2_customer_orders | 8.4 (9.5) | 82.0 (83.0) | 28.7 (40.3) | 180 (666) | 57.4 (244) | 10.1 (11.9) | 20 |
| q3_join_3_entities | 4.5 (5.1) | 18.4 (44.0) | 62.5 (66.1) | 25.0 (43.7) | 18.8 (79.6) | 7.6 (8.3) | 50 |
| q4_optional_aggregation | 7.9 (8.0) | 58.6 (59.5) | 40.2 (41.2) | 99.4 (148) | 97.9 (80.1) | 14.7 (14.2) | 50 |
| q5_construct | 14.0 (13.1) | 31.2 (33.2) | 59.6 (62.9) | 31.7 (102) | 68.6 (152) | 28.0 (157) | 3878 |
| q6_delete_insert | 12.5 | 5.9 | 27.7 | 76.6 | 229 | 10.9 |  |
| geometric mean q1-q5 | 6.4 | 37.1 | 29.5 | 61.3 | 48.0 | 9.7 | |

## large (1,001,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.596 | 1.556 | 1.743 | 4.46 | 13.34 | 0.316 | |
| q1_count | 2.3 (4.8) | 277 (340) | 5.4 (10.3) | 153 (771) | 377 (288) | 1.7 (8.1) | 1 |
| q2_customer_orders | 31.1 (28.6) | 1,051 (1,047) | 69.1 (92.5) | 935 (2,652) | 861 (979) | 14.9 (24.9) | 20 |
| q3_join_3_entities | 24.2 (25.4) | 221 (257) | 73.9 (77.7) | 271 (361) | 112 (169) | 24.3 (28.4) | 50 |
| q4_optional_aggregation | 46.7 (44.0) | 832 (833) | 48.5 (65.7) | 840 (1,029) | 578 (598) | 21.0 (24.8) | 50 |
| q5_construct | 86.2 (88.6) | 408 (443) | 172 (161) | 286 (276) | 362 (453) | 65.3 (211) | 43091 |
| q6_delete_insert | 66.7 | 33.0 | 14.4 | 250 | 404 | 14.9 |  |
| geometric mean q1-q5 | 23.3 | 466 | 47.0 | 393 | 376 | 15.4 | |

## xlarge (9,995,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 2.787 | 11.562 | 8.915 | 31.539 | 51.334 | 2.87 | |
| q1_count | 2.4 (5.9) | 2,805 (3,237) | 6.6 (9.5) | 1,796 (2,639) | 1,439 (3,456) | 2.8 (9.1) | 1 |
| q2_customer_orders | 86.4 (140) | 14,234 (14,242) | 352 (411) | 14,640 (26,339) | 5,344 (5,563) | 35.1 (64.2) | 20 |
| q3_join_3_entities | 2.8 (3.5) | 3,540 (3,486) | 251 (233) | 1,276 (1,317) | 936 (951) | 43.0 (54.9) | 50 |
| q4_optional_aggregation | 198 (177) | 12,120 (12,594) | 463 (505) | 21,596 (18,025) | 6,256 (7,406) | 34.1 (65.8) | 50 |
| q5_construct | 633 (593) | 5,788 (5,590) | 1,631 (3,042) | 1,833 (3,029) | 3,564 (3,702) | 453 (640) | 439240 |
| q6_delete_insert | 133 | 390 | 64.2 | 578 | 906 | 112 |  |
| geometric mean q1-q5 | 37.1 | 6,299 | 213 | 4,214 | 2,761 | 36.6 | |
