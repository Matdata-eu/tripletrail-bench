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
                                          "sha256": SHA, "date": "2026-11-28T21:21:02Z", "triples": 1000,
                                          "data_version": 1})

    def test_provenance_keeps_runs_on_other_extracts_apart(self):
        job = {"suite": "scale", "dataset": "osm_europe", "status": "ok"}
        manifest(os.path.join(self.dir, "runs", "1.json"), "1", "2026-11-21T00:00:00+00:00",
                 [dict(job, engines=["qlever"], extract={"sha256": "a" * 64})])
        manifest(os.path.join(self.dir, "runs", "2.json"), "2", "2026-11-28T00:00:00+00:00",
                 [dict(job, engines=["tripletrail"], extract={"sha256": SHA})])
        rows = [r for r in dashboard.provenance(self.dir) if r[0] == "scale"]
        self.assertEqual(sorted((r[6], r[8], r[9]) for r in rows),
                         [("qlever", "1", "a" * 12), ("tripletrail", "2", SHA[:12])])

    def test_provenance_names_the_data_version_past_the_first(self):
        # The same OSM file made into data version 2 (#160) is another extract.
        job = {"suite": "scale", "dataset": "osm_europe", "status": "ok"}
        manifest(os.path.join(self.dir, "runs", "1.json"), "1", "2026-11-21T00:00:00+00:00",
                 [dict(job, engines=["qlever"], extract={"sha256": SHA, "data_version": 1})])
        manifest(os.path.join(self.dir, "runs", "2.json"), "2", "2026-11-28T00:00:00+00:00",
                 [dict(job, engines=["tripletrail"], extract={"sha256": SHA, "data_version": 2})])
        rows = [r for r in dashboard.provenance(self.dir) if r[0] == "scale"]
        self.assertEqual(sorted((r[6], r[8], r[9]) for r in rows),
                         [("qlever", "1", SHA[:12]), ("tripletrail", "2", f"{SHA[:12]} data v2")])

    def test_a_job_without_an_extract_has_an_empty_one(self):
        manifest(os.path.join(self.dir, "runs", "1.json"), "1", "2026-11-21T00:00:00+00:00",
                 [{"suite": "bsbm", "dataset": "2785", "status": "ok", "engines": ["jena", "tripletrail"]}])
        [r] = dashboard.provenance(self.dir)
        self.assertEqual((r[6], r[9]), ("jena tripletrail", ""))


class Labels(unittest.TestCase):
    """Every result names its hardware and inference level (tripletrail-bench#175)."""

    def test_hardware_from_env(self):
        env = {"cpu": "AMD EPYC-Milan Processor", "cpus": 16, "memory": "64291320 kB"}
        self.assertEqual(dashboard.hardware(env), "16 × AMD EPYC-Milan Processor / 61 GiB RAM")
        self.assertEqual(dashboard.hardware({}), "")

    def test_inference_is_none_unless_recorded(self):
        self.assertEqual(dashboard.inference({}), "none")
        self.assertEqual(dashboard.inference({"inference": "per level: none rdfs owl-rl (levels.json)"}),
                         "per level: none rdfs owl-rl (levels.json)")

    def test_provenance_has_a_column_for_each(self):
        self.assertEqual(dashboard.PROVENANCE[-2:], ["hardware", "inference"])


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

    def test_bsbm_rows_say_what_was_skipped_and_restarted(self):
        os.makedirs(os.path.join(self.dir, "bsbm", "bsbm-1000"))
        ox = {"engine": "oxigraph", "usecases": {
            "explore": {"status": "ok", "qmph": 1000.0, "queries": {},
                        "restarts": [{"time": 1, "path": "/query", "restart_s": 1.0}], "not_sent": 2},
            "bi": {"status": "skipped", "reason": "left out of this run (BSBM_SKIP_USECASES)"}}}
        with open(os.path.join(self.dir, "bsbm", "bsbm-1000", "oxigraph.json"), "w") as f:
            json.dump(ox, f)
        rows = {r[1]: r for r in dashboard.bsbm(self.dir)[0]}
        self.assertEqual(rows["explore"][3], "1000")
        # clean() writes the commas of a note as semicolons.
        self.assertEqual(rows["explore"][4], "the engine was restarted 1 time after a timed-out query; the query "
                                             "after each restart includes the restart's time; and 2 queries that "
                                             "waited for a restart past the timeout were not sent")
        self.assertEqual(rows["bi"][3], "")
        self.assertEqual(rows["bi"][4], "skipped: left out of this run (BSBM_SKIP_USECASES)")
        self.assertEqual(rows["update"][4], "")


