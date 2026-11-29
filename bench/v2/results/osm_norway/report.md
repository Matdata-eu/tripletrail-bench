| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 1.6 | 1.049 | 130 MiB | 311 MiB (heap 154 MiB); 204 MiB (heap 49 MiB) when it first answered | 1,458,029 |
| PostGIS/pgRouting | 24.2 | - | 826 MiB | 283 MiB (sum over backends, shared buffers counted per process) | 290,336 rows |
| GraphDB | 16.1 | 23.96 | 1.01 GiB | 9.417GiB / 61.31GiB | 1,458,029 |
| Jena GeoSPARQL | 14.5 | 31.473 | 811 MiB | 5315 MiB | 1,458,029 |
| QLever | 10.4 | 0.264 | 190 MiB | 6.102MiB / 61.31GiB | 1,458,029 |


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| osm_station_admin | 17 / 18 (32) | 165 / 167 (205) | 163 s / 163 s (175 s) | 6.18 s / 9.19 s (5.70 s) | 2.65 s / 2.69 s (2.66 s) |
| osm_track_landuse | 91 / 99 (91) | 685 / 686 (819) | timeout [1] | timeout [2] | 2.07 s / 2.10 s (2.13 s) |
| osm_track_track_5m | 48 / 48 (52) | 2.73 s / 2.74 s (2.76 s) | timeout [3] | ~~89 s / 90 s (103 s)~~ wrong [4] | 353 / 357 (367) |

Notes:

1. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL osm_track_landuse: HTTP 503: Query timed out

3. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL osm_track_track_5m: answer differs from the reference (correctness.csv): traced: measures from the point of the way nearest in degrees of longitude and latitude, not the nearest in metres, so it overstates distances and misses pairs 
