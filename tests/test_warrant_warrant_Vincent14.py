"""Which conclusions can both witnesses prove from the same grants?"""
import unittest

from casaubon import supports
from casaubon.corpus import DOCS, RULES
from casaubon.theory import closure


class VincentComparisons(unittest.TestCase):
    def test_single_omissions(self):
        grants = set(DOCS["Vincent14"].claims)
        partners = {k: set(d.claims) for k, d in DOCS.items() if k != "Vincent14"}
        affected = {
            "union": {"431", "1994", "451", "553", "681", "2014"},
            "!fusion": {"451", "553", "2014"},
            "!changed": {"451", "553"},
        }
        self.assertEqual(grants, set(affected))
        self.assertEqual(len(partners), 21)
        for name, rule in RULES.items():
            self.assertNotIn(rule.conclusion, grants, name)
            self.assertFalse(grants.issuperset(rule.premises), name)

        # Both conditions persist under deletion, including intersection.
        self.assertEqual(closure(grants), grants)
        baseline = {k: grants & row for k, row in partners.items()}
        report = supports.single_grant_comparisons(grants, partners)
        self.assertEqual(report["separate"], baseline)
        self.assertEqual(report["common"], baseline)
        self.assertEqual(set(report["withdrawals"]), grants)
        for sign, keys in affected.items():
            with self.subTest(omitted=sign):
                trial = grants - {sign}
                known = closure(trial)
                self.assertEqual(known, trial)
                losses = {k: {sign} for k in keys}
                self.assertEqual(report["withdrawals"][sign], {
                    "recoverable": False, "lost": {sign},
                    "separate": losses, "common": losses,
                })
                emptied = set()
                for key, row in partners.items():
                    expected = trial & row
                    self.assertEqual(known & closure(row), expected, key)
                    self.assertEqual(closure(trial & row), expected, key)
                    if baseline[key] and not expected:
                        emptied.add(key)
                self.assertEqual(emptied, {"431", "1994", "681"} if sign == "union" else set())

    def test_chalcedon_loses_a_consequence_as_well_as_the_grant(self):
        report = supports.single_grant_comparisons(DOCS["451"].claims, {"553": DOCS["553"].claims})
        lost = {"!divided", "united"}
        self.assertEqual(report["withdrawals"]["!divided"], {
            "recoverable": False, "lost": lost,
            "separate": {"553": lost}, "common": {"553": lost},
        })

    def test_lending_the_count_is_different_from_pooling_with_681(self):
        trial = set(DOCS["Vincent14"].claims) - {"union"}
        council = set(DOCS["681"].claims)
        count = "count(natures,two)"
        self.assertTrue({count, "union"} <= council)
        borrowed = closure(trial | {count})
        self.assertIn("!count(natures,one)", borrowed)
        self.assertTrue(borrowed.isdisjoint({"union", "!union"}))
        self.assertIn("union", closure(trial | council))

    def test_cyril_can_recover_suffering_without_gregory_sharing_the_proof(self):
        suffering = "suffered(word,human)"
        cyril = set(DOCS["Cyril12"].claims)
        gregory = set(DOCS["Gregory101"].claims)
        trial = cyril - {suffering}
        self.assertEqual(trial, {"crucified(word,human)"})
        self.assertEqual(closure(trial), closure(cyril))
        self.assertEqual(closure(trial) & closure(gregory), {suffering})
        self.assertEqual(closure(trial & gregory), set())

        report = supports.single_grant_comparisons(cyril, {"Gregory101": gregory})
        for mode in ("separate", "common"):
            self.assertEqual(report[mode], {"Gregory101": {suffering}})
        self.assertEqual(report["withdrawals"][suffering], {
            "recoverable": True, "lost": set(), "separate": {},
            "common": {"Gregory101": {suffering}},
        })
