#!/bin/bash
# TripleTrail with tuning settings from the environment (tripletrail#347), for engines
# tripletrail-tune-a, -b and -c: the job variable TT_TUNE_<A|B|C> is a comma-separated list of
# NAME=VALUE, each exported as TRIPLETRAIL_NAME for the server, such as
# TT_TUNE_A=PARALLEL_ROWS=16384,CHUNKS_PER_THREAD=8. Same binary, store and port as
# tripletrail.sh, which does the work, as tripletrail-1t.sh. Diagnostic runs only.
slot=$1; shift
var="TT_TUNE_${slot^^}"
IFS=, read -ra settings <<<"${!var:-}"
for s in "${settings[@]}"; do
  case $s in
    [A-Z]*=*) export "TRIPLETRAIL_$s" ;;
    "") ;;
    *) echo "tripletrail-tune-$slot: not NAME=VALUE: $s" >&2; exit 2 ;;
  esac
done
exec "$(dirname "$0")/tripletrail.sh" "$@"
