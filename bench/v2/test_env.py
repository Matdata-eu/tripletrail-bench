#!/usr/bin/env python3
"""Tests of env.py's engine image records (tripletrail-bench#99), against a fake `docker`.

    python3 bench/v2/test_env.py
"""
import os
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import env  # noqa: E402

# Knows one image, under its docker.io name only, as after engines/qlever.sh fell back to
# Docker Hub; any other name is not pulled. A --format template fails the way it did on the
# ccx43 runners' Docker CLI (tripletrail-bench#133).
FAKE = """#!/bin/sh
for a; do
  case $a in --format*) echo 'template parsing error: template: :1:15: executing "" at <.RepoTags>: wrong type for value; expected []string; got []interface {}' >&2; exit 1 ;; esac
  last=$a
done
if [ "$last" = docker.io/adfreiburg/qlever:commit-ba7b74ccb0 ]; then
  cat <<'J'
[{"Id": "sha256:22ba", "RepoTags": ["docker.io/adfreiburg/qlever:commit-ba7b74ccb0"],
  "RepoDigests": ["docker.io/adfreiburg/qlever@sha256:22bada"], "Os": "linux"}]
J
  exit 0
fi
echo "[]"
echo "Error response from daemon: No such image: $last" >&2
exit 1
"""


def real_docker_image():
    """An image the local Docker daemon has, or None when there is no daemon or no image."""
    try:
        r = subprocess.run(["docker", "image", "ls", "--format", "{{.Repository}}:{{.Tag}}"],
                           capture_output=True, text=True, timeout=30)
    except Exception:  # noqa: BLE001
        return None
    names = [n for n in r.stdout.split() if "<none>" not in n] if r.returncode == 0 else []
    return names[0] if names else None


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
        r = env.image("mirror.gcr.io/adfreiburg/qlever:commit-ba7b74ccb0")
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

    def test_qlever_is_pinned_from_versions_env_like_its_engine_script(self):
        with open(os.path.join(HERE, "engines", "qlever.sh")) as f:
            self.assertIn("QLEVER_IMAGE:-mirror.gcr.io/adfreiburg/qlever:$QLEVER_BUILD}", f.read())
        if "QLEVER_BUILD" not in os.environ:
            self.assertEqual(env.QLEVER_IMAGE, "mirror.gcr.io/adfreiburg/qlever:" + env.read_versions()["QLEVER_BUILD"])
        self.assertNotIn(":latest", env.QLEVER_IMAGE)


class RealDocker(unittest.TestCase):
    """Against the real `docker image inspect` output, when a daemon with an image is here."""

    def test_a_present_image_has_its_id_tags_and_digests(self):
        name = real_docker_image()
        if not name:
            self.skipTest("no Docker daemon with an image here")
        r = env.image(name)
        self.assertTrue(r["id"].startswith("sha256:"), r)
        self.assertIn(name, r["tags"])
        self.assertIsInstance(r["digests"], list)

    def test_a_missing_image_is_not_pulled(self):
        if not real_docker_image():
            self.skipTest("no Docker daemon with an image here")
        r = env.image("bench-env-test-missing:0")
        self.assertEqual(r, {"ref": "bench-env-test-missing:0", "id": "not pulled"})


if __name__ == "__main__":
    unittest.main()
