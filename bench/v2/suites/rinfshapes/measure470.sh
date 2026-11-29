#!/bin/bash
# RINF Atlas's facet requests on a TripleTrail build (core #470; the cases of #436, #437, #438).
# Usage: measure470.sh BINARY STORE PACK
#   STORE: a store of RINF with one named graph per IM, dataset "ds" (copied, never changed);
#   PACK:  the folder `tripletrail shapes import-atlas` writes from RINF Atlas's shapes/;
# Prints one tab-separated line per request: case, seconds, a digest of the answer.
set -euo pipefail
bin=$1 store=$2 pack=$3
port=${PORT:-7899} base=http://127.0.0.1:${PORT:-7899}/ds
work=$(mktemp -d); cp -r "$store" "$work/store"
"$bin" serve --location "$work/store" --dataset ds --union-default-graph ds --pack "$pack" \
  --threads 4 --bind 127.0.0.1:$port >"$work/log" 2>&1 &
pid=$!; trap 'kill $pid 2>/dev/null; wait $pid 2>/dev/null; rm -rf "$work"' EXIT
until grep -qE "map ready|panic|Error" "$work/log"; do sleep 3; done
grep -E "map ready" "$work/log" >&2
# The map's collections (the pack hides the generated ones from the map only).
cols=$(curl -s "$base/tiles/style.json" | python3 -c 'import json,sys; d=json.load(sys.stdin); ls=sorted({l["source-layer"] for l in d["layers"] if l.get("source-layer")}); print("&".join("collection="+c for c in ls))')
echo "collections: $(echo "$cols" | tr '&' '\n' | wc -l)" >&2
g=http://data.europa.eu/949/graph
# The answers, without "stale", go to $OUT/<case>.json (OUT defaults to the work folder) to
# compare two builds.
out=${OUT:-$work}; mkdir -p "$out"
norm() { python3 -c '
import json, sys
def strip(v):
    if isinstance(v, dict):
        return {k: strip(x) for k, x in v.items() if k not in ("stale", "dataVersion", "took", "query")}
    if isinstance(v, list):
        return [strip(x) for x in v]
    return v
print(json.dumps(strip(json.load(open(sys.argv[1]))), sort_keys=True, indent=1))' "$1"; }
req() { # case url
  local t f; t=$(curl -s -o "$work/out" -w '%{time_total}' "$2")
  f="$out/$(echo "$1" | tr -c 'A-Za-z0-9\n' '_').json"
  norm "$work/out" >"$f" 2>/dev/null || cp "$work/out" "$f"
  printf '%s\t%s\t%s\n' "$1" "$t" "$(sha1sum <"$f" | cut -c1-10)"
}
req "unfiltered, warm" "$base/tiles/facets?$cols"
for b in "brussels 4.25,50.80,4.45,50.90" "ghent 3.6,51.0,3.8,51.1" "lyon 4.75,45.7,4.95,45.8"; do
  set -- $b; req "bbox $1, first" "$base/tiles/facets?$cols&bbox=$2"; req "bbox $1, repeat" "$base/tiles/facets?$cols&bbox=$2"
done
req "running-track only, lyon" "$base/tiles/facets?collection=running-track&bbox=4.74,45.69,4.96,45.81"
for im in 0088 0084; do req "graph $im, first" "$base/tiles/facets?$cols&graph=$g/$im"; done
req "graph 0088, repeat" "$base/tiles/facets?$cols&graph=$g/0088"
req "running-track only, graph 0081" "$base/tiles/facets?collection=running-track&graph=$g/0081"
# #438: the same graph PUT back (as when ERA republishes it), then the first request and the
# time until the counts are fresh again (no "stale" in the answer).
curl -s -o "$work/g.nt" -H 'Accept: application/n-triples' "$base/data?graph=$g/0088"
size=$(du -m "$work/g.nt" | cut -f1)
t=$(curl -s -o /dev/null -w '%{time_total}' -X PUT -H 'Content-Type: application/n-triples' --data-binary @"$work/g.nt" "$base/data?graph=$g/0088")
printf 'PUT graph 0088 (%s MB)\t%s\t\n' "$size" "$t"
start=$(date +%s.%N)
req "unfiltered, first after PUT" "$base/tiles/facets?$cols"
req "running-track country=FRA, after PUT" "$base/tiles/facets/running-track?country=http://publications.europa.eu/resource/authority/country/FRA"
for i in $(seq 1 60); do
  curl -s -o "$work/w" "$base/tiles/facets?$cols"
  grep -q '"stale"' "$work/w" || break
  sleep 5
done
printf 'fresh counts after PUT (s)\t%.1f\t\n' "$(echo "$(date +%s.%N) - $start" | bc)"
req "unfiltered, once fresh" "$base/tiles/facets?$cols"
