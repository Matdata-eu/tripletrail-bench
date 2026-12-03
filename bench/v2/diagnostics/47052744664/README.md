# Diagnostic run 47052744664 (tripletrail#340, after the fix in PR #810)

Not a published result, and kept outside `bench/v2/results/` so that `runs.py`, `dashboard.py` and the
suite reports never read it: the dashboard and the osm_europe result files stay as run 46978072387
left them. One job (`profiles/landuse-340-confirm.txt`): scale osm_europe, TripleTrail main d9e6db0
only, map warm-up on, osm_track_landuse only. These files are that run's TripleTrail load, the
landuse query result, the slow-join lines, the end of each server log and the update batches.
