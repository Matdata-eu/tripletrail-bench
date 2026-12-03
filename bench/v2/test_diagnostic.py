#!/usr/bin/env python3
"""Tests of diagnostic.py (tripletrail-bench#156): a diagnostic run's files leave the published
results, and the dashboard, as they were.

  python3 bench/v2/test_diagnostic.py
"""
import filecmp
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import diagnostic  # noqa: E402

RUN = "99999999999"


class Marker(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def profile(self, text):
        path = os.path.join(self.dir, "p.txt")
        with open(path, "w") as f:
            f.write(text)
        return path

    def test_the_marker_is_a_line_of_its_own(self):
        self.assertTrue(diagnostic.marked(self.profile("# diagnostic\nscale osm_europe\n")))
        self.assertTrue(diagnostic.marked(self.profile("# about it\n#  Diagnostic  \nv2 small\n")))
        self.assertFalse(diagnostic.marked(self.profile("# One diagnostic job\nv2 small\n")))
        self.assertFalse(diagnostic.marked(self.profile("v2 small # diagnostic\n")))
        self.assertFalse(diagnostic.marked(os.path.join(self.dir, "none.txt")))

    def test_the_diagnostic_profiles_are_marked(self):
        for name in ("landuse-340", "landuse-340-confirm"):
            self.assertTrue(diagnostic.marked(os.path.join(HERE, "profiles", name + ".txt")), name)
        for name in ("full", "scale", "dashboard"):
            self.assertFalse(diagnostic.marked(os.path.join(HERE, "profiles", name + ".txt")), name)


class Move(unittest.TestCase):
    """A copy of the repository's results, then a diagnostic run's files over them, as the
    collect job extracts them: the newest manifest, and results over the published ones."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.cwd = os.getcwd()
        os.chdir(self.dir)
        shutil.copytree(os.path.join(HERE, "results"), diagnostic.RESULTS)
        self.dashboard("before")
        runs = os.path.join(diagnostic.RESULTS, "runs")
        latest = sorted(f for f in os.listdir(runs) if f[0].isdigit() and f.endswith(".json"))[-1]
        with open(os.path.join(runs, latest)) as f:
            manifest = json.load(f)
        manifest.update(run=RUN, started="2099-01-01T00:00:00+00:00", commit="f" * 40)
        manifest["env"]["tripletrail_commit"] = "f" * 40
        self.files = [os.path.join(runs, RUN + ".json"), os.path.join(runs, RUN + ".log")]
        with open(self.files[0], "w") as f:
            json.dump(manifest, f)
        with open(self.files[1], "w") as f:
            f.write("the run's log\n")
        result = os.path.join(diagnostic.RESULTS, "osm_europe", "tripletrail", "osm_track_landuse.json")
        with open(result) as f:
            data = json.load(f)
        with open(result, "w") as f:
            json.dump({**data, "diagnostic": True, "runs": []}, f)
        self.files.append(result)
        self.original = os.path.join(HERE, "results", "osm_europe", "tripletrail", "osm_track_landuse.json")

    def tearDown(self):
        os.chdir(self.cwd)
        shutil.rmtree(self.dir)

    def dashboard(self, name):
        subprocess.run([sys.executable, os.path.join(HERE, "dashboard.py"), diagnostic.RESULTS, name],
                       check=True, capture_output=True)
        return name

    def same(self, a, b):
        files = sorted(os.listdir(a))
        match, mismatch, errors = filecmp.cmpfiles(a, b, files, shallow=False)
        return not mismatch and not errors and sorted(os.listdir(b)) == files

    def test_without_the_move_the_run_changes_the_dashboard(self):
        self.assertFalse(self.same("before", self.dashboard("after")))

    def test_moved_files_leave_the_results_and_the_dashboard_as_they_were(self):
        # The run wrote over a published result: the collect job checks out main's again.
        moved = diagnostic.move(RUN, self.files, "scale osm_europe")
        shutil.copy(self.original, self.files[2])
        home = os.path.join(diagnostic.DIAGNOSTICS, RUN)
        self.assertEqual(sorted(moved), sorted([
            os.path.join(home, "runs", RUN + ".json"),
            os.path.join(home, "runs", RUN + ".log"),
            os.path.join(home, "osm_europe", "tripletrail", "osm_track_landuse.json"),
        ]))
        with open(os.path.join(home, "osm_europe", "tripletrail", "osm_track_landuse.json")) as f:
            self.assertTrue(json.load(f)["diagnostic"])
        with open(os.path.join(home, "README.md")) as f:
            self.assertIn("scale osm_europe", f.read())
        self.assertFalse(os.path.exists(self.files[0]))
        self.assertTrue(self.same("before", self.dashboard("after")))

    def test_only_files_under_the_results_move(self):
        with self.assertRaises(ValueError):
            diagnostic.move(RUN, self.files + ["site/summary.py"])
        with self.assertRaises(ValueError):
            diagnostic.move(RUN, [diagnostic.RESULTS + "/../diagnostic.py"])
        with self.assertRaises(ValueError):
            diagnostic.move("../x", self.files)
        with self.assertRaises(ValueError):
            diagnostic.move("..", self.files)
        self.assertTrue(all(os.path.exists(f) for f in self.files))


if __name__ == "__main__":
    unittest.main()
