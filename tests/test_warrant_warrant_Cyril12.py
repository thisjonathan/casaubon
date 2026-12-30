"""Which clause of the confession can be left to inference?"""
import unittest

from casaubon import supports
from casaubon.corpus import DOCS
from casaubon.dialogue import status
from casaubon.theory import closure


P = "suffered(word,human)"
K = "crucified(word,human)"


class CyrilGrantTests(unittest.TestCase):
    def setUp(self):
        self.losses = getattr(supports, "grant_losses", None)
        self.assertTrue(callable(self.losses), "Expected supports.grant_losses")

    def test_registered_confession(self):
        self.assertEqual(set(DOCS["Cyril12"].claims), {P, K})
        self.assertEqual(set(DOCS["Leo28"].claims), {K})
        self.assertEqual(self.losses(("Cyril12", P)), {
            "local": set(), "conclusions": {},
            "direct": {"Gregory101": {P}},
            "grounds": {"Gregory101": {P}},
        })
        self.assertEqual(self.losses(("Cyril12", K)), {
            "local": {K},
            "conclusions": {"Leo28": {K}, "553": {K}},
            "direct": {"Leo28": {K}, "553": {K}},
            "grounds": {"Leo28": {P, K}, "553": {P, K}},
        })
        for grants in ({P, K}, {P}, {K}):
            for respect in ("human", "divine"):
                self.assertEqual(status(closure(grants), f"born(word,mary,{respect})"), "open")
        letter = closure(DOCS["431"].claims)
        self.assertEqual(status(letter, "born(word,mary,human)"), "supported")
        self.assertEqual(status(letter, "born(word,mary,divine)"), "opposed")

    def test_wider_council_ties_only_on_direct_premises(self):
        original = {key: set(doc.claims) for key, doc in DOCS.items()}
        wider = original["553"] | {P}
        self.assertNotIn(P, original["553"])
        self.assertEqual(closure(wider), closure(original["553"]))
        suffering, cross = [
            self.losses(("Cyril12", sign), partner_grants={"553": wider})
            for sign in (P, K)
        ]
        self.assertEqual(suffering["direct"], {"Gregory101": {P}, "553": {P}})
        self.assertEqual(cross["direct"], {"Leo28": {K}, "553": {K}})
        self.assertEqual(suffering["grounds"], {"Gregory101": {P}})
        self.assertEqual(cross["grounds"], {"Leo28": {K, P}, "553": {K}})
        for report, sign in ((suffering, P), (cross, K)):
            self.assertEqual(report["conclusions"],
                             supports.agreement_losses(("Cyril12", sign))["conclusions"])
        self.assertEqual({key: set(doc.claims) for key, doc in DOCS.items()}, original)
        self.assertEqual(wider, original["553"] | {P})

    def test_partner_replacement_can_remove_a_grant(self):
        capacity = set(DOCS["Gregory101"].claims) - {P}
        report = self.losses(("Cyril12", P), partner_grants={"Gregory101": capacity})
        self.assertEqual(report, {"local": set(), "conclusions": {}, "direct": {}, "grounds": {}})
        for invalid in ({"Cyril12": set()}, {"unknown": set()}, {"553": P}, [P]):
            with self.assertRaises(ValueError):
                self.losses(("Cyril12", P), partner_grants=invalid)
