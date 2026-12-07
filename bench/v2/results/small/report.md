| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.532 | 30 MiB | 178 MiB (heap 120 MiB); 168 MiB (heap 110 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 3.7 | - | 83 MiB | 296 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 11.7 | 1.949 | 143 MiB | 3.046GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 4.8 | 4.162 | 317 MiB | 1605 MiB | 805,538 |
| QLever | 1.5 | 0.27 | 16 MiB | 6.066MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 1.5 / 2.5 (11) | 0.2 / 0.2 (13) | 39 / 58 (399) | 10 / 15 (158) | 12 / 13 (17) |
| sel_polygon | 1.1 / 2.6 (1.3) | 0.2 / 0.2 (0.2) | 26 / 37 (32) | 17 / 30 (80) | 10 / 11 (9.8) |
| sel_distance | 1.3 / 1.9 (1.9) | 1.4 / 1.4 (9.6) | 157 / 271 (304) | 8.0 / 13 (20) | 9.9 / 12 (9.7) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 3.0 / 4.6 (8.3) | 0.4 / 0.5 (21) | 343 / 632 (774) | 185 / 329 (1.09 s) | 11 / 12 (18) |
| knn_ops | 4.8 / 6.2 (5.4) | 0.3 / 0.5 (0.8) | 101 / 132 (95) | ~~37 / 45 (114)~~ wrong [1] | ~~6.4 / 6.9 (7.0)~~ wrong [2] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 28 / 31 (34) | 134 / 135 (154) | timeout [3] | ~~7.49 s / 11 s (9.66 s)~~ wrong [4] | 167 / 181 (174) |
| join_op_region | 5.9 / 6.4 (6.5) | 2.7 / 2.8 (5.2) | 679 / 686 (1.11 s) | 237 / 239 (449) | 39 / 41 (43) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 65 / 73 (64) | 254 / 257 (286) | N/A [5] | N/A [6] | N/A [7] |
| agg_total_length | 13 / 18 (17) | 51 / 51 (55) | N/A [5] | N/A [6] | 28 / 28 (32) |
| agg_union_buffers | 3.7 / 5.7 (8.1) | 3.5 / 5.4 (5.8) | N/A [5] | N/A [6] | N/A [8] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 2.4 / 3.1 (3.9) | 2.7 / 3.4 (25) | N/A [9] | N/A [9] | N/A [9] |
| lr_assets_between_km | 1.2 / 1.4 (29) | 0.1 / 0.2 (1.0) | 10 / 15 (158) | 15 / 23 (119) | 5.4 / 6.7 (10) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 3.4 / 5.8 (274) | 41 / 48 (65) | N/A [10] | N/A [10] | N/A [10] |
| route_dijkstra_cost | 2.4 / 4.1 (2.6) | 36 / 44 (33) | N/A [10] | N/A [10] | N/A [10] |
| route_bddijkstra | 2.9 / 5.7 (2.8) | 42 / 49 (38) | N/A [10] | N/A [10] | N/A [10] |
| route_ch | 2.0 / 2.9 (80) unchecked [11] | N/A [12] | N/A [10] | N/A [10] | N/A [10] |
| route_constrained | 2.9 / 4.5 (491) | 34 / 39 (39) | N/A [10] | N/A [10] | N/A [10] |
| driving_distance_50km | 3.0 / 4.2 (1.8) | 91 / 123 (39) | N/A [10] | N/A [10] | N/A [10] |
| ksp5 | 7.1 / 17 (5.7) | 223 / 729 (134) | N/A [10] | N/A [10] | N/A [10] |
| cost_matrix_100 | 31 / 37 (35) | 620 / 739 (433) | N/A [10] | N/A [10] | N/A [10] |
| components | 16 / 21 (34) | 47 / 47 (46) | N/A [10] | N/A [10] | N/A [10] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 53 / 65 (69) | 38 / 45 (83) | N/A [10] | N/A [10] | N/A [10] |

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
