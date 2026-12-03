#!/usr/bin/env python3
"""Tests of compare.py's reference rule (tripletrail-bench#96): PostGIS when it answered, else
the majority of the engines that answered, and never one engine alone; and of majority.py, the
same rule for result sizes.

    python3 bench/v2/test_compare.py
"""
import csv
import json
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import compare  # noqa: E402
import majority  # noqa: E402

QID = "agg_total_length"  # a scalars query: one number per run


def write(folder, answers, triples=None, sha=None, version=None):
    """answers: {engine: [value of run 0, value of run 1, ...]}; triples: {engine: n} for load.json,
    sha: {engine: the SHA-256 of its OSM file} there too, version: {engine: its data version}."""
    for e, values in answers.items():
        os.makedirs(os.path.join(folder, e), exist_ok=True)
        runs = [{"index": i, "ok": True, "result": {"values": [v]}} for i, v in enumerate(values)]
        with open(os.path.join(folder, e, f"{QID}.json"), "w") as f:
            json.dump({"qid": QID, "status": "ok", "runs": runs}, f)
        if triples and e in triples:
            load = {"triples": triples[e]}
            if sha and e in sha:
                load["extract"] = {"sha256": sha[e], "date": "2026-11-28T21:21:02Z", "url": "x"}
                if version and e in version:
                    load["extract"]["data_version"] = version[e]
            with open(os.path.join(folder, e, "load.json"), "w") as f:
                json.dump(load, f)


def rows(folder):
    old = sys.argv
    sys.argv = ["compare.py", folder]
    try:
        compare.main()
    finally:
        sys.argv = old
    with open(os.path.join(folder, "correctness.csv"), newline="") as f:
        return {r["engine"]: r for r in csv.DictReader(f) if r["qid"] == QID}


