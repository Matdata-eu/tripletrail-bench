# Trainmarks-style results

Synthetic e-commerce data and queries from Trainmarks (seed 42), run over HTTP against each engine's SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). Query times in ms: median of the warm runs (cold run in brackets); q6 is the DELETE/INSERT update, run once. Row counts that differ between engines are flagged; an engine whose row count differs from the majority (at least two engines, more than half of those that answered) answered wrongly: its time is struck out and left out of its geometric mean. Geometric mean: of the warm medians of the five read queries q1-q5 (not the update), over the queries the engine answered correctly; fewer than 5 is marked. maplib keeps its data in memory only: its load is reading the file into RAM, behind a small HTTP wrapper (engines/maplib_server.py).

## medium (98,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.615 | 0.806 | 0.987 | 2.189 | 7.413 | 0.085 | |
| q1_count | 2.7 (5.1) | 27.0 (65.3) | 5.5 (10.1) | 90.6 (175) | 26.0 (303) | 3.7 (11.4) | 1 |
| q2_customer_orders | 8.3 (9.0) | 80.2 (82.6) | 26.6 (43.3) | 175 (594) | 68.4 (207) | 12.6 (16.5) | 20 |
| q3_join_3_entities | 6.5 (24.6) | 18.9 (19.1) | 29.9 (37.5) | 26.1 (52.8) | 18.7 (78.2) | 20.9 (20.8) | 50 |
| q4_optional_aggregation | 7.8 (8.2) | 59.3 (60.6) | 20.0 (22.3) | 81.7 (136) | 60.2 (98.4) | 16.9 (16.7) | 50 |
| q5_construct | 13.4 (12.3) | 31.0 (33.1) | 61.8 (33.3) | 38.0 (95.6) | 55.0 (112) | 76.2 (190) | 3878 |
| q6_delete_insert | 12.3 | 5.6 | 17.1 | 82.9 | 170 | 24.1 |  |
| geometric mean q1-q5 | 6.8 | 37.6 | 22.2 | 66.3 | 40.6 | 16.6 | |

## large (1,001,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.574 | 1.149 | 1.302 | 4.084 | 12.787 | 0.298 | |
| q1_count | 1.1 (3.8) | 247 (283) | 2.3 (4.8) | 130 (640) | 141 (380) | 1.6 (6.3) | 1 |
| q2_customer_orders | 12.3 (13.4) | 959 (954) | 29.9 (41.2) | 784 (2,711) | 470 (625) | 8.5 (10.5) | 20 |
| q3_join_3_entities | 7.8 (117) | 217 (216) | 30.2 (33.7) | 289 (211) | 85.8 (136) | 14.0 (14.1) | 50 |
| q4_optional_aggregation | 16.4 (18.4) | 732 (768) | 42.4 (48.4) | 1,481 (1,210) | 505 (604) | 11.7 (13.4) | 50 |
| q5_construct | 45.8 (43.1) | 386 (382) | 139 (160) | 168 (345) | 670 (465) | 51.5 (166) | 43091 |
| q6_delete_insert | 29.2 | 32.4 | 12.4 | 153 | 421 | 12.1 |  |
| geometric mean q1-q5 | 9.5 | 429 | 26.2 | 374 | 286 | 10.2 | |

## xlarge (9,995,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 2.731 | 10.821 | 9.035 | 32.396 | 50.475 | 2.979 | |
| q1_count | 1.1 (3.9) | 2,449 (2,915) | 2.7 (4.5) | 3,059 (2,373) | 1,514 (1,745) | 1.5 (5.1) | 1 |
| q2_customer_orders | 78.4 (73.0) | 12,389 (12,350) | 244 (280) | 14,339 (28,003) | 5,560 (5,331) | 20.1 (26.3) | 20 |
| q3_join_3_entities | 2.5 (1,169) | 2,963 (3,012) | 107 (115) | 1,269 (1,318) | 956 (973) | 38.3 (44.3) | 50 |
| q4_optional_aggregation | 132 (128) | 10,392 (10,919) | 408 (399) | 16,127 (19,509) | 6,137 (7,918) | 34.4 (35.7) | 50 |
| q5_construct | 435 (413) | 5,021 (4,925) | 1,531 (3,298) | 1,856 (2,927) | 3,758 (4,063) | 285 (418) | 439240 |
| q6_delete_insert | 117 | 340 | 34.6 | 608 | 953 | 15.9 |  |
| geometric mean q1-q5 | 26.0 | 5,423 | 135 | 4,409 | 2,842 | 25.8 | |
