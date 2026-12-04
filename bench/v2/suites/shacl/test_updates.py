#!/usr/bin/env python3
"""updates.py: the sample and the base split the data, the store engines' logs become steps,
and the report shows each write with its validation.

  python3 bench/v2/suites/shacl/test_updates.py
"""
import os
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_phase0  # noqa: E402
import run_shacl  # noqa: E402
import updates  # noqa: E402


class Split(unittest.TestCase):
    def test_the_sample_comes_from_the_rinf_part_without_blank_nodes(self):
        with tempfile.TemporaryDirectory() as d:
            data = os.path.join(d, "data.nt")
            lines = [f"<http://x/{i}> <http://x/p> \"{i}\" .\n" for i in range(50)]
            lines[3] = "_:b <http://x/p> \"blank\" .\n"
            lookup = ["<http://x/lookup> <http://x/p> \"l\" .\n"] * 5
            open(data, "w").writelines(lines + lookup)
            with mock.patch.object(updates, "N", 10):
                base, sample = updates.split(data, 50, d)
            got = open(sample).readlines()
            self.assertEqual(len(got), 10)
            self.assertFalse(any(line.startswith("_:") or "lookup" in line for line in got))
            self.assertEqual(sorted(open(base).readlines() + got), sorted(lines + lookup))


class Transactions(unittest.TestCase):
    def test_the_log_gives_the_load_and_each_validated_write(self):
        log = ("loaded the data without validation in 12.5 s\n"
               "insert conforms in 0.580 s\n"
               "delete does not conform in 0.250 s with 393 results\n"
               "graphdb: container peak memory 2048 bytes\n")

        def run(engine, cmd, stdout_to, out):
            open(os.path.join(out, f"{engine}.log"), "w").write(log)
            return {"exit": 0, "timed_out": False, "wall_s": 20.0, "peak_rss_bytes": 1,
                    "peak_memory_bytes": 1, "peak_source": "ru_maxrss"}
        with tempfile.TemporaryDirectory() as out, mock.patch.object(run_phase0, "run", run):
            rec = updates.transactions("graphdb", ["x"], out)
        self.assertEqual(rec["steps"], [
            {"step": "load", "wall_s": 12.5},
            {"step": "insert", "wall_s": 0.58, "results": 0, "conforms": True},
            {"step": "delete", "wall_s": 0.25, "results": 393, "conforms": False}])
        self.assertEqual((rec["peak_memory_bytes"], rec["peak_source"]), (2048, "container cgroup"))
        self.assertNotIn("error", rec)


class Report(unittest.TestCase):
    def test_a_full_revalidation_shows_the_write_and_the_validation(self):
        steps = [{"step": "insert", "wall_s": 0.6}, {"step": "validate after insert", "wall_s": 18.0,
                                                     "results": 31783, "same_as_full_run": True}]
        self.assertEqual(run_shacl.write_cell(steps, "insert"), ("18.60 (0.60 + 18.00)", "31,783 (as the full run)"))
        self.assertEqual(run_shacl.write_cell(steps, "delete"), ("", ""))

    def test_a_validated_transaction_is_one_time(self):
        self.assertEqual(run_shacl.write_cell([{"step": "delete", "wall_s": 0.25, "results": 393}], "delete"),
                         ("0.25", "393"))


if __name__ == "__main__":
    unittest.main()
