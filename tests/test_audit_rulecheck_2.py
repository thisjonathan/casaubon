"""Permutation controls for validation and its two graph consumers."""
from itertools import permutations
import unittest

from casaubon.corpus import Rule
from casaubon.rulecheck import dependencies, diagnose_rules, validate_rules


class RuleDiagnosticTests(unittest.TestCase):
    def assert_diagnostic(self, rules, expected):
        for check, args in ((validate_rules, ()), (dependencies, ("z",)),
                            (diagnose_rules, ())):
            with self.subTest(check=check.__name__):
                with self.assertRaises(ValueError) as error:
                    check(rules, *args)
                self.assertEqual(str(error.exception), expected)

    def test_invalid_identifiers(self):
        rule = Rule(("a",), "z", "trial")
        for labels, expected in [
            (("bad-", ""), "invalid rule identifier ''"),
            ((None, 1, "R"), "invalid rule identifier 1"),
            ((None,), "invalid rule identifier None"),
        ]:
            for order in permutations(labels):
                with self.subTest(order=order):
                    self.assert_diagnostic(dict.fromkeys(order, rule), expected)

    def test_invalid_before_duplicate_and_first_duplicate(self):
        for body, expected in [
            (("a", "a", ""), "rule R has an invalid premise"),
            (("a", "a", "b", "b"), "rule R has duplicate premise 'a'"),
            (("b", "b"), "rule R has duplicate premise 'b'"),
        ]:
            for order in sorted(set(permutations(body))):
                with self.subTest(order=order):
                    self.assert_diagnostic({"R": Rule(order, "z", "trial")}, expected)

    def test_parallel_edge_cycle_and_declared_route_order(self):
        for body in permutations(("a", "!a")):
            rules = {"Z": Rule(body, "b", "trial"), "A": Rule(("a",), "b", "trial")}
            self.assertEqual(validate_rules(rules), ("!a", "a", "b"))
            self.assertEqual(dependencies(rules, "b").routes["b"], {"A": ("a",), "Z": body})
            rules["B"] = Rule(("b",), "a", "trial")
            for order in permutations(rules.items()):
                with self.subTest(body=body, labels=tuple(k for k, _ in order)):
                    self.assert_diagnostic(dict(order), "rule cycle: b -[B]-> a -[A]-> b")
