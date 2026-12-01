#!/usr/bin/env python3
"""Tests of check_versions.py and of versions.env being the one place engine versions are set
(tripletrail-bench#140). Offline: no registry is asked.

    python3 bench/v2/test_check_versions.py
"""
import glob
import os
import re
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_versions as cv  # noqa: E402


class Parsing(unittest.TestCase):
    def test_every_engine_has_a_pin(self):
        pins = cv.read()
        for _, name, _ in cv.ENGINES:
            self.assertIn(name, pins)
        self.assertEqual(len(pins["JENA_DIST_SHA512"]), 128)

    def test_the_shell_reads_the_same_values(self):
        names = sorted(cv.read())
        script = f'. "{cv.VERSIONS}"; ' + "; ".join(f'echo "{n}=${n}"' for n in names)
        env = {k: v for k, v in os.environ.items() if k not in names}
        out = subprocess.run(["bash", "-c", script], capture_output=True, text=True, env=env, check=True).stdout
        self.assertEqual(dict(line.split("=", 1) for line in out.splitlines()), cv.read())

    def test_an_environment_variable_overrides_a_pin(self):
        out = subprocess.run(["bash", "-c", f'. "{cv.VERSIONS}"; echo $MAPLIB_VERSION'], capture_output=True,
                             text=True, env={**os.environ, "MAPLIB_VERSION": "9.9.9"}, check=True).stdout
        self.assertEqual(out.strip(), "9.9.9")

    def test_rewrite_changes_only_the_named_lines(self):
        text = '# c\n: "${A:=1.0.0}"\n: "${B:=2.0.0}"\n'
        self.assertEqual(cv.rewrite(text, {"B": "2.1.0"}), '# c\n: "${A:=1.0.0}"\n: "${B:=2.1.0}"\n')

    def test_holds_name_a_prefix_and_a_reason(self):
        for name, (prefix, reason) in cv.holds().items():
            self.assertIn(name, cv.read())
            self.assertTrue(cv.read()[name].startswith(prefix))
            self.assertTrue(reason)


class Newest(unittest.TestCase):
    def test_semver_not_string_order(self):
        self.assertEqual(cv.newest(["0.9.1", "0.24.0", "0.5.13", "latest", "0.25.0-rc1"]), "0.24.0")

    def test_a_prefix_holds_a_major_version(self):
        tags = ["10.8.9", "10.8.14", "11.5.3", "11.5.3-amd64"]
        self.assertEqual(cv.newest(tags), "11.5.3")
        self.assertEqual(cv.newest(tags, "10."), "10.8.14")

    def test_postgis_newest_pgrouting_then_postgis_then_postgresql(self):
        tags = ["16-3.4-3.6.1", "17-3.5-4.0.1", "18-3.6-4.0.1", "18-3.6-4.0.0", "18-3.6-develop", "latest"]
        self.assertEqual(cv.newest_postgis(tags), "18-3.6-4.0.1")
        self.assertEqual(cv.newest_postgis(tags, "17-"), "17-3.5-4.0.1")


class OnePlace(unittest.TestCase):
    """No copy of a pinned version outside versions.env, where a script would read it."""

    def test_no_engine_script_hardcodes_a_pinned_version(self):
        pins = {k: v for k, v in cv.read().items() if k != "JENA_DIST_SHA512"}
        files = glob.glob(os.path.join(HERE, "engines", "*.sh")) + [
            os.path.join(HERE, f) for f in ("env.py", "bench.sh", "suites/shacl/graphdb_validate.sh",
                                            "suites/shacl/run_phase0.py", "suites/shacl/run_shacl.py")]
        for f in files:
            with open(f) as fh:
                text = fh.read()
            for name, v in pins.items():
                self.assertNotRegex(text, r"[:/-]" + re.escape(v) + r"\b", f"{f} repeats {name}={v}")

    def test_docker_compose_runs_the_pinned_postgis(self):
        with open(cv.COMPOSE) as f:
            m = cv.COMPOSE_IMAGE.search(f.read())
        self.assertEqual(m.group(0).split(":")[-1], cv.read()["POSTGIS_TAG"])


if __name__ == "__main__":
    unittest.main()
