| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 4399.5 | 0.566 | 66.53 GiB | 58114 MiB (heap 42558 MiB); 6778 MiB (heap 31 MiB) when it first answered | 1,000,001,572 |
| GraphDB | 4747.3 | 6286.912 | 234.92 GiB | 31.92GiB / 61.31GiB | 1,000,066,611 |
| QLever | 1655.7 | 1.61 | 50.05 GiB | 94.63MiB / 61.31GiB | 1,000,001,572 |

The engines loaded different extracts (see the Triples column), so their answers are compared across extracts. data-<engine>.json and env-<engine>.json describe an engine that ran on its own.


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| osm_station_admin | 5.13 s / 5.27 s (23 s) unchecked [1] | not run | 59 s / 59 s (96 s) unchecked [2] |
| osm_track_landuse | error [3] | not run | timeout [4] |
| osm_track_track_5m | 7.49 s / 7.60 s (57 s) unchecked [5] | timeout [6] | 27 s / 27 s (27 s) unchecked [7] |

**Family 9 scale** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | GraphDB | QLever |
|---|---|---|---|
| scale_class_counts | 5.3 / 15 (314) | 62 s / 63 s (73 s) unchecked [8] | 8.4 / 8.4 (14) |
| scale_building_kinds | 14 / 16 (5.29 s) | 19 s / 19 s (23 s) unchecked [9] | 39 / 42 (1.63 s) |
| scale_label_lookup | 2.3 / 4.6 (545) | 5.2 / 7.7 (33) | 17 / 18 (30) |
| scale_named_stations | 32 / 34 (3.65 s) | 308 / 354 (1.73 s) unchecked [10] | 990 / 997 (1.04 s) |

Notes:

1. tripletrail osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
2. QLever osm_station_admin: not checked (correctness.csv): 6 runs without a majority answer
3. tripletrail osm_track_landuse: ('Connection aborted.', RemoteDisconnected('Remote end closed connection without response'))
4. QLever osm_track_landuse: HTTP 429: {
    "exception": "Operation timed out. Last operation: Spatial Join of ?w1 and ?w2 using intersects",
    "query": "PREFIX era: <http://data.europa.
5. tripletrail osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
6. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

7. QLever osm_track_track_5m: not checked (correctness.csv): 6 runs without a majority answer
8. GraphDB scale_class_counts: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,001,572 triples): 0 agree, 6 differ
9. GraphDB scale_building_kinds: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,001,572 triples): 0 agree, 6 differ
10. GraphDB scale_named_stations: not checked (correctness.csv): other extract (1,000,066,611 triples against 1,000,001,572 triples): 0 agree, 6 differ

GraphDB's `osm_station_admin` and `osm_track_landuse` are not run here. In run 45004762850 they ran only in the
triple form of bench commit 2b9eb00, which is not the query in main. The form in main already hit the 600 s limit
at 201M triples (osm_benelux, run 44958878631).
