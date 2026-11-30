| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.566 | 29 MiB | 284 MiB (heap 227 MiB); 87 MiB (heap 32 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 4.5 | - | 83 MiB | 252 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 12.9 | 2.468 | 143 MiB | 3.419GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 5.7 | 5.264 | 317 MiB | 1582 MiB | 805,538 |
| QLever | 2.5 | 0.552 | 16 MiB | 5.887MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 3.3 / 4.4 (19) | 0.7 / 0.8 (21) | 59 / 70 (506) | 18 / 29 (135) | 27 / 30 (36) |
| sel_polygon | 2.4 / 3.0 (3.2) | 0.7 / 0.7 (0.8) | 41 / 63 (64) | 27 / 44 (108) | 27 / 29 (27) |
| sel_distance | 2.6 / 3.3 (3.9) | 1.8 / 4.1 (24) | 175 / 194 (399) | 24 / 38 (48) | 24 / 27 (25) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 6.9 / 11 (21) | 0.6 / 0.7 (34) | 294 / 417 (979) | 193 / 335 (1.48 s) | 25 / 33 (47) |
| knn_ops | 12 / 17 (14) | 0.9 / 1.4 (2.0) | 76 / 150 (81) | ~~44 / 65 (167)~~ wrong [1] | ~~18 / 18 (19)~~ wrong [2] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 69 / 75 (89) | 153 / 168 (216) | timeout [3] | ~~9.43 s / 11 s (11 s)~~ wrong [4] | 322 / 324 (312) |
| join_op_region | 15 / 16 (16) | 3.8 / 3.9 (6.1) | 472 / 487 (948) | 222 / 236 (573) | 95 / 100 (106) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 101 / 127 (145) | 424 / 426 (479) | N/A [5] | N/A [6] | N/A [7] |
| agg_total_length | 41 / 45 (28) | 49 / 63 (65) | N/A [5] | N/A [6] | 43 / 69 (77) |
| agg_union_buffers | 8.8 / 13 (22) | 5.5 / 9.4 (12) | N/A [5] | N/A [6] | N/A [8] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 4.5 / 6.7 (7.6) | 2.8 / 3.5 (37) | N/A [9] | N/A [9] | N/A [9] |
| lr_assets_between_km | 3.2 / 3.5 (49) | 0.3 / 0.4 (1.0) | 14 / 27 (259) | 23 / 36 (163) | 16 / 17 (24) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 7.4 / 12 (321) | 36 / 40 (74) | N/A [10] | N/A [10] | N/A [10] |
| route_dijkstra_cost | 4.5 / 7.2 (4.6) | 35 / 38 (36) | N/A [10] | N/A [10] | N/A [10] |
| route_bddijkstra | 6.2 / 12 (5.3) | 35 / 40 (33) | N/A [10] | N/A [10] | N/A [10] |
| route_ch | 3.4 / 5.5 (113) unchecked [11] | N/A [12] | N/A [10] | N/A [10] | N/A [10] |
| route_constrained | 7.0 / 10 (558) | 31 / 34 (31) | N/A [10] | N/A [10] | N/A [10] |
| driving_distance_50km | 6.8 / 9.6 (3.6) | 115 / 159 (32) | N/A [10] | N/A [10] | N/A [10] |
| ksp5 | 17 / 42 (14) | 242 / 658 (136) | N/A [10] | N/A [10] | N/A [10] |
| cost_matrix_100 | 31 / 35 (70) | 498 / 509 (494) | N/A [10] | N/A [10] | N/A [10] |
| components | 18 / 28 (37) | 48 / 51 (51) | N/A [10] | N/A [10] | N/A [10] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 84 / 97 (131) | 39 / 51 (98) | N/A [10] | N/A [10] | N/A [10] |

Notes:

1. Jena GeoSPARQL knn_ops: answer differs from the reference (correctness.csv): match: same set, other order; 9/10 in common
2. QLever knn_ops: answer differs from the reference (correctness.csv): match: same set, other order; 9/10 in common
3. GraphDB join_signal_ne_20m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL join_signal_ne_20m: answer differs from the reference (correctness.csv): traced: measures from the point of the element nearest in degrees of longitude and latitude, not the nearest in metres (at 60 degrees north a degree of longitud
5. geof:metricLength / metricArea / aggUnion (GeoSPARQL 1.1) are unknown to GraphDB 10.8 (HTTP 500 'Unknown function')
6. geof:metricLength / metricArea / aggUnion are not implemented by jena-geosparql 6.2 (they return no value; geof:intersection works)
7. geof:intersection is not supported by QLever (HTTP 400 'not supported')
8. geof:buffer and geof:aggUnion are not supported by QLever
9. no linear-referencing functions
10. no routing
11. tripletrail route_ch: not checked (correctness.csv): 1003 runs without a majority answer
12. pgRouting has no contraction-hierarchy query (pgr_contraction only contracts)
