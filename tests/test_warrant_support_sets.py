"""Check labelled failures independently by backward proof search."""
from functools import cache
from itertools import combinations
import unittest

from casaubon import dialogue, supports
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.theory import audit


GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
SPIRIT = "sameessence(spirit,father)"
BODY = ("coworship(spirit)", "!created(spirit)", "count(essences,one)")


def independent_row(keys, rules):
    grants = frozenset().union(*(GRANTS[key] for key in keys))

    @cache
    def proves(sign):
        return sign in grants or any(
            all(proves(p) for p in rule.premises)
            for rule in rules.values() if rule.conclusion == sign)

    return grants.union(r.conclusion for r in rules.values() if proves(r.conclusion))


class WarrantSupportTests(unittest.TestCase):
    def diagnose(self, docs, rules):
        self.assertTrue(hasattr(supports, "first_supplier_failure"))
        return supports.first_supplier_failure(docs, rules)

    def test_shared_supplier_replaces_redundant_witness(self):
        self.assertEqual((len(GRANTS), len(RULES)), (22, 61))
        strict = dict(RULES, strict=Rule(BODY, SPIRIT, "trial"))
        for key in GRANTS:
            self.assertEqual(independent_row([key], strict), set(dialogue.close([key])), key)
        self.assertEqual(audit(GRANTS, strict)["strict"].counterexample,
                         ("381", "382", "362"))
        self.assertIsNone(self.diagnose(GRANTS, RULES))
        pair = ("381", "382")
        self.assertEqual(self.diagnose(GRANTS, strict),
                         ("strict", pair, ("381", "382", "382")))
        for size in range(3):
            for keys in combinations(pair, size):
                self.assertEqual(dialogue.status(dialogue.close(keys), SPIRIT), "open")
                self.assertEqual(dialogue.status(independent_row(keys, strict), SPIRIT),
                                 "supported" if keys == pair else "open")

    def test_alternative_last_step_changes_the_label(self):
        docs = {k: GRANTS[k] for k in ("381", "Quicumque", "362")}
        strict = dict(RULES, first=Rule(BODY, SPIRIT, "trial"))
        both = dict(strict, second=Rule(BODY[:2], SPIRIT, "trial"))
        triple = tuple(docs)
        pair = triple[:2]
        self.assertEqual(self.diagnose(docs, strict), ("first", triple, triple))
        self.assertEqual(self.diagnose(docs, both), ("second", pair, pair))
        for size in range(4):
            for keys in combinations(triple, size):
                self.assertEqual(SPIRIT in independent_row(keys, strict), keys == triple)
                self.assertEqual(SPIRIT in independent_row(keys, both), set(pair) <= set(keys))

    def test_earlier_failure_precedes_alphabetical_label(self):
        rules = {"a": Rule(("q", "c"), "r", "later"),
                 "z": Rule(("a", "b"), "q", "earlier")}
        docs = {"A": {"a"}, "B": {"b"}, "C": {"c"}, "D": {"q"}}
        self.assertEqual(self.diagnose(docs, rules), ("z", ("A", "B"), ("A", "B")))
        rules["cycle"] = Rule(("r",), "a", "invalid")
        with self.assertRaisesRegex(ValueError, "cycle"):
            self.diagnose(docs, rules)

    def test_guarded_trial_breaks_registered_rule(self):
        pair = ("Vincent14", "325")
        docs = {k: GRANTS[k] for k in pair}
        birth = "born(word,mary,human)"
        trial = dict(RULES, incarnation=Rule(("union",), birth, "trial"))
        self.assertEqual(self.diagnose(docs, trial), ("title", pair, pair))
        title = "theotokos(mary)"
        for key in pair:
            self.assertNotIn(title, independent_row([key], trial))
        self.assertIn(title, independent_row(pair, trial))
        docs["Vincent14"] |= {"god(word)"}
        self.assertIsNone(self.diagnose(docs, trial))
