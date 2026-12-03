| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 4050.3 | 0.542 | 66.31 GiB | 46042 MiB (heap 11234 MiB); 4623 MiB (heap 31 MiB) when it first answered | 1,000,070,477 |
| GraphDB | 4747.3 | 6286.912 | 234.92 GiB | 31.92GiB / 61.31GiB | 1,000,066,611 |
| QLever | 1655.7 | 1.61 | 50.05 GiB | 94.63MiB / 61.31GiB | 1,000,001,572 |

The engines loaded different extracts (see the Triples column), so their answers are compared across extracts. data-<engine>.json and env-<engine>.json describe an engine that ran on its own.


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| osm_station_admin | 5.13 s / 5.27 s (23 s) unchecked [1] | not run | 59 s / 59 s (96 s) unchecked [2] |
| osm_track_landuse | 32 s / 32 s (40 s) unchecked [3] | not run | timeout [4] |
| osm_track_track_5m | 7.49 s / 7.60 s (57 s) unchecked [5] | timeout [6] | 27 s / 27 s (27 s) unchecked [7] |

**Family 9 scale** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| scale_class_counts | 5.3 / 15 (314) unchecked [8] | 62 s / 63 s (73 s) unchecked [9] | 8.4 / 8.4 (14) unchecked [10] |
| scale_building_kinds | 14 / 16 (5.29 s) unchecked [11] | 19 s / 19 s (23 s) unchecked [12] | 39 / 42 (1.63 s) unchecked [13] |
| scale_label_lookup | 2.3 / 4.6 (545) unchecked [14] | 5.2 / 7.7 (33) unchecked [15] | 17 / 18 (30) unchecked [16] |
| scale_named_stations | 32 / 34 (3.65 s) unchecked [17] | 308 / 354 (1.73 s) unchecked [18] | 990 / 997 (1.04 s) unchecked [19] |

Notes:

1. tripletrail osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
2. QLever osm_station_admin: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 6 differ
3. tripletrail osm_track_landuse: not checked (correctness.csv): 6 runs without a majority answer
4. QLever osm_track_landuse: HTTP 429: {
    "exception": "Operation timed out. Last operation: Spatial Join of ?w1 and ?w2 using intersects",
    "query": "PREFIX era: <http://data.europa.
5. tripletrail osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
6. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

7. QLever osm_track_track_5m: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 6 differ
8. tripletrail scale_class_counts: not checked (correctness.csv): 6 runs without a majority answer
9. GraphDB scale_class_counts: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,070,477 triples): 0 agree, 6 differ
10. QLever scale_class_counts: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 6 differ
11. tripletrail scale_building_kinds: not checked (correctness.csv): 6 runs without a majority answer
12. GraphDB scale_building_kinds: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,070,477 triples): 0 agree, 6 differ
13. QLever scale_building_kinds: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 6 differ
14. tripletrail scale_label_lookup: not checked (correctness.csv): 23 runs without a majority answer
15. GraphDB scale_label_lookup: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,070,477 triples): 0 agree, 23 differ
16. QLever scale_label_lookup: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 23 differ
17. tripletrail scale_named_stations: not checked (correctness.csv): 6 runs without a majority answer
18. GraphDB scale_named_stations: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,070,477 triples): 0 agree, 6 differ
19. QLever scale_named_stations: not checked (correctness.csv): other extract (1,000,001,572 triples against 1,000,070,477 triples): 0 agree, 6 differ

GraphDB's `osm_station_admin` and `osm_track_landuse` are not run here. In run 45004762850 they ran only in the
triple form of bench commit 2b9eb00, which is not the query in main. The form in main already hit the 600 s limit
at 201M triples (osm_benelux, run 44958878631).
