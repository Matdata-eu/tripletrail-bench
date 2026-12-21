| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.568 | 30 MiB | 192 MiB (heap 130 MiB); 129 MiB (heap 68 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 4.3 | - | 83 MiB | 270 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 14.1 | 2.973 | 195 MiB | 5.014GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 6.2 | 5.275 | 317 MiB | 1598 MiB | 805,538 |
| QLever | 2.9 | 0.532 | 16 MiB | 6.09MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 3.1 / 4.5 (23) | 0.6 / 0.8 (31) | 50 / 73 (194) | 17 / 30 (134) | 24 / 28 (39) |
| sel_polygon | 2.6 / 2.9 (3.1) | 0.6 / 0.7 (0.8) | 33 / 39 (44) | 22 / 45 (115) | 24 / 27 (21) |
| sel_distance | 2.5 / 3.1 (3.3) | 2.2 / 3.5 (28) | 249 / 303 (337) | 18 / 31 (44) | 20 / 23 (25) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 5.2 / 9.3 (9.6) | 1.0 / 1.1 (49) | 442 / 875 (700) | 189 / 324 (1.38 s) | 20 / 31 (45) |
| knn_ops | 11 / 16 (14) | 1.1 / 1.3 (2.1) | ~~61 / 82 (71)~~ wrong [1] | ~~54 / 63 (151)~~ wrong [2] | ~~17 / 19 (18)~~ wrong [3] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 66 / 70 (86) | 176 / 180 (249) | timeout [4] | ~~9.44 s / 11 s (11 s)~~ wrong [5] | 289 / 318 (312) |
| join_op_region | 12 / 12 (13) | 3.3 / 3.4 (5.7) | 363 / 386 (586) | 260 / 270 (543) | 85 / 98 (101) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 94 / 114 (139) | 307 / 309 (360) | N/A [6] | N/A [7] | N/A [8] |
| agg_total_length | 31 / 34 (38) | 65 / 71 (69) | N/A [6] | N/A [7] | 44 / 50 (72) |
| agg_union_buffers | 9.2 / 12 (20) | 4.1 / 6.0 (6.2) | N/A [6] | N/A [7] | N/A [9] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 5.4 / 6.5 (6.5) | 3.0 / 3.8 (54) | N/A [10] | N/A [10] | N/A [10] |
| lr_assets_between_km | 2.9 / 3.2 (3.5) | 0.4 / 0.4 (0.9) | 16 / 24 (104) | 22 / 28 (146) | 15 / 17 (26) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 7.5 / 12 (304) | 39 / 44 (89) | N/A [11] | N/A [11] | N/A [11] |
| route_dijkstra_cost | 5.0 / 8.2 (5.0) | 32 / 36 (32) | N/A [11] | N/A [11] | N/A [11] |
| route_bddijkstra | 6.5 / 12 (5.8) | 39 / 45 (38) | N/A [11] | N/A [11] | N/A [11] |
| route_ch | 3.6 / 5.8 (116) unchecked [12] | N/A [13] | N/A [11] | N/A [11] | N/A [11] |
| route_constrained | 7.0 / 10 (574) | 32 / 37 (35) | N/A [11] | N/A [11] | N/A [11] |
| driving_distance_50km | 6.8 / 9.1 (3.7) | 86 / 116 (31) | N/A [11] | N/A [11] | N/A [11] |
| ksp5 | 19 / 43 (14) | 235 / 642 (127) | N/A [11] | N/A [11] | N/A [11] |
| cost_matrix_100 | 33 / 35 (65) | 438 / 462 (433) | N/A [11] | N/A [11] | N/A [11] |
| components | 19 / 34 (38) | 44 / 44 (46) | N/A [11] | N/A [11] | N/A [11] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 90 / 100 (122) | 45 / 52 (114) | N/A [11] | N/A [11] | N/A [11] |

Notes:

1. GraphDB knn_ops: answer differs from the reference (correctness.csv): match: same set, other order; 9/10 in common
2. Jena GeoSPARQL knn_ops: answer differs from the reference (correctness.csv): match: same set, other order; 9/10 in common
3. QLever knn_ops: answer differs from the reference (correctness.csv): match: same set, other order; 9/10 in common
4. GraphDB join_signal_ne_20m: HTTP 503: Query interrupted: Query evaluation took too long

5. Jena GeoSPARQL join_signal_ne_20m: answer differs from the reference (correctness.csv): traced: measures from the point of the element nearest in degrees of longitude and latitude, not the nearest in metres (at 60 degrees north a degree of longitud
6. geof:metricLength / metricArea / aggUnion (GeoSPARQL 1.1) are unknown to GraphDB 10.8 (HTTP 500 'Unknown function')
7. geof:metricLength / metricArea / aggUnion are not implemented by jena-geosparql 6.2 (they return no value; geof:intersection works)
8. geof:intersection is not supported by QLever (HTTP 400 'not supported')
9. geof:buffer and geof:aggUnion are not supported by QLever
10. no linear-referencing functions
11. no routing
12. tripletrail route_ch: not checked (correctness.csv): 1003 runs without a majority answer
13. pgRouting has no contraction-hierarchy query (pgr_contraction only contracts)
