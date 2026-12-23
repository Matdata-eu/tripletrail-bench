"""python3 test_release_check.py"""
import argparse
import contextlib
import io
import json
import os
import tempfile
import unittest

from release_check import answer, ends_ordered, report, turns


def rows(build, ms, peak=100, answers=("200 a",), suite="s"):
    return [{"suite": suite, "case": c, "build": build, "start": i, "first": 0, "ms": m, "peak": peak, "answers": list(answers)}
            for c, all_ms in ms.items() for i, m in enumerate(all_ms)]


class Report(unittest.TestCase):
    def table(self, data):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "r"), "w") as f:
                f.writelines(json.dumps(r) + "\n" for r in data)
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                report(argparse.Namespace(work=d, results="r", compare=None, flagged=False, floor=1.0))
        return {x.split(" | ")[1]: x.rsplit("|", 2)[1].strip() for x in out.getvalue().splitlines()[2:]}

    def test_flags(self):
        old = rows("old", {"same": [10, 11, 12], "slow": [10, 11, 12], "noisy": [10, 11, 30], "tiny": [0.2, 0.2, 0.2]})
        new = rows("new", {"same": [11, 11, 12], "slow": [20, 21, 22], "noisy": [10, 20, 25], "tiny": [0.5, 0.5, 0.5]})
        self.assertEqual(self.table(old + new), {"same": "", "slow": "slower", "noisy": "slower?", "tiny": ""})

    def test_memory_and_answers(self):
        got = self.table(rows("old", {"a": [10]}) + rows("new", {"a": [10]}, 300, ("200 b",)))
        self.assertEqual(got, {"a": "memory, ANSWERS"})

    def test_timeout_is_no_wrong_answer(self):
        got = self.table(rows("old", {"a": [120000]}, answers=("503 The operation took longer than its timeout",)) + rows("new", {"a": [10]}))
        self.assertEqual(got, {"a": "old timed out"})

    def test_a_failure_in_both_builds_is_flagged(self):
        for suite, bad, good, flag in (
            ("s", "400 bad query", "200 a", "failed (400 bad query)"),
            ("clients", "412 errors, 0 wrong x", "0 errors, 0 wrong ", "412 errors, 0 wrong x"),
            ("clients", "0 errors, 3 wrong ", "0 errors, 0 wrong ", "0 errors, 3 wrong"),
            ("bsbm", "2 timeouts, rows ['1']", "0 timeouts, rows ['1']", "2 timeouts"),
            ("load", "1", "0", "load failed (1)"),
        ):
            both = [self.table(rows("old", {"a": [10]}, answers=(x,), suite=suite) + rows("new", {"a": [10]}, answers=(x,), suite=suite))["a"] for x in (bad, good)]
            self.assertEqual(both, [f"old {flag}, new {flag}", ""])

    def test_one_round_is_compared_with_the_first(self):
        old, new = rows("old", {"a": [50]}), rows("new", {"a": [5]})
        old[0].update(rounds=1, first=50)
        new[0].update(rounds=3, first=49)
        self.assertEqual(self.table(new + old), {"a": ""})


class Runs(unittest.TestCase):
    def test_order_turns_around(self):
        a = argparse.Namespace(bin=["o=/o", "n=/n"], starts=3)
        self.assertEqual([b for _, b, _ in turns(a)], ["o", "n", "n", "o", "o", "n"])

    def test_answers_without_order_and_versions(self):
        self.assertEqual(answer(200, b"a\nb\n"), answer(200, b"b\na\n"))
        self.assertNotEqual(answer(200, b"a\nb\n"), answer(200, b"a\nc\n"))
        self.assertNotEqual(answer(200, b"a\nb\n", True), answer(200, b"b\na\n", True))
        self.assertTrue(ends_ordered("SELECT ?a { ?a ?b ?c } order by ?a LIMIT 3"))
        self.assertFalse(ends_ordered("SELECT ?a { { SELECT ?a { ?a ?b ?c } ORDER BY ?a LIMIT 3 } }"))
        self.assertEqual(answer(200, b'{"n": 1, "dataVersion": 1}'), answer(200, b'{"n": 1, "dataVersion": 2}'))


if __name__ == "__main__":
    unittest.main()
