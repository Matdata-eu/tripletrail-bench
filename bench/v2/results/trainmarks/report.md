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
| load (s) | 0.559 | 0.972 | 1.154 | 3.474 | 12.913 | 0.273 | |
| q1_count | 1.0 (2.5) | 224 (250) | 2.0 (4.3) | 124 (568) | 167 (303) | 1.1 (4.9) | 1 |
| q2_customer_orders | 12.6 (14.5) | 907 (876) | 25.1 (34.8) | 903 (2,274) | 384 (488) | 7.6 (10.9) | 20 |
| q3_join_3_entities | 8.3 (113) | 193 (196) | 25.8 (28.1) | 264 (281) | 68.0 (97.3) | 11.1 (12.2) | 50 |
| q4_optional_aggregation | 16.6 (15.9) | 692 (700) | 34.9 (38.8) | 1,342 (966) | 625 (434) | 11.1 (12.5) | 50 |
| q5_construct | 45.0 (42.6) | 349 (364) | 120 (133) | 256 (364) | 600 (668) | 41.6 (150) | 43091 |
| q6_delete_insert | 28.8 | 30.7 | 10.9 | 171 | 375 | 9.2 |  |
| geometric mean q1-q5 | 9.6 | 394 | 22.2 | 399 | 277 | 8.4 | |

## xlarge (9,995,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 2.211 | 9.907 | 7.673 | 27.738 | 61.903 | 2.642 | |
| q1_count | 1.0 (3.4) | 2,238 (2,722) | 2.6 (4.2) | 2,006 (2,279) | 3,078 (1,469) | 1.0 (4.5) | 1 |
| q2_customer_orders | 77.9 (76.3) | 11,826 (11,590) | 192 (222) | 12,537 (21,421) | 4,306 (4,274) | 19.5 (26.5) | 20 |
| q3_join_3_entities | 2.7 (974) | 2,838 (2,874) | 97.9 (98.6) | 1,183 (1,209) | 855 (883) | 23.7 (30.8) | 50 |
| q4_optional_aggregation | 125 (132) | 9,673 (10,012) | 342 (336) | 17,789 (14,664) | 5,019 (5,075) | 33.4 (33.4) | 50 |
| q5_construct | 446 (448) | 4,719 (4,705) | 1,351 (2,700) | 1,673 (2,558) | 3,502 (3,631) | 271 (443) | 439240 |
| q6_delete_insert | 110 | 325 | 29.1 | 482 | 872 | 52.8 |  |
| geometric mean q1-q5 | 25.8 | 5,094 | 118 | 3,885 | 2,883 | 21.1 | |
