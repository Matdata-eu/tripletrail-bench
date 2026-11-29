| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 0.6 | 0.536 | 29 MiB | 106 MiB (heap 51 MiB); 102 MiB (heap 47 MiB) when it first answered | 805,538 |
| PostGIS/pgRouting | 4.0 | - | 83 MiB | 252 MiB (sum over backends, shared buffers counted per process) | 165,466 rows |
| GraphDB | 12.4 | 2.237 | 143 MiB | 3.431GiB / 61.31GiB | 805,538 |
| Jena GeoSPARQL | 6.1 | 5.199 | 317 MiB | 1593 MiB | 805,538 |
| QLever | 1.8 | 0.28 | 16 MiB | 6.148MiB / 61.31GiB | 805,538 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 1.5 / 1.9 (8.0) | 0.2 / 0.8 (9.9) | 41 / 63 (506) | 13 / 27 (145) | 11 / 13 (18) |
| sel_polygon | 1.2 / 1.3 (1.4) | 0.2 / 0.2 (0.3) | 29 / 31 (35) | 22 / 32 (106) | 11 / 13 (11) |
| sel_distance | 1.3 / 1.7 (1.8) | 1.8 / 2.0 (11) | 173 / 188 (360) | 14 / 19 (25) | 9.9 / 11 (10) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 2.9 / 4.4 (9.3) | 0.4 / 0.5 (18) | 319 / 768 (874) | 195 / 359 (1.35 s) | 12 / 15 (20) |
| knn_ops | 4.9 / 8.4 (5.9) | 0.4 / 0.5 (0.8) | 70 / 165 (125) | ~~42 / 49 (139)~~ wrong [1] | ~~6.6 / 7.2 (7.9)~~ wrong [2] |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 28 / 33 (51) | 152 / 153 (178) | timeout [3] | ~~8.79 s / 13 s (11 s)~~ wrong [4] | 189 / 190 (201) |
| join_op_region | 6.0 / 6.5 (7.2) | 3.7 / 3.7 (6.1) | 452 / 464 (983) | 242 / 577 (478) | 48 / 49 (48) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 58 / 68 (64) | 374 / 379 (418) | N/A [5] | N/A [6] | N/A [7] |
| agg_total_length | 15 / 15 (14) | 52 / 53 (55) | N/A [5] | N/A [6] | 39 / 40 (44) |
| agg_union_buffers | 3.5 / 5.5 (8.6) | 5.4 / 9.5 (13) | N/A [5] | N/A [6] | N/A [8] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 2.4 / 3.0 (5.3) | 2.6 / 3.3 (21) | N/A [9] | N/A [9] | N/A [9] |
| lr_assets_between_km | 1.2 / 1.5 (28) | 0.2 / 0.2 (0.9) | 11 / 19 (229) | 19 / 28 (128) | 6.1 / 7.6 (12) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 3.4 / 5.5 (234) | 37 / 43 (66) | N/A [10] | N/A [10] | N/A [10] |
| route_dijkstra_cost | 2.6 / 3.9 (3.0) | 36 / 43 (39) | N/A [10] | N/A [10] | N/A [10] |
| route_bddijkstra | 3.0 / 5.7 (2.6) | 43 / 50 (40) | N/A [10] | N/A [10] | N/A [10] |
| route_ch | 2.0 / 3.0 (84) unchecked [11] | N/A [12] | N/A [10] | N/A [10] | N/A [10] |
| route_constrained | 3.0 / 4.4 (514) | 37 / 41 (39) | N/A [10] | N/A [10] | N/A [10] |
| driving_distance_50km | 3.1 / 4.5 (1.8) | 93 / 121 (45) | N/A [10] | N/A [10] | N/A [10] |
| ksp5 | 7.3 / 18 (6.3) | 249 / 647 (139) | N/A [10] | N/A [10] | N/A [10] |
| cost_matrix_100 | 32 / 36 (37) | 498 / 560 (1.02 s) | N/A [10] | N/A [10] | N/A [10] |
| components | 17 / 20 (36) | 53 / 53 (56) | N/A [10] | N/A [10] | N/A [10] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 53 / 62 (73) | 42 / 51 (87) | N/A [10] | N/A [10] | N/A [10] |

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
