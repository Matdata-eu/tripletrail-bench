#!/usr/bin/env python3
"""Print the machine and software versions of a benchmark run as JSON."""
import json
import os
import platform
import subprocess
import sys


def out(*cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        return (r.stdout.strip() or r.stderr.strip())[-400:]
    except Exception as e:  # noqa: BLE001
        return f"n/a ({e})"


# The engine versions of versions.env (tripletrail-bench#140), unless the environment overrides one,
# as in the engine scripts. QLever publishes no releases; its image is pinned to one build (#99).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from check_versions import read as read_versions  # noqa: E402
V = {**read_versions(), **{k: v for k, v in os.environ.items() if k in read_versions()}}
QLEVER_IMAGE = "mirror.gcr.io/adfreiburg/qlever:" + V["QLEVER_BUILD"]


def image(ref, base=None):
    """What `docker image inspect` says of an engine image: its id, tags and registry digests;
    "not pulled" when neither the name nor its docker.io fallback is here. base: the image a
    locally built one (maplib's) starts from, recorded as well."""
    names = [ref]
    registry, _, path = ref.partition("/")
    if registry == "mirror.gcr.io":
        names.append("docker.io/" + path)
    rec = {"ref": ref, "id": "not pulled"}
    for n in names:
        # The plain JSON, not a --format template: the Docker CLI on the ccx43 runners failed
        # `{{join .RepoTags ","}}` with "wrong type for value" for every image (tripletrail-bench#133).
        try:
            r = subprocess.run(["docker", "image", "inspect", n],
                               capture_output=True, text=True, timeout=60)
        except Exception as e:  # noqa: BLE001
            rec["id"] = f"n/a ({e})"
            break
        if r.returncode == 0 and r.stdout.strip():
            try:
                i = json.loads(r.stdout)[0]
                rec = {"ref": n, "id": i["Id"], "tags": i.get("RepoTags") or [],
                       "digests": i.get("RepoDigests") or []}
            except (ValueError, LookupError, TypeError) as e:
                rec["id"] = f"n/a (docker image inspect: {e})"
            break
        if "No such image" not in r.stderr:
            rec["id"] = f"n/a ({r.stderr.strip()[-200:]})"
            break
    if base:
        rec["base"] = image(base)
    return rec


def postgis_server():
    dsn = os.environ.get("PG_DSN_BASE", "host=/var/run/postgresql user=postgres")
    try:
        r = subprocess.run(["psql", f"{dsn} dbname=postgres connect_timeout=5", "-Atc",
                            "SELECT version() || ' | ' || string_agg(name || ' ' || default_version, ', ' ORDER BY name) "
                            "FROM pg_available_extensions WHERE name IN ('postgis', 'pgrouting')"],
                           capture_output=True, text=True, timeout=30)
    except Exception as e:  # noqa: BLE001
        return f"n/a ({e})"
    if r.returncode == 0:
        return r.stdout.strip()[-600:]
    # no server up
    return f"n/a ({r.stderr.strip()[-200:]})"


def budget(here):
    try:
        r = subprocess.run(["bash", os.path.join(here, "engines", "budget.sh"), "json"],
                           capture_output=True, text=True, timeout=60)
        return json.loads(r.stdout)
    except Exception as e:  # noqa: BLE001
        return f"n/a ({e})"


def main():
    cpu = ""
    try:
        for line in open("/proc/cpuinfo"):
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    mem = ""
    try:
        mem = open("/proc/meminfo").readline().split(":", 1)[1].strip()
    except OSError:
        pass
    here = os.path.dirname(os.path.abspath(__file__))
    env = {
        "cpu": cpu, "cpus": os.cpu_count(), "memory": mem, "kernel": platform.release(),
        "disk_free": out("df", "-h", here),
        "tripletrail_commit": out("git", "-C", os.environ.get("TRIPLETRAIL_SRC", os.path.join(here, "../../core")), "rev-parse", "HEAD"),
        "bench_commit": out("git", "-C", here, "rev-parse", "HEAD"),
        "postgres": out("psql", "--version"),
        # from the packages, so the server need not run
        "postgis": out("dpkg-query", "-W", "-f", "${Package} ${Version}\\n", "postgresql-16-postgis-3",
                       "postgresql-16-pgrouting"),
        # the versions of PostgreSQL, PostGIS and pgRouting the server offers, when one is up
        "postgis_server": postgis_server(),
        "docker": out("docker", "version", "--format", "{{.Server.Version}}"),
        # Each engine image's id, tag and registry digest (tripletrail-bench#99). The engine
        # scripts pull mirror.gcr.io images from docker.io when the mirror has no copy, so both
        # names are looked up.
        # what the GraphDB licence allows (versions.env GRAPHDB_NOTE), shown with its version
        "graphdb_note": V.get("GRAPHDB_NOTE", ""),
        "graphdb_image": image(os.environ.get("GRAPHDB_IMAGE", "mirror.gcr.io/ontotext/graphdb:" + V["GRAPHDB_VERSION"])),
        "qlever_image": image(os.environ.get("QLEVER_IMAGE", QLEVER_IMAGE)),
        "oxigraph_image": image(os.environ.get("OXIGRAPH_IMAGE", "ghcr.io/oxigraph/oxigraph:" + V["OXIGRAPH_VERSION"])),
        # bench.sh's PostGIS container, on a machine without a local cluster
        "postgis_image": image(os.environ.get("POSTGIS_IMAGE", "mirror.gcr.io/pgrouting/pgrouting:" + V["POSTGIS_TAG"])),
        "maplib_image": image("bench-maplib:" + V["MAPLIB_VERSION"],
                              os.environ.get("MAPLIB_PY_IMAGE", "mirror.gcr.io/library/python:3.12-slim")),
        # used only by hosts without java (engines/jena.sh) and by BSBM's tools
        "java_image": image(os.environ.get("JENA_JAVA_IMAGE", "mirror.gcr.io/library/eclipse-temurin:21-jre")),
        # the last lines only: JAVA_TOOL_OPTIONS (proxy settings) is echoed first
        "java": "\n".join(out("java", "-version").splitlines()[-3:]),
        "jena_jar": os.path.basename(os.environ.get("JENA_JAR", f"jena-fuseki-geosparql-{V['JENA_VERSION']}.jar")),
        # What the engines inferred (tripletrail-bench#175): "none" for every suite but the users
        # suite, which sets BENCH_INFERENCE (its levels are in levels.json). None of the others
        # turns inference on: GraphDB's repositories use ruleset "empty", TripleTrail runs
        # without --rdfs or --owl-rl, and the other engines have no reasoner on.
        "inference": os.environ.get("BENCH_INFERENCE", "none"),
        # The memory and cores every engine was given (engines/budget.sh, #94).
        "budget": budget(here),
    }
    print(json.dumps(env, indent=1))


if __name__ == "__main__":
    main()
