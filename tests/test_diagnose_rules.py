"""Compare rule diagnostics with forward closure on finite trial graphs."""
from copy import deepcopy
from itertools import combinations
from types import MappingProxyType
import unittest

from casaubon import dialogue, rulecheck
from casaubon.corpus import RULES, Rule


def closure(rules, seeds):
    """Independent fixed point without a topological ordering."""
    known = set(seeds)
    while True:
        more = {r.conclusion for r in rules.values() if known.issuperset(r.premises)}
        if more <= known:
            return known
        known.update(more)


class RuleAuditTests(unittest.TestCase):
    def test_mapping_diagnostics_and_read_only_recovery(self):
        blank = Rule(["x"], " ", "trial")
        duplicate = Rule(("a", "a"), "b", "trial")
        for check, args in ((rulecheck.validate_rules, ()),
                            (rulecheck.dependencies, ("c",)),
                            (rulecheck.diagnose_rules, ())):
            labels = iter(["A"])
            for rules in ([], ["A"], None, labels):
                with self.subTest(check=check.__name__, rules=rules):
                    with self.assertRaises((ValueError, TypeError)) as error:
                        check(rules, *args)
                    self.assertIsInstance(error.exception, ValueError)
                    self.assertEqual(str(error.exception), "rules must be a mapping")
            with self.subTest(check=check.__name__):
                self.assertEqual(list(labels), ["A"])

            for rules, message in (
                ({"Z": duplicate, "A": blank}, "rule A needs a conclusion"),
                ({"A": blank, "Z": duplicate}, "rule A needs a conclusion"),
                ({"Z": duplicate}, "rule Z has duplicate premise 'a'"),
            ):
                with self.subTest(check=check.__name__, labels=tuple(rules)):
                    before = deepcopy(list(rules.items()))
                    with self.assertRaises(ValueError) as error:
                        check(rules, *args)
                    self.assertEqual(str(error.exception), message)
                    self.assertEqual(list(rules.items()), before)

        self.assertEqual(rulecheck.validate_rules({}), ())
        self.assertEqual(rulecheck.dependencies({}, "c"), rulecheck.RuleGraph({}, (("c",),)))
        self.assertEqual(rulecheck.diagnose_rules({}), rulecheck.RuleAudit({}, {}, {}))

        valid = MappingProxyType({"A": Rule(["a"], "b", "trial"),
                                  "B": Rule(("a", "b"), "c", "trial")})
        before = deepcopy(list(valid.items()))
        self.assertEqual(rulecheck.validate_rules(valid), ("a", "b", "c"))
        graph = rulecheck.dependencies(valid, "c")
        self.assertEqual(graph.layers, (("a",), ("b",), ("c",)))
        self.assertEqual(graph.routes, {"b": {"A": ("a",)}, "c": {"B": ("a", "b")}})
        self.assertEqual(rulecheck.diagnose_rules(valid),
                         rulecheck.RuleAudit({}, {("B", "b"): ("A",)}, {}))
        self.assertEqual(list(valid.items()), before)

    def test_corpus_and_hypothetical_title(self):
        self.assertTrue(hasattr(rulecheck, "diagnose_rules"))
        original = deepcopy(list(RULES.items()))
        before = dialogue.close(["431"])
        audit = rulecheck.diagnose_rules(RULES)
        self.assertEqual(len(audit.duplicate_bodies), 26)
        self.assertEqual(audit.duplicate_bodies[("jointorigin(spirit,father,word)",)],
                         ("jointfather", "jointnotsole", "jointson"))
        self.assertEqual(audit.redundant_premises, {})
        self.assertEqual(audit.alternatives, {})
        birth, title = RULES["birth"], RULES["title"]
        self.assertEqual(before[title.conclusion].premises[0], before[birth.conclusion])
        trial = dict(RULES, trial=Rule((*birth.premises, *title.premises),
                                      title.conclusion, "hypothetical"))
        report = rulecheck.diagnose_rules(trial)
        self.assertEqual(report.redundant_premises, {("trial", birth.conclusion): ("birth",)})
        self.assertEqual(report.alternatives, {"trial": ("title",)})
        self.assertEqual(list(RULES.items()), original)
        self.assertEqual(dialogue.close(["431"]), before)

    def test_reordered_bodies_parallel_labels_and_conjunction(self):
        self.assertTrue(hasattr(rulecheck, "diagnose_rules"))
        rules = {
            "join": Rule(["b", "a"], "c", "first"),
            "copy": Rule(("a", "b"), "c", "second"),
            "deny": Rule(("b", "a"), "!c", "opposite"),
            "end": Rule(("c", "!c"), "d", "both signs required"),
            "direct": Rule(("a", "b"), "d", "shortcut"),
            "partial": Rule(("a",), "d", "missing b for the join"),
        }
        original = deepcopy(list(rules.items()))
        report = rulecheck.diagnose_rules(rules)
        self.assertEqual(report.duplicate_bodies, {("a", "b"): ("copy", "deny", "direct", "join")})
        self.assertEqual(report.alternatives, {
            "copy": ("join",), "join": ("copy",), "direct": ("deny", "copy", "end")})
        self.assertEqual(report.redundant_premises, {})
        self.assertEqual(list(rules.items()), original)
        self.assertEqual(report, rulecheck.diagnose_rules(dict(reversed(original))))

    def test_invalid_graph(self):
        self.assertTrue(hasattr(rulecheck, "diagnose_rules"))
        rules = {"first": Rule(("a",), "b", "forward"),
                 "back": Rule(("b",), "a", "cycle")}
        with self.assertRaisesRegex(ValueError, "rule cycle"):
            rulecheck.diagnose_rules(rules)
        with self.assertRaisesRegex(ValueError, "duplicate premise"):
            rulecheck.diagnose_rules({"bad": Rule(("a", "a"), "b", "repeat")})

    def test_every_forward_rule_subset_on_four_literals(self):
        self.assertTrue(hasattr(rulecheck, "diagnose_rules"))
        vertices = ("a", "!a", "b", "c")
        pool = [Rule(body, goal, "trial") for i, goal in enumerate(vertices)
                for size in range(1, i + 1) for body in combinations(vertices[:i], size)]
        self.assertEqual(len(pool), 11)
        for mask in range(1 << len(pool)):
            rules = {f"r{i}": r for i, r in enumerate(pool) if mask & (1 << i)}
            report = rulecheck.diagnose_rules(rules)
            groups = {}
            for label, rule in rules.items():
                groups.setdefault(tuple(sorted(rule.premises)), []).append(label)
                others = rules.copy()
                del others[label]
                seeds = set(rule.premises)
                self.check_witness(others, seeds, rule.conclusion, report.alternatives.get(label))
                for p in seeds:
                    self.check_witness(others, seeds - {p}, p,
                                       report.redundant_premises.get((label, p)))
            self.assertEqual(report.duplicate_bodies,
                             {b: tuple(sorted(ls)) for b, ls in groups.items() if len(ls) > 1})

    def check_witness(self, rules, seeds, goal, witness):
        self.assertEqual(witness is not None, goal in closure(rules, seeds))
        if witness is not None:
            known = seeds.copy()
            for label in witness:
                self.assertIn(label, rules)
                rule = rules[label]
                self.assertTrue(known.issuperset(rule.premises))
                self.assertNotIn(rule.conclusion, known)
                known.add(rule.conclusion)
            self.assertIn(goal, known)
