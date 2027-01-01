"""Compare the optional five links with the catalog and the registered cases."""
from collections import Counter
from itertools import combinations
import json
import unittest

from casaubon import catalog
from casaubon.registry import DOCS, SOURCES
from tests.test_agreement_topology import M, P, T, measure, skeleton


EDITIONS = SOURCES / "_editions"
C, G, K = "Cyril12", "Gregory101", "553"
X = "crucified(word,human)"
EXPECTED = {
    "E04": (G, T),
    "E05": (G, M),
    "E09": (K, M),
    "E10": (K, T),
    "E11": (K, X),
}


def perimeters(grants):
    # Close each intersection before taking the union of the two questions.
    faces = skeleton(grants)
    return {q: measure(faces[P] | faces.get(q, set())) for q in (T, M)}


class ParallelEdition(unittest.TestCase):
    def setUp(self):
        path = EDITIONS / "links.json"
        self.assertTrue(path.is_file(), "Missing supplemental evidence for the two perimeters")
        self.rows = json.loads(path.read_text(encoding="utf-8"))
        self.assertIsInstance(self.rows, list)
        self.assertEqual(len(self.rows), 5)
        self.links = {r["evidence"]: (r["document"], r["literal"]) for r in self.rows}
        self.assertEqual(self.links, EXPECTED)
        self.catalog = {p.id: p for p in catalog.load()}
        self.linked = {key: frozenset(q for p in self.catalog.values()
                                      if p.document == key for q in p.grants)
                       for key in DOCS}

    def supplemented(self, ids):
        trial = self.linked.copy()
        for eid in ids:
            key, claim = self.links[eid]
            trial[key] |= {claim}
        return trial

    def test_documentary_routes(self):
        passages = json.loads((EDITIONS / "passages.json").read_text(encoding="utf-8"))
        by_id = {p["id"]: p for p in passages}
        self.assertEqual(len(by_id), len(passages))
        anchors = {"E04": "Θεοτόκον", "E05": "ἄνουν", "E09": "rational and intellectual soul",
                   "E10": "Θεοτόκον", "E11": "crucified in the flesh"}
        for row in self.rows:
            self.assertEqual(set(row), {"document", "literal", "evidence", "gloss", "warrant"})
            for value in row.values():
                self.assertIsInstance(value, str)
                self.assertTrue(value.strip())
            key, claim = self.links[row["evidence"]]
            passage = by_id[row["evidence"]]
            self.assertEqual(passage["document"], key)
            self.assertIn(anchors[row["evidence"]], passage["excerpt"])
            for field in ("locator", "url", "excerpt", "context"):
                self.assertTrue(passage[field].strip())
            self.assertIn(claim, DOCS[key].claims)
            self.assertNotIn(claim, self.linked[key])

        cyril = self.catalog["cyril-cross"]
        gregory = self.catalog["gregory-passion"]
        self.assertEqual((cyril.document, set(cyril.grants)), (C, {P, X}))
        self.assertIn("παθόντα σαρκὶ", cyril.excerpt)
        self.assertIn("ἐσταυρωμένον σαρκὶ", cyril.excerpt)
        self.assertEqual((gregory.document, set(gregory.grants)),
                         (G, {P, "!suffered(word,divine)"}))
        self.assertEqual(by_id["E12"]["excerpt"], gregory.excerpt)
        self.assertEqual(by_id["E12"]["document"], G)

    def test_both_perimeters_require_all_five_links(self):
        full = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
        self.assertEqual((len(full), sum(map(len, full.values()))), (22, 114))
        self.assertEqual((len(self.catalog), sum(map(len, self.linked.values()))), (24, 32))
        self.assertEqual(self.linked[K], set())
        self.assertEqual(self.linked[C] & self.linked[G], {P})
        self.assertEqual(perimeters(self.linked), dict.fromkeys((T, M), (0, "absent")))
        self.assertEqual(perimeters(full), dict.fromkeys((T, M), (1, "nonzero")))

        outcomes = Counter()
        for size in range(6):
            for ids in combinations(self.links, size):
                trial = self.supplemented(ids)
                results = perimeters(trial)
                for q in (T, M):
                    complete = X in trial[K] and q in trial[G] & trial[K]
                    self.assertEqual(results[q], (1, "nonzero") if complete else (0, "absent"),
                                     (ids, q))
                actual = {q for q, (_, state) in results.items() if state == "nonzero"}
                self.assertEqual(actual == {T, M}, size == 5, ids)
                outcomes[frozenset(actual)] += 1
        self.assertEqual(outcomes, {frozenset(): 25, frozenset({T}): 3,
                                    frozenset({M}): 3, frozenset({T, M}): 1})

        for grants in (full, self.supplemented(self.links)):
            self.assertEqual(grants[C] & grants[G], {P})
            self.assertEqual(grants[C] & grants[K], {X})
            self.assertEqual(grants[G] & grants[K], {T, M})
            self.assertFalse(grants[C] & grants[G] & grants[K])

    def test_alternative_passion_readings_one_at_a_time(self):
        full = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
        for key, replacement, expected in (
            (G, full[G] - {P}, "absent"),
            (G, full[G] | {X}, "boundary"),
            (K, full[K] | {P}, "boundary"),
        ):
            results = perimeters({**full, key: replacement})
            self.assertEqual(results, dict.fromkeys((T, M), (0, expected)), key)
