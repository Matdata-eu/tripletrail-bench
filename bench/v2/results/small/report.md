| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.559 | 29 MiB | 290 MiB (heap 233 MiB); 85 MiB (heap 31 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 4.4 | - | 83 MiB | 298 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 11.8 | 2.217 | 143 MiB | 3.065GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 5.7 | 5.264 | 317 MiB | 1579 MiB | 805,538 |
| QLever | 2.5 | 0.493 | 16 MiB | 6.02MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 3.0 / 3.7 (20) | 0.4 / 0.4 (29) | 60 / 84 (443) | 14 / 32 (188) | 24 / 28 (39) |
| sel_polygon | 2.5 / 3.0 (3.1) | 0.6 / 0.7 (0.7) | 46 / 61 (62) | 20 / 36 (114) | 24 / 26 (25) |
| sel_distance | 2.6 / 3.3 (3.2) | 1.6 / 3.0 (24) | 168 / 272 (362) | 17 / 27 (50) | 20 / 24 (27) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 6.9 / 12 (22) | 0.9 / 1.1 (42) | 305 / 602 (822) | 181 / 323 (1.31 s) | 26 / 32 (46) |
| knn_ops | 12 / 16 (13) | 1.1 / 1.3 (1.8) | 110 / 138 (118) | ~~32 / 49 (157)~~ wrong [1] | ~~9.9 / 16 (18)~~ wrong [2] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 57 / 69 (83) | 153 / 165 (215) | timeout [3] | ~~9.24 s / 12 s (12 s)~~ wrong [4] | 278 / 305 (289) |
| join_op_region | 13 / 14 (14) | 3.2 / 3.2 (5.5) | 551 / 566 (961) | 264 / 278 (592) | 88 / 95 (103) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 111 / 126 (134) | 298 / 300 (342) | N/A [5] | N/A [6] | N/A [7] |
| agg_total_length | 32 / 39 (30) | 60 / 65 (67) | N/A [5] | N/A [6] | 43 / 43 (78) |
| agg_union_buffers | 8.4 / 12 (23) | 4.1 / 6.1 (5.9) | N/A [5] | N/A [6] | N/A [8] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 5.4 / 6.4 (10) | 2.9 / 3.7 (42) | N/A [9] | N/A [9] | N/A [9] |
| lr_assets_between_km | 3.0 / 3.3 (48) | 0.5 / 0.6 (1.9) | 14 / 28 (143) | 15 / 28 (154) | 15 / 16 (26) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 7.0 / 11 (295) | 37 / 40 (80) | N/A [10] | N/A [10] | N/A [10] |
| route_dijkstra_cost | 5.4 / 8.1 (5.2) | 31 / 34 (31) | N/A [10] | N/A [10] | N/A [10] |
| route_bddijkstra | 5.7 / 11 (5.1) | 38 / 43 (39) | N/A [10] | N/A [10] | N/A [10] |
| route_ch | 3.3 / 5.4 (107) unchecked [11] | N/A [12] | N/A [10] | N/A [10] | N/A [10] |
| route_constrained | 5.2 / 8.9 (546) | 32 / 38 (34) | N/A [10] | N/A [10] | N/A [10] |
| driving_distance_50km | 6.4 / 8.5 (3.4) | 91 / 120 (34) | N/A [10] | N/A [10] | N/A [10] |
| ksp5 | 14 / 39 (13) | 250 / 663 (164) | N/A [10] | N/A [10] | N/A [10] |
| cost_matrix_100 | 33 / 35 (65) | 428 / 457 (421) | N/A [10] | N/A [10] | N/A [10] |
| components | 21 / 44 (38) | 45 / 46 (45) | N/A [10] | N/A [10] | N/A [10] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 80 / 93 (112) | 42 / 48 (116) | N/A [10] | N/A [10] | N/A [10] |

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
