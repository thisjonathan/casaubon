"""Check the three-question cut against full simplicial inclusion."""
from itertools import combinations
import unittest

from casaubon import agreement
from casaubon.corpus import RULES
from tests.test_agreement_topology import GRANTS, M, P, close, skeleton


class TripleParity(unittest.TestCase):
    def setUp(self):
        self.parity = getattr(agreement, "triple_parity", None)
        self.assertTrue(callable(self.parity), "agreement.triple_parity is required")

    def check_image(self, families, expected):
        source = [face for family in families for face in family]
        target = [set().union(*family) for family in families]
        result = self.parity(*(map(reversed, family) for family in families))
        self.assertEqual(result["rank"], expected)
        self.assertEqual(result["rank"], agreement.inclusion_basis(source, target)["rank"])
        if not expected:
            self.assertEqual(result, dict(rank=0, cycle=[], marks=[]))
            return

        cycle, marks = set(result["cycle"]), set(result["marks"])
        self.assertEqual(result["cycle"], sorted(cycle))
        self.assertEqual(result["marks"], sorted(marks))
        self.assertLessEqual(cycle, agreement.edges(source))
        odd = set()
        for edge in cycle:
            odd.symmetric_difference_update(edge)
        self.assertFalse(odd)
        self.assertLessEqual(marks, agreement.edges(target))
        for simplex in target:
            for triangle in combinations(sorted(simplex), 3):
                self.assertEqual(len(marks.intersection(combinations(triangle, 2))) % 2, 0)
        self.assertEqual(len(marks & cycle) % 2, 1)
        return marks

    def test_same_corners_and_spirit(self):
        least = {}
        for key, grants in GRANTS.items():
            facts = close(grants)
            least[key] = facts - {r.conclusion for r in RULES.values()
                                  if facts.issuperset(r.premises)}
        for grants in (least, GRANTS):
            layer = skeleton(grants)
            fixed = (layer["!born(word,mary,divine)"], layer["christotokos(mary)"])
            for q, rank in (("!count(subjects,three)", 1), ("born(word,mary,human)", 0)):
                families = (*fixed, layer[q])
                a, b, c = (set().union(*f) for f in families)
                self.assertEqual((a & b, a & c, b & c), ({"Nestorius"}, {"431"}, {"1994"}))
                self.assertEqual(agreement.betti1(agreement.maximal([a, b, c])), 1)
                self.check_image(families, rank)
            self.assertEqual(agreement.edges(layer["born(word,mary,human)"]),
                             {("1994", "553"), ("431", "451")})

            spirit = (layer["sameessence(word,father)"], layer["!created(spirit)"],
                      layer["proceeds(spirit,father)"])
            marks = self.check_image(spirit, 1)
            rim = set(combinations(("381", "382", "Quicumque"), 2))
            self.assertLessEqual(rim, agreement.edges(f for family in spirit for f in family))
            self.assertEqual(len(rim & marks) % 2, 1)

    def test_recording_the_word_birth_directly(self):
        birth = "born(word,mary,human)"
        trial = {**GRANTS, "431": GRANTS["431"] | {birth}}
        self.assertEqual(close(trial["431"]), close(GRANTS["431"]))
        layer = skeleton(trial)
        self.assertIn(("1994", "431"), agreement.edges(layer[birth]))
        self.check_image((layer[birth], layer["christotokos(mary)"],
                          layer["!born(word,mary,divine)"]), 1)

    def test_replacement(self):
        layer = skeleton(GRANTS)
        families = (layer["born(child,mary,human)"], layer[M], layer[P])
        source = agreement.maximal(f for family in families for f in family)
        target = agreement.maximal(set().union(*family) for family in families)
        self.assertEqual((agreement.betti1(source), agreement.betti1(target)), (1, 1))
        self.check_image(families, 0)

    def test_paths_and_missing_contacts(self):
        # No family is a simplex. X also contains a rim that fills in the target.
        x = ["ad", "db", "gh", "hi", "ig"]
        y, z = ["be", "ec"], ["cf", "fa"]
        self.check_image((x, y, z), 1)
        self.check_image((x, y, ["cf", "a"]), 0)
        self.check_image((x, y, ["cf", "fa", "b"]), 0)
        self.check_image((x, y, []), 0)
