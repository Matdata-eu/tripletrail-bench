| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.57 | 29 MiB | 290 MiB (heap 233 MiB); 86 MiB (heap 32 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 4.5 | - | 83 MiB | 252 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 12.9 | 2.492 | 143 MiB | 3.43GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 5.8 | 5.281 | 317 MiB | 1575 MiB | 805,538 |
| QLever | 2.6 | 0.543 | 16 MiB | 5.914MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 3.4 / 4.3 (22) | 0.7 / 0.8 (20) | 50 / 73 (544) | 19 / 37 (192) | 28 / 29 (40) |
| sel_polygon | 2.5 / 3.0 (3.3) | 0.6 / 0.7 (0.9) | 39 / 60 (62) | 37 / 47 (88) | 19 / 27 (26) |
| sel_distance | 3.0 / 3.9 (3.5) | 1.8 / 4.5 (25) | 184 / 210 (399) | 13 / 26 (50) | 23 / 26 (25) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 6.8 / 11 (20) | 0.8 / 1.1 (34) | 338 / 684 (882) | 189 / 328 (1.29 s) | 17 / 20 (47) |
| knn_ops | 12 / 17 (15) | 1.1 / 1.3 (1.5) | 130 / 169 (130) | ~~38 / 58 (157)~~ wrong [1] | ~~11 / 18 (19)~~ wrong [2] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 67 / 79 (80) | 160 / 173 (214) | timeout [3] | ~~9.55 s / 12 s (11 s)~~ wrong [4] | 312 / 324 (340) |
| join_op_region | 15 / 17 (18) | 3.9 / 3.9 (5.9) | 467 / 501 (989) | 246 / 286 (575) | 96 / 101 (99) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 95 / 129 (127) | 418 / 420 (472) | N/A [5] | N/A [6] | N/A [7] |
| agg_total_length | 44 / 47 (36) | 60 / 63 (66) | N/A [5] | N/A [6] | 46 / 70 (74) |
| agg_union_buffers | 9.0 / 14 (20) | 5.6 / 9.4 (12) | N/A [5] | N/A [6] | N/A [8] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 4.6 / 5.7 (8.8) | 2.8 / 3.5 (30) | N/A [9] | N/A [9] | N/A [9] |
| lr_assets_between_km | 3.0 / 3.6 (53) | 0.4 / 0.5 (1.0) | 8.0 / 18 (242) | 15 / 27 (185) | 16 / 17 (27) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 7.4 / 12 (296) | 36 / 41 (81) | N/A [10] | N/A [10] | N/A [10] |
| route_dijkstra_cost | 5.7 / 8.5 (5.2) | 34 / 39 (33) | N/A [10] | N/A [10] | N/A [10] |
| route_bddijkstra | 6.2 / 12 (5.3) | 35 / 40 (34) | N/A [10] | N/A [10] | N/A [10] |
| route_ch | 3.4 / 5.6 (109) unchecked [11] | N/A [12] | N/A [10] | N/A [10] | N/A [10] |
| route_constrained | 6.5 / 9.6 (540) | 31 / 33 (31) | N/A [10] | N/A [10] | N/A [10] |
| driving_distance_50km | 5.8 / 9.1 (3.6) | 109 / 158 (35) | N/A [10] | N/A [10] | N/A [10] |
| ksp5 | 18 / 44 (13) | 247 / 637 (138) | N/A [10] | N/A [10] | N/A [10] |
| cost_matrix_100 | 32 / 35 (67) | 488 / 637 (479) | N/A [10] | N/A [10] | N/A [10] |
| components | 19 / 45 (37) | 51 / 51 (52) | N/A [10] | N/A [10] | N/A [10] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 84 / 94 (120) | 40 / 49 (98) | N/A [10] | N/A [10] | N/A [10] |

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
