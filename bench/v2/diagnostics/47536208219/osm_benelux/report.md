| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 127.4 | 0.533 | 11.61 GiB | 8389 MiB (heap 1324 MiB); 1780 MiB (heap 32 MiB) when it first answered | 201,289,096 |
| GraphDB | 906.6 | 1082.251 | 41.06 GiB | 24.57GiB / 61.31GiB | 201,065,992 |
| QLever | 198.3 | 1.28 | 8.28 GiB | 21.64MiB / 61.31GiB | 201,065,992 |

The engines loaded different extracts (see the Triples column), so their answers are compared across extracts. data-<engine>.json and env-<engine>.json describe an engine that ran on its own.


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| osm_station_admin | 83 / 84 (97) unchecked [1] | timeout [2] | 2.42 s / 2.42 s (2.46 s) unchecked [3] |
| osm_track_landuse | 1.39 s / 1.39 s (1.49 s) unchecked [4] | timeout [5] | 16 s / 16 s (16 s) unchecked [6] |
| osm_track_track_5m | 584 / 628 (568) unchecked [7] | timeout [8] | 2.33 s / 2.34 s (2.31 s) unchecked [9] |

**Family 9 scale** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| scale_class_counts | 1.3 / 1.5 (7.0) unchecked [10] | 12 s / 12 s (16 s) | 3.7 / 4.8 (7.0) |
| scale_building_kinds | 3.2 / 3.4 (304) unchecked [11] | 4.38 s / 4.41 s (4.72 s) | 16 / 16 (17) |
| scale_label_lookup | 0.9 / 2.7 (17) unchecked [12] | 3.5 / 6.1 (13) | 6.7 / 8.5 (9.7) |
| scale_named_stations | 2.3 / 2.8 (5.7) unchecked [13] | 19 / 22 (46) | 87 / 89 (89) |

Notes:

1. tripletrail osm_station_admin: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
2. GraphDB osm_station_admin: HTTP 503: Query interrupted: Query evaluation took too long

3. QLever osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
4. tripletrail osm_track_landuse: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
5. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

6. QLever osm_track_landuse: not checked (correctness.csv): 6 runs without a majority answer
7. tripletrail osm_track_track_5m: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
8. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

9. QLever osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
10. tripletrail scale_class_counts: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
11. tripletrail scale_building_kinds: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
12. tripletrail scale_label_lookup: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 23 differ
13. tripletrail scale_named_stations: not checked (correctness.csv): other extract (201,289,096 triples against 201,065,992 triples): 0 agree, 6 differ
