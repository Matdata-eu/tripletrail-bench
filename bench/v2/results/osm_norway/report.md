| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 1.7 | 1.095 | 140 MiB | 661 MiB (heap 497 MiB); 232 MiB (heap 74 MiB) when it first answered | 1,458,045 |
| PostGIS/pgRouting | 18.5 | - | 843 MiB | 462 MiB (sum over backends, shared buffers counted per process) | 290,339 rows |
| GraphDB | 20.6 | 38.996 | 1.04 GiB | 20.84GiB / 61.31GiB | 1,458,045 |
| Jena GeoSPARQL | 14.4 | 30.718 | 812 MiB | 5398 MiB | 1,458,045 |
| QLever | 10.7 | 0.502 | 192 MiB | 6.203MiB / 61.31GiB | 1,458,045 |


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| osm_station_admin | 26 / 136 (74) | 60 / 60 (121) | 4.50 s / 6.77 s (6.22 s) | 5.22 s / 8.20 s (5.52 s) | 2.39 s / 2.46 s (2.45 s) |
| osm_track_landuse | 164 / 169 (142) | 639 / 643 (770) | timeout [1] | timeout [2] | 2.03 s / 2.06 s (2.09 s) |
| osm_track_track_5m | 51 / 53 (75) | 2.30 s / 2.31 s (2.33 s) | timeout [3] | ~~100 s / 102 s (118 s)~~ wrong [4] | ~~475 / 483 (498)~~ wrong [5] |

Notes:

1. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL osm_track_landuse: HTTP 503: Query timed out

3. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL osm_track_track_5m: answer differs from the reference (correctness.csv): traced: measures from the point of the way nearest in degrees of longitude and latitude, not the nearest in metres, so it overstates distances and misses pairs 
5. QLever osm_track_track_5m: answer differs from the reference (correctness.csv): [42326.0] vs [42306.0] (x6)
