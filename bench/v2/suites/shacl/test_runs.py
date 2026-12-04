#!/usr/bin/env python3
"""run_one() times a cold run and the median of three warm runs, takes the validation time from
the engine's log or as its time minus a load-only run's, and keeps the largest peak memory;
the report shows the cold run in brackets and marks a subtracted validation time.

  python3 bench/v2/suites/shacl/test_runs.py
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_phase0  # noqa: E402
import run_shacl  # noqa: E402


def fake_runs(times, log=""):
    """run_phase0.run answering the given wall times in turn, and writing log as the engine's log."""
    times = list(times)

    def run(engine, cmd, stdout_to, out):
        with open(os.path.join(out, f"{engine}.log"), "w") as f:
            f.write(log)
        t = times.pop(0)
        return {"exit": 0, "timed_out": False, "wall_s": t, "peak_rss_bytes": int(t * 10),
                "peak_memory_bytes": int(t * 100), "peak_source": "cgroup memory.peak"}
    return run


class Runs(unittest.TestCase):
    def run_one(self, engine, times, log="", **kw):
        with tempfile.TemporaryDirectory() as out, \
                mock.patch.object(run_phase0, "run", fake_runs(times, log)), \
                mock.patch.object(run_phase0, "version", lambda e: "1.0"), \
                mock.patch.object(run_phase0, "count_report", lambda *a: {"results": 0}):
            return run_shacl.run_one(engine, "data.nt", "shapes.ttl", out, **kw)

    def test_a_quick_engine_gets_a_cold_run_and_the_median_of_three_warm_runs(self):
        r = self.run_one("jena", [20.0, 12.0, 10.0, 11.0])
        self.assertEqual([x["phase"] for x in r["runs"]], ["cold", "warm", "warm", "warm"])
        self.assertEqual((r["cold"]["wall_s"], r["wall_s"], r["warm_runs"]), (20.0, 11.0, 3))
        self.assertEqual((r["peak_memory_bytes"], r["peak_rss_bytes"]), (2000, 200))
        self.assertNotIn("validate_s", r)

    def test_a_slow_cold_run_is_the_only_one(self):
        r = self.run_one("jena", [400.0])
        self.assertEqual((r["wall_s"], r["warm_runs"], len(r["runs"])), (400.0, 0, 1))

    def test_once_runs_once(self):
        self.assertEqual(len(self.run_one("jena", [1.0], once=True)["runs"]), 1)

    def test_validation_time_is_the_time_minus_a_load_only_run(self):
        load = {"wall_s": 4.0, "cold": {"wall_s": 6.0}, "warm_runs": 3}
        r = self.run_one("topbraid", [20.0, 12.0, 10.0, 11.0], load=load)
        self.assertEqual((r["validate_s"], r["cold"]["validate_s"], r["load_s"]), (7.0, 14.0, 4.0))
        self.assertEqual(r["validate_source"], "time minus a load-only run")
        self.assertEqual(run_shacl.time_cell(r, "validate_s"), "7.0 † (14.0)")
        self.assertEqual(run_shacl.time_cell(r, "wall_s"), "11.0 (20.0)")

    def test_an_engine_that_logs_its_validation_time_keeps_it(self):
        load = {"wall_s": 4.0, "cold": {"wall_s": 6.0}, "warm_runs": 3}
        r = self.run_one("tripletrail", [3.0, 2.0, 2.0, 2.0], "does not conform in 1.5 s", load=load)
        self.assertEqual((r["validate_s"], r["cold"]["validate_s"]), (1.5, 1.5))
        self.assertEqual(r["validate_source"], "engine log")
        self.assertEqual(run_shacl.time_cell(r, "validate_s"), "1.5 (1.5)")

    def test_a_load_only_run_that_times_out_says_so(self):
        def timeout(engine, cmd, stdout_to, out):
            open(os.path.join(out, f"{engine}.log"), "w").close()
            return {"exit": -9, "timed_out": True, "wall_s": 9.0, "peak_rss_bytes": 1,
                    "peak_memory_bytes": 1, "peak_source": "ru_maxrss"}
        with tempfile.TemporaryDirectory() as work, mock.patch.object(run_phase0, "run", timeout), \
                mock.patch.object(run_phase0, "version", lambda e: "1.0"):
            self.assertEqual(run_shacl.load_only("pyshacl", "data.nt", work), {"timed_out": True})
        r = self.run_one("pyshacl", [2.0, 1.0, 1.0, 1.0], load={"timed_out": True})
        self.assertNotIn("validate_s", r)

    def test_load_only_is_for_the_engines_that_log_no_validation_time(self):
        self.assertIsNone(run_shacl.load_only("tripletrail", "data.nt", "work"))

    def test_older_results_show_their_ru_maxrss(self):
        self.assertEqual(run_shacl.peak_mb({"peak_rss_bytes": 2**21}), "2")
        self.assertEqual(run_shacl.time_cell({"wall_s": 5.0}, "wall_s"), "5.0")


