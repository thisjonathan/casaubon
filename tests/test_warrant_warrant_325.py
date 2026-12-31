"""What the Nicene profession shares and what the anathema settles."""
import unittest

from casaubon import supports
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import status
from casaubon.rulecheck import validate_rules
from casaubon.theory import closure


QUESTION = "priorabsence(word)"
DENIAL = "!" + QUESTION


class NiceneProfessionTests(unittest.TestCase):
    def test_profession_inference_would_also_reach_381(self):
        profession = {p for p, passage in DOCS["325"].claims.items()
                      if passage == "Profession §1"}
        self.assertEqual(profession, {
            "begotten(word,father)", "!created(word)",
            "sameessence(word,father)", "god(word)",
        })
        later = set(DOCS["381"].claims)
        self.assertLessEqual(profession, later)
        self.assertEqual({DOCS["381"].claims[p] for p in profession},
                         {"Exposition of the 150, Son"})
        self.assertEqual(status(closure(later), QUESTION), "open")

        trial = dict(RULES, profession=Rule(
            tuple(sorted(profession)), DENIAL, "Hypothetical reading of §1 alone."))
        validate_rules(trial)
        for grants in (profession, later):
            self.assertIn(DENIAL, closure(grants, trial))
        for premise in profession:
            self.assertNotIn(DENIAL, closure(later - {premise}, trial))

    def test_agreement_and_the_dispute_with_arius(self):
        full = set(DOCS["325"].claims)
        reduced = full - {DENIAL}
        self.assertEqual(status(closure(full), QUESTION), "opposed")
        self.assertEqual(status(closure(reduced), QUESTION), "open")
        arius = set(DOCS["Arius"].claims)
        self.assertEqual(status(closure(full | arius), QUESTION), "both")
        self.assertEqual(status(closure(reduced | arius), QUESTION), "supported")
        self.assertEqual(closure(reduced) & closure(arius), {"begotten(word,father)"})

        seven = {"381", "431", "Nestorius", "1994", "451", "553", "681"}
        self.assertEqual({key for key, doc in DOCS.items()
                          if key != "325" and "god(word)" in doc.claims}, seven)
        self.assertEqual(closure(full), full)
        self.assertTrue(full.isdisjoint(rule.conclusion for rule in RULES.values()))
        losses = getattr(supports, "agreement_losses", None)
        self.assertTrue(callable(losses), "Expected supports.agreement_losses")
        for sign, partners in (("god(word)", seven), (DENIAL, set())):
            with self.subTest(omitted=sign):
                expected = {key: {sign} for key in partners}
                self.assertEqual(losses(("325", sign)),
                                 {"conclusions": expected, "grounds": expected})

    def test_inferred_divinity_costs_six_shared_proofs(self):
        trial = dict(RULES, divinity=Rule(
            ("!created(word)",), "god(word)", "Hypothesis for the Son alone."))
        for key, doc in DOCS.items():
            self.assertEqual(closure(doc.claims, trial), closure(doc.claims), key)
        partners = {k: doc.claims for k, doc in DOCS.items() if k != "325"}
        losses = supports.single_grant_comparisons(DOCS["325"].claims, partners, trial)
        loss = losses["withdrawals"]["god(word)"]
        self.assertEqual(loss["lost"], set())
        self.assertEqual(loss["separate"], {})
        self.assertEqual(loss["common"], {k: {"god(word)"} for k in
                                          ("431", "Nestorius", "1994", "451", "553", "681")})

    def test_inferred_suffering_preserves_only_the_conclusion(self):
        losses = getattr(supports, "agreement_losses", None)
        self.assertTrue(callable(losses), "Expected supports.agreement_losses")
        sign = "suffered(word,human)"
        self.assertEqual(losses(("Cyril12", sign)), {
            "conclusions": {}, "grounds": {"Gregory101": {sign}},
        })
        with self.assertRaises(ValueError):
            losses(("381", DENIAL))
