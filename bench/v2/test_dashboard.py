#!/usr/bin/env python3
"""Tests of runs.py's extract and dashboard.py's provenance (tripletrail-bench#95).

  python3 bench/v2/test_dashboard.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dashboard  # noqa: E402

SHA = "0123456789ab" + "c" * 52


def manifest(path, run, started, jobs):
    with open(path, "w") as f:
        json.dump({"run": run, "started": started, "machine": "ccx43", "commit": "abcdef0",
                   "env": {"cpus": 16}, "jobs": jobs}, f)


class Extract(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, "runs"))

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_a_scale_job_records_its_extract(self):
        data = os.path.join(self.dir, "data.json")
        with open(data, "w") as f:
            json.dump({"source": "europe-latest.osm.pbf", "source_url": "https://x/europe-latest.osm.pbf",
                       "source_sha256": SHA, "source_date": "2026-11-28T21:21:02Z", "triples": 1000}, f)
        m = os.path.join(self.dir, "runs", "1.json")
        manifest(m, "1", "2026-11-29T00:00:00+00:00", [])
        subprocess.run([sys.executable, os.path.join(HERE, "runs.py"), "job", m, "--suite", "scale",
                        "--dataset", "osm_europe", "--engines", "tripletrail qlever", "--status", "ok",
                        "--seconds", "1", "--extract", data], check=True)
        [job] = json.load(open(m))["jobs"]
        self.assertEqual(job["extract"], {"source": "europe-latest.osm.pbf", "url": "https://x/europe-latest.osm.pbf",
                                          "sha256": SHA, "date": "2026-11-28T21:21:02Z", "triples": 1000})

    def test_provenance_keeps_runs_on_other_extracts_apart(self):
        job = {"suite": "scale", "dataset": "osm_europe", "status": "ok"}
        manifest(os.path.join(self.dir, "runs", "1.json"), "1", "2026-11-21T00:00:00+00:00",
                 [dict(job, engines=["qlever"], extract={"sha256": "a" * 64})])
        manifest(os.path.join(self.dir, "runs", "2.json"), "2", "2026-11-28T00:00:00+00:00",
                 [dict(job, engines=["tripletrail"], extract={"sha256": SHA})])
        rows = [r for r in dashboard.provenance(self.dir) if r[0] == "scale"]
        self.assertEqual(sorted((r[6], r[8], r[9]) for r in rows),
                         [("qlever", "1", "a" * 12), ("tripletrail", "2", SHA[:12])])

    def test_a_job_without_an_extract_has_an_empty_one(self):
        manifest(os.path.join(self.dir, "runs", "1.json"), "1", "2026-11-21T00:00:00+00:00",
                 [{"suite": "bsbm", "dataset": "2785", "status": "ok", "engines": ["jena", "tripletrail"]}])
        [r] = dashboard.provenance(self.dir)
        self.assertEqual((r[6], r[9]), ("jena tripletrail", ""))


if __name__ == "__main__":
    unittest.main()
