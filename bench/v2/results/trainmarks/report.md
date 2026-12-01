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
| load (s) | 0.604 | 1.555 | 1.927 | 4.113 | 13.429 | 0.349 | |
| q1_count | 2.7 (5.3) | 295 (368) | 5.3 (9.8) | 166 (653) | 189 (451) | 3.9 (11.6) | 1 |
| q2_customer_orders | 34.2 (31.2) | 1,023 (1,051) | 85.3 (101) | 745 (2,477) | 487 (668) | 16.6 (24.7) | 20 |
| q3_join_3_entities | 23.9 (133) | 251 (225) | 75.8 (80.2) | 265 (257) | 84.0 (163) | 27.0 (29.0) | 50 |
| q4_optional_aggregation | 44.5 (42.5) | 814 (812) | 77.6 (71.5) | 1,393 (916) | 538 (572) | 26.6 (25.2) | 50 |
| q5_construct | 79.9 (67.2) | 402 (438) | 288 (312) | 180 (473) | 407 (487) | 104 (228) | 43091 |
| q6_delete_insert | 58.5 | 63.9 | 26.4 | 244 | 431 | 21.9 |  |
| geometric mean q1-q5 | 24.0 | 477 | 59.9 | 383 | 279 | 21.8 | |

## xlarge (9,995,000 triples)

| | tripletrail | oxigraph | qlever | jena | graphdb | maplib | rows |
|---|---:|---:|---:|---:|---:|---:|---|
| load (s) | 2.77 | 13.06 | 9.824 | 30.059 | 52.998 | 3.097 | |
| q1_count | 2.3 (2.7) | 2,840 (3,317) | 6.8 (10.0) | 3,071 (2,307) | 3,185 (2,123) | 3.9 (9.2) | 1 |
| q2_customer_orders | 91.1 (139) | 13,574 (13,518) | 380 (442) | 13,549 (25,349) | 5,054 (5,455) | 31.5 (56.9) | 20 |
| q3_join_3_entities | 6.0 (1,044) | 3,215 (3,250) | 262 (259) | 1,311 (1,367) | 934 (1,015) | 45.2 (59.0) | 50 |
| q4_optional_aggregation | 213 (198) | 11,323 (11,553) | 581 (632) | 15,363 (18,655) | 6,133 (6,114) | 36.4 (37.0) | 50 |
| q5_construct | 608 (541) | 5,480 (5,388) | 1,647 (3,195) | 1,948 (3,104) | 3,939 (4,067) | 443 (496) | 439240 |
| q6_delete_insert | 202 | 356 | 64.4 | 589 | 1,113 | 35.5 |  |
| geometric mean q1-q5 | 43.8 | 5,987 | 231 | 4,391 | 3,251 | 38.9 | |
