| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 3.3 | 0.567 | 405 MiB | 865 MiB (heap 447 MiB); 473 MiB (heap 62 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 36.1 | - | 892 MiB | 574 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 44.7 | 19.136 | 1.10 GiB | 18.76GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 60.7 | 61.235 | 1.94 GiB | 4784 MiB | 10,539,890 |
| QLever | 10.5 | 0.529 | 207 MiB | 6.566MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 3.9 / 5.3 (37) | 0.5 / 0.7 (31) | 53 / 66 (258) | 33 / 49 (251) | 105 / 114 (144) |
| sel_polygon | 2.8 / 3.2 (3.6) | 0.8 / 0.9 (1.0) | 43 / 48 (55) | 43 / 49 (141) | 105 / 109 (132) |
| sel_distance | 4.3 / 7.1 (2.7) | 2.6 / 3.3 (26) | 1.73 s / 2.48 s (3.64 s) | 38 / 56 (38) | 97 / 105 (129) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 13 / 23 (102) | 1.0 / 1.2 (49) | 3.55 s / 10 s (6.29 s) | 2.67 s / 4.78 s (11 s) | 109 / 133 (166) |
| knn_ops | 24 / 36 (20) | 1.5 / 1.9 (2.0) | 542 / 961 (519) | 452 / 513 (1.71 s) | 42 / 61 (69) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 347 / 416 (371) | 885 / 892 (1.03 s) | timeout [1] | timeout [2] | 1.98 s / 2.02 s (2.06 s) |
| join_op_region | 90 / 95 (94) | 36 / 36 (50) | 6.55 s / 11 s (10 s) | 6.91 s / 7.92 s (11 s) | 374 / 387 (425) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 855 / 888 (778) | 4.09 s / 4.13 s (4.29 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 121 / 138 (177) | 269 / 271 (316) | N/A [3] | N/A [4] | 435 / 436 (473) |
| agg_union_buffers | 9.4 / 15 (17) | 4.1 / 8.2 (6.0) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 12 / 15 (9.2) | 9.5 / 13 (52) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 4.7 / 9.2 (5.1) | 0.4 / 0.5 (0.9) | 25 / 35 (141) | 26 / 47 (191) | 22 / 29 (33) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 51 / 81 (3.87 s) | 680 / 744 (1.02 s) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 45 / 76 (80) | 675 / 739 (744) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 43 / 83 (98) | 698 / 775 (725) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 9.7 / 17 (3.83 s) unchecked [9] | N/A [10] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 42 / 69 (7.56 s) | 563 / 624 (558) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 9.1 / 12 (6.4) | 1.55 s / 2.07 s (1.00 s) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 93 / 215 (163) | 12 s / 46 s (46 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 644 / 661 (602) | 16 s / 16 s (16 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 296 / 320 (557) | 858 / 863 (897) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 652 / 745 (1.19 s) | 703 / 797 (1.09 s) | N/A [8] | N/A [8] | N/A [8] |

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
