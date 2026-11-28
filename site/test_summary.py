#!/usr/bin/env python3
"""Tests of summary.py's spatial means (tripletrail-bench#98): a query an engine was asked but
did not answer counts as twice its timeout, and each mean says how many each engine answered.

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
            # A wrong answer counts as not answered too.
            row("c", "tripletrail", "ok", "100"), row("c", "qlever", "wrong answer", "5", timeout="1"),
            # Not run on one of them: not compared.
            row("d", "tripletrail", "ok", "1"), row("d", "qlever", "n/a"),
        ]
        [d] = summary.spatial_means(rows)
        q = d["others"]["qlever"]
        ours = math.exp((math.log(10) + math.log(20000) + math.log(100)) / 3)
        theirs = math.exp((math.log(40) + math.log(1000) + math.log(2000)) / 3)
        self.assertAlmostEqual(q["tripletrail"], round(ours, 3))
        self.assertAlmostEqual(q["value"], round(theirs, 3))
        self.assertEqual((q["total"], q["tripletrail_answered"], q["answered"]), (3, 2, 2))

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


if __name__ == "__main__":
    unittest.main()
