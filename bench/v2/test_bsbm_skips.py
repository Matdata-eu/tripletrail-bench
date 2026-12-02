#!/usr/bin/env python3
"""Tests of which BSBM templates a run left out (suites/bsbm/run_bsbm.py, #146): a result says
it itself; results from before that keep what their run skipped.

    python3 bench/v2/test_bsbm_skips.py
"""
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "suites", "bsbm"))
import run_bsbm  # noqa: E402


class Skips(unittest.TestCase):
    def test_maplib_runs_bi_q5_now(self):
        self.assertNotIn("bi", run_bsbm.SKIP["maplib"])

    def test_a_result_that_records_its_skips_is_taken_at_its_word(self):
        self.assertFalse(run_bsbm.skipped("maplib", "bi", "5", {"skipped": ""}))
        self.assertTrue(run_bsbm.skipped("maplib", "explore", "9", {"skipped": "9 12"}))

    def test_an_older_result_keeps_what_its_run_skipped(self):
        old = {"note": "BI Q5 skipped: maplib 0.22.0 rejects GROUP BY on a variable its subquery does not bind"}
        self.assertTrue(run_bsbm.skipped("maplib", "bi", "5", old))
        self.assertTrue(run_bsbm.skipped("qlever", "explore", "12", {}))
        self.assertFalse(run_bsbm.skipped("oxigraph", "bi", "5", {}))
        # Its note stays the one it was measured with.
        self.assertEqual(run_bsbm.note_of("maplib", "bi", old), old["note"])


if __name__ == "__main__":
    unittest.main()
