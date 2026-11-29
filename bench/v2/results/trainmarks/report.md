# Trainmarks-style results

Synthetic e-commerce data and queries from Trainmarks (seed 42), run over HTTP against each engine's SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). Query times in ms: median of the warm runs (cold run in brackets); q6 is the DELETE/INSERT update, run once. Row counts that differ between engines are flagged; an engine whose row count differs from the majority (at least two engines, more than half of those that answered) answered wrongly: its time is struck out and left out of its geometric mean. Geometric mean: of the warm medians of the five read queries q1-q5 (not the update), over the queries the engine answered correctly; fewer than 5 is marked. maplib keeps its data in memory only: its load is reading the file into RAM, behind a small HTTP wrapper (engines/maplib_server.py).

## medium (98,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.567 | 0.435 | 0.634 | 2.109 | 6.599 | 0.044 | |
| q1_count | 1.1 (3.9) | 22.3 (32.9) | 2.3 (4.6) | 62.5 (215) | 21.3 (214) | 1.6 (6.2) | 1 |
| q2_customer_orders | 3.0 (3.9) | 74.8 (78.0) | 11.1 (16.4) | 172 (603) | 61.7 (165) | 4.4 (6.9) | 20 |
| q3_join_3_entities | 2.3 (9.2) | 16.4 (17.0) | 24.3 (27.0) | 24.8 (42.8) | 18.4 (40.9) | 7.0 (7.9) | 50 |
| q4_optional_aggregation | 3.0 (3.5) | 52.5 (54.1) | 15.3 (16.6) | 84.5 (145) | 56.0 (90.0) | 6.8 (6.3) | 50 |
| q5_construct | 5.1 (4.6) | 27.5 (30.0) | 24.4 (26.0) | 39.7 (76.6) | 44.3 (104) | 25.9 (137) | 3878 |
| q6_delete_insert | 5.1 | 4.3 | 12.0 | 72.4 | 156 | 9.6 |  |
| geometric mean q1-q5 | 2.6 | 33.1 | 11.8 | 61.7 | 35.9 | 6.1 | |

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
