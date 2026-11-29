#!/usr/bin/env python3
"""Tests of summary.py's spatial means (tripletrail-bench#98): a query an engine was asked but
failed or timed out on counts as twice its timeout, a query either answered wrongly is left out
of that pair's mean (#96), and each mean says how many each engine answered.

    python3 site/test_summary.py
"""
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summary  # noqa: E402


def row(query, engine, status, p50="", timeout="10", dataset="d"):
    return {"dataset": dataset, "query": query, "engine": engine, "status": status,
            "p50_ms": p50, "timeout_s": timeout}


class SpatialMeans(unittest.TestCase):
    def test_a_failure_counts_as_twice_its_timeout(self):
        rows = [
            row("a", "tripletrail", "ok", "10"), row("a", "qlever", "ok", "40"),
            # TripleTrail timed out: 2 x 10 s, not dropped.
            row("b", "tripletrail", "failed", timeout="10"), row("b", "qlever", "ok", "1000"),
            # A wrong answer is left out of the mean, but counted as not answered.
            row("c", "tripletrail", "ok", "100"), row("c", "qlever", "wrong answer", "5", timeout="1"),
            # Not run on one of them: not compared.
            row("d", "tripletrail", "ok", "1"), row("d", "qlever", "n/a"),
        ]
        [d] = summary.spatial_means(rows)
        q = d["others"]["qlever"]
        ours = math.exp((math.log(10) + math.log(20000)) / 2)
        theirs = math.exp((math.log(40) + math.log(1000)) / 2)
        self.assertAlmostEqual(q["tripletrail"], round(ours, 3))
        self.assertAlmostEqual(q["value"], round(theirs, 3))
        self.assertEqual((q["total"], q["tripletrail_answered"], q["answered"]), (3, 2, 2))

    def test_a_wrong_answer_of_ours_is_left_out_too(self):
        rows = [row("a", "tripletrail", "ok", "10"), row("a", "jena", "ok", "20"),
                row("b", "tripletrail", "wrong answer", "1"), row("b", "jena", "ok", "1000")]
        [d] = summary.spatial_means(rows)
        j = d["others"]["jena"]
        self.assertEqual((j["speedup"], j["total"], j["tripletrail_answered"], j["answered"]), (2.0, 2, 1, 2))
        self.assertIsNone(summary.spatial_time(row("b", "tripletrail", "wrong answer", "1")))

    def test_both_failed_counts_for_both(self):
        rows = [row("a", "tripletrail", "ok", "10"), row("a", "jena", "ok", "10"),
                row("b", "tripletrail", "failed"), row("b", "jena", "failed")]
        [d] = summary.spatial_means(rows)
        self.assertEqual(d["others"]["jena"]["speedup"], 1.0)
        self.assertEqual(d["others"]["jena"]["total"], 2)

    def test_an_unknown_timeout_leaves_the_failure_out(self):
        self.assertIsNone(summary.spatial_time(row("a", "jena", "failed", timeout="")))
        self.assertEqual(summary.spatial_time(row("a", "jena", "failed", timeout="600")), 1_200_000)
        self.assertEqual(summary.spatial_time(row("a", "jena", "ok", "3.5")), 3.5)


def prov(suite, ds, run, date, engines, extract=""):
    return {"suite": suite, "dataset": ds, "run": run, "date": date, "commit": "c", "engines": engines,
            "extract": extract}


class SameRunOnly(unittest.TestCase):
    """#95: no speedup between TripleTrail and an engine of another run."""

    def test_an_engine_of_another_run_has_no_speedup(self):
        runs = summary.Runs([prov("bsbm", "2785", "1", "2026-11-22", "jena qlever"),
                             prov("bsbm", "2785", "2", "2026-11-27", "tripletrail")])
        [d] = summary.compare({"bsbm-2785 explore": {"tripletrail": 100.0, "jena": 50.0}}, "qmph",
                              lower_is_better=False, runs=runs,
                              where=lambda k: (("bsbm",), k.split()[0].removeprefix("bsbm-")))
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"jena": {"value": 50.0, "date": "2026-11-22"}})

    def test_engines_of_the_same_run_are_compared(self):
        runs = summary.Runs([prov("bsbm", "2785", "1", "2026-11-22", "jena tripletrail")])
        [d] = summary.compare({"k": {"tripletrail": 100.0, "jena": 50.0}}, "qmph", lower_is_better=False,
                              runs=runs, where=lambda k: (("bsbm",), "2785"))
        self.assertEqual(d["others"]["jena"]["speedup"], 2.0)
        self.assertNotIn("other_runs", d)

    def test_without_a_manifest_the_comparison_stays(self):
        [d] = summary.compare({"k": {"tripletrail": 1.0, "jena": 2.0}}, "ms", runs=summary.Runs([]))
        self.assertEqual(d["others"]["jena"]["speedup"], 2.0)

    def test_spatial_means_of_another_run(self):
        runs = summary.Runs([prov("v2", "osm_benelux", "", "", ""),
                             prov("scale", "osm_benelux", "1", "2026-11-21", "qlever"),
                             prov("scale", "osm_benelux", "2", "2026-11-27", "tripletrail")])
        rows = [row("a", "tripletrail", "ok", "10", dataset="osm_benelux"),
                row("a", "qlever", "ok", "40", dataset="osm_benelux")]
        [d] = summary.spatial_means(rows, runs)
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"qlever": {"date": "2026-11-21", "total": 1}})

    def test_another_extract_is_another_run(self):
        runs = summary.Runs([prov("scale", "osm_europe", "1", "2026-11-28", "qlever", "aaaaaaaaaaaa"),
                             prov("scale", "osm_europe", "1", "2026-11-28", "tripletrail", "bbbbbbbbbbbb")])
        [d] = summary.compare({"k": {"tripletrail": 1.0, "qlever": 2.0}}, "ms", runs=runs,
                              where=lambda k: (("scale",), "osm_europe"))
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"qlever": {"value": 2.0, "date": "2026-11-28"}})

    def test_the_same_extract_in_one_run_is_compared(self):
        runs = summary.Runs([prov("scale", "osm_europe", "1", "2026-11-28", "qlever tripletrail", "aaaaaaaaaaaa")])
        [d] = summary.compare({"k": {"tripletrail": 1.0, "qlever": 2.0}}, "ms", runs=runs,
                              where=lambda k: (("scale",), "osm_europe"))
        self.assertEqual(d["others"]["qlever"]["speedup"], 2.0)


if __name__ == "__main__":
    unittest.main()
