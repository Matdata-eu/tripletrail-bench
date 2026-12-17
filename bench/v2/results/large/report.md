| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 3.2 | 0.553 | 405 MiB | 836 MiB (heap 419 MiB); 486 MiB (heap 75 MiB) when it first answered | 10,539,890 |
| tripletrail, settings A | 3.2 | 0.556 | 405 MiB | 839 MiB (heap 422 MiB); 502 MiB (heap 92 MiB) when it first answered | 10,539,890 |
| tripletrail, settings B | 3.2 | 0.558 | 405 MiB | 852 MiB (heap 435 MiB); 486 MiB (heap 75 MiB) when it first answered | 10,539,890 |
| tripletrail, settings C | 3.2 | 0.554 | 405 MiB | 784 MiB (heap 367 MiB); 484 MiB (heap 73 MiB) when it first answered | 10,539,890 |
| PostGIS/pgRouting | 28.3 | - | 893 MiB | 599 MiB (sum over backends, shared buffers counted per process) | 2,166,762 rows |
| GraphDB | 60.4 | 22.651 | 1.07 GiB | 20.68GiB / 61.31GiB | 10,539,890 |
| Jena GeoSPARQL | 51.5 | 48.585 | 1.94 GiB | 4820 MiB | 10,539,890 |
| QLever | 8.8 | 0.253 | 207 MiB | 6.543MiB / 61.31GiB | 10,539,890 |


**Family 1 selection** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| sel_bbox | 2.3 / 2.9 (16) | 1.9 / 2.5 (16) | 1.9 / 2.4 (16) | 2.2 / 3.0 (18) | 0.3 / 0.3 (13) | 125 / 256 (486) | 21 / 33 (208) | 58 / 62 (69) |
| sel_polygon | 1.3 / 1.5 (2.7) | 1.2 / 1.6 (1.8) | 1.3 / 1.5 (1.8) | 1.2 / 1.5 (2.2) | 0.2 / 0.3 (0.3) | 117 / 123 (128) | 28 / 38 (105) | 52 / 55 (58) |
| sel_distance | 1.7 / 2.9 (1.4) | 1.7 / 2.9 (1.1) | 1.9 / 3.1 (1.1) | 1.7 / 3.6 (1.2) | 1.3 / 1.4 (9.8) | 1.98 s / 3.65 s (2.72 s) | 21 / 34 (23) | 52 / 54 (52) |

**Family 2 knn** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| knn_signals | 5.8 / 11 (52) | 5.7 / 12 (53) | 5.6 / 8.7 (54) | 6.0 / 9.5 (55) | 0.5 / 0.6 (21) | 3.32 s / 4.01 s (4.61 s) | 2.42 s / 4.51 s (8.98 s) | 94 / 109 (121) |
| knn_ops | 9.6 / 14 (7.1) | 9.2 / 12 (6.4) | 9.2 / 13 (7.1) | 9.8 / 15 (7.2) | 0.5 / 0.6 (1.1) | 587 / 730 (571) | 466 / 501 (1.39 s) | 27 / 28 (32) |

**Family 3 join** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| join_signal_ne_20m | 244 / 246 (260) | 221 / 245 (264) | 236 / 251 (270) | 221 / 261 (262) | 733 / 737 (798) | timeout [1] | timeout [2] | 2.75 s / 2.90 s (2.82 s) |
| join_op_region | 45 / 52 (36) | 30 / 44 (41) | 34 / 38 (29) | 46 / 51 (43) | 35 / 36 (48) | 24 s / 24 s (34 s) | 6.76 s / 6.85 s (11 s) | 237 / 247 (237) |

**Family 4 aggregate** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| agg_length_region | 698 / 723 (688) | 756 / 794 (688) | 741 / 771 (673) | 788 / 800 (662) | 3.30 s / 3.30 s (3.44 s) | N/A [3] | N/A [4] | N/A [5] |
| agg_total_length | 89 / 102 (110) | 97 / 104 (120) | 94 / 103 (117) | 90 / 99 (112) | 260 / 264 (274) | N/A [3] | N/A [4] | 311 / 314 (326) |
| agg_union_buffers | 4.1 / 6.9 (26) | 4.5 / 6.9 (16) | 4.1 / 6.9 (17) | 4.1 / 6.3 (18) | 3.7 / 7.5 (6.3) | N/A [3] | N/A [4] | N/A [6] |

