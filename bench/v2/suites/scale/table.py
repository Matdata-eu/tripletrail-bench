#!/usr/bin/env python3
"""The scale table (tripletrail-bench#75): writes the table of README.md in this folder from
bench/v2/results/dashboard/scale.csv (bench/v2/dashboard.py writes it).

    python3 bench/v2/suites/scale/table.py [scale.csv] [README.md]

Every number links the run that measured it. An engine that loaded another extract than most
did is marked †. Which results tag holds a run is looked up in git (`git tag --contains`
of the commit that added its manifest); a run in no tag yet says so.
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
V2 = os.path.dirname(os.path.dirname(HERE))
ENGINES = ["tripletrail", "qlever", "graphdb"]
NAMES = {"tripletrail": "TripleTrail", "qlever": "QLever", "graphdb": "GraphDB"}
# The sizes of the table: the dataset, its heading, and for a size without results what to say.
SIZES = [
    ("osm_benelux", "Benelux", None),
    ("osm_europe", "Europe", None),
    ("osm_planet", "Planet, 5B", "planned, Matdata-eu/tripletrail#1040"),
]
ITEMS = [("load", "Load"), ("disk", "On disk"), ("rss_after_start", "Memory after start")]
QUERY_NAMES = {
    "osm_station_admin": "station-admin", "osm_track_landuse": "track-landuse",
    "osm_track_track_5m": "track-track 5 m", "scale_building_kinds": "building kinds",
    "scale_class_counts": "class counts", "scale_label_lookup": "label lookup",
    "scale_named_stations": "named stations",
}
START = "<!-- scale table: written by table.py, do not edit by hand -->"
END = "<!-- end of the scale table -->"


def number(v, unit):
    """A number as the table writes it: no decimals from 100, one from 10, two below."""
    if v in ("", None):
        return None
    x = float(v)
    d = 0 if x >= 100 else 1 if x >= 10 else 2
    return f"{x:,.{d}f} {unit}"


def triples(n):
    n = int(n)
    return f"{n / 1e9:.1f}B" if n >= 1e9 else f"{round(n / 1e6)}M" if n >= 1e6 else f"{n:,}"


def link(text, url):
    """`text` linking `url`, or plain when no run manifest names one."""
    return f"[{text}]({url})" if url else text


def tags_of(run, repo):
    """The tags that hold the manifest of `run` (runs/<run>.json), oldest first; None when git
    does not know the commit that added it (a shallow clone)."""
    path = os.path.relpath(os.path.join(V2, "results", "runs", f"{run}.json"), repo)
    try:
        added = subprocess.run(["git", "-C", repo, "log", "--diff-filter=A", "--format=%H", "--", path],
                               capture_output=True, text=True, check=True).stdout.split()
        if not added:
            return None
        out = subprocess.run(["git", "-C", repo, "tag", "--contains", added[-1], "--sort=creatordate"],
                             capture_output=True, text=True, check=True).stdout.split()
        return out
    except (OSError, subprocess.CalledProcessError):
        return None


def table(rows, tags=lambda run: []):
    """The Markdown of the scale table from the rows of scale.csv."""
    by = {}
    for r in rows:
        by.setdefault((r["dataset"], r["engine"]), []).append(r)
    cols = []  # (dataset, engine or None, heading)
    for ds, label, missing in SIZES:
        engines = [e for e in ENGINES if (ds, e) in by]
        if not engines:
            cols.append((ds, None, f"{label}: {missing or 'no tagged run yet'}"))
            continue
        # The size: the triples of the extract most engines loaded.
        n = next((r["triples"] for e in engines for r in by[(ds, e)] if r["other_extract"] != "yes"),
                 by[(ds, engines[0])][0]["triples"])
        for e in engines:
            other = any(r["other_extract"] == "yes" for r in by[(ds, e)])
            cols.append((ds, e, f"{label} {triples(n)}: {NAMES[e]}{' †' if other else ''}"))

    def cell(ds, e, item):
        if e is None:
            return "–"
        r = next((r for r in by[(ds, e)] if r["item"] == item), None)
        if r is None:
            return "not run"
        if r["unit"] == "ms":
            if r["status"] != "ok":
                return link(r["status"], r["run_url"])
            warm, cold = number(r["warm"], ""), number(r["cold"], "")
            return link(f"{warm.strip()} / {cold.strip() if cold else '–'}", r["run_url"])
        v = number(r["warm"], r["unit"])
        return link(v, r["run_url"]) if v else "–"

    lines = ["| | " + " | ".join(h for _, _, h in cols) + " |", "|---|" + "---:|" * len(cols)]
    for item, label in ITEMS:
        lines.append(f"| {label} | " + " | ".join(cell(ds, e, item) for ds, e, _ in cols) + " |")
    queries = []
    for r in rows:
        if r["unit"] == "ms" and r["item"] not in [q for q, _ in queries]:
            queries.append((r["item"], r["family"]))
    queries.sort(key=lambda q: q[1])
    for q, fam in queries:
        lines.append(f"| {QUERY_NAMES.get(q, q)}, warm / cold ms | " +
                     " | ".join(cell(ds, e, q) for ds, e, _ in cols) + " |")

    def run_cell(ds, e):
        if e is None:
            return "–"
        r = by[(ds, e)][0]
        if not r["run"]:
            return "no run manifest"
        t = tags(r["run"])
        where = "" if t is None else f", tag `{t[0]}`" if t else ", no results tag yet"
        return f"[{r['run']}]({r['run_url']}) at [{r['commit']}](https://github.com/Matdata-eu/tripletrail/commit/{r['commit']}){where}"

    lines.append("| Run | " + " | ".join(run_cell(ds, e) for ds, e, _ in cols) + " |")
    return "\n".join(lines) + "\n"


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(V2, "results", "dashboard", "scale.csv")
    readme = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "README.md")
    rows = list(csv.DictReader(open(src, encoding="utf-8")))
    repo = os.path.dirname(os.path.dirname(V2))
    text = open(readme, encoding="utf-8").read()
    new = f"{START}\n\n{table(rows, lambda run: tags_of(run, repo))}\n{END}"
    text, n = re.subn(re.escape(START) + r".*?" + re.escape(END), lambda _: new, text, flags=re.S)
    if not n:
        sys.exit(f"{readme} has no scale table markers")
    open(readme, "w", encoding="utf-8").write(text)
    print(f"scale table written to {readme}")


if __name__ == "__main__":
    main()
