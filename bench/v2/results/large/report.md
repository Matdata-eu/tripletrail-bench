| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 3.3 | 0.577 | 385 MiB | 1833 MiB (heap 1420 MiB); 474 MiB (heap 67 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 34.4 | - | 893 MiB | 281 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 50.2 | 19.999 | 1.07 GiB | 7.454GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 61.1 | 61.356 | 1.94 GiB | 4811 MiB | 10,539,890 |
| QLever | 10.7 | 0.491 | 204 MiB | 6.605MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 4.4 / 5.6 (54) | 0.8 / 0.9 (21) | 199 / 358 (704) | 31 / 55 (202) | 106 / 111 (158) |
| sel_polygon | 3.1 / 3.7 (5.4) | 0.7 / 0.8 (1.0) | 185 / 197 (201) | 35 / 54 (127) | 105 / 111 (136) |
| sel_distance | 4.9 / 7.4 (3.1) | 1.7 / 3.8 (23) | 2.15 s / 3.03 s (2.37 s) | 29 / 59 (41) | 108 / 112 (135) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 15 / 22 (70) | 0.6 / 0.7 (25) | 3.35 s / 4.36 s (4.31 s) | 2.26 s / 4.83 s (11 s) | 125 / 149 (173) |
| knn_ops | 24 / 34 (16) | 0.7 / 0.8 (1.1) | 600 / 693 (580) | 420 / 460 (1.62 s) | 42 / 67 (72) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 314 / 373 (327) | 860 / 869 (956) | timeout [1] | timeout [2] | 3.11 s / 3.16 s (3.34 s) |
| join_op_region | 91 / 95 (106) | 44 / 44 (56) | 15 s / 16 s (18 s) | 7.21 s / 8.25 s (11 s) | 395 / 405 (406) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 645 / 692 (778) | 5.36 s / 5.38 s (5.68 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 152 / 173 (146) | 259 / 264 (299) | N/A [3] | N/A [4] | 439 / 469 (466) |
| agg_union_buffers | 11 / 17 (40) | 5.6 / 12 (12) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 13 / 17 (34) | 9.0 / 12 (44) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 4.8 / 6.5 (366) | 0.3 / 0.3 (0.9) | 16 / 24 (274) | 42 / 52 (239) | 24 / 34 (37) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 49 / 79 (4.03 s) | 775 / 852 (1.24 s) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 46 / 75 (76) | 775 / 850 (841) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 42 / 79 (85) | 764 / 847 (844) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 8.6 / 16 (3.50 s) unchecked [9] | N/A [10] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 43 / 69 (7.61 s) | 681 / 740 (690) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 9.9 / 13 (6.6) | 1.74 s / 2.23 s (1.13 s) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 100 / 215 (170) | 12 s / 53 s (51 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 607 / 629 (570) | 19 s / 20 s (19 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 297 / 356 (548) | 899 / 905 (920) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 604 / 676 (1.12 s) | 781 / 892 (1.29 s) | N/A [8] | N/A [8] | N/A [8] |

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
