#!/usr/bin/env bash
# GraphDB for the cost of validating a write (updates.py calls it):
#
#   graphdb_update.sh <base.nt> <sample.nt> <shapes.ttl> <report dir>
#
# Starts the GraphDB image with an empty SHACL repository (graphdb-repo.ttl), adds the shapes,
# then the base data in a transaction with validation disabled (RDF4J's transaction setting
# ValidationApproach=Disabled), then one transaction that inserts the sample and one that deletes
# it, each validated by GraphDB at its commit (what the transaction changed). A refused insert is
# rolled back and the sample added without validation, so the delete has it to remove. Writes
# "insert ..." and "delete ..." lines to standard error, as rdf4j/Validate.java's update mode
# does (a refused write's report goes to <report dir>/graphdb.<insert|delete>.report.ttl), and the
# container's peak memory. Env as graphdb_validate.sh.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
. "$HERE/../../versions.env"
IMAGE=${GRAPHDB_IMAGE:-mirror.gcr.io/ontotext/graphdb:$GRAPHDB_VERSION}
HEAP=${GRAPHDB_HEAP:-8g}
LIC=(); LIC_OPT=""
if [ -n "${GRAPHDB_LICENSE:-}" ]; then
  LIC=(-v "$(realpath "$GRAPHDB_LICENSE"):/opt/graphdb/license/graphdb.license:ro")
  LIC_OPT=" -Dgraphdb.license.file=/opt/graphdb/license/graphdb.license"
elif [ "$(echo "${IMAGE##*:}" | cut -d. -f1)" -ge 11 ] 2>/dev/null; then
  echo "GraphDB ${IMAGE##*:} needs a licence file: set GRAPHDB_LICENSE (README, Engine versions)" >&2; exit 2
fi
NAME=shacl-graphdb
PORT=${GRAPHDB_PORT:-7201}
REPO=http://localhost:$PORT/repositories/shacl
BASE=$(realpath "$1") SAMPLE=$(realpath "$2") SHAPES=$(realpath "$3") REPORTS=$(realpath "$4")
NT=application/n-triples
DISABLED='transaction-setting__org.eclipse.rdf4j.sail.shacl.ShaclSail.TransactionSettings.ValidationApproach=Disabled'

docker rm -f $NAME >/dev/null 2>&1 || true
docker run -d --name $NAME -p $PORT:7200 "${LIC[@]}" \
  -e GDB_JAVA_OPTS="-Xms$HEAP -Xmx$HEAP -Xss${JAVA_STACK:-1g}$LIC_OPT" "$IMAGE" >/dev/null
# The container's peak memory, also when a step fails; then the container goes.
finish() {
  peak=$(docker exec $NAME sh -c 'cat /sys/fs/cgroup/memory.peak 2>/dev/null ||
    cat /sys/fs/cgroup/memory/memory.max_usage_in_bytes 2>/dev/null || echo 0' 2>/dev/null || echo 0)
  echo "graphdb: container peak memory $peak bytes" >&2
  docker rm -f $NAME >/dev/null 2>&1 || true
}
trap finish EXIT
for _ in $(seq 1 300); do curl -sf "http://localhost:$PORT/rest/repositories" >/dev/null 2>&1 && break; sleep 1; done
curl -sSf -X POST "http://localhost:$PORT/rest/repositories" -F "config=@$HERE/graphdb-repo.ttl" >/dev/null || exit 2
curl -sSf -X POST "$REPO/statements?context=%3Chttp%3A%2F%2Frdf4j.org%2Fschema%2Frdf4j%23SHACLShapeGraph%3E" \
  -H "Content-Type: text/turtle" --data-binary "@$SHAPES" >/dev/null || { echo "graphdb: adding the shapes failed" >&2; exit 2; }

begin() {  # a transaction's URL; $1 = extra query parameters
  curl -sSf -D - -o /dev/null -X POST "$REPO/transactions${1:+?$1}" | tr -d '\r' | sed -n 's/^[Ll]ocation: //p'
}
now() { date +%s.%N; }

t0=$(now)
tx=$(begin "$DISABLED")
curl -sSf -X PUT "$tx?action=ADD" -H "Content-Type: $NT" -T "$BASE" >/dev/null || { echo "graphdb: loading the data failed" >&2; exit 2; }
curl -sSf -X PUT "$tx?action=COMMIT" >/dev/null || { echo "graphdb: loading the data failed" >&2; exit 2; }
echo "loaded the data without validation in $(echo "$(now) - $t0" | bc) s" >&2

validated() {  # $1 = insert or delete; returns 1 when GraphDB refused the transaction
  local action=ADD body code s n
  [ "$1" = delete ] && action=DELETE
  body=$(mktemp)
  t0=$(now)
  tx=$(begin "")
  curl -sSf -X PUT "$tx?action=$action" -H "Content-Type: $NT" --data-binary "@$SAMPLE" >/dev/null
  code=$(curl -s -o "$body" -w '%{http_code}' -X PUT "$tx?action=COMMIT" -H "Accept: text/turtle")
  s=$(echo "$(now) - $t0" | bc)
  if [ "$code" = 200 ] || [ "$code" = 204 ]; then
    echo "$1 conforms in $s s" >&2; rm -f "$body"; return 0
  fi
  if ! grep -q ValidationReport "$body"; then
    echo "graphdb: the $1 failed (HTTP $code)" >&2; head -c 2000 "$body" >&2; rm -f "$body"; exit 2
  fi
  curl -s -o /dev/null -X DELETE "$tx" || true
  echo "$1 does not conform in $s s" >&2
  # The report, from its first @prefix on (GraphDB wraps it in an error message), for updates.py
  # to count; it holds RINF values, so it stays in the work directory and is deleted once counted.
  sed -n '/@prefix/,$p' "$body" >"$REPORTS/graphdb.$1.report.ttl"
  rm -f "$body"
  return 1
}

if ! validated insert; then
  tx=$(begin "$DISABLED")
  curl -sSf -X PUT "$tx?action=ADD" -H "Content-Type: $NT" --data-binary "@$SAMPLE" >/dev/null
  curl -sSf -X PUT "$tx?action=COMMIT" >/dev/null
fi
validated delete || true
