"""Tests of suites/users/report.py (tripletrail-bench#174)."""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "suites", "users"))
import report  # noqa: E402


def row(level, users, p95, errors=0, wrong=0, workload="users-ro"):
    return {"engine": "tripletrail", "scenario": "users", "inference": level, "think_ms": 1000,
            "workload": workload, "clients": users, "seconds": 30, "ops_per_s": users * 0.9,
            "all": {"n": users * 27, "p50_ms": p95 / 3, "p90_ms": p95 / 2, "p95_ms": p95, "p99_ms": p95 * 2,
                    "max_ms": p95 * 3, "mean_ms": p95 / 3, "errors": errors, "wrong": wrong}, "ops": {}}


class UsersReport(unittest.TestCase):
    def test_served_needs_p95_no_errors_and_right_answers(self):
        rows = [row("rdfs", 100, 5), row("rdfs", 1000, 50), row("rdfs", 10000, 2500),
                row("none", 100, 5, wrong=2700), row("owl-rl", 100, 5), row("owl-rl", 1000, 20, errors=3)]
        best = report.served(rows, 1000)
        self.assertEqual(best[("tripletrail", "rdfs", "users-ro")], 1000)
        self.assertEqual(best[("tripletrail", "none", "users-ro")], 0)
        self.assertEqual(best[("tripletrail", "owl-rl", "users-ro")], 100)

    def test_report_names_hardware_levels_and_wrong_answers(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "results.jsonl"), "w") as f:
                for r in [row("none", 100, 5, wrong=12), row("rdfs", 100, 6)]:
                    f.write(json.dumps(r) + "\n")
            json.dump([{"engine": "tripletrail", "inference": "rdfs", "inferred_triples": 1234,
                        "rss_after_start": "300 MiB", "load": {"load_s": 1.5, "start_s": 0.5}}],
                      open(os.path.join(d, "levels.json"), "w"))
            json.dump({"cpu": "AMD EPYC-Milan Processor", "cpus": 16, "memory": "64291320 kB",
                       "tripletrail_commit": "ffedff2c00", "bench_commit": "dea477f00"},
                      open(os.path.join(d, "env.json"), "w"))
            md = report.report(d, 1000)
        self.assertIn("AMD EPYC-Milan Processor, 16 cores, 61 GB RAM", md)
        self.assertIn("| tripletrail | rdfs | 1,234 | 300 MiB | 2.0 |", md)
        self.assertIn("12 wrong", md)
        self.assertIn("| users-ro | 0 | 100 |", md)


if __name__ == "__main__":
    unittest.main()
