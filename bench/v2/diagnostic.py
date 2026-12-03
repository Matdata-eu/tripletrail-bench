#!/usr/bin/env python3
"""Diagnostic benchmark runs (tripletrail-bench#156): runs made to look into one problem, never
published. Their files go to bench/v2/diagnostics/<run id>/ instead of bench/v2/results/, so
that runs.py, the suite reports, dashboard.py and site/summary.py never read them.

  diagnostic.py marked <profile.txt>
      exit 0 when the profile has a line "# diagnostic", 1 when not (or no such file)
  diagnostic.py move <run id> <file list> [title...]
      moves the files of the list (paths under bench/v2/results/, one per line, as the
      Benchmarks workflow's collect job lists them) to bench/v2/diagnostics/<run id>/, keeping
      their paths under results/, and writes a README.md there

Paths are relative to the current directory (the repository's root in the workflow).
"""
import os
import re
import shutil
import sys

RESULTS = "bench/v2/results"
DIAGNOSTICS = "bench/v2/diagnostics"
MARKER = re.compile(r"^#\s*diagnostic\s*$", re.IGNORECASE)


def marked(profile):
    """Whether `profile` has the marker line "# diagnostic"."""
    try:
        with open(profile) as f:
            return any(MARKER.match(line.strip()) for line in f)
    except OSError:
        return False


def move(run, files, title=""):
    """Moves `files` (under RESULTS) to DIAGNOSTICS/<run>/, with a README. Answers the paths
    they now have. A path outside RESULTS is an error: nothing is moved then."""
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", run):
        raise ValueError(f"not a run id: {run!r}")
    prefix = RESULTS + "/"
    outside = [f for f in files if not f.startswith(prefix) or ".." in f.split("/")]
    if outside:
        raise ValueError(f"not under {RESULTS}: {', '.join(outside)}")
    home = os.path.join(DIAGNOSTICS, run)
    os.makedirs(home, exist_ok=True)
    moved = []
    for f in files:
        to = os.path.join(home, f[len(prefix):])
        os.makedirs(os.path.dirname(to), exist_ok=True)
        shutil.move(f, to)
        moved.append(to)
    with open(os.path.join(home, "README.md"), "w") as out:
        out.write(f"# Diagnostic run {run}\n\n")
        if title:
            out.write(f"{title}\n\n")
        out.write(
            "Not a published result, and kept outside `bench/v2/results/` so that `runs.py`, "
            "`dashboard.py` and the suite reports never read it (tripletrail-bench#156). The "
            "files keep their paths under `results/`; the run's manifest and log are under "
            "`runs/`.\n")
    return moved


def main(argv):
    if len(argv) >= 2 and argv[0] == "marked":
        return 0 if marked(argv[1]) else 1
    if len(argv) >= 3 and argv[0] == "move":
        with open(argv[2]) as f:
            files = [line.strip() for line in f if line.strip()]
        for path in move(argv[1], files, " ".join(argv[3:])):
            print(path)
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
