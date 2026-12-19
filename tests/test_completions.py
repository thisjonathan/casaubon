"""Compare missing-premise reports with independent powerset searches."""
from importlib.util import find_spec
from itertools import combinations
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon.corpus import RULES, Rule
from casaubon.dialogue import close, status, typed
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
CHILD = "born(child,mary,human)"
IDENTITY = "sameperson(child,word)"
PASSION = "suffered(word,human)"
CROSS = "crucified(word,human)"
SUFFERING = "suffered(child,human)"


class CompletionTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.completions"))
        from casaubon.completions import analyze
        self.analyze = analyze

    def check_sets(self, target, candidates, *, docs=(), local=(), **bounds):
        report = self.analyze(target, candidates, docs=docs, local=local, **bounds)
        pool = sorted(set(map(typed, candidates)) - {target})

        def trial(add):
            return close(docs, dict.fromkeys((*local, *add), "trial"))

        self.assertEqual(report["baseline"]["status"], status(trial([]), target))
        # Include even irrelevant candidates. Compare with every proper subset.
        sufficient = []
        for size in range(len(pool) + 1):
            for add in combinations(pool, size):
                if target in trial(add):
                    sufficient.append(set(add))
        expected = [s for s in sufficient if not any(t < s for t in sufficient)]
        actual = []
        for result in report["solutions"]:
            add = result["add"]
            self.assertEqual(add, sorted(set(add)))
            self.assertTrue(set(add) <= set(pool))
            self.assertIn(target, trial(add))
            self.assertEqual(result["status"], status(trial(add), target))
            self.assertEqual(result["without"], {
                p: status(trial(set(add) - {p}), target) for p in add})
            self.assertIn(set(add), expected)
            actual.append(set(add))
        if not report["truncated"]:
            self.assertEqual(actual, expected)
        return report

    def test_title(self):
        report = self.check_sets(TITLE, [IDENTITY, CHILD, BIRTH, "god(word)",
                                        "theotokos( mary )", CHILD], docs=["Nestorius"])
        self.assertEqual(report["baseline"]["status"], "open")
        self.assertEqual([s["add"] for s in report["solutions"]], [[BIRTH], [CHILD, IDENTITY]])
        self.assertIn("Nestorius", str(report["solutions"][0]["proof"]))
        self.assertIn("hypothetical", str(report["solutions"][0]["proof"]))

    def test_pooled_grants(self):
        self.check_sets(TITLE, ["god(word)", BIRTH, CHILD, IDENTITY])
        report = self.check_sets(TITLE, [IDENTITY], local=[CHILD, "god(word)", "!" + TITLE])
        self.assertEqual(report["baseline"]["status"], "opposed")
        self.assertEqual(report["solutions"][0]["status"], "both")
        self.assertEqual(report["solutions"][0]["clashes"], [TITLE])

    def test_shared_subgoal(self):
        # Test-only conjunction of two real conclusions sharing the identity grant.
        fixture = Rule((BIRTH, PASSION), "concord", "Synthetic conjunction for this test only")
        with patch.dict(RULES, {"testConjunction": fixture}):
            report = self.check_sets("concord", [CHILD, IDENTITY, SUFFERING, CROSS])
        self.assertEqual([s["add"] for s in report["solutions"]],
                         [[CHILD, CROSS, IDENTITY], [CHILD, IDENTITY, SUFFERING]])

    def test_alternative_rules_and_budget(self):
        pool = [SUFFERING, CROSS, IDENTITY]
        partial = self.check_sets(PASSION, pool, docs=["Nestorius"], max_checks=1)
        self.assertTrue(partial["truncated"])
        self.assertEqual(partial["checked"], 1)
        self.assertEqual([s["add"] for s in partial["solutions"]], [[CROSS]])
        full = self.check_sets(PASSION, pool[::-1], docs=["Nestorius"], max_checks=7)
        self.assertFalse(full["truncated"])
        self.assertEqual([s["add"] for s in full["solutions"]], [[CROSS], [IDENTITY, SUFFERING]])

    def test_signed_counts_and_negative_premise(self):
        one = "count(naturalwills,one)"
        pool = ["!" + one, "count(personalwills,two)", "count(naturalwills,two)",
                "count(naturalwills,three)", "!count(naturalwills,two)"]
        report = self.check_sets("!" + one, pool, local=[one])
        self.assertEqual(len(report["solutions"]), 2)
        self.assertTrue(all(s["status"] == "both" for s in report["solutions"]))
        self.check_sets("!healed(intellect)", ["!mind(word)", "requires(intellect)", "mind(word)"])

    def test_empty_solution_vs_no_solution_vs_unknown(self):
        for docs, local in [(["431"], []), ([], [TITLE, "!" + TITLE])]:
            report = self.check_sets(TITLE, [BIRTH], docs=docs, local=local, max_checks=0)
            self.assertFalse(report["truncated"])
            self.assertEqual([s["add"] for s in report["solutions"]], [[]])
        none = self.check_sets(TITLE, [TITLE, "!" + TITLE, CHILD], docs=["Nestorius"])
        self.assertFalse(none["truncated"])
        self.assertEqual(none["solutions"], [])
        unknown = self.check_sets(TITLE, [BIRTH], docs=["Nestorius"], max_checks=0)
        self.assertTrue(unknown["truncated"])
        self.assertEqual(unknown["solutions"], [])

    def test_validate_before_search(self):
        for kwargs in ({"docs": ["missing"]}, {"max_checks": -1}, {"local": ["god(divine)"]}):
            with self.assertRaises(ValueError):
                self.analyze(TITLE, [], **kwargs)
        with self.assertRaises(ValueError):
            self.analyze(TITLE, ["god(divine)"], docs=["431"])

    def test_cli(self):
        def invoke(*args):
            return subprocess.run([sys.executable, "-B", "-m", "casaubon.completions", *args],
                                  cwd=ROOT, capture_output=True, encoding="utf-8")
        args = [TITLE, "--doc", "Nestorius", "--candidate", BIRTH, "--local", "!" + TITLE]
        result = invoke(*args, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), self.analyze(
            TITLE, [BIRTH], docs=["Nestorius"], local=["!" + TITLE]))
        limited = invoke(*args, "--max-checks", "0")
        self.assertIn("TRUNCATED", limited.stdout)
        self.assertNotIn("No solution", limited.stdout)
        error = invoke(TITLE, "--candidate", "god(divine)")
        self.assertNotEqual(error.returncode, 0)
        self.assertIn("Person", error.stderr)
        self.assertNotIn("Traceback", error.stderr)
