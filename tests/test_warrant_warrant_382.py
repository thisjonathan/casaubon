"""What can 381 replace in 382, and what can both witnesses prove?"""
import unittest

from casaubon import supports as reports
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.rulecheck import validate_rules
from casaubon.theory import closure, supports


ESSENCE = "sameessence(word,father)"
ONE = "count(essences,one)"
THREE = "count(hypostases,three)"
MIND = "mind(word)"


class SynodalLetterTests(unittest.TestCase):
    def setUp(self):
        self.letter = set(DOCS["382"].claims)
        self.creed = set(DOCS["381"].claims)

    def losses(self, sign, rules=RULES):
        others = {k: doc.claims for k, doc in DOCS.items() if k != "382"}
        data = reports.single_grant_comparisons(self.letter, others, rules)
        loss = data["withdrawals"][sign]
        return {"conclusions": loss["separate"], "grounds": loss["common"]}

    def test_single_omissions(self):
        expected = {
            ESSENCE: {"325", "362", "381", "451"},
            MIND: {"451", "553", "681", "Gregory101"},
            ONE: {"362", "553", "Tert25"},
            THREE: {"362", "553"},
            "!created(spirit)": {"Quicumque"},
            "!sameperson(word,father)": set(),
        }
        self.assertEqual(self.letter, set(expected))
        vocabulary = set().union(*(doc.claims for doc in DOCS.values()))
        basis = supports(vocabulary).requirements
        for sign, partners in expected.items():
            with self.subTest(sign=sign):
                self.assertNotIn(sign, closure(self.letter - {sign}))
                lost = closure({sign})
                for claim in lost:
                    self.assertEqual(basis[claim], {frozenset({sign})})
                losses = self.losses(sign)
                self.assertEqual(losses["conclusions"], {key: lost for key in partners})
                self.assertEqual(losses["grounds"], losses["conclusions"])

    def test_creed_replaces_only_one_of_the_tied_grants(self):
        pool = closure(self.creed | self.letter)
        self.assertEqual(len(pool - closure(self.creed)), 9)
        self.assertEqual(closure(self.creed | (self.letter - {MIND})), pool - {MIND})
        reduced = self.letter - {ESSENCE}
        self.assertEqual(closure(self.creed | reduced), pool)
        for grants, expected in [(self.letter, {ESSENCE}), (reduced, set())]:
            self.assertEqual(closure(self.creed) & closure(grants), expected)
            self.assertEqual(closure(self.creed & grants), expected)

    def test_infer_shared_essence_from_one_essence(self):
        rules = {**RULES, "trialEssence": Rule((ONE,), ESSENCE, "Assume both bearers.")}
        validate_rules(rules)
        reduced = self.letter - {ESSENCE}
        before, after = closure(self.letter, rules), closure(reduced, rules)
        self.assertEqual(before, after)
        self.assertIn(ESSENCE, after)
        partners = set(DOCS) - {"382"}
        self.assertEqual(len(partners), 21)
        changed = {}
        for key in partners:
            other = set(DOCS[key].claims)
            known = closure(other, rules)
            self.assertEqual(before & known, after & known, key)
            full = closure(self.letter & other, rules)
            short = closure(reduced & other, rules)
            if full != short:
                changed[key] = full - short
        self.assertEqual(changed, {key: {ESSENCE} for key in ("325", "381", "451")})
        shared = reduced & set(DOCS["362"].claims)
        self.assertIn(ONE, shared)
        self.assertIn(ESSENCE, closure(shared, rules))
        self.assertNotIn(ESSENCE, closure(shared - {ONE}, rules))

        strict = {**RULES, "trialBoth": Rule((ONE, THREE), ESSENCE, "Require both counts.")}
        validate_rules(strict)
        self.assertIn(ESSENCE, closure(shared, strict))
        tertullian = set(DOCS["Tert25"].claims)
        self.assertEqual(tertullian, {ONE})
        self.assertNotIn(ESSENCE, closure(tertullian))
        self.assertIn(ESSENCE, closure(reduced & tertullian, rules))
        self.assertNotIn(ESSENCE, closure(reduced & tertullian, strict))
        for program in (rules, strict):
            self.assertEqual(self.losses(ESSENCE, program),
                             {"conclusions": {}, "grounds": changed})
