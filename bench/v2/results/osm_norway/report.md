| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 1.7 | 1.069 | 130 MiB | 1748 MiB (heap 1590 MiB); 209 MiB (heap 53 MiB) when it first answered | 1,458,029 |
| PostGIS/pgRouting | 23.8 | - | 816 MiB | 487 MiB (sum over backends, shared buffers counted per process) | 290,336 rows |
| GraphDB | 15.5 | 29.908 | 1.01 GiB | 20.61GiB / 61.31GiB | 1,458,029 |
| Jena GeoSPARQL | 13.6 | 32.736 | 811 MiB | 5188 MiB | 1,458,029 |
| QLever | 10.5 | 0.473 | 193 MiB | 6.133MiB / 61.31GiB | 1,458,029 |


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| osm_station_admin | 46 / 49 (81) | 58 / 58 (121) | 244 s / 244 s (251 s) | 3.68 s / 5.40 s (5.93 s) | 2.83 s / 2.84 s (2.84 s) |
| osm_track_landuse | 157 / 182 (173) | 619 / 623 (684) | timeout [1] | timeout [2] | 2.14 s / 2.15 s (2.11 s) |
| osm_track_track_5m | 43 / 44 (75) | 2.27 s / 2.27 s (2.53 s) | timeout [3] | ~~98 s / 98 s (110 s)~~ wrong [4] | 447 / 482 (493) |

Notes:

1. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL osm_track_landuse: HTTP 503: Query timed out

3. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL osm_track_track_5m: answer differs from the reference (correctness.csv): traced: measures from the point of the way nearest in degrees of longitude and latitude, not the nearest in metres, so it overstates distances and misses pairs 
