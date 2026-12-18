#!/usr/bin/env python3
"""Tests of the WatDiv suite's runner (suites/watdiv/run_watdiv.py, #186): how the generator's
output is split into queries, and how a template's time leaves out wrong and failed instances.

    python3 bench/v2/test_watdiv.py
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "suites", "watdiv"))
import run_watdiv  # noqa: E402


def ok(ms, rows):
    return {"status": "ok", "rows": rows, "warm": {"median_ms": ms}}


class Queries(unittest.TestCase):
    def test_the_generators_output_is_split_at_each_select(self):
        text = ("SELECT ?a WHERE {\n\t?a <p> <o1> .\n}\n\n"
                "SELECT ?a WHERE {\n\t?a <p> <o2> .\n}\n\n")
        self.assertEqual(run_watdiv.split_queries(text), [
            "SELECT ?a WHERE {\n\t?a <p> <o1> .\n}",
            "SELECT ?a WHERE {\n\t?a <p> <o2> .\n}",
        ])

    def test_there_are_twenty_templates_in_four_shapes(self):
        self.assertEqual(len(run_watdiv.TEMPLATES), 20)
        self.assertEqual(list(run_watdiv.SHAPES), ["linear", "star", "snowflake", "complex"])


class Times(unittest.TestCase):
    def test_a_template_leaves_out_wrong_and_failed_instances(self):
        recs = {
            "a": {"queries": {"L1": [ok(2.0, 5), ok(8.0, 7)]}},
            "b": {"queries": {"L1": [ok(4.0, 5), ok(1.0, 7)]}},
            "c": {"queries": {"L1": [ok(1.0, 6), {"status": "timeout"}]}},
        }
        times = run_watdiv.template_times(recs, ["a", "b", "c"])
        a, b, c = times["a"]["L1"], times["b"]["L1"], times["c"]["L1"]
        self.assertAlmostEqual(a[0], 4.0)  # geometric mean of 2 and 8
        self.assertEqual(a[1:], (0, 0))
        self.assertAlmostEqual(b[0], 2.0)
        # c's first answer is off the majority (5), its second timed out.
        self.assertEqual(c, (None, 1, 1))


if __name__ == "__main__":
    unittest.main()