class Versions(unittest.TestCase):
    """engine_versions.csv and shacl.csv (tripletrail-bench#137)."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, "runs"))

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_image_entries_in_every_form_env_py_wrote(self):
        ref = "mirror.gcr.io/ontotext/graphdb:10.8.0"
        for v in [{"ref": ref, "id": "n/a (template parsing error)"}, ref, f"sha256:{'a' * 64} {ref}",
                  f"Error response from daemon: No such image: {ref}"]:
            self.assertEqual(dashboard.engine_version("graphdb", {"graphdb_image": v})[0], "10.8.0")
            self.assertEqual(dashboard.engine_version("graphdb", {"graphdb_image": v, "graphdb_note": "Free licence: 1 CPU core"})[0],
                             "10.8.0 (Free licence: 1 CPU core)")
        self.assertEqual(dashboard.engine_version("qlever", {"qlever_image": "x/qlever:commit-ba7b74ccb0"})[0], "build ba7b74ccb0")
        self.assertEqual(dashboard.engine_version("qlever", {"qlever_image": "x/qlever:latest"})[0], "latest (build not recorded)")
        self.assertEqual(dashboard.engine_version("jena", {"jena_jar": "jena-fuseki-geosparql-6.2.0.jar"})[0],
                         "6.2.0 (Fuseki GeoSPARQL)")
        self.assertEqual(dashboard.engine_version("postgis", {
            "postgis_server": "PostgreSQL 16.2 (Debian) on x86_64 | pgrouting 3.6.1, postgis 3.4.2"})[0],
            "3.4.2 (PostgreSQL 16.2; pgRouting 3.6.1)")
        self.assertEqual(dashboard.engine_version("postgis", {"postgis_server": "n/a (no server)",
                                                              "postgis_image": "x/pgrouting:16-3.4-3.6.1"})[0],
                         "3.4 (PostgreSQL 16; pgRouting 3.6.1)")
        self.assertEqual(dashboard.engine_version("oxigraph", {"oxigraph_image": "n/a (docker missing)"}), ("", ""))

    def test_versions_come_from_the_run_that_measured_each_engine(self):
        old = {"oxigraph_image": "ghcr.io/oxigraph/oxigraph:0.5.12"}
        new = {"oxigraph_image": {"ref": "ghcr.io/oxigraph/oxigraph:0.5.13", "id": "sha256:" + "b" * 64,
                                  "digests": ["ghcr.io/oxigraph/oxigraph@sha256:" + "c" * 64]}}
        for run, started, env, engines in [("1", "2026-11-21", old, ["oxigraph", "tripletrail"]),
                                           ("2", "2026-11-28", new, ["oxigraph"])]:
            with open(os.path.join(self.dir, "runs", f"{run}.json"), "w") as f:
                json.dump({"run": run, "started": started, "commit": "abcdef0123", "env": env,
                           "jobs": [{"suite": "bsbm", "dataset": "2785", "status": "ok", "engines": engines}]}, f)
        self.assertEqual(dashboard.engine_versions(self.dir), [
            ["bsbm", "2785", "tripletrail", "commit abcdef0", ""],
            ["bsbm", "2785", "oxigraph", "0.5.13", "ghcr.io/oxigraph/oxigraph:0.5.13 sha256:" + "c" * 64]])

    def test_shacl_rows_flag_results_that_differ_from_the_majority(self):
        d = os.path.join(self.dir, "shacl", "rinf-0076", "core")
        os.makedirs(d)
        for e, h, extra in [("tripletrail", "x", {}), ("jena", "x", {}), ("rdf4j", "y", {}),
                            ("pyshacl", None, {"timed_out": True}), ("graphdb", None, {"skipped": "profile"})]:
            r = {"engine": e, "version": f"{e} 1.0", **extra}
            if h:
                r.update(results=10, results_sha256=h, wall_s=2.5, peak_rss_bytes=2**30)
            with open(os.path.join(d, f"{e}.json"), "w") as f:
                json.dump(r, f)
        rows = {r[2]: (r[3], r[8]) for r in dashboard.shacl(self.dir)}
        self.assertEqual(rows, {"tripletrail": ("ok", "yes"), "jena": ("ok", "yes"), "rdf4j": ("wrong", "no"),
                                "pyshacl": ("timed out", ""), "graphdb": ("skipped", "")})
        self.assertEqual([r[2:4] for r in dashboard.engine_versions(self.dir)],
                         [["jena", "1.0"], ["graphdb", "1.0"], ["pyshacl", "1.0"], ["rdf4j", "1.0"]])

    def test_shacl_validation_rows_have_cold_runs_and_agreement_with_topbraid_and_pyshacl(self):
        d = os.path.join(self.dir, "shacl", "rinf-0076", "core")
        os.makedirs(d)
        for e, h, extra in [("tripletrail", "x", {"cold": {"wall_s": 3.0, "validate_s": 2.0}, "warm_runs": 3,
                                                  "validate_s": 1.5, "validate_source": "engine log",
                                                  "peak_memory_bytes": 2**31, "peak_source": "cgroup memory.peak"}),
                            ("topbraid", "x", {}), ("pyshacl", "y", {}), ("jena", None, {"error": "x"})]:
            r = {"engine": e, "version": "1.0", "peak_rss_bytes": 2**30, "wall_s": 2.5, **extra}
            if h:
                r.update(results=10, results_sha256=h, by_severity={"Violation": 4, "Warning": 6})
            with open(os.path.join(d, f"{e}.json"), "w") as f:
                json.dump(r, f)
        rows = {r["engine"]: r for r in dashboard.shacl_validation(self.dir)}
        tt = rows["tripletrail"]
        self.assertEqual([tt[c] for c in ("wall_s", "cold_s", "validate_s", "cold_validate_s", "validate_source",
                                          "peak_mib", "peak_source", "violations", "warnings")],
                         ["2.5", "3", "1.5", "2", "engine log", "2048", "cgroup memory.peak", 4, 6])
        self.assertEqual([(rows[e]["same_as_topbraid"], rows[e]["same_as_pyshacl"], rows[e]["agrees"])
                          for e in ("tripletrail", "topbraid", "pyshacl", "jena")],
                         [("yes", "no", "yes"), ("", "no", "yes"), ("no", "", "no"), ("", "", "")])
        self.assertEqual((rows["jena"]["status"], rows["jena"]["violations"], rows["jena"]["peak_source"]),
                         ("failed", "", "ru_maxrss"))
        self.assertEqual(dashboard.shacl(self.dir)[0][2:], ["tripletrail", "ok", "2.5", "1.5", "2048", 10, "yes"])


class Scale(unittest.TestCase):
    """scale.csv and the scale suite's README table (#75)."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        os.makedirs(os.path.join(self.dir, "runs"))
        job = {"suite": "scale", "dataset": "osm_europe", "status": "ok"}
        with open(os.path.join(self.dir, "runs", "7.json"), "w") as f:
            json.dump({"run": "7", "started": "2026-12-04T00:00:00+00:00", "commit": "ffedff2" + "0" * 33,
                       "workflow_run": "https://x/runs/7", "env": {}, "jobs": [dict(job, engines=["tripletrail", "graphdb"])]}, f)
        for e, triples, rss in [("tripletrail", 1000, "45700 MiB (heap 9841 MiB)"), ("qlever", 1000, "94.14MiB / 61.31GiB"),
                                ("graphdb", 1001, "31.92GiB / 61.31GiB")]:
            os.makedirs(os.path.join(self.dir, "osm_europe", e))
            with open(os.path.join(self.dir, "osm_europe", e, "load.json"), "w") as f:
                json.dump({"load_s": 4378.892, "disk_bytes": 2**30 * 66, "rss_after_start": rss, "triples": triples}, f)
            with open(os.path.join(self.dir, "osm_europe", e, "scale_class_counts.json"), "w") as f:
                json.dump({"qid": "scale_class_counts", "family": "9 scale", "status": "ok" if e != "qlever" else "failed",
                           "cold_ms": 26.5, "warm": {"p50_ms": 0.959}}, f)

    def tearDown(self):
        shutil.rmtree(self.dir)

    def test_memory_readings_in_gib(self):
        self.assertAlmostEqual(dashboard.gib("45700 MiB (heap 9841 MiB)"), 44.629, places=3)
        self.assertAlmostEqual(dashboard.gib("24.57GiB / 61.31GiB"), 24.57)
        self.assertEqual(dashboard.gib(2**31), 2)
        self.assertIsNone(dashboard.gib(""))

    def test_rows_name_their_run_and_mark_another_extract(self):
        rows = {(r[1], r[3]): r for r in dashboard.scale(self.dir)}
        tt = rows[("tripletrail", "rss_after_start")]
        self.assertEqual(tt[4:6] + tt[8:], ["44.629", "", 1000, "", "7", "https://x/runs/7", "ffedff2"])
        self.assertEqual(rows[("tripletrail", "scale_class_counts")][2:8],
                         ["9 scale", "scale_class_counts", "0.959", "26.5", "ms", "ok"])
        self.assertEqual(rows[("graphdb", "load")][9], "yes")
        # An engine without a run manifest has no run to link.
        self.assertEqual(rows[("qlever", "load")][10:], ["", "", ""])
        self.assertEqual(rows[("qlever", "scale_class_counts")][7], "failed")

    def test_the_readme_table_links_every_number(self):
        sys.path.insert(0, os.path.join(HERE, "suites", "scale"))
        import table  # noqa: E402
        rows = [dict(zip(dashboard.SCALE, map(str, r))) for r in dashboard.scale(self.dir)]
        md = table.table(rows, lambda run: ["results-2026-12"] if run == "7" else [])
        self.assertIn("| | Benelux: no tagged run yet | Europe 1,000: TripleTrail | Europe 1,000: QLever | "
                      "Europe 1,000: GraphDB † |", md)
        self.assertIn("Benelux: no tagged run yet", md)
        self.assertIn("Planet, 5B: planned, Matdata-eu/tripletrail#1040", md)
        self.assertIn("| class counts, warm / cold ms | – | [0.96 / 26.5](https://x/runs/7) | failed |", md)
        self.assertIn("| no run manifest |", md)
        self.assertIn("tag `results-2026-12`", md)


if __name__ == "__main__":
    unittest.main()
