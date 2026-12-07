| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 2.7 | 0.54 | 405 MiB | 843 MiB (heap 428 MiB); 480 MiB (heap 71 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 28.3 | - | 893 MiB | 599 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 60.4 | 22.651 | 1.07 GiB | 20.68GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 51.5 | 48.585 | 1.94 GiB | 4820 MiB | 10,539,890 |
| QLever | 8.8 | 0.253 | 207 MiB | 6.543MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| sel_bbox | 1.9 / 2.7 (16) | 0.3 / 0.3 (13) | 125 / 256 (486) | 21 / 33 (208) | 58 / 62 (69) |
| sel_polygon | 1.4 / 1.9 (5.0) | 0.2 / 0.3 (0.3) | 117 / 123 (128) | 28 / 38 (105) | 52 / 55 (58) |
| sel_distance | 1.8 / 3.0 (1.8) | 1.3 / 1.4 (9.8) | 1.98 s / 3.65 s (2.72 s) | 21 / 34 (23) | 52 / 54 (52) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| knn_signals | 6.1 / 9.0 (53) | 0.5 / 0.6 (21) | 3.32 s / 4.01 s (4.61 s) | 2.42 s / 4.51 s (8.98 s) | 94 / 109 (121) |
| knn_ops | 10 / 20 (7.7) | 0.5 / 0.6 (1.1) | 587 / 730 (571) | 466 / 501 (1.39 s) | 27 / 28 (32) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| join_signal_ne_20m | 244 / 274 (291) | 733 / 737 (798) | timeout [1] | timeout [2] | 2.75 s / 2.90 s (2.82 s) |
| join_op_region | 42 / 43 (48) | 35 / 36 (48) | 24 s / 24 s (34 s) | 6.76 s / 6.85 s (11 s) | 237 / 247 (237) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| agg_length_region | 816 / 840 (732) | 3.30 s / 3.30 s (3.44 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 82 / 95 (129) | 260 / 264 (274) | N/A [3] | N/A [4] | 311 / 314 (326) |
| agg_union_buffers | 4.2 / 7.3 (16) | 3.7 / 7.5 (6.3) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| lr_km_to_point | 5.1 / 6.6 (7.1) | 9.1 / 12 (30) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 2.0 / 2.5 (423) | 0.2 / 0.2 (1.0) | 10 / 20 (171) | 24 / 47 (147) | 9.0 / 13 (16) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| route_dijkstra | 31 / 57 (4.17 s) | 681 / 762 (984) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 28 / 54 (53) | 693 / 775 (761) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 23 / 56 (84) | 654 / 735 (781) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 5.0 / 8.0 (3.42 s) unchecked [9] | N/A [10] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 24 / 45 (7.18 s) | 533 / 606 (564) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 4.5 / 7.2 (5.1) | 1.52 s / 2.04 s (970) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 78 / 171 (128) | 12 s / 45 s (45 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 579 / 610 (512) | 15 s / 16 s (15 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 229 / 230 (496) | 795 / 804 (817) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| mixed_route_signals | 578 / 648 (1.11 s) | 681 / 767 (1.07 s) | N/A [8] | N/A [8] | N/A [8] |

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
