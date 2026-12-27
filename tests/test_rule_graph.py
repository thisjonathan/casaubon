"""Query dependencies before any document or local grants are selected."""
from collections import UserDict
from types import MappingProxyType
import unittest

from casaubon import rulecheck
from casaubon.corpus import RULES, Rule


class RuleGraphTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(rulecheck, "dependencies"))
        self.dependencies = rulecheck.dependencies

    def test_rejects_nonmappings_before_iteration_or_query_validation(self):
        query = "suffered(word,human)"
        for check, args in ((rulecheck.validate_rules, ()), (rulecheck.diagnose_rules, ()),
                            (self.dependencies, (query,)), (self.dependencies, (" ",))):
            labels = iter(["cross"])
            for rules in ([], labels, ["cross"], None):
                with self.subTest(check=check.__name__, args=args, rules=rules):
                    with self.assertRaises((ValueError, TypeError)) as error:
                        check(rules, *args)
                    self.assertIsInstance(error.exception, ValueError)
                    self.assertEqual(str(error.exception), "rules must be a mapping")
            with self.subTest(check=check.__name__, args=args):
                self.assertEqual(list(labels), ["cross"])

    def test_empty_and_single_rule_mappings(self):
        query = "suffered(word,human)"
        leaf = "crucified(word,human)"
        empty = self.dependencies({}, query)
        self.assertEqual(empty.routes, {})
        self.assertEqual(empty.layers, ((query,),))
        self.assertEqual(empty.leaves, (query,))

        cross = {"cross": RULES["cross"]}
        for rules in (cross, UserDict(cross), MappingProxyType(cross)):
            with self.subTest(mapping=type(rules)):
                graph = self.dependencies(rules, query)
                self.assertEqual(graph.routes, {query: {"cross": (leaf,)}})
                self.assertEqual(graph.layers, ((leaf,), (query,)))
                self.assertEqual(graph.leaves, (leaf,))
                self.assertEqual(rulecheck.validate_rules(rules), (leaf, query))
                self.assertEqual(rulecheck.diagnose_rules(rules).alternatives, {})

    def test_rule_errors_precede_blank_query_in_label_order(self):
        duplicate = Rule(("x", "x"), "y", "trial")
        blank_reason = Rule(("a",), "b", " ")
        for rules in ({"A": duplicate, "Z": blank_reason},
                      {"Z": blank_reason, "A": duplicate}):
            with self.subTest(labels=tuple(rules)):
                with self.assertRaises(ValueError) as error:
                    self.dependencies(rules, " ")
                self.assertEqual(str(error.exception), "rule A has duplicate premise 'x'")
        with self.assertRaises(ValueError) as error:
            self.dependencies({"Z": blank_reason}, " ")
        self.assertEqual(str(error.exception), "rule Z needs a nonempty reason")

    def test_case_four_alternatives(self):
        original = list(RULES.items())
        query = "suffered(word,human)"
        graph = self.dependencies(RULES, query)
        self.assertEqual(graph.routes, {query: {
            "cross": ("crucified(word,human)",),
            "passion": ("sameperson(child,word)", "suffered(child,human)"),
        }})
        self.assertEqual(tuple(graph.routes[query]), ("cross", "passion"))
        self.assertEqual(graph.leaves, ("crucified(word,human)",
                                        "sameperson(child,word)", "suffered(child,human)"))
        self.assertEqual(graph.layers, (graph.leaves, (query,)))
        self.assertEqual(list(RULES.items()), original)

    def test_diamond_with_shortcut_parallel_rules_and_opposite(self):
        rules = {
            "right": Rule(("a",), "c", "shared leaf"),
            "left": Rule(("a",), "b", "shared leaf"),
            "join": Rule(("c", "b"), "!d", "both"),
            "shortcut": Rule(["!a"], "!d", "another route"),
            "duplicate": Rule(("!a",), "!d", "same edge"),
            "other": Rule(("x",), "d", "other sign"),
            "later": Rule(("!d",), "e", "downstream"),
        }
        for mapping in (rules, dict(reversed(list(rules.items())))):
            graph = self.dependencies(mapping, "!d")
            self.assertEqual(graph.layers, (("!a", "a"), ("b", "c"), ("!d",)))
            self.assertEqual(tuple(graph.routes), ("b", "c", "!d"))
            self.assertEqual(tuple(graph.routes["!d"]), ("duplicate", "join", "shortcut"))
            self.assertEqual(graph.routes["!d"]["join"], ("c", "b"))
            self.assertEqual(graph.routes["!d"]["shortcut"], ("!a",))
            self.assertEqual(graph.routes["b"], {"left": ("a",)})
            self.assertEqual(graph.routes["c"], {"right": ("a",)})

    def test_no_incoming_rule(self):
        for rules, query in (({}, "trial"), (RULES, "god(word)"),
                             (RULES, "!suffered(word,human)")):
            graph = self.dependencies(rules, query)
            self.assertEqual(graph.routes, {})
            self.assertEqual(graph.layers, ((query,),))
            self.assertEqual(graph.leaves, (query,))
        for query in (None, "", "  "):
            with self.assertRaisesRegex(ValueError, "query"):
                self.dependencies({}, query)

    def test_validates_even_unreachable_rules(self):
        rules = {"ok": Rule(("a",), "b", "reachable"),
                 "forward": Rule(("x",), "y", "unrelated"),
                 "back": Rule(("y",), "x", "unrelated")}
        with self.assertRaisesRegex(ValueError, "rule cycle"):
            self.dependencies(rules, "b")
        rules["back"] = Rule(("y", "y"), "z", "invalid")
        with self.assertRaisesRegex(ValueError, "duplicate premise"):
            self.dependencies(rules, "absent")

    def test_long_chain(self):
        rules = {f"r{i}": Rule((f"v{i}",), f"v{i+1}", "step") for i in range(5000)}
        graph = self.dependencies(rules, "v5000")
        self.assertEqual(graph.layers, tuple((f"v{i}",) for i in range(5001)))
        self.assertEqual(len(graph.routes), 5000)
