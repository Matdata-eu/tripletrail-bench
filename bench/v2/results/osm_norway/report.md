| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 1.1 | 1.045 | 140 MiB | 395 MiB (heap 234 MiB); 305 MiB (heap 146 MiB) when it first answered | 1,458,045 |
| PostGIS/pgRouting | 20.9 | - | 816 MiB | 487 MiB (sum over backends, shared buffers counted per process) | 290,339 rows |
| GraphDB | 16.9 | 29.981 | 1.01 GiB | 20.66GiB / 61.31GiB | 1,458,045 |
| Jena GeoSPARQL | 11.6 | 25.375 | 812 MiB | 5508 MiB | 1,458,045 |
| QLever | 9.9 | 0.23 | 193 MiB | 6.332MiB / 61.31GiB | 1,458,045 |


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| osm_station_admin | 15 / 15 (34) | 52 / 52 (86) | 375 s / 375 s (377 s) | 5.49 s / 7.27 s (4.90 s) | 2.45 s / 2.50 s (2.43 s) |
| osm_track_landuse | 89 / 93 (89) | 562 / 566 (618) | timeout [1] | timeout [2] | 1.73 s / 1.76 s (1.73 s) |
| osm_track_track_5m | 45 / 46 (40) | 2.14 s / 2.15 s (2.34 s) | timeout [3] | ~~83 s / 88 s (91 s)~~ wrong [4] | 318 / 320 (330) |

Notes:

1. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL osm_track_landuse: HTTP 503: Query timed out

3. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL osm_track_track_5m: answer differs from the reference (correctness.csv): traced: measures from the point of the way nearest in degrees of longitude and latitude, not the nearest in metres, so it overstates distances and misses pairs 