class ReferenceRule(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self._stdout = sys.stdout
        sys.stdout = open(os.devnull, "w")

    def tearDown(self):
        sys.stdout.close()
        sys.stdout = self._stdout
        shutil.rmtree(self.dir)

    def test_postgis_is_the_reference_when_it_answered(self):
        write(self.dir, {"postgis": [10.0], "tripletrail": [10.0], "qlever": [11.0], "jena": [11.0]})
        r = rows(self.dir)
        self.assertNotIn("postgis", r)
        self.assertEqual({e: x["reference"] for e, x in r.items()}, {e: "postgis" for e in r})
        self.assertEqual(r["tripletrail"]["match"], "1")
        # PostGIS wins over a majority that disagrees with it.
        self.assertEqual(r["qlever"]["mismatch"], "1")
        self.assertEqual(r["jena"]["mismatch"], "1")

    def test_without_postgis_the_majority_is_the_reference(self):
        write(self.dir, {"tripletrail": [10.0, 5.0], "qlever": [11.0, 5.0], "graphdb": [11.0, 5.0]})
        r = rows(self.dir)
        self.assertEqual({x["reference"] for x in r.values()}, {"majority"})
        # TripleTrail is the one that differs in run 0, so it is the one charged with it.
        self.assertEqual((r["tripletrail"]["match"], r["tripletrail"]["mismatch"]), ("1", "1"))
        for e in ("qlever", "graphdb"):
            self.assertEqual((r[e]["match"], r[e]["mismatch"]), ("2", "0"))
        self.assertEqual(compare.verdicts(self.dir)[(QID, "tripletrail")][0], "mismatch")
        self.assertEqual(compare.verdicts(self.dir)[(QID, "qlever")][0], "ok")

    def test_no_majority_means_no_reference(self):
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [12.0]})
        r = rows(self.dir)
        for e in r:
            self.assertEqual((r[e]["mismatch"], r[e]["no_reference"]), ("0", "1"))
            self.assertEqual(compare.verdicts(self.dir)[(QID, e)][0], "unchecked")

    def test_two_engines_that_disagree_have_no_reference(self):
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0]})
        r = rows(self.dir)
        self.assertEqual((r["qlever"]["mismatch"], r["qlever"]["no_reference"]), ("0", "1"))
        self.assertEqual((r["tripletrail"]["mismatch"], r["tripletrail"]["no_reference"]), ("0", "1"))

    def test_tripletrail_alone_is_never_the_reference(self):
        write(self.dir, {"tripletrail": [10.0]})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["match"], r["tripletrail"]["no_reference"]), ("0", "1"))
        self.assertEqual(compare.verdicts(self.dir)[(QID, "tripletrail")][0], "unchecked")

    def test_the_majority_is_taken_on_the_extract_most_engines_loaded(self):
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [11.0]},
              triples={"tripletrail": 201, "qlever": 200, "graphdb": 200})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["mismatch"], r["tripletrail"]["other_extract"]), ("0", "1"))
        self.assertIn("other extract", r["tripletrail"]["note"])
        self.assertEqual((r["qlever"]["match"], r["graphdb"]["match"]), ("1", "1"))

    def test_the_extract_is_its_sha256_when_every_engine_has_one(self):
        # The same triple count from another OSM file is another extract (#95).
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [11.0]},
              triples={"tripletrail": 200, "qlever": 200, "graphdb": 200},
              sha={"tripletrail": "b" * 64, "qlever": "a" * 64, "graphdb": "a" * 64})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["mismatch"], r["tripletrail"]["other_extract"]), ("0", "1"))
        self.assertIn("SHA-256 bbbbbbbbbbbb against SHA-256 aaaaaaaaaaaa", r["tripletrail"]["note"])

    def test_another_data_version_of_one_file_is_another_extract(self):
        # N-Triples made by another osm_scale.py from the same OSM file are other data (#160);
        # version 1 is what load.json without a version means.
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [11.0]},
              triples={"tripletrail": 200, "qlever": 200, "graphdb": 200},
              sha={"tripletrail": "a" * 64, "qlever": "a" * 64, "graphdb": "a" * 64},
              version={"tripletrail": 2, "graphdb": 1})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["mismatch"], r["tripletrail"]["other_extract"]), ("0", "1"))
        self.assertIn("SHA-256 aaaaaaaaaaaa data v2 against SHA-256 aaaaaaaaaaaa", r["tripletrail"]["note"])

    def test_one_sha256_is_one_extract_whatever_the_counts(self):
        # An engine that counts a triple more on the same file still disagrees on its own.
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [11.0]},
              triples={"tripletrail": 201, "qlever": 200, "graphdb": 200},
              sha={"tripletrail": "a" * 64, "qlever": "a" * 64, "graphdb": "a" * 64})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["mismatch"], r["tripletrail"]["other_extract"]), ("1", "0"))

    def test_counts_decide_when_an_engine_has_no_sha256(self):
        # Results from before the SHA-256 was kept: the triple counts, as before.
        write(self.dir, {"tripletrail": [10.0], "qlever": [11.0], "graphdb": [11.0]},
              triples={"tripletrail": 201, "qlever": 200, "graphdb": 200},
              sha={"tripletrail": "a" * 64, "qlever": "a" * 64})
        r = rows(self.dir)
        self.assertEqual(r["tripletrail"]["other_extract"], "1")
        self.assertIn("201 triples against 200 triples", r["tripletrail"]["note"])


def write_runs(folder, qid, kind, answers):
    """answers: {engine: [result of run 0, ...]} for any result kind."""
    for e, results in answers.items():
        os.makedirs(os.path.join(folder, e), exist_ok=True)
        runs = [{"index": i, "ok": True, "result": r} for i, r in enumerate(results)]
        with open(os.path.join(folder, e, f"{qid}.json"), "w") as f:
            json.dump({"qid": qid, "kind": kind, "status": "ok", "runs": runs}, f)


