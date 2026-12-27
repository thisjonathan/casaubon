"""Single hypothetical grants against the selected Ephesus fragment."""
from collections import Counter
import unittest

from casaubon import conflicts
from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import clashes, close, flip


class DocumentObjectionsTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(conflicts, "audit_objections", None)))
        self.audit = conflicts.audit_objections

    def test_all_signed_trials_and_grounds(self):
        report = self.audit("431", max_trials=98)
        self.assertEqual(report["baseline"], [])
        self.assertEqual(report["candidates"], 98)
        self.assertEqual(report["checked"], 98)
        self.assertFalse(report["truncated"])
        trials = report["trials"]
        vocabulary = set(DOCS["431"].claims)
        for rule in RULES.values():
            vocabulary.update(rule.premises)
            vocabulary.add(rule.conclusion)
        self.assertEqual(set(trials), vocabulary | {flip(p) for p in vocabulary})
        self.assertEqual(sum(bool(rows) for rows in trials.values()), 14)
        self.assertEqual(sum(map(len, trials.values())), 16)
        kinds = Counter()
        for literal, rows in trials.items():
            expected = clashes(close(["431"], {literal: "T"}))
            self.assertEqual([r["query"] for r in rows], sorted(expected))
            for row in rows:
                self.assertEqual(row, conflicts.analyze(
                    row["query"], docs=["431"], assumptions=[("T", literal)],
                    max_checks=4, max_pairs=4, explain_pooling=True, full_without=True))
                conflict, = row["conflicts"]
                self.assertFalse(conflict["pairs_truncated"])
                self.assertEqual(len(conflict["pairs"]), 1)
                kinds[conflict["kind"]] += 1
        self.assertEqual(kinds, {"direct": 9, "rule-mediated": 7})

        self.assertEqual([r["query"] for r in trials["count(subjects,two)"]],
                         ["count(subjects,one)", "count(subjects,two)"])
        title, = trials["!theotokos(mary)"]
        self.assertEqual(title["query"], "theotokos(mary)")
        clash, = title["conflicts"]
        self.assertEqual(clash["kind"], "rule-mediated")
        pair, = clash["pairs"]
        self.assertEqual(pair["query"]["proof"]["rule"], "title")
        self.assertEqual(pair["query"]["proof"]["premises"][0]["rule"], "birth")
        self.assertEqual(pair["opposite"]["members"], ["trial:T"])
        self.assertEqual(trials["crucified(word,human)"], [])

    def test_prefix_and_invalid_inputs(self):
        full = self.audit("431", max_trials=100)
        self.assertFalse(full["truncated"])
        prefix = self.audit("431", max_trials=97)
        self.assertEqual(prefix["max_trials"], 97)
        self.assertEqual(prefix["checked"], 97)
        self.assertTrue(prefix["truncated"])
        self.assertEqual(prefix["candidates"], 98)
        self.assertEqual(list(prefix["trials"].items()), list(full["trials"].items())[:97])
        for limit in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                self.audit("431", max_trials=limit)
        with self.assertRaises(ValueError):
            self.audit("unknown", max_trials=1)
