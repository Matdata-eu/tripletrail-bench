| Engine | Load (s) | Index / start (s) | On disk | RSS after start | Triples |
|---|---|---|---|---|---|
| tripletrail | 1.7 | 1.086 | 130 MiB | 1683 MiB (heap 1524 MiB); 206 MiB (heap 53 MiB) when it first answered | 1,458,029 |
| PostGIS/pgRouting | 24.4 | - | 815 MiB | 284 MiB (sum over backends, shared buffers counted per process) | 290,336 rows |
| GraphDB | 17.1 | 24.569 | 1.01 GiB | 9.33GiB / 61.31GiB | 1,458,029 |
| Jena GeoSPARQL | 13.9 | 31.761 | 811 MiB | 4829 MiB | 1,458,029 |
| QLever | 11.0 | 0.513 | 190 MiB | 6.125MiB / 61.31GiB | 1,458,029 |


**Family 8 osm** — warm p50 / p95 in ms (cold first run in brackets)

| Query | tripletrail | PostGIS/pgRouting | GraphDB | Jena GeoSPARQL | QLever |
|---|---|---|---|---|---|
| osm_station_admin | 45 / 45 (82) | 156 / 156 (208) | 188 s / 188 s (196 s) | 3.76 s / 6.50 s (5.73 s) | 2.75 s / 2.76 s (2.80 s) |
| osm_track_landuse | 189 / 200 (176) | 704 / 709 (831) | timeout [1] | timeout [2] | 2.14 s / 2.21 s (2.18 s) |
| osm_track_track_5m | 48 / 48 (86) | 2.73 s / 2.77 s (2.75 s) | timeout [3] | ~~99 s / 100 s (110 s)~~ wrong [4] | 478 / 491 (492) |

Notes:

1. GraphDB osm_track_landuse: HTTP 503: Query interrupted: Query evaluation took too long

2. Jena GeoSPARQL osm_track_landuse: HTTP 503: Query timed out

3. GraphDB osm_track_track_5m: HTTP 503: Query interrupted: Query evaluation took too long

4. Jena GeoSPARQL osm_track_track_5m: answer differs from the reference (correctness.csv): traced: measures from the point of the way nearest in degrees of longitude and latitude, not the nearest in metres, so it overstates distances and misses pairs 
