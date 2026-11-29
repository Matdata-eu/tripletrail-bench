# RINF Atlas's facet requests (core #470)

`measure470.sh BINARY STORE PACK` measures, on one TripleTrail build, the facet requests that
RINF Atlas makes and that core #436, #437 and #438 found slow on v0.2.0:

- facets of the map's collections for three new boxes (Brussels, Ghent, Lyon) and their repeats;
- facets with `graph=` for one IM's named graph;
- a `PUT` of one IM's graph (95 MB, the same triples back), then the first unfiltered
  request, a filtered one, and the time until the counts are no longer `stale`.

`STORE` is a store of RINF with one named graph per IM (dataset `ds`, served with
`--union-default-graph`); it is copied and never changed. `PACK` is the folder
`tripletrail shapes import-atlas` writes from RINF Atlas's `shapes/`. The server gets
`--threads 4`. `OUT=dir` keeps each answer (without `stale`, `dataVersion`, `took` and the
echoed `query`) to compare two builds. Numbers from a shared cloud container are not for
quoting.
