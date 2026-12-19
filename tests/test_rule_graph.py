"""Query dependencies before any document or local grants are selected."""
import unittest

from casaubon import rulecheck
from casaubon.corpus import RULES, Rule


class RuleGraphTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(rulecheck, "dependencies"))
        self.dependencies = rulecheck.dependencies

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
