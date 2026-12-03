#!/usr/bin/env python3
"""Tests of the OSM datasets' IRIs (tripletrail-bench#160): each OSM object its own IRI, with
one class and one geometry.

    python3 bench/v2/test_osm_data.py
"""
import json
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "data"))
import osm_ids  # noqa: E402
import osm_scale  # noqa: E402

OSM = "https://www.openstreetmap.org/"
SQUARE = {"type": "Polygon", "coordinates": [[[5, 60], [5.1, 60], [5.1, 60.1], [5, 60.1], [5, 60]]]}
LINE = {"type": "LineString", "coordinates": [[5, 60], [5.1, 60.1]]}


def feature(uid, geometry, **tags):
    return {"type": "Feature", "id": uid, "geometry": geometry, "properties": tags}


def triples(which, features):
    """The N-Triples osm_scale.py writes for `features`, as (subject, predicate, object)."""
    chunk = "\n".join("\x1e" + json.dumps(f) for f in features).encode() + b"\n"
    text, _, _ = osm_scale.convert((which, chunk))
    return [re.match(r"(<[^>]*>) (<[^>]*>) (.*) \.$", line).groups() for line in text.splitlines()]


class Iris(unittest.TestCase):
    def test_areas_get_the_iri_of_their_way_or_relation(self):
        self.assertEqual(osm_ids.iri("a246"), OSM + "way/123")
        self.assertEqual(osm_ids.iri("a11"), OSM + "relation/5")
        self.assertEqual(osm_ids.iri("w246"), OSM + "way/246")
        self.assertEqual(osm_ids.iri("r5"), OSM + "relation/5")
        self.assertEqual(osm_ids.iri("n7"), OSM + "node/7")
        self.assertTrue(osm_ids.from_way("a246"))
        self.assertFalse(osm_ids.from_way("a11"))
        self.assertFalse(osm_ids.from_way("w246"))

    def test_one_class_and_geometry_per_iri(self):
        rows = triples("a", [
            # An area from way 123, an area from relation 5, and way 246: the area's raw number.
            feature("a246", SQUARE, landuse="forest"),
            feature("a11", SQUARE, landuse="meadow"),
            feature("w246", LINE, railway="rail"),
            # Way 300, closed and tagged both: its line (a track) and its area (a land use).
            feature("w300", LINE, railway="rail", landuse="railway"),
            feature("a600", SQUARE, railway="rail", landuse="railway"),
        ])
        types = {}
        geometries = {}
        wkts = {}
        for s, p, o in rows:
            if p.endswith("#type>") and "/geom/" not in s:
                types.setdefault(s, []).append(o)
            elif p.endswith("#hasGeometry>"):
                geometries.setdefault(s, []).append(o)
            elif p.endswith("#asWKT>"):
                wkts.setdefault(s, []).append(o)
        self.assertEqual(types, {
            f"<{OSM}way/123>": ["<http://example.org/bench/OsmLanduse>"],
            f"<{OSM}relation/5>": ["<http://example.org/bench/OsmLanduse>"],
            f"<{OSM}way/246>": ["<http://example.org/bench/OsmTrack>"],
            f"<{OSM}way/300>": ["<http://example.org/bench/OsmTrack>"],
        })
        self.assertTrue(all(len(g) == 1 for g in geometries.values()), geometries)
        self.assertTrue(all(len(w) == 1 for w in wkts.values()), wkts)
        self.assertEqual(len(geometries), 4)

    def test_set_b_keeps_a_closed_ways_line(self):
        rows = triples("b", [feature("w8", LINE, highway="service", building="yes"),
                             feature("a16", SQUARE, highway="service", building="yes"),
                             feature("a18", SQUARE, building="house")])
        classes = sorted((s, o) for s, p, o in rows if p.endswith("#type>") and "/geom/" not in s)
        self.assertEqual(classes, [(f"<{OSM}way/8>", "<http://example.org/bench/OsmHighway>"),
                                   (f"<{OSM}way/9>", "<http://example.org/bench/OsmBuilding>")])


if __name__ == "__main__":
    unittest.main()
