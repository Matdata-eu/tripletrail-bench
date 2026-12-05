#!/usr/bin/env python3
"""Tests of summary.py's spatial means (tripletrail-bench#98): a query an engine was asked but
failed or timed out on counts as twice its timeout, a query either answered wrongly is left out
of that pair's mean (#96), and each mean says how many each engine answered.

    python3 site/test_summary.py
"""
import csv
import math
import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summary  # noqa: E402


def row(query, engine, status, p50="", timeout="10", dataset="d"):
    return {"dataset": dataset, "query": query, "engine": engine, "status": status,
            "p50_ms": p50, "timeout_s": timeout}


class SpatialMeans(unittest.TestCase):
    def test_a_failure_counts_as_twice_its_timeout(self):
        rows = [
            row("a", "tripletrail", "ok", "10"), row("a", "qlever", "ok", "40"),
            # TripleTrail timed out: 2 x 10 s, not dropped.
            row("b", "tripletrail", "failed", timeout="10"), row("b", "qlever", "ok", "1000"),
            # A wrong answer is left out of the mean, but counted as not answered.
            row("c", "tripletrail", "ok", "100"), row("c", "qlever", "wrong answer", "5", timeout="1"),
            # Not run on one of them: not compared.
            row("d", "tripletrail", "ok", "1"), row("d", "qlever", "n/a"),
        ]
        [d] = summary.spatial_means(rows)
        q = d["others"]["qlever"]
        ours = math.exp((math.log(10) + math.log(20000)) / 2)
        theirs = math.exp((math.log(40) + math.log(1000)) / 2)
        self.assertAlmostEqual(q["tripletrail"], round(ours, 3))
        self.assertAlmostEqual(q["value"], round(theirs, 3))
        self.assertEqual((q["total"], q["tripletrail_answered"], q["answered"]), (3, 2, 2))

    def test_a_wrong_answer_of_ours_is_left_out_too(self):
        rows = [row("a", "tripletrail", "ok", "10"), row("a", "jena", "ok", "20"),
                row("b", "tripletrail", "wrong answer", "1"), row("b", "jena", "ok", "1000")]
        [d] = summary.spatial_means(rows)
        j = d["others"]["jena"]
        self.assertEqual((j["speedup"], j["total"], j["tripletrail_answered"], j["answered"]), (2.0, 2, 1, 2))
        self.assertIsNone(summary.spatial_time(row("b", "tripletrail", "wrong answer", "1")))

    def test_both_failed_counts_for_both(self):
        rows = [row("a", "tripletrail", "ok", "10"), row("a", "jena", "ok", "10"),
                row("b", "tripletrail", "failed"), row("b", "jena", "failed")]
        [d] = summary.spatial_means(rows)
        self.assertEqual(d["others"]["jena"]["speedup"], 1.0)
        self.assertEqual(d["others"]["jena"]["total"], 2)

    def test_an_unknown_timeout_leaves_the_failure_out(self):
        self.assertIsNone(summary.spatial_time(row("a", "jena", "failed", timeout="")))
        self.assertEqual(summary.spatial_time(row("a", "jena", "failed", timeout="600")), 1_200_000)
        self.assertEqual(summary.spatial_time(row("a", "jena", "ok", "3.5")), 3.5)


def prov(suite, ds, run, date, engines, extract=""):
    return {"suite": suite, "dataset": ds, "run": run, "date": date, "commit": "c", "engines": engines,
            "extract": extract}


class Labels(unittest.TestCase):
    def test_a_tables_runs_name_hardware_and_inference(self):
        p = dict(prov("bsbm", "2785", "1", "2026-12-01", "jena tripletrail"), hardware="16 × EPYC / 61 GiB RAM")
        [r] = summary.table_runs([p], ("bsbm",), {"2785"})
        self.assertEqual((r["hardware"], r["inference"]), ("16 × EPYC / 61 GiB RAM", "none"))
        [r] = summary.table_runs([dict(p, inference="rdfs")], ("bsbm",), {"2785"})
        self.assertEqual(r["inference"], "rdfs")


