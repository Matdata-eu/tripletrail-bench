#!/usr/bin/env python3
"""Tests of run.py's read and memory counters of a server process (tripletrail#341), on this
test's own process and a fake engine script.

    python3 bench/v2/test_run_io.py
"""
import os
import sys
import unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run  # noqa: E402


class ProcIo(unittest.TestCase):
    def test_reads_the_counters_of_the_engine_process(self):
        with mock.patch.object(run, "sh", return_value=f"{os.getpid()}\n"):
            io = run.proc_io("tripletrail")
        if not os.path.exists(f"/proc/{os.getpid()}/io"):
            self.skipTest("no /proc/<pid>/io here")
        self.assertIsNotNone(io)
        for k in ("read_bytes", "rchar", "majflt", "rss_kb", "anon_kb"):
            self.assertIsInstance(io[k], int, k)
        self.assertGreater(io["rss_kb"], 0)

    def test_an_engine_without_a_pid_command_gives_none(self):
        with mock.patch.object(run, "sh", side_effect=RuntimeError("usage")):
            self.assertIsNone(run.proc_io("postgis"))

    def test_the_delta_of_a_cold_run(self):
        before = {"read_bytes": 100, "rchar": 10, "majflt": 1, "rss_kb": 1000, "anon_kb": 400}
        after = {"read_bytes": 4196, "rchar": 30, "majflt": 5, "rss_kb": 1500, "anon_kb": 450}
        self.assertEqual(
            run.io_delta(before, after),
            {"read_bytes": 4096, "rchar": 20, "majflt": 4, "rss_kb_before": 1000, "rss_kb_after": 1500,
             "anon_kb_before": 400, "anon_kb_after": 450},
        )
        self.assertIsNone(run.io_delta(None, after))


if __name__ == "__main__":
    unittest.main()
