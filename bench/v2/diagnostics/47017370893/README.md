# Diagnostic run 47017370893 (tripletrail#340)

Not a published result, and kept outside `bench/v2/results/` so that `runs.py`, `dashboard.py` and the
suite reports never read it: the dashboard and the osm_europe result files stay as run 46978072387
left them. One job (`profiles/landuse-340.txt`): scale osm_europe, TripleTrail main 12f73ac only,
`--no-warm-up`, with the slow-join logging of tripletrail PR #790, and the three OSM joins.
These files are that run's TripleTrail load, query results, slow-join lines and the end of each
server log.
