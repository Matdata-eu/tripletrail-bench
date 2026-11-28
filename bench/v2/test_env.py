#!/usr/bin/env python3
"""Tests of env.py's engine image records (tripletrail-bench#99), against a fake `docker`.

    python3 bench/v2/test_env.py
"""
import os
import shutil
import stat
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import env  # noqa: E402

# Knows one image, under its docker.io name only, as after engines/qlever.sh fell back to
# Docker Hub; any other name is not pulled.
FAKE = """#!/bin/sh
for a; do last=$a; done
if [ "$last" = docker.io/adfreiburg/qlever:commit-ba7b74ccb0 ]; then
  echo 'sha256:22ba|docker.io/adfreiburg/qlever:commit-ba7b74ccb0|docker.io/adfreiburg/qlever@sha256:22bada'
  exit 0
fi
echo "Error response from daemon: No such image: $last" >&2
exit 1
"""


class ImageRecords(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        p = os.path.join(self.dir, "docker")
        with open(p, "w") as f:
            f.write(FAKE)
        os.chmod(p, stat.S_IRWXU)
        self.path = os.environ["PATH"]
        os.environ["PATH"] = self.dir + os.pathsep + self.path

    def tearDown(self):
        os.environ["PATH"] = self.path
        shutil.rmtree(self.dir)

    def test_the_docker_io_fallback_is_found_with_its_digest(self):
        r = env.image(env.QLEVER_IMAGE)
        self.assertEqual(r["ref"], "docker.io/adfreiburg/qlever:commit-ba7b74ccb0")
        self.assertEqual(r["id"], "sha256:22ba")
        self.assertEqual(r["digests"], ["docker.io/adfreiburg/qlever@sha256:22bada"])

    def test_an_image_not_pulled_says_so(self):
        r = env.image("ghcr.io/oxigraph/oxigraph:0.5.13")
        self.assertEqual(r, {"ref": "ghcr.io/oxigraph/oxigraph:0.5.13", "id": "not pulled"})

    def test_a_locally_built_image_records_its_base(self):
        r = env.image("bench-maplib:0.22.0", "mirror.gcr.io/library/python:3.12-slim")
        self.assertEqual(r["id"], "not pulled")
        self.assertEqual(r["base"]["ref"], "mirror.gcr.io/library/python:3.12-slim")

    def test_qlever_is_pinned_the_same_in_its_engine_script(self):
        with open(os.path.join(HERE, "engines", "qlever.sh")) as f:
            self.assertIn("QLEVER_IMAGE:-" + env.QLEVER_IMAGE + "}", f.read())
        self.assertNotIn(":latest", env.QLEVER_IMAGE)


if __name__ == "__main__":
    unittest.main()
