# The scale suite

How TripleTrail, QLever and GraphDB load and answer an OpenStreetMap extract at about 200
million (Benelux), 1 billion (Europe) and, later, 5 billion triples (the planet). At Europe every
store is larger than the memory budget each engine gets (32 GB on a ccx43, `engines/budget.sh`);
the Benelux stores (8 to 41 GiB) mostly fit in it. [`run_scale.sh`](run_scale.sh) runs it; see its header for the datasets,
the budget and the environment variables, and [`updates.py`](updates.py) for the small commits
timed against TripleTrail's store afterwards.

## Results

<!-- scale table: written by table.py, do not edit by hand -->

| | Benelux 201M: TripleTrail † | Benelux 201M: QLever | Benelux 201M: GraphDB | Europe 1.0B: TripleTrail | Europe 1.0B: QLever | Europe 1.0B: GraphDB † | Planet, 5B: planned, Matdata-eu/tripletrail#1040 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Load | [192 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [198 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [907 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [4,379 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [1,607 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [4,747 s](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| On disk | [11.6 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [8.28 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [41.1 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [66.3 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [49.7 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [235 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| Memory after start | [12.8 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [0.02 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [24.6 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [44.6 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [0.09 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [31.9 GiB](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| station-admin, warm / cold ms | [105 / 174](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [2,420 / 2,461](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [failed](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [4,504 / 11,560](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [59,963 / 91,660](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | not run | – |
| track-landuse, warm / cold ms | [1,375 / 1,417](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [16,009 / 15,829](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [failed](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [22,830 / 32,199](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [failed](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | not run | – |
| track-track 5 m, warm / cold ms | [1,204 / 1,237](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [2,328 / 2,315](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [failed](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [7,666 / 7,630](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [22,027 / 89,129](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [failed](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| building kinds, warm / cold ms | [8.11 / 74.6](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [15.6 / 17.2](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [4,384 / 4,722](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [4.08 / 1,074](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [14.0 / 1,014](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [19,369 / 22,632](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| class counts, warm / cold ms | [4.09 / 3.07](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [3.69 / 7.01](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [12,397 / 16,090](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [0.96 / 26.5](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [3.30 / 5.94](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [62,313 / 72,755](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| label lookup, warm / cold ms | [2.56 / 34.1](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [6.73 / 9.70](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [3.49 / 13.1](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [0.85 / 250](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [7.76 / 23.4](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [5.23 / 32.6](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| named stations, warm / cold ms | [7.21 / 6.22](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) | [86.6 / 89.3](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) | [19.1 / 46.5](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) | [14.5 / 149](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [643 / 664](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) | [308 / 1,729](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) | – |
| Run | [46078229895](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/46078229895) at [fed8e96](https://github.com/Matdata-eu/tripletrail/commit/fed8e96), tag `run-2026-12-01-v0.3.1` | [44938601022](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44938601022) at [cee8c3c](https://github.com/Matdata-eu/tripletrail/commit/cee8c3c), tag `run-2026-12-01-v0.3.1` | [44958878631](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/44958878631) at [5d76345](https://github.com/Matdata-eu/tripletrail/commit/5d76345), tag `run-2026-12-01-v0.3.1` | [47419753156](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) at [ffedff2](https://github.com/Matdata-eu/tripletrail/commit/ffedff2), tag `run-2026-12-05-1b` | [47419753156](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/47419753156) at [ffedff2](https://github.com/Matdata-eu/tripletrail/commit/ffedff2), tag `run-2026-12-05-1b` | [45004762850](https://github.com/Matdata-eu/tripletrail-bench/actions/runs/45004762850) at [3a26643](https://github.com/Matdata-eu/tripletrail/commit/3a26643), tag `run-2026-12-01-v0.3.1` | – |

<!-- end of the scale table -->

- **Load** is the bulk load into the engine's store, in seconds (for GraphDB without its
  spatial index, built afterwards). **On disk** is the store's size. **Memory after start** is
  the engine's resident memory once it is started on the loaded store: TripleTrail's own
  reading, and the container's for QLever and GraphDB (`docker stats`). QLever maps its index
  files and reads them on demand, so its reading after start is small.
- A query's cell is the median of the warm runs, then the first (cold) run, in ms; `failed`
  links the run that says why (a timeout, or an error). `not run`: the engine was not asked.
- The Benelux runs are older than the equal budget (#94): TripleTrail ran with `--memory-limit
  32G` (`run_scale.sh`'s default then), QLever and GraphDB with their own settings. The Europe
  run of TripleTrail and QLever gave each engine 32 GB and 16 cores.
- † marks an engine that loaded another extract than the others at that size (another day's
  OSM file, so other triples): its numbers are not compared with theirs. The dashboard's
  correctness check leaves its answers unchecked for the same reason.
- Each number links the GitHub Actions run that measured it; the last row names the
  TripleTrail commit of that run, and the results tag that holds it. The website quotes only a
  tagged state of this table.

The [dashboard](https://matdata-eu.github.io/tripletrail-bench/#scale) shows the same table.
`bench/v2/dashboard.py` writes its data, `bench/v2/results/dashboard/scale.csv`, from the
results; after a run, `python3 bench/v2/suites/scale/table.py` rewrites the table above from it.
