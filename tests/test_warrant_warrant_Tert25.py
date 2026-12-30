"""What depends on reading Tertullian's unity as an exact count?"""
import unittest

from casaubon.registry import DOCS, ROOT
from casaubon.supports import compare_grant
from casaubon.theory import closure, supports


class TertullianAgreementTests(unittest.TestCase):
    def test_withholding_one_essence(self):
        one = "count(essences,one)"
        signs = {one, "!count(essences,two)", "!count(essences,three)"}
        full = set(DOCS["Tert25"].claims)
        reduced = full - {one}
        self.assertEqual(full, {one})
        self.assertEqual(closure(full), signs)
        self.assertEqual(closure(reduced), set())
        vocabulary = set().union(*(doc.claims for doc in DOCS.values()))
        requirements = supports(vocabulary).requirements
        for sign in signs:
            self.assertEqual(requirements[sign], {frozenset(full)}, sign)

        partners = set(DOCS) - {"Tert25"}
        self.assertEqual(len(partners), 21)
        affected = {"362", "382", "553"}
        report = compare_grant(("Tert25", one))
        for measure in ("conclusions", "grounds"):
            self.assertEqual(set(report[measure]), partners)
        for key in partners:
            with self.subTest(partner=key):
                other = set(DOCS[key].claims)
                expected = signs if key in affected else set()
                self.assertEqual(full & other, {one} if key in affected else set())
                self.assertEqual(report["conclusions"][key], (expected, set()))
                self.assertEqual(report["grounds"][key], (expected, set()))
                if key in affected:
                    self.assertEqual(closure(full | other), closure(reduced | other))

        study = ROOT / "docs/studies/02-hypostasis.md"
        self.assertTrue(study.is_file(), study)
        passage = " ".join(study.read_text(encoding="utf-8").split())
        self.assertIn("With `362`, `382` and `553`, `Tert25` loses all three "
                      "agreements by either measure", passage)

    def test_partner_granting_only_a_denial(self):
        latin = set(DOCS["Tert25"].claims)
        trial = {"!count(essences,three)"}
        self.assertEqual(closure(latin) & closure(trial), trial)
        self.assertEqual(closure(latin & trial), set())
        reduced = latin - {"count(essences,one)"}
        self.assertEqual(closure(reduced) & closure(trial), set())
        self.assertEqual(closure(reduced & trial), set())
