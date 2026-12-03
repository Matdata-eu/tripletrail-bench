"""OSM IRIs from osmium's `--add-unique-id=type_id` ids, shared by osm_extract.py and osm_scale.py.

osmium gives a node `n<id>`, a way `w<id>` and a relation `r<id>` their OSM ids, but an area
`a<n>` the area id it numbers areas with: `n = 2 * id` for an area from a closed way and
`n = 2 * id + 1` for one from a multipolygon relation. Before data version 2 the area id was
taken as a way id, so an area could get the IRI of another way (`a246`, from way 123, became
way/246) and features shared IRIs (tripletrail-bench#160).
"""

OSM = "https://www.openstreetmap.org/"

# The version of the OSM datasets' N-Triples, in their meta files: results of different
# versions are not compared as answers to the same data.
#   1: area ids taken as way ids.
#   2: an area's IRI is its way's or relation's; one class per OSM object (#160).
DATA_VERSION = 2

KIND = {"n": "node", "w": "way", "r": "relation"}


def iri(uid):
    """The IRI of the OSM object of an osmium `type_id` id (`n1`, `w2`, `r3`, `a6`)."""
    kind, rest = uid[0], uid[1:]
    if kind == "a":
        n = int(rest)
        return f"{OSM}way/{n // 2}" if n % 2 == 0 else f"{OSM}relation/{(n - 1) // 2}"
    return f"{OSM}{KIND[kind]}/{rest}"


def from_way(uid):
    """Whether an osmium id is a closed way's area, which osmium exports beside the way's line."""
    return uid[0] == "a" and int(uid[1:]) % 2 == 0