class SlowestShapes(unittest.TestCase):
    LOG = ("Execution of plan took 50 ms for:\n<http://x/A> a sh:NodeShape .\n"
           "loaded the shapes in 0.5 s\n"
           "Execution of plan took 7 ms for:\n<http://x/A> a sh:NodeShape .\n"
           "Execution of plan took 5 ms for:\n<http://x/A> a sh:NodeShape .\n"
           "Execution of plan took 9 ms for:\n<http://x/B> a sh:NodeShape .\n"
           "Execution of plan took 1 ms for:\n[] a sh:NodeShape .\n")

    def test_rdf4j_plan_times_are_summed_per_shape_after_the_shapes_load(self):
        self.assertEqual(run_shacl.slowest_shapes("rdf4j", self.LOG), [
            {"shape": "http://x/A", "ms": 12}, {"shape": "http://x/B", "ms": 9}, {"shape": "blank", "ms": 1}])
        self.assertIsNone(run_shacl.slowest_shapes("jena", self.LOG))

    def test_the_record_keeps_the_median_runs_shapes_once(self):
        r = Runs().run_one("rdf4j", [3.0, 2.0, 2.0, 2.0], self.LOG)
        self.assertEqual(r["slowest_shapes"]["shapes"][0], {"shape": "http://x/A", "ms": 12})
        self.assertFalse(r["slowest_shapes"]["partial"])
        self.assertFalse(any("slowest_shapes" in x for x in r["runs"]))
        self.assertEqual(run_shacl.slowest_lines({"rdf4j": r})[0],
                         "- rdf4j's slowest shapes: `A` 12 ms; `B` 9 ms; `blank` 1 ms.")


class Agreement(unittest.TestCase):
    def test_each_engine_is_compared_with_topbraid_pyshacl_and_the_majority(self):
        recs = {"tripletrail": {"results_sha256": "x"}, "jena": {"results_sha256": "x"},
                "topbraid": {"results_sha256": "x"}, "pyshacl": {"results_sha256": "y"}, "rdf4j": {"error": "e"}}
        self.assertEqual(run_shacl.agreement(recs), {
            "tripletrail": ("yes", "no", "yes"), "jena": ("yes", "no", "yes"),
            "topbraid": ("", "no", "yes"), "pyshacl": ("no", "", "no")})

    def test_without_pyshacl_its_column_is_empty(self):
        recs = {"tripletrail": {"results_sha256": "x"}, "topbraid": {"results_sha256": "x"}}
        self.assertEqual(run_shacl.agreement(recs)["tripletrail"], ("yes", "", "yes"))


class Scope(unittest.TestCase):
    def test_the_peak_script_writes_the_cgroup_peak_and_keeps_the_exit_code(self):
        with tempfile.TemporaryDirectory() as d:
            peak = os.path.join(d, "peak")
            rc = run_phase0.subprocess.run(["sh", "-c", run_phase0.PEAK_SH, "sh", peak, "sh", "-c", "exit 3"]).returncode
            self.assertEqual(rc, 3)
            self.assertTrue(os.path.exists(peak))


if __name__ == "__main__":
    unittest.main()
