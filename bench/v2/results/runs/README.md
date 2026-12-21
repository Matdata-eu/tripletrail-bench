# Benchmark runs

Written by `bench/v2/runs.py index`. One row per run of `bench/v2/bench.sh` (the
workflow `Benchmarks`); each run's manifest is `<run>.json` here. Commit is the
TripleTrail commit the run measured. The result
folders (`../small`, `../bsbm`, ...) hold the latest run of each job; git history has
the older ones.

| Run | Started | Commit | Machine | Request | Jobs ok / failed / skipped | Time |
|---|---|---|---|---|---|---|
| [50779849862](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/50779849862) | 2026-12-21T10:33 | `997b41f7` | ccx43 | all full | 12 / 0 / 0 | 6.9 h |
| [47715471398](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47715471398) | 2026-12-06T23:26 | `07cbc059` | ccx43 | all full | 12 / 0 / 0 | 7.1 h |
| [47516577947](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47516577947) | 2026-12-05T11:59 | `9b736b42` | ccx43 | all shacl-ml | 0 / 2 / 0 (shacl rinf-0080, shacl rinf-all) | 9.2 h |
| [47419753156](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | 2026-12-04T20:41 | `ffedff2c` | ccx43 | scale osm_europe | 1 / 0 / 0 | 3.7 h |
| [47189130399](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47189130399) | 2026-12-03T19:57 | `b8e5d259` | ccx43 | all bsbm100m-shacl | 1 / 3 / 0 (shacl rinf-0076, shacl rinf-0080, shacl rinf-all) | 12.6 h |
| [46978072387](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46978072387) | 2026-12-02T21:54 | `648ec84e` | ccx43 | scale osm_europe | 1 / 0 / 0 | 4.1 h |
| [46759314610](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46759314610) | 2026-12-01T22:32 | `5cd7f9a5` | ccx43 | all full | 12 / 0 / 0 | 7.5 h |
| [46525781303](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46525781303) | 2026-11-30T22:25 | `e70e4290` | ccx43 | all full | 12 / 0 / 0 | 8.0 h |
| [46239914867](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46239914867) | 2026-11-29T07:59 | `1a042754` | ccx43 | all full | 12 / 0 / 0 | 7.6 h |
| [46236682088](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46236682088) | 2026-11-29T07:16 | `1a042754` | ccx43 | all sparqloscope | 2 / 0 / 0 | 15 min |
| [46199627269](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46199627269) | 2026-11-28T23:09 | `bb4b496d` | ccx43 | scale osm_europe | 1 / 0 / 0 | 2.8 h |
| local-20261128T152621 | 2026-11-28T15:26 | `b3f39d42` | cloud container (4 cores, 16 GB) | rinfshapes rinf-all | 1 / 0 / 0 | 1.5 h |
| [46130457055](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46130457055) | 2026-11-28T09:32 | `63f3986b` | ccx43 | shacl rinf-all | 1 / 0 / 0 | 2.8 h |
| [46118182898](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46118182898) | 2026-11-28T06:53 | `5f3ea551` | ccx43 | shacl rinf-all | 1 / 0 / 0 | 2.4 h |
| [46078229895](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | 2026-11-27T22:49 | `fed8e960` | ccx43 | all memory | 1 / 0 / 0 | 31 min |
| [46047628718](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46047628718) | 2026-11-27T18:18 | `c8755719` | ccx43 | bsbm 2785 | 1 / 0 / 0 | 1 min |
| [45969184263](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45969184263) | 2026-11-27T09:00 | `13e940f6` | ccx43 | scale osm_europe | 1 / 0 / 0 | 3.2 h |
| [45883044532](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45883044532) | 2026-11-26T19:28 | `9f32d6ce` | ccx43 | all shacl-ml | 0 / 2 / 0 (shacl rinf-0080, shacl rinf-all) | 10.0 h |
| [45816390204](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45816390204) | 2026-11-26T12:12 | `99d1a36b` | ccx43 | all shacl | 0 / 1 / 0 (shacl rinf-0076) | 2.2 h |
| [45275973194](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45275973194) | 2026-11-23T22:10 | `0f9b0a14` | ccx43 | scale osm_benelux | 1 / 0 / 0 | 22 min |
| [45127025267](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45127025267) | 2026-11-23T06:58 | `44f5dcd2` | ccx43 | scale osm_benelux | 1 / 0 / 0 | 22 min |
| [45065789620](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45065789620) | 2026-11-22T20:26 | `a9aae028` | ccx43 | all full | 12 / 0 / 0 | 7.7 h |
| [45065786454](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45065786454) | 2026-11-22T20:26 | `a9aae028` | ccx43 | scale osm_europe | 1 / 0 / 0 | 1.7 h |
| [45004762850](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | 2026-11-22T08:58 | `3a266437` | ccx43 | scale osm_europe | 1 / 0 / 0 | 4.9 h |
| [44958878631](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | 2026-11-21T22:58 | `5d76345f` | ccx43 | scale osm_benelux | 1 / 0 / 0 | 1.3 h |
| [44938601022](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | 2026-11-21T19:07 | `cee8c3c2` | ccx43 | scale osm_benelux | 1 / 0 / 0 | 25 min |
| [44901267384](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44901267384) | 2026-11-21T12:00 | `cc8c2f43` | ccx43 | scale osm_europe | 1 / 0 / 0 | 2.6 h |
| [44484189037](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44484189037) | 2026-11-19T08:09 | `e36d3baa` | ccx43 | updates bsbm-28480 | 1 / 0 / 0 | 4 min |
| [44375757624](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44375757624) | 2026-11-18T19:07 | `e36d3baa` | ccx43 | all full | 11 / 1 / 0 (updates bsbm-28480) | 7.9 h |
