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
| load (s) | 3.765 | 13.136 | 10.233 | 26.275 | 49.332 | 3.098 | |
| q1_count | 2.6 (5.0) | 2,852 (3,302) | 6.8 (10.1) | 1,445 (3,690) | 1,724 (2,166) | 3.4 (8.4) | 1 |
| q2_customer_orders | 120 (153) | 13,681 (13,695) | 408 (442) | 13,416 (25,605) | 5,226 (5,504) | 37.7 (58.2) | 20 |
| q3_join_3_entities | 87.3 (63.0) | 3,245 (3,294) | 259 (273) | 1,309 (1,329) | 968 (1,033) | 48.0 (65.1) | 50 |
| q4_optional_aggregation | 175 (173) | 11,571 (11,875) | 566 (619) | 15,618 (18,453) | 6,361 (6,311) | 36.7 (37.9) | 50 |
| q5_construct | 1,067 (1,038) | 5,563 (5,554) | 1,731 (2,901) | 1,874 (2,964) | 4,074 (4,205) | 441 (500) | 439240 |
| q6_delete_insert | 176 | 366 | 62.4 | 618 | 1,060 | 37.4 |  |
| geometric mean q1-q5 | 87.6 | 6,057 | 234 | 3,751 | 2,957 | 39.7 | |