class SameRunOnly(unittest.TestCase):
    """#95: no speedup between TripleTrail and an engine of another run."""

    def test_an_engine_of_another_run_has_no_speedup(self):
        runs = summary.Runs([prov("bsbm", "2785", "1", "2026-11-22", "jena qlever"),
                             prov("bsbm", "2785", "2", "2026-11-27", "tripletrail")])
        [d] = summary.compare({"bsbm-2785 explore": {"tripletrail": 100.0, "jena": 50.0}}, "qmph",
                              lower_is_better=False, runs=runs,
                              where=lambda k: (("bsbm",), k.split()[0].removeprefix("bsbm-")))
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"jena": {"value": 50.0, "date": "2026-11-22"}})

    def test_engines_of_the_same_run_are_compared(self):
        runs = summary.Runs([prov("bsbm", "2785", "1", "2026-11-22", "jena tripletrail")])
        [d] = summary.compare({"k": {"tripletrail": 100.0, "jena": 50.0}}, "qmph", lower_is_better=False,
                              runs=runs, where=lambda k: (("bsbm",), "2785"))
        self.assertEqual(d["others"]["jena"]["speedup"], 2.0)
        self.assertNotIn("other_runs", d)

    def test_without_a_manifest_the_comparison_stays(self):
        [d] = summary.compare({"k": {"tripletrail": 1.0, "jena": 2.0}}, "ms", runs=summary.Runs([]))
        self.assertEqual(d["others"]["jena"]["speedup"], 2.0)

    def test_spatial_means_of_another_run(self):
        runs = summary.Runs([prov("v2", "osm_benelux", "", "", ""),
                             prov("scale", "osm_benelux", "1", "2026-11-21", "qlever"),
                             prov("scale", "osm_benelux", "2", "2026-11-27", "tripletrail")])
        rows = [row("a", "tripletrail", "ok", "10", dataset="osm_benelux"),
                row("a", "qlever", "ok", "40", dataset="osm_benelux")]
        [d] = summary.spatial_means(rows, runs)
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"qlever": {"date": "2026-11-21", "total": 1}})

    def test_another_extract_is_another_run(self):
        runs = summary.Runs([prov("scale", "osm_europe", "1", "2026-11-28", "qlever", "aaaaaaaaaaaa"),
                             prov("scale", "osm_europe", "1", "2026-11-28", "tripletrail", "bbbbbbbbbbbb")])
        [d] = summary.compare({"k": {"tripletrail": 1.0, "qlever": 2.0}}, "ms", runs=runs,
                              where=lambda k: (("scale",), "osm_europe"))
        self.assertEqual(d["others"], {})
        self.assertEqual(d["other_runs"], {"qlever": {"value": 2.0, "date": "2026-11-28"}})

    def test_the_same_extract_in_one_run_is_compared(self):
        runs = summary.Runs([prov("scale", "osm_europe", "1", "2026-11-28", "qlever tripletrail", "aaaaaaaaaaaa")])
        [d] = summary.compare({"k": {"tripletrail": 1.0, "qlever": 2.0}}, "ms", runs=runs,
                              where=lambda k: (("scale",), "osm_europe"))
        self.assertEqual(d["others"]["qlever"]["speedup"], 2.0)


def write_csv(d, name, cols, rows_):
    with open(os.path.join(d, name), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows_)


PROV = ["suite", "dataset", "machine", "cpus", "commit", "date", "engines", "budget", "run", "extract"]


