#!/bin/bash
# Run one general benchmark suite on several engines, one engine at a time, and write its report.
#   run_suite.sh bsbm <products> [engine...]          e.g. run_suite.sh bsbm 28480
#   run_suite.sh sparqloscope <dataset> [engine...]   bsbm-<products> | rinf-<code> | dblp
#   run_suite.sh trainmarks <scale> [engine...]       medium | large | xlarge
#   run_suite.sh updates <dataset> [engine...]        bsbm-<products> | rinf-<code> | any $BENCH_WORK/data/<name>.nt
#   run_suite.sh shacl <dataset> [engine...]          rinf-<code> | rinf-all (engines: tripletrail jena topbraid graphdb rdf4j pyshacl)
#   run_suite.sh rinfshapes <dataset> [engine...]     rinf-all | rinf-<code> (engines: tripletrail oxigraph qlever jena graphdb)
#   run_suite.sh watdiv <dataset> [engine...]         10M | 100M (WatDiv scale factor 100 | 1000)
# Default engines: tripletrail oxigraph qlever jena graphdb maplib (updates: no qlever, no maplib). Datasets are generated or downloaded
# on first use (into $BENCH_WORK/data, never into git). DROP_AFTER=1 deletes each engine's store
# after its run (needed for dblp on a 300 GB disk). Never run in CI on pull requests: see
# README.md (manual workflow .github/workflows/bench-suites.yml).
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
V2=$(dirname "$HERE")
W=${BENCH_WORK:-$V2/work}
SUITE=$1; DS=$2; shift 2
DEFAULT="tripletrail oxigraph qlever jena graphdb maplib"
[ "$SUITE" = updates ] && DEFAULT="tripletrail oxigraph jena graphdb"
[ "$SUITE" = shacl ] && DEFAULT="tripletrail jena topbraid graphdb rdf4j pyshacl"
[ "$SUITE" = rinfshapes ] && DEFAULT="tripletrail oxigraph qlever jena graphdb"
ENGINES=${*:-$DEFAULT}
# SHACL_SKIP (a profile line's KEY=VALUE, such as GraphDB on all of RINF): engines left out.
# Out of the default set too, so a run of the profile still counts as one of the default engines
# (ENV_FILE below); run_shacl.py records each as skipped with the reason.
for x in ${SHACL_SKIP:-}; do
  ENGINES=$(echo " $ENGINES " | sed "s/ $x / /; s/^ *//; s/ *$//")
  DEFAULT=$(echo " $DEFAULT " | sed "s/ $x / /; s/^ *//; s/ *$//")
done
ALL="tripletrail tripletrail-ids tripletrail-1t tripletrail-tune-a tripletrail-tune-b tripletrail-tune-c oxigraph qlever jena graphdb maplib postgis"
# The general suites need no spatial index.
export GRAPHDB_NO_GEO=1
mkdir -p "$V2/results/$SUITE"
# A run of some engines only (say, one engine added later) keeps its environment apart, so the
# dataset's env file still describes the run that the other engines' numbers come from.
ENV_FILE="$V2/results/$SUITE/env-$DS.json"
[ "$ENGINES" = "$DEFAULT" ] || ENV_FILE="$V2/results/$SUITE/env-$DS.only-$(echo $ENGINES | tr ' ' '-').json"
python3 "$V2/env.py" >"$ENV_FILE"
stop_all() { for x in $ALL; do "$V2/engines/$x.sh" stop >/dev/null 2>&1; done; sync; }

case $SUITE in
  bsbm)
    [ -f "$W/data/bsbm-$DS.nt" ] || "$HERE/bsbm/bsbm.sh" generate "$DS" ;;
  sparqloscope)
    case $DS in
      bsbm-*) [ -f "$W/data/$DS.nt" ] || "$HERE/bsbm/bsbm.sh" generate "${DS#bsbm-}" ;;
      rinf-*) [ -f "$W/data/$DS.nt" ] || python3 "$HERE/data/fetch_rinf.py" "${DS#rinf-}" ;;
      dblp) "$HERE/data/fetch_dblp.sh" ;;
    esac
    if [ ! -f "$HERE/sparqloscope/benchmarks/$DS.benchmark.tsv" ] && [ "$DS" != dblp ]; then
      stop_all; "$V2/engines/qlever.sh" load "$DS" && python3 "$HERE/sparqloscope/run_sparqloscope.py" generate --dataset "$DS"
    fi ;;
  trainmarks)
    [ -f "$W/data/trainmarks-$DS.nt" ] || python3 "$HERE/trainmarks/run_trainmarks.py" generate ;;
  updates)
    case $DS in
      bsbm-*) [ -f "$W/data/$DS.nt" ] || "$HERE/bsbm/bsbm.sh" generate "${DS#bsbm-}" ;;
      rinf-*) [ -f "$W/data/$DS.nt" ] || python3 "$HERE/data/fetch_rinf.py" "${DS#rinf-}" ;;
    esac
    python3 "$HERE/updates/run_updates.py" generate --source "$DS" || exit 1 ;;
  shacl)
    # setup makes a venv with rdflib and pySHACL; the suite then runs in it.
    python3 "$HERE/shacl/run_shacl.py" setup || exit 1
    SHPY=$W/shacl-engines/py/bin/python3 ;;
  watdiv)
    case $DS in 10M|100M) ;; *) echo "watdiv runs on 10M or 100M" >&2; exit 2 ;; esac
    [ -f "$W/data/watdiv-$DS.nt" ] && [ -f "$W/watdiv/watdiv-$DS.queries.json" ] \
      || python3 "$HERE/watdiv/run_watdiv.py" generate --dataset "$DS" || exit 1 ;;
  rinfshapes)
    case $DS in
      rinf-*) [ -f "$W/data/$DS.nt" ] || python3 "$HERE/data/fetch_rinf.py" "${DS#rinf-}" || exit 1 ;;
      *) echo "rinfshapes runs on rinf-all or rinf-<code>" >&2; exit 2 ;;
    esac
    # No spatial queries: QLever skips its geometry preprocessing, which asserts on some RINF WKT.
    export QLEVER_NO_GEO=1
    # The engines load a copy without the triples some of them cannot load (rinfshapes-<code>).
    [ -f "$W/data/rinfshapes-${DS#rinf-}.nt" ] || python3 "$HERE/rinfshapes/run_rinfshapes.py" prepare --dataset "$DS" || exit 1 ;;
  *) echo "unknown suite $SUITE" >&2; exit 2 ;;