**Family 5 linear referencing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| lr_km_to_point | 5.1 / 7.1 (7.3) | 4.9 / 6.1 (6.6) | 5.1 / 5.9 (6.7) | 4.6 / 6.8 (6.4) | 9.1 / 12 (30) | N/A [7] | N/A [7] | N/A [7] |
| lr_assets_between_km | 1.8 / 2.0 (389) | 2.0 / 3.5 (397) | 2.1 / 5.2 (378) | 1.7 / 2.3 (375) | 0.2 / 0.2 (1.0) | 10 / 20 (171) | 24 / 47 (147) | 9.0 / 13 (16) |

**Family 6 routing** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| route_dijkstra | 32 / 58 (3.67 s) | 30 / 56 (3.76 s) | 29 / 55 (4.34 s) | 30 / 56 (4.30 s) | 681 / 762 (984) | N/A [8] | N/A [8] | N/A [8] |
| route_dijkstra_cost | 27 / 52 (55) | 26 / 52 (51) | 27 / 51 (51) | 27 / 51 (54) | 693 / 775 (761) | N/A [8] | N/A [8] | N/A [8] |
| route_bddijkstra | 23 / 55 (63) | 23 / 55 (74) | 23 / 54 (69) | 23 / 54 (65) | 654 / 735 (781) | N/A [8] | N/A [8] | N/A [8] |
| route_ch | 4.7 / 7.6 (3.57 s) | 4.6 / 7.7 (3.48 s) | 4.7 / 7.7 (3.58 s) | 4.6 / 7.5 (3.51 s) | N/A [9] | N/A [8] | N/A [8] | N/A [8] |
| route_constrained | 24 / 44 (7.36 s) | 24 / 44 (7.20 s) | 24 / 44 (7.27 s) | 23 / 44 (7.23 s) | 533 / 606 (564) | N/A [8] | N/A [8] | N/A [8] |
| driving_distance_50km | 4.3 / 6.3 (3.6) | 4.5 / 6.3 (2.8) | 4.4 / 6.2 (4.4) | 4.5 / 6.3 (3.1) | 1.52 s / 2.04 s (970) | N/A [8] | N/A [8] | N/A [8] |
| ksp5 | 73 / 169 (128) | 73 / 175 (124) | 70 / 170 (128) | 74 / 172 (134) | 12 s / 45 s (45 s) | N/A [8] | N/A [8] | N/A [8] |
| cost_matrix_100 | 577 / 605 (525) | 548 / 565 (508) | 562 / 615 (527) | 559 / 591 (498) | 15 s / 16 s (15 s) | N/A [8] | N/A [8] | N/A [8] |
| components | 235 / 241 (542) | 232 / 233 (506) | 232 / 241 (518) | 228 / 230 (491) | 795 / 804 (817) | N/A [8] | N/A [8] | N/A [8] |

**Family 7 mixed** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | tripletrail, settings A | tripletrail, settings B | tripletrail, settings C | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|---|---|---|
| mixed_route_signals | 565 / 640 (1.09 s) | 575 / 650 (1.07 s) | 574 / 636 (1.07 s) | 565 / 659 (1.08 s) | 681 / 767 (1.07 s) | N/A [8] | N/A [8] | N/A [8] |

Notes:

1. GraphDB join_signal_ne_20m: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL join_signal_ne_20m: HTTP 503: Query timed out

3. geof:metricLength / metricArea / aggUnion (GeoSPARQL 1.1) are unknown to GraphDB 10.8 (HTTP 500 'Unknown function')
4. geof:metricLength / metricArea / aggUnion are not implemented by jena-geosparql 6.2 (they return no value; geof:intersection works)
5. geof:intersection is not supported by QLever (HTTP 400 'not supported')
6. geof:buffer and geof:aggUnion are not supported by QLever
7. no linear-referencing functions
8. no routing
9. pgRouting has no contraction-hierarchy query (pgr_contraction only contracts)
