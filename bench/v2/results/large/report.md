| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 3.3 | 0.57 | 385 MiB | 1827 MiB (heap 1414 MiB); 475 MiB (heap 68 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 34.4 | - | 893 MiB | 610 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 42.8 | 24.518 | 1.07 GiB | 20.71GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 60.7 | 61.222 | 1.94 GiB | 4768 MiB | 10,539,890 |
| QLever | 9.9 | 0.479 | 207 MiB | 6.535MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 4.5 / 6.4 (53) | 0.8 / 0.9 (31) | 180 / 298 (568) | 31 / 45 (182) | 75 / 79 (117) |
| sel_polygon | 3.1 / 4.6 (4.6) | 0.7 / 0.8 (1.0) | 168 / 184 (179) | 41 / 51 (162) | 75 / 81 (108) |
| sel_distance | 4.5 / 7.1 (3.1) | 1.6 / 3.6 (24) | 1.84 s / 3.54 s (2.65 s) | 30 / 57 (39) | 77 / 80 (108) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 13 / 22 (95) | 1.3 / 4.5 (42) | 2.79 s / 3.74 s (4.03 s) | 2.25 s / 4.60 s (11 s) | 115 / 124 (185) |
| knn_ops | 23 / 34 (19) | 1.5 / 1.9 (5.5) | 503 / 592 (512) | 446 / 476 (1.53 s) | 40 / 64 (70) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 261 / 294 (318) | 829 / 856 (951) | timeout [1] | timeout [2] | 2.34 s / 2.39 s (2.46 s) |
| join_op_region | 72 / 76 (62) | 33 / 34 (49) | 17 s / 17 s (28 s) | 6.75 s / 7.41 s (11 s) | 397 / 398 (391) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 616 / 654 (710) | 3.94 s / 3.95 s (4.14 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 128 / 135 (123) | 263 / 273 (302) | N/A [3] | N/A [4] | 437 / 440 (493) |
| agg_union_buffers | 9.1 / 13 (38) | 4.2 / 8.4 (5.9) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 13 / 15 (20) | 9.6 / 13 (43) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 4.8 / 6.3 (362) | 0.4 / 0.5 (1.0) | 18 / 25 (190) | 42 / 52 (168) | 21 / 31 (35) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 50 / 80 (3.48 s) | 706 / 778 (1.02 s) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 44 / 74 (60) | 694 / 763 (785) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 42 / 80 (97) | 687 / 767 (773) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 9.4 / 16 (3.53 s) unchecked [9] | N/A [10] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 41 / 66 (7.24 s) | 561 / 607 (536) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 8.7 / 12 (9.9) | 1.52 s / 2.04 s (1.02 s) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 84 / 215 (162) | 12 s / 46 s (46 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 554 / 565 (552) | 17 s / 17 s (16 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 296 / 297 (517) | 848 / 895 (947) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 585 / 675 (1.16 s) | 701 / 803 (1.10 s) | N/A [8] | N/A [8] | N/A [8] |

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