esac

for e in $ENGINES; do
  stop_all
  echo "=== $SUITE $DS on $e ($(date -Is))"
  case $SUITE in
    bsbm) python3 "$HERE/bsbm/run_bsbm.py" run --products "$DS" --engine "$e" ;;
    sparqloscope) python3 "$HERE/sparqloscope/run_sparqloscope.py" run --dataset "$DS" --engine "$e" ;;
    trainmarks) python3 "$HERE/trainmarks/run_trainmarks.py" run --scale "$DS" --engine "$e" ;;
    updates) python3 "$HERE/updates/run_updates.py" run --source "$DS" --engine "$e" ;;
    # run_shacl.py prints "!!! " itself for a profile an engine fails on.
    # Seeded violations (recall and precision) on the datasets in SHACL_INJECT, Norway by default.
    shacl) "$SHPY" "$HERE/shacl/run_shacl.py" run --dataset "$DS" --engine "$e"; rc=$?
      case " ${SHACL_INJECT-rinf-0076} " in
        *" $DS "*) "$SHPY" "$HERE/shacl/run_shacl.py" inject --dataset "$DS" --engine "$e" \
          || echo "!!! $SUITE $DS injected violations failed on $e" ;;
      esac
      # The cost of validating a write (store engines) on the datasets in SHACL_UPDATE.
      case " ${SHACL_UPDATE-rinf-0076} " in
        *" $DS "*) case $e in tripletrail|graphdb|rdf4j)
          "$SHPY" "$HERE/shacl/run_shacl.py" update --dataset "$DS" --engine "$e" \
            || echo "!!! $SUITE $DS validating a write failed on $e" ;;
        esac ;;
      esac
      (exit $rc) ;;
    rinfshapes) python3 "$HERE/rinfshapes/run_rinfshapes.py" run --dataset "$DS" --engine "$e" ;;
    watdiv) python3 "$HERE/watdiv/run_watdiv.py" run --dataset "$DS" --engine "$e" ;;
  esac || echo "!!! $SUITE $DS failed on $e"
  "$V2/engines/$e.sh" stop >/dev/null 2>&1
  if [ -n "${DROP_AFTER:-}" ]; then
    case $SUITE in bsbm) d=bsbm-$DS ;; trainmarks) d=trainmarks-$DS ;; watdiv) d=watdiv-$DS ;; updates) d=updates-$DS ;; rinfshapes) d=rinfshapes-${DS#rinf-} ;; *) d=$DS ;; esac
    # tripletrail-ids and tripletrail-1t keep their store in tripletrail's directory (engines/).
    s=$e; case $e in tripletrail-*) s=tripletrail ;; esac
    rm -rf "${W:?}/$s/$d"
  fi
done
case $SUITE in
  bsbm) python3 "$HERE/bsbm/run_bsbm.py" report ;;
  sparqloscope) python3 "$HERE/sparqloscope/run_sparqloscope.py" report ;;
  trainmarks) python3 "$HERE/trainmarks/run_trainmarks.py" report ;;
  updates) python3 "$HERE/updates/run_updates.py" report ;;
  shacl) python3 "$HERE/shacl/run_shacl.py" report ;;
  rinfshapes) python3 "$HERE/rinfshapes/run_rinfshapes.py" report ;;
  watdiv) python3 "$HERE/watdiv/run_watdiv.py" report ;;
esac
# Again now that the engines' images are pulled (the first capture runs before, on a fresh server).
python3 "$V2/env.py" >"$ENV_FILE"
echo "=== done ($(date -Is))"
