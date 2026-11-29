# RINF Atlas's facets on TripleTrail and on its PostGIS stack (core #439, #490)

`atlas_facets.py` asks the same map facets of two running stacks on one machine, so that the
"not more than 1.5× PostGIS" target of core #439 can be checked:

- **TripleTrail**: `tripletrail serve` on a store of RINF with one named graph per IM (dataset
  `ds`, `--union-default-graph`, `--threads 4`) and the pack that `tripletrail shapes
  import-atlas` writes from RINF Atlas's `shapes/`, after its map warm-up (`map ready` in the
  log). One request, `/ds/tiles/facets?collection=…` for all 31 collections.
- **RINF Atlas**: its API (`uvicorn app.main:app` in the atlas's `api/`) on the atlas's PostGIS
  index of the same data (the worker's `atlas sync`, or `atlas load-file` per graph). Asked
  twice per box: `ui`, as the web app asks with no class panel open (the shared facets), and
  `all`, every facet of every class, the same work as TripleTrail's request. The ratio uses
  `all`.

Cases, each a box neither stack has answered before: the unfiltered facets; five city boxes
(Brussels, Ghent, Lyon, Oslo, Vienna); `--boxes` (40) seeded random boxes of 0.2° × 0.1°
between 1° W and 20° E, 43° and 60° N (many hold no feature of the 8 IMs); `--graph-boxes`
(20) more with `graph=` (`--graph`, IM 0088 by default); and with `--put FILE` the first
unfiltered request and a new box after that graph is written again (a `PUT` on TripleTrail,
with one triple added so that the data version changes; the `--atlas-load` command on the
atlas, such as `atlas load-file --env prod --graph IRI FILE`, which indexes the graph again
whatever changed). The atlas answers its old index until its load ends (minutes); TripleTrail
answers right after the `PUT`, its unfiltered counts marked `stale` until its map is warmed
again.

```
python3 atlas_facets.py --tt http://127.0.0.1:7899/ds --atlas http://127.0.0.1:8000 \
  --put g0088.nt --atlas-load "atlas load-file --env prod --graph http://data.europa.eu/949/graph/0088 g0088.nt" \
  --out answers/
```

It prints p50, p95 and max per case and stack and the two ratios, then each count that
differs between TripleTrail and the atlas (`all`), per case, collection and facet: the located
features (the atlas's `by_class` less `unlocated_by_class`), range facets (count, min, max) and
values facets (shared facets are left out: the atlas sums them over the classes). Known
differences: `track`, which the atlas leaves empty and TripleTrail fills until
core #448 (most-specific collections), and boxes where TripleTrail meets a feature through any geometry on the
collection's paths (core #436, such as an operational point's part) where the atlas keeps one
geometry per feature. Numbers from a shared cloud container are not for quoting.
