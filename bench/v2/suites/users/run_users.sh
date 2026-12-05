#!/bin/bash
# Many simultaneous users with entailment on (tripletrail-bench#174): the OLTP load generator
# (../oltp) with think time, on its data plus a small RDFS / OWL 2 RL schema, at each inference
# level the engine offers, one level at a time from a fresh store.
#   run_users.sh <size> [engine...]     size: small (20k assets, ~0.23M triples) | medium (200k, ~2.3M) | large (2M, ~23M)
# Engines: tripletrail (levels none, rdfs, owl-rl).
# Env: USERS (default 10,100,1000,2000,5000,10000), THINK (mean think time, default 1s),
#      WARMUP (unmeasured time before each point, default 10s), POOL (connections shared by the users, default 0: one each), WORKLOADS (default users-ro,users),
#      DUR (measured seconds per point, default 30s), LEVELS (default none,rdfs,owl-rl), SLO_MS (p95
#      target of the report, default 1000), plus those of engines/tripletrail.sh.
# Writes results/users/<size>/results.jsonl, levels.json, env.json and report.md. The load
# generator runs on the same machine as the engine; the report says so. Never run in CI.
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
V2=$(cd "$HERE/../.." && pwd)
W=${BENCH_WORK:-$V2/work}
SIZE=$1; shift
ENGINES=${*:-tripletrail}
case $SIZE in
  small) A=20000; D=1000 ;; medium) A=200000; D=10000 ;; large) A=2000000; D=100000 ;;
  *) echo "unknown size $SIZE (small | medium | large)" >&2; exit 2 ;;
esac
OUTD=$V2/results/users/$SIZE
mkdir -p "$OUTD" "$W/data"
OLTP=$V2/suites/oltp/oltp
(cd "$V2/suites/oltp" && go build -o oltp .) || { echo "!!! cannot build the load generator (Go is needed)"; exit 1; }
DATA=$W/data/users-$SIZE.nq
[ -f "$DATA" ] || "$OLTP" gen -assets $A -docs $D -schema -out "$DATA" || exit 1
# 10,000 users hold 10,000 connections: the client and the server need the file descriptors.
ulimit -n "$(ulimit -Hn)" 2>/dev/null || true
echo "file descriptors: $(ulimit -n)"
THINK=${THINK:-1s}
# Long enough for every user to have arrived (they come spread over one think time).
WARM=${WARMUP:-10s}
: >"$OUTD/results.jsonl.new"
echo "[" >"$OUTD/levels.json.new"; sep=""
failed=0
for e in $ENGINES; do
  case $e in
    tripletrail) ;;
    *) echo "!!! users: no settings for $e yet (tripletrail-bench#174)"; failed=1; continue ;;
  esac
  for level in $(echo "${LEVELS:-none,rdfs,owl-rl}" | tr , ' '); do
    case $level in
      none) args="" ;;
      rdfs) args="--rdfs ds" ;;
      owl-rl) args="--owl-rl ds" ;;
      *) echo "!!! unknown level $level"; failed=1; continue ;;
    esac
    echo "=== users $SIZE on $e, inference $level ($(date -Is))"
    # A fresh store for each level: the writes of the users workload add data. The server
    # entails once at start (into urn:tripletrail:inferred) and keeps it up to date with every
    # write; queries read it through the union default graph.
    if ! load=$(TRIPLETRAIL_SERVE_ARGS="$args --union-default-graph ds ${TRIPLETRAIL_SERVE_ARGS:-}" \
        "$V2/engines/tripletrail.sh" load "users-$SIZE"); then
      echo "!!! users: load failed on $e ($level)"; failed=1; continue
    fi
    EP=http://127.0.0.1:7878/ds
    inferred=$(curl -s --max-time 600 -H 'Accept: text/csv' --data-urlencode \
      'query=SELECT (COUNT(*) AS ?n) WHERE { GRAPH <urn:tripletrail:inferred> { ?s ?p ?o } }' "$EP/query" | tail -n 1 | tr -d '\r')
    rss=$("$V2/engines/tripletrail.sh" rss)
    printf '%s{"engine":"%s","inference":"%s","serve_args":"%s","inferred_triples":%s,"rss_after_start":"%s","load":%s}\n' \
      "$sep" "$e" "$level" "$args --union-default-graph ds" "${inferred:-null}" "$rss" "$load" >>"$OUTD/levels.json.new"; sep=","
    if ! "$OLTP" run -engine "$e" -scenario users -inference "$level" -query "$EP/query" -update "$EP/update" -gsp "$EP/data" \
        -workloads "${WORKLOADS:-users-ro,users}" -clients "${USERS:-10,100,1000,2000,5000,10000}" -think "$THINK" \
        -pool "${POOL:-0}" -duration "${DUR:-30s}" -warmup "$WARM" -assets $A -docs $D -out "$OUTD/results.jsonl.new"; then
      echo "!!! users: load generator failed on $e ($level)"; failed=1
    fi
    echo "after: $("$V2/engines/tripletrail.sh" rss)"
    "$V2/engines/tripletrail.sh" stop >/dev/null 2>&1
    [ -n "${DROP_AFTER:-}" ] && rm -rf "${W:?}/tripletrail/users-$SIZE"
  done
done
echo "]" >>"$OUTD/levels.json.new"
mv "$OUTD/results.jsonl.new" "$OUTD/results.jsonl"
mv "$OUTD/levels.json.new" "$OUTD/levels.json"
BENCH_INFERENCE="per level: $(echo "${LEVELS:-none,rdfs,owl-rl}" | tr , ' ') (levels.json)" python3 "$V2/env.py" >"$OUTD/env.json"
python3 "$HERE/report.py" "$OUTD" || failed=1
exit $failed
