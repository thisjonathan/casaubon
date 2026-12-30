"""Can 381 still establish procession once its direct grant is withheld?"""
import inspect
import unittest

from casaubon import supports
from casaubon.corpus import DOCS
from casaubon.theory import closure


class ConstantinopleAgreementTests(unittest.TestCase):
    def test_single_withdrawals(self):
        creed = set(DOCS["381"].claims)
        self.assertEqual(len(creed), 7)
        self.assertEqual(closure(creed), creed)
        seven = {"325", "431", "Nestorius", "1994", "451", "553", "681"}
        direct = {"John1526", "Quicumque"}
        for sign in creed:
            with self.subTest(sign=sign):
                self.assertEqual(closure(creed - {sign}), creed - {sign})
                losses = supports.agreement_losses(("381", sign))
                if sign == "proceeds(spirit,father)":
                    self.assertEqual(losses, {
                        "conclusions": {k: {sign} for k in direct | {"1439", "Augustine5"}},
                        "grounds": {k: {sign} for k in direct},
                    })
                for partners in losses.values():
                    if sign == "god(word)":
                        self.assertEqual(partners, {k: {sign} for k in seven})
                    else:
                        self.assertLess(len(partners), len(seven))

    def test_procession_inferred_from_sole_origin(self):
        sign = "proceeds(spirit,father)"
        sole = "soleorigin(spirit,father)"
        creed = set(DOCS["381"].claims)
        self.assertNotIn(sole, creed)
        full = creed | {sole}
        reduced = full - {sign}
        self.assertIn(sign, closure(reduced))
        self.assertEqual(closure(full), closure(reduced))

        compare = getattr(supports, "compare_grant", None)
        self.assertTrue(callable(compare))
        self.assertIn("extra_grants", inspect.signature(compare).parameters)
        trial = compare(("381", sign), extra_grants=[sole])
        partners = set(DOCS) - {"381"}
        self.assertEqual(len(partners), 21)
        self.assertEqual(set(trial["conclusions"]), partners)
        self.assertEqual(set(trial["grounds"]), partners)
        known = closure(full)
        for key in partners:
            shared = known & closure(DOCS[key].claims)
            self.assertEqual(trial["conclusions"][key], (shared, shared), key)
        changed = {key: pair for key, pair in trial["grounds"].items() if pair[0] != pair[1]}
        self.assertEqual(changed, {
            "John1526": ({sign}, set()),
            "Quicumque": ({sign}, set()),
        })
        self.assertEqual(set(DOCS["381"].claims), creed)