class WebsiteTables(unittest.TestCase):
    """tripletrail-website#21: the site's tables, from summary.json alone."""

    def setUp(self):
        self.dir = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.dir)

    def tables(self):
        prov = summary.rows(self.dir, "provenance.csv")
        return summary.tables(self.dir, prov, summary.Runs(prov))

    def test_a_cell_of_another_run_is_marked_and_the_runs_named(self):
        write_csv(self.dir, "provenance.csv", PROV, [
            ["bsbm", "2785", "ccx43", "16", "a9aae02", "2026-11-22", "jena", "", "1", ""],
            ["bsbm", "2785", "ccx43", "16", "c875571", "2026-11-27", "tripletrail", "", "2", ""],
            ["bsbm", "28480", "ccx43", "16", "a9aae02", "2026-11-22", "jena tripletrail", "", "1", ""]])
        write_csv(self.dir, "bsbm_qmph.csv", ["scale", "usecase", "engine", "qmph", "note", "wrong"], [
            ["bsbm-2785", "explore", "tripletrail", "200", "", ""], ["bsbm-2785", "explore", "jena", "10", "", ""],
            ["bsbm-28480", "explore", "tripletrail", "50", "", ""],
            ["bsbm-28480", "explore", "jena", "5", "skipped 2 of 12", "1"],
            ["bsbm-28480", "update", "qlever", "", "", ""]])
        t = self.tables()["bsbm_qmph"]
        cells = {r["key"]: r["cells"] for r in t["rows"]}
        self.assertEqual(cells["bsbm-2785 explore"]["jena"],
                         {"value": 10.0, "status": "ok", "other_run": "2026-11-22"})
        self.assertNotIn("other_run", cells["bsbm-28480 explore"]["jena"])
        self.assertEqual(cells["bsbm-28480 explore"]["jena"]["status"], "wrong")
        self.assertEqual(cells["bsbm-28480 explore"]["jena"]["note"], "skipped 2 of 12")
        self.assertEqual(cells["bsbm-28480 update"]["qlever"], {"value": None, "status": "n/a"})
        # Run 1 measured both scales: one entry, with both datasets.
        self.assertEqual([(r["run"], r["date"], r["commit"], r["engines"], r["datasets"]) for r in t["runs"]],
                         [("1", "2026-11-22", "a9aae02", ["jena", "tripletrail"], ["2785", "28480"]),
                          ("2", "2026-11-27", "c875571", ["tripletrail"], ["2785"])])

    def test_trainmarks_means_leave_out_the_update_and_an_incomplete_engine(self):
        write_csv(self.dir, "trainmarks_queries.csv", ["scale", "query", "engine", "warm_ms", "cold_ms", "check"], [
            ["medium", "q1", "tripletrail", "4", "", ""], ["medium", "q2", "tripletrail", "9", "", ""],
            ["medium", summary.TRAINMARKS_UPDATE, "tripletrail", "1000", "", ""],
            ["medium", "q1", "jena", "8", "", ""], ["medium", "q2", "jena", "", "", ""]])
        cells = {r["key"]: r["cells"] for r in self.tables()["trainmarks"]["rows"]}
        self.assertEqual(cells["medium queries"]["tripletrail"], {"value": 6.0, "status": "ok"})
        self.assertEqual(cells["medium queries"]["jena"], {"value": None, "status": "failed"})

    def test_geographica_and_failed_updates(self):
        write_csv(self.dir, "geographica.csv", ["engine", "queries", "answered", "partial", "timeout", "error", "fastest"],
                  [["tripletrail", "43", "40", "3", "0", "0", "34"]])
        write_csv(self.dir, "updates.csv", ["dataset", "engine", "op", "size", "us_per_triple", "failed"], [
            ["bsbm-28480", "oxigraph", "insert", "1000000", "", "1"],
            ["bsbm-28480", "oxigraph", "insert", "10", "226.1", "0"]])
        t = self.tables()
        self.assertEqual({r["key"]: r["cells"]["tripletrail"]["value"] for r in t["geographica"]["rows"]}["fastest"], 34)
        u = t["updates_us_per_triple"]["rows"]
        self.assertEqual([r["key"] for r in u], ["bsbm-28480 insert 10", "bsbm-28480 insert 1000000"])
        self.assertEqual(u[1]["cells"]["oxigraph"], {"value": None, "status": "failed"})


if __name__ == "__main__":
    unittest.main()
