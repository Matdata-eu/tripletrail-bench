#!/usr/bin/env python3
"""Compare the engine versions in versions.env with the latest upstream releases.

  check_versions.py            print a table; exit status 1 when a pin is behind upstream
  check_versions.py --markdown the same table in Markdown (the weekly workflow's issue body)
  check_versions.py --write    rewrite versions.env with the latest releases

The benchmarks always measure the latest release of every engine (tripletrail-bench#140). The
sources: PyPI (maplib), the GitHub container registry (Oxigraph), Maven Central (Jena), and
Docker Hub (GraphDB; pgrouting/pgrouting for PostGIS + pgRouting; QLever, which publishes no
releases, so its newest build is the commit-<id> tag that `latest` points at).

A newer major version can need changes in the engine's wrapper (engines/*.sh): run the engine's
suites locally before a paid run.
"""
import argparse
import json
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
VERSIONS = os.path.join(HERE, "versions.env")
# docker compose cannot read versions.env, so --write keeps its PostGIS image in step.
COMPOSE = os.path.join(HERE, "docker-compose.yml")
COMPOSE_IMAGE = re.compile(r"(image: pgrouting/pgrouting:)\S+")
LINE = re.compile(r'^: "\$\{(\w+):=(.*)\}"\s*$')
HOLD = re.compile(r"^#\s*hold\s+(\w+)\s+(\S+):\s*(.*)$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
UA = {"User-Agent": "tripletrail-bench-version-check"}


def read(path=VERSIONS):
    """NAME -> value of every `: "${NAME:=value}"` line."""
    pins = {}
    with open(path) as f:
        for line in f:
            m = LINE.match(line)
            if m:
                pins[m.group(1)] = m.group(2)
    return pins


def holds(path=VERSIONS):
    """NAME -> (prefix, reason) of every `# hold NAME <prefix>: <reason>` line."""
    out = {}
    with open(path) as f:
        for line in f:
            m = HOLD.match(line.strip())
            if m:
                out[m.group(1)] = (m.group(2), m.group(3))
    return out


def rewrite(text, new):
    """versions.env text with the values in `new` (NAME -> value) put in."""
    def sub(line):
        m = LINE.match(line)
        if not m or m.group(1) not in new:
            return line
        return f': "${{{m.group(1)}:={new[m.group(1)]}}}"\n'
    return "".join(sub(line) for line in text.splitlines(keepends=True))


def key(v):
    """Sort key of a dotted version: 0.24.0 > 0.9.1."""
    return tuple(int(x) for x in v.split("."))


def newest(tags, prefix=""):
    """The highest plain x.y.z tag that starts with prefix."""
    return max((t for t in tags if SEMVER.match(t) and t.startswith(prefix)), key=key)


def newest_postgis(tags, prefix=""):
    """The highest <PostgreSQL>-<PostGIS>-<pgRouting> tag of pgrouting/pgrouting that starts with
    prefix: newest pgRouting first, then PostGIS, then PostgreSQL."""
    full = re.compile(r"^(\d+)-(\d+\.\d+)-(\d+\.\d+\.\d+)$")
    return max((t for t in tags if full.match(t) and t.startswith(prefix)),
               key=lambda t: (key(full.match(t).group(3)), key(full.match(t).group(2)), int(full.match(t).group(1))))


def get(url, headers=None):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read().decode()


def hub_tags(repo):
    """Every tag of a Docker Hub repository, as (name, digest), newest first."""
    url = f"https://hub.docker.com/v2/repositories/{repo}/tags?page_size=100&ordering=last_updated"
    out = []
    while url and len(out) < 2000:
        d = json.loads(get(url))
        out += [(t["name"], t.get("digest")) for t in d["results"]]
        url = d.get("next")
    return out


def latest_maplib(prefix=""):
    return json.loads(get("https://pypi.org/pypi/maplib/json"))["info"]["version"]


def latest_oxigraph(prefix=""):
    token = json.loads(get("https://ghcr.io/token?scope=repository:oxigraph/oxigraph:pull"))["token"]
    tags = json.loads(get("https://ghcr.io/v2/oxigraph/oxigraph/tags/list?n=10000",
                          {"Authorization": f"Bearer {token}"}))["tags"]
    return newest(tags, prefix)


def latest_jena(prefix=""):
    meta = get("https://repo1.maven.org/maven2/org/apache/jena/jena-fuseki-geosparql/maven-metadata.xml")
    return re.search(r"<release>([^<]+)</release>", meta).group(1)


def jena_sha512(version):
    return get(f"https://archive.apache.org/dist/jena/binaries/apache-jena-{version}.tar.gz.sha512").split()[0]


def latest_graphdb(prefix=""):
    return newest((t for t, _ in hub_tags("ontotext/graphdb")), prefix)


def latest_postgis(prefix=""):
    return newest_postgis((t for t, _ in hub_tags("pgrouting/pgrouting")), prefix)


def latest_qlever(prefix=""):
    d = json.loads(get("https://hub.docker.com/v2/repositories/adfreiburg/qlever/tags/latest"))
    url = "https://hub.docker.com/v2/repositories/adfreiburg/qlever/tags?page_size=100&ordering=last_updated"
    for t in json.loads(get(url))["results"]:
        if t["name"].startswith("commit-") and t.get("digest") == d["digest"]:
            return t["name"]
    raise RuntimeError("no commit-<id> tag of adfreiburg/qlever matches `latest`")


ENGINES = [  # (label, versions.env name, latest())
    ("maplib", "MAPLIB_VERSION", latest_maplib),
    ("Oxigraph", "OXIGRAPH_VERSION", latest_oxigraph),
    ("Jena", "JENA_VERSION", latest_jena),
    ("GraphDB", "GRAPHDB_VERSION", latest_graphdb),
    ("PostGIS + pgRouting", "POSTGIS_TAG", latest_postgis),
    ("QLever", "QLEVER_BUILD", latest_qlever),
]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--markdown", action="store_true", help="print a Markdown table")
    ap.add_argument("--write", action="store_true", help="update versions.env to the latest releases")
    a = ap.parse_args()
    pins, held = read(), holds()
    rows, behind, errors = [], {}, False
    for label, name, latest in ENGINES:
        try:
            up = latest()
            target = latest(held[name][0]) if name in held else up
        except Exception as e:  # noqa: BLE001 - one unreachable registry must not hide the others
            up = target = f"n/a ({e})"
            errors = True
        if up.startswith("n/a"):
            state = "unknown"
        elif target != pins.get(name):
            state = "behind"
            behind[name] = target
        elif up != target:
            state = f"held at {held[name][0]}* ({held[name][1]})"
        else:
            state = "ok"
        rows.append((label, name, pins.get(name, "-"), up if target == up else f"{target} ({up} held)", state))
    if a.markdown:
        print("| Engine | versions.env | Pinned | Latest release | |\n|---|---|---|---|---|")
        for r in rows:
            print(f"| {r[0]} | `{r[1]}` | {r[2]} | {r[3]} | {'⚠ behind' if r[4] == 'behind' else r[4]} |")
    else:
        w = max(len(r[0]) for r in rows)
        for r in rows:
            print(f"{r[0]:<{w}}  {r[2]:<20} latest {r[3]:<20} {r[4]}")
    if a.write and behind:
        if "JENA_VERSION" in behind:
            behind["JENA_DIST_SHA512"] = jena_sha512(behind["JENA_VERSION"])
        with open(VERSIONS) as f:
            text = f.read()
        with open(VERSIONS, "w") as f:
            f.write(rewrite(text, behind))
        if "POSTGIS_TAG" in behind:
            with open(COMPOSE) as f:
                text = f.read()
            with open(COMPOSE, "w") as f:
                f.write(COMPOSE_IMAGE.sub(lambda m: m.group(1) + behind["POSTGIS_TAG"], text))
        print(f"updated {', '.join(sorted(behind))} in {VERSIONS}", file=sys.stderr)
        return 0
    return 1 if behind or errors else 0


if __name__ == "__main__":
    sys.exit(main())
