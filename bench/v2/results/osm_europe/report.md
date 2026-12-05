| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 4378.9 | 0.534 | 66.31 GiB | 45700 MiB (heap 9841 MiB); 4827 MiB (heap 31 MiB) when it first answered | 1,000,060,198 |
| GraphDB | 4747.3 | 6286.912 | 234.92 GiB | 31.92GiB / 61.31GiB | 1,000,066,611 |
| QLever | 1607.1 | 1.28 | 49.70 GiB | 94.14MiB / 61.31GiB | 1,000,060,198 |

The engines loaded different extracts (see the Triples column), so their answers are compared across extracts. data-<engine>.json and env-<engine>.json describe an engine that ran on its own.


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| osm_station_admin | 4.50 s / 4.55 s (12 s) unchecked [1] | not run | 60 s / 60 s (92 s) unchecked [2] |
| osm_track_landuse | 23 s / 23 s (32 s) unchecked [3] | not run | timeout [4] |
| osm_track_track_5m | 7.67 s / 7.77 s (7.63 s) unchecked [5] | timeout [6] | 22 s / 22 s (89 s) unchecked [7] |

**Family 9 scale** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| scale_class_counts | 1.0 / 1.3 (26) | 62 s / 63 s (73 s) unchecked [8] | 3.3 / 3.3 (5.9) |
| scale_building_kinds | 4.1 / 5.2 (1.07 s) | 19 s / 19 s (23 s) unchecked [9] | 14 / 15 (1.01 s) |
| scale_label_lookup | 0.8 / 1.0 (250) | 5.2 / 7.7 (33) unchecked [10] | 7.8 / 9.2 (23) |
| scale_named_stations | 15 / 16 (149) | 308 / 354 (1.73 s) unchecked [11] | 643 / 646 (664) |

Notes:

1. tripletrail osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
2. QLever osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
3. tripletrail osm_track_landuse: not checked (correctness.csv): 6 runs without a majority answer
4. QLever osm_track_landuse: HTTP 429: {
    "exception": "Operation timed out. Last operation: Spatial Join of ?w1 and ?w2 using intersects",
    "query": "PREFIX era: <http://data.europa.
5. tripletrail osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
6. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

7. QLever osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
8. GraphDB scale_class_counts: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,060,198 triples): 0 agree, 6 differ
9. GraphDB scale_building_kinds: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,060,198 triples): 0 agree, 6 differ
10. GraphDB scale_label_lookup: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,060,198 triples): 0 agree, 23 differ
11. GraphDB scale_named_stations: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,060,198 triples): 0 agree, 6 differ

GraphDB's `osm_station_admin` and `osm_track_landuse` are not run here. In run 45004762850 they ran only in the
triple form of bench commit 2b9eb00, which is not the query in main. The form in main already hit the 600 s limit
at 201M triples (osm_benelux, run 44958878631).