def rows_of(folder, qid):
    old = sys.argv
    sys.argv = ["compare.py", folder]
    try:
        compare.main()
    finally:
        sys.argv = old
    with open(os.path.join(folder, "correctness.csv"), newline="") as f:
        return {r["engine"]: r for r in csv.DictReader(f) if r["qid"] == qid}


class MethodDifferences(unittest.TestCase):
    """Answers that differ from PostGIS because of the reference's method (tripletrail-bench#113)."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self._stdout = sys.stdout
        sys.stdout = open(os.devnull, "w")

    def tearDown(self):
        sys.stdout.close()
        sys.stdout = self._stdout
        shutil.rmtree(self.dir)

    def notes(self, notes):
        with open(os.path.join(self.dir, "reference_notes.json"), "w") as f:
            json.dump(notes, f)

    def test_a_shortest_path_has_one_cost(self):
        path = lambda total, digest: {"n": 3, "total": total, "digest": digest}  # noqa: E731
        # Run 0: pgr_bdDijkstra costs more than pgr_dijkstra, and the engine has pgr_dijkstra's
        # cost. Run 1: the engine costs more than both, which stays a mismatch.
        write_runs(self.dir, "route_dijkstra", "path", {"postgis": [path(10.0, "a"), path(10.0, "a")]})
        write_runs(self.dir, "route_bddijkstra", "path", {
            "postgis": [path(12.0, "b"), path(10.0, "a")],
            "tripletrail": [path(10.0, "a"), path(11.0, "c")]})
        r = rows_of(self.dir, "route_bddijkstra")["tripletrail"]
        self.assertEqual((r["match"], r["method"], r["mismatch"]), ("0", "1", "1"))
        self.assertIn("pgr_bdDijkstra costs more than pgr_dijkstra", r["note"])
        self.assertEqual(compare.verdicts(self.dir)[("route_bddijkstra", "tripletrail")][0], "mismatch")

    def test_the_kth_neighbour_on_the_spheroid(self):
        ids = lambda *n: {"n": len(n), "ids": [f"http://x/op/{i}" for i in n]}  # noqa: E731
        write_runs(self.dir, "knn_ops", "ranked", {
            "postgis": [ids(1, 2, 3), ids(1, 2, 3)],
            "tripletrail": [ids(1, 2, 4), ids(1, 2, 5)]})
        self.notes({"knn_ops": {"rule": "spheroid_knn", "source": "test",
                                "runs": {"0": {"reference": "http://x/op/3", "spheroid": "http://x/op/4"}}}})
        r = rows_of(self.dir, "knn_ops")["tripletrail"]
        # Run 0 is the traced one; run 1 has no note and stays a mismatch.
        self.assertEqual((r["method"], r["mismatch"]), ("1", "1"))
        self.assertIn("op/4 is k-th on the spheroid", r["note"])

    def test_a_threshold_join_agrees_within_the_band(self):
        write(self.dir, {"postgis": [100.0], "tripletrail": [102.0], "qlever": [103.0]})
        self.notes({QID: {"rule": "threshold_band", "source": "test", "band_m": 0.01, "rows": 2}})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["method"], r["tripletrail"]["mismatch"]), ("1", "0"))
        self.assertIn("within 1 cm of the threshold", r["tripletrail"]["note"])
        self.assertEqual(compare.verdicts(self.dir)[(QID, "tripletrail")][0], "ok")
        # Three rows off is more than the band.
        self.assertEqual((r["qlever"]["method"], r["qlever"]["mismatch"]), ("0", "1"))

    def test_the_answer_under_another_earth_model(self):
        # tripletrail-bench#118: an answer equal to the same query's answer on a sphere (worked out
        # from the data) is a method difference; any other differing answer stays a mismatch.
        ids = lambda *n: {"n": len(n), "digest": "-".join(map(str, n)), "ids": [f"http://x/sig/{i}" for i in n]}  # noqa: E731
        write_runs(self.dir, "sel_distance", "ids", {
            "postgis": [ids(1, 2), ids(1, 2)],
            "jena": [ids(1, 2, 3), ids(1, 2, 3)]})
        self.notes({"sel_distance": {"rule": "models", "source": "test",
                                     "runs": {"0": {"models": {"on a sphere": {"ids": ["http://x/sig/1", "http://x/sig/2", "http://x/sig/3"]}}}}}})
        r = rows_of(self.dir, "sel_distance")["jena"]
        self.assertEqual((r["method"], r["mismatch"]), ("1", "1"))
        self.assertIn("method: the answer on a sphere", r["note"])

    def test_groups_under_another_projection(self):
        g = lambda a, b: {"groups": {"http://x/r/a": a, "http://x/r/b": b}}  # noqa: E731
        write_runs(self.dir, "join_op_region", "groups", {
            "postgis": [g(10.0, 5.0)], "qlever": [g(11.0, 4.0)], "jena": [g(11.0, 5.0)]})
        self.notes({"join_op_region": {"rule": "models", "source": "test",
                                       "models": {"with edges straight in Web Mercator": {"groups": {"http://x/r/a": 11.0, "http://x/r/b": 4.0}}}}})
        r = rows_of(self.dir, "join_op_region")
        self.assertEqual((r["qlever"]["method"], r["qlever"]["mismatch"]), ("1", "0"))
        self.assertEqual((r["jena"]["method"], r["jena"]["mismatch"]), ("0", "1"))

    def test_a_count_between_the_earth_models_and_a_traced_error(self):
        write(self.dir, {"postgis": [100.0], "qlever": [104.0], "jena": [90.0], "graphdb": [111.0]})
        self.notes({QID: [{"rule": "threshold_band", "source": "test", "band_m": 0.01, "rows": 2},
                          {"rule": "models", "source": "test", "range": True,
                           "models": {"on a sphere": {"values": [110.0]}},
                           "errors": [{"answer": {"values": [90.0]}, "why": "measured from the wrong point"}]}]})
        r = rows(self.dir)
        self.assertEqual((r["qlever"]["method"], r["qlever"]["mismatch"]), ("1", "0"))
        self.assertIn("between the reference and the answer on a sphere", r["qlever"]["note"])
        # Outside the range: a mismatch; a traced error: a mismatch with its reason.
        self.assertEqual((r["graphdb"]["method"], r["graphdb"]["mismatch"]), ("0", "1"))
        self.assertEqual((r["jena"]["method"], r["jena"]["mismatch"]), ("0", "1"))
        self.assertIn("traced: measured from the wrong point", r["jena"]["note"])

    def test_notes_do_not_apply_without_postgis(self):
        write(self.dir, {"tripletrail": [102.0], "qlever": [100.0], "jena": [100.0]})
        self.notes({QID: {"rule": "threshold_band", "source": "test", "band_m": 0.01, "rows": 2}})
        r = rows(self.dir)
        self.assertEqual((r["tripletrail"]["method"], r["tripletrail"]["mismatch"]), ("0", "1"))


class MajorityOfSizes(unittest.TestCase):
    """majority.wrong, the same rule for Sparqloscope's and Trainmarks' result sizes."""

    def test_the_odd_one_out_is_wrong(self):
        self.assertEqual(majority.wrong({"tripletrail": 3, "qlever": 3, "jena": 4}), {"jena"})
        self.assertEqual(majority.wrong({"tripletrail": 4, "qlever": 3, "jena": 3}), {"tripletrail"})

    def test_no_majority_says_nothing(self):
        self.assertEqual(majority.wrong({"tripletrail": 3, "qlever": 4}), set())
        self.assertEqual(majority.wrong({"tripletrail": 1, "qlever": 1, "jena": 2, "graphdb": 2}), set())
        self.assertEqual(majority.wrong({"tripletrail": 1, "qlever": 2, "jena": 3}), set())

    def test_one_engine_alone_is_never_right_by_default(self):
        self.assertEqual(majority.wrong({"tripletrail": 3}), set())


if __name__ == "__main__":
    unittest.main()
