# Trainmarks-style results

Synthetic e-commerce data and queries from Trainmarks (seed 42), run over HTTP against each engine's SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). Query times in ms: median of the warm runs (cold run in brackets); q6 is the DELETE/INSERT update, run once. Row counts that differ between engines are flagged; an engine whose row count differs from the majority (at least two engines, more than half of those that answered) answered wrongly: its time is struck out and left out of its geometric mean. Geometric mean: of the warm medians of the five read queries q1-q5 (not the update), over the queries the engine answered correctly; fewer than 5 is marked. maplib keeps its data in memory only: its load is reading the file into RAM, behind a small HTTP wrapper (engines/maplib_server.py).

## medium (98,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.56 | 0.406 | 0.6 | 1.932 | 5.892 | 0.034 | |
| q1_count | 1.0 (2.6) | 19.7 (28.8) | 2.0 (4.5) | 48.6 (175) | 19.2 (171) | 1.0 (4.8) | 1 |
| q2_customer_orders | 2.9 (3.9) | 70.1 (71.2) | 10.4 (14.4) | 154 (492) | 46.8 (144) | 4.3 (5.2) | 20 |
| q3_join_3_entities | 2.3 (9.3) | 15.0 (15.5) | 23.8 (25.8) | 27.0 (35.3) | 16.1 (38.2) | 2.7 (4.0) | 50 |
| q4_optional_aggregation | 3.1 (3.1) | 50.6 (50.8) | 14.5 (17.3) | 72.6 (125) | 47.4 (66.4) | 5.4 (5.6) | 50 |
| q5_construct | 4.9 (4.5) | 26.8 (28.5) | 23.1 (24.9) | 21.3 (72.0) | 35.7 (80.7) | 10.5 (111) | 3878 |
| q6_delete_insert | 5.1 | 4.1 | 10.9 | 59.3 | 181 | 4.6 |  |
| geometric mean q1-q5 | 2.5 | 30.9 | 11.0 | 50.0 | 30.0 | 3.7 | |

## large (1,001,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.596 | 1.526 | 1.881 | 4.013 | 12.177 | 0.278 | |
| q1_count | 2.3 (5.1) | 288 (344) | 5.3 (9.7) | 151 (754) | 161 (336) | 2.6 (8.1) | 1 |
| q2_customer_orders | 24.6 (29.1) | 1,050 (1,038) | 76.3 (101) | 765 (2,554) | 432 (560) | 15.7 (25.0) | 20 |
| q3_join_3_entities | 21.4 (117) | 222 (228) | 52.4 (76.1) | 263 (294) | 118 (153) | 20.9 (24.5) | 50 |
| q4_optional_aggregation | 34.3 (36.4) | 825 (813) | 52.4 (66.4) | 1,399 (995) | 477 (735) | 21.3 (23.5) | 50 |
| q5_construct | 82.0 (76.7) | 400 (418) | 166 (161) | 278 (403) | 651 (651) | 68.0 (231) | 43091 |
| q6_delete_insert | 62.0 | 32.8 | 28.4 | 245 | 434 | 15.9 |  |
| geometric mean q1-q5 | 20.3 | 467 | 45.1 | 412 | 303 | 16.5 | |

## xlarge (9,995,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 2.735 | 10.209 | 9.132 | 30.485 | 47.599 | 2.594 | |
| q1_count | 2.5 (3.2) | 2,855 (3,310) | 6.6 (9.4) | 2,325 (2,630) | 3,522 (1,668) | 2.8 (9.1) | 1 |
| q2_customer_orders | 65.1 (120) | 13,644 (13,661) | 400 (454) | 13,880 (25,766) | 4,861 (5,507) | 38.5 (59.7) | 20 |
| q3_join_3_entities | 5.9 (991) | 3,246 (3,277) | 263 (204) | 1,257 (1,287) | 897 (943) | 44.6 (57.0) | 50 |
| q4_optional_aggregation | 188 (197) | 11,600 (11,741) | 559 (571) | 21,154 (17,102) | 5,890 (5,982) | 36.7 (63.5) | 50 |
| q5_construct | 545 (497) | 5,374 (5,386) | 1,595 (3,021) | 1,800 (2,949) | 3,779 (3,821) | 421 (620) | 439240 |
| q6_delete_insert | 199 | 244 | 48.8 | 590 | 1,023 | 118 |  |
| geometric mean q1-q5 | 39.8 | 6,016 | 228 | 4,342 | 3,212 | 37.4 | |
