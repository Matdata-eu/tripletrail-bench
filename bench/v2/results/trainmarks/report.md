# Trainmarks-style results

Synthetic e-commerce data and queries from Trainmarks (seed 42), run over HTTP against each engine's SPARQL endpoint. Load = bulk load of the N-Triples file into the engine's store (s). Query times in ms: median of the warm runs (cold run in brackets); q6 is the DELETE/INSERT update, run once. Row counts that differ between engines are flagged; an engine whose row count differs from the majority (at least two engines, more than half of those that answered) answered wrongly: its time is struck out and left out of its geometric mean. Geometric mean: of the warm medians of the five read queries q1-q5 (not the update), over the queries the engine answered correctly; fewer than 5 is marked. maplib keeps its data in memory only: its load is reading the file into RAM, behind a small HTTP wrapper (engines/maplib_server.py).

## medium (98,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 0.611 | 0.818 | 0.961 | 2.188 | 6.842 | 0.069 | |
| q1_count | 2.2 (2.7) | 26.3 (60.9) | 5.0 (9.7) | 78.8 (172) | 21.9 (213) | 2.7 (8.4) | 1 |
| q2_customer_orders | 7.5 (8.7) | 81.9 (83.6) | 29.0 (42.4) | 171 (585) | 59.1 (175) | 8.7 (11.6) | 20 |
| q3_join_3_entities | 6.3 (23.6) | 18.4 (19.0) | 64.9 (68.8) | 22.0 (43.4) | 27.4 (43.4) | 7.7 (8.5) | 50 |
| q4_optional_aggregation | 7.3 (8.0) | 58.9 (88.8) | 40.5 (42.0) | 82.9 (168) | 57.9 (90.7) | 12.0 (13.7) | 50 |
| q5_construct | 12.4 (11.9) | 31.0 (33.1) | 60.6 (63.3) | 33.7 (114) | 39.3 (96.2) | 25.6 (143) | 3878 |
| q6_delete_insert | 9.0 | 5.4 | 27.6 | 84.3 | 181 | 9.9 |  |
| geometric mean q1-q5 | 6.2 | 37.3 | 29.7 | 60.8 | 38.1 | 8.9 | |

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
