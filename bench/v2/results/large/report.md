| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 3.3 | 0.56 | 385 MiB | 912 MiB (heap 500 MiB); 478 MiB (heap 71 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 30.9 | - | 893 MiB | 280 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 47.0 | 19.982 | 1.07 GiB | 8.472GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 64.0 | 66.839 | 1.94 GiB | 4802 MiB | 10,539,890 |
| QLever | 10.1 | 0.269 | 204 MiB | 6.52MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 2.4 / 3.3 (20) | 0.3 / 0.3 (10) | 154 / 293 (647) | 25 / 33 (163) | 62 / 66 (79) |
| sel_polygon | 1.5 / 1.9 (2.6) | 0.2 / 0.3 (0.4) | 148 / 154 (154) | 33 / 44 (111) | 60 / 65 (67) |
| sel_distance | 1.9 / 3.1 (1.8) | 1.7 / 1.8 (11) | 2.26 s / 4.05 s (2.48 s) | 26 / 42 (28) | 68 / 71 (70) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 6.3 / 9.7 (60) | 0.5 / 0.6 (21) | 3.80 s / 6.35 s (4.89 s) | 2.44 s / 5.90 s (12 s) | 110 / 125 (145) |
| knn_ops | 9.9 / 13 (7.2) | 0.6 / 0.7 (1.2) | 654 / 792 (629) | 470 / 494 (1.75 s) | 30 / 31 (38) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 216 / 225 (242) | 843 / 858 (922) | timeout [1] | timeout [2] | 2.73 s / 3.00 s (2.96 s) |
| join_op_region | 39 / 46 (45) | 46 / 49 (58) | 15 s / 16 s (18 s) | 7.02 s / 7.11 s (11 s) | 252 / 258 (265) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 667 / 688 (636) | 4.92 s / 4.98 s (5.33 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 80 / 104 (94) | 269 / 271 (307) | N/A [3] | N/A [4] | 437 / 437 (449) |
| agg_union_buffers | 3.9 / 10 (18) | 5.5 / 13 (13) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 5.2 / 6.3 (8.0) | 8.9 / 11 (27) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 1.9 / 2.3 (373) | 0.1 / 0.2 (0.9) | 13 / 19 (244) | 29 / 58 (159) | 9.2 / 12 (18) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 31 / 58 (4.03 s) | 844 / 929 (1.29 s) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 28 / 52 (56) | 832 / 918 (922) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 23 / 55 (59) | 830 / 923 (891) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 5.0 / 8.3 (3.33 s) unchecked [9] | N/A [10] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 24 / 46 (7.30 s) | 723 / 790 (700) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 4.9 / 8.4 (5.5) | 1.60 s / 2.20 s (1.10 s) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 77 / 180 (137) | 13 s / 55 s (54 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 547 / 576 (505) | 19 s / 19 s (19 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 246 / 247 (567) | 901 / 915 (905) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 564 / 633 (1.04 s) | 818 / 947 (1.36 s) | N/A [8] | N/A [8] | N/A [8] |

Notes:

1. GraphDB join_signal_ne_20m: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL join_signal_ne_20m: HTTP 503: Query timed out

3. geof:metricLength / metricArea / aggUnion (GeoSPARQL 1.1) are unknown to GraphDB 10.8 (HTTP 500 'Unknown function')
4. geof:metricLength / metricArea / aggUnion are not implemented by jena-geosparql 6.2 (they return no value; geof:intersection works)
5. geof:intersection is not supported by QLever (HTTP 400 'not supported')
6. geof:buffer and geof:aggUnion are not supported by QLever
7. no linear-referencing functions
8. no routing
9. tripletrail route_ch: not checked (correctness.csv): 1003 runs without a majority answer
10. pgRouting has no contraction-hierarchy query (pgr_contraction only contracts)
