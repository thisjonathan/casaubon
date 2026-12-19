"""Structural checks on the shared rules and small temporary graphs."""
from importlib.util import find_spec
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from casaubon import certify, corpus
from casaubon.corpus import Rule


class RuleCheckTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.rulecheck"))
        from casaubon.rulecheck import validate_rules
        self.validate = validate_rules

    def assert_order(self, rules):
        original = list(rules.items())
        order = self.validate(rules)
        self.assertEqual(list(rules.items()), original)
        self.assertEqual(order, self.validate(dict(reversed(original))))
        vertices = {p for r in rules.values() for p in (*r.premises, r.conclusion)}
        self.assertCountEqual(order, vertices)
        position = {p: i for i, p in enumerate(order)}
        for rule in rules.values():
            for premise in rule.premises:
                self.assertLess(position[premise], position[rule.conclusion])
        return order

    def test_import_checks_complete_corpus(self):
        self.assertEqual(corpus.RULE_ORDER, self.assert_order(corpus.RULES))

    def test_diamond_and_parallel_edges(self):
        self.assert_order({
            "left": Rule(("a",), "b", "left branch"),
            "right": Rule(("a",), "c", "right branch"),
            "join": Rule(("b", "c"), "d", "both"),
            "either": Rule(("b",), "d", "another route"),
        })

    def test_opposite_signs_are_distinct(self):
        self.assertEqual(self.assert_order({"deny": Rule(("a",), "!a", "trial")}),
                         ("a", "!a"))

    def test_cycle_on_one_alternative_even_with_direct_grant(self):
        rules = {
            "safe": Rule(("fusion",), "union", "first alternative"),
            "returning": Rule(("!divided",), "union", "second alternative"),
            "step": Rule(("union",), "concord", "first step"),
            "finish": Rule(("concord",), "!divided", "second step"),
        }
        with patch.object(certify, "RULES", rules):
            sample = ((), ("union",), "union", "supported", "direct")
            self.assertIn("given input-1", certify.sessions([sample]))
        for graph in (rules, dict(reversed(list(rules.items())))):
            with self.assertRaises(ValueError) as error:
                self.validate(graph)
            message = str(error.exception)
            for edge in ("union -[step]-> concord", "concord -[finish]-> !divided",
                         "!divided -[returning]-> union"):
                self.assertIn(edge, message)
            self.assertNotIn("safe", message)

    def test_self_loop(self):
        with self.assertRaisesRegex(ValueError, r"cycle.*!a -\[loop\]-> !a"):
            self.validate({"loop": Rule(("!a",), "!a", "trial")})

    def test_long_chain(self):
        rules = {f"r{i}": Rule((f"v{i}",), f"v{i+1}", "step") for i in range(5000)}
        self.assertEqual(self.assert_order(rules), tuple(f"v{i}" for i in range(5001)))

    def test_invalid_records(self):
        for key in ("", "not-safe", "é", "line\n", 1):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "identifier"):
                self.validate({key: Rule(("a",), "b", "trial")})
        for rule, diagnostic in [
            (SimpleNamespace(conclusion="b", reason="trial"), "premises"),
            (Rule(None, "b", "trial"), "premises"),
            (Rule((), "b", "trial"), "premises"),
            (Rule("ab", "b", "trial"), "premises"),
            (Rule(("a", "a"), "b", "trial"), "duplicate"),
            (Rule(("a",), "b", " \t"), "reason"),
            (Rule(("a",), "b", None), "reason"),
            (Rule(("",), "b", "trial"), "premise"),
            (Rule(("a",), None, "trial"), "conclusion"),
        ]:
            with self.subTest(rule=rule), self.assertRaisesRegex(ValueError, "bad.*" + diagnostic):
                self.validate({"bad": rule})
