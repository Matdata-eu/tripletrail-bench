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


class WebsiteCsvs(unittest.TestCase):
    """geographica.csv and updates.csv (tripletrail-website#21)."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_geographica_counts_as_its_report(self):
        os.makedirs(os.path.join(self.dir, "geographica", "load"))
        run = lambda ms, ok=True, **x: dict({"ok": ok, "ms": ms, "rows": 1, "rows_with_unbound": 0}, **x)  # noqa: E731
        q = lambda n, *runs: {"workload": "w", "n": n, "name": f"q{n}", "runs": list(runs)}  # noqa: E731
        for e, qs in {"tripletrail": [q(1, run(5), run(4)), q(2, run(9, rows_with_unbound=2)), q(3, run(1), run(2))],
                      "jena": [q(1, run(3), run(3)), q(2, run(300000, ok=False, error="")),
                               q(3, run(5, ok=False, error="HTTP 500"))]}.items():
            with open(os.path.join(self.dir, "geographica", f"{e}.json"), "w") as f:
                json.dump({"engine": e, "timeout_s": 300, "queries": qs}, f)
        rows = {r[0]: r[1:] for r in dashboard.geographica(self.dir)}
        # queries, answered, partial, timeout, error, fastest
        self.assertEqual(rows["tripletrail"], [3, 2, 1, 0, 0, 1])
        self.assertEqual(rows["jena"], [3, 1, 0, 1, 1, 1])

    def test_updates_keep_a_failed_batch(self):
        os.makedirs(os.path.join(self.dir, "updates", "bsbm-28480"))
        with open(os.path.join(self.dir, "updates", "bsbm-28480", "oxigraph.json"), "w") as f:
            json.dump({"sizes": {"1000000": {"insert": {"failed": 1}}, "10": {"insert": {"us_per_triple": 226.0},
                                                                              "delete": {"us_per_triple": 221.0}}}}, f)
        self.assertEqual(dashboard.updates(self.dir), [
            ["bsbm-28480", "oxigraph", "insert", 10, "226", 0], ["bsbm-28480", "oxigraph", "delete", 10, "221", 0],
            ["bsbm-28480", "oxigraph", "insert", 1000000, "", 1]])


if __name__ == "__main__":
    unittest.main()
