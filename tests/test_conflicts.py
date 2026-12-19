"""Compare conflict witnesses with exhaustive dialogue closure."""
from importlib.util import find_spec
from itertools import combinations
import json
import os
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon.corpus import RULES
from casaubon.dialogue import close, flip, status
from casaubon.registry import DOCS, ROOT


PRIOR = "priorabsence(word)"
ONE = "count(naturalwills,one)"
TWO = "count(naturalwills,two)"


class ConflictTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.conflicts"))
        from casaubon import conflicts
        self.module = conflicts

    def cli(self, *args, code=0):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.conflicts", *args],
            cwd=ROOT, capture_output=True, encoding="utf-8",
            env={**os.environ, "PYTHONIOENCODING": "ascii"})
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if code else result.stdout

    def test_direct_and_redundant(self):
        report = self.exhaustive(PRIOR, ["Arius", "325", "381"], {})
        self.assertEqual(report["conflicts"][0]["members"], ["doc:325", "doc:Arius"])
        args = (PRIOR, "--doc", "381", "--doc", "325", "--doc", "Arius", "--max-checks", "8")
        self.assertEqual(json.loads(self.cli(*args, "--json")), report)
        output = self.cli(*args)
        for fragment in ("direct", "Closing anathemas §2", "Church History I.4, close of letter"):
            self.assertIn(fragment, output)

    def check_tree(self, tree, claim, members, trials):
        self.assertEqual(tree["claim"], claim)
        if "rule" in tree:
            rule = RULES[tree["rule"]]
            self.assertEqual(rule.conclusion, claim)
            self.assertEqual(rule.reason, tree["reason"])
            for child, premise in zip(tree["premises"], rule.premises, strict=True):
                self.check_tree(child, premise, members, trials)
        elif "document" in tree:
            book = tree["document"]
            self.assertIn("doc:" + book, members)
            self.assertEqual(tree, dict(claim=claim, document=book,
                                        locator=DOCS[book].claims[claim], url=DOCS[book].url))
        else:
            name = tree["assumption"]
            self.assertIn("trial:" + name, members)
            self.assertEqual(tree, dict(claim=trials[name], assumption=name))

    def exhaustive(self, query, docs, trials, limit=None):
        domain = ["doc:" + d for d in docs] + ["trial:" + t for t in trials]
        verdicts = {}
        for size in range(len(domain) + 1):
            for subset in combinations(domain, size):
                known = close([d for d in docs if "doc:" + d in subset],
                              {p: n for n, p in trials.items() if "trial:" + n in subset})
                verdicts[frozenset(subset)] = status(known, query)
        expected = {s for s, v in verdicts.items() if v == "both"
                    and not any(t < s and w == "both" for t, w in verdicts.items())}
        if limit is None:
            limit = len(verdicts)
        report = self.module.analyze(query, docs=docs, assumptions=trials.items(), max_checks=limit)
        self.assertEqual(report["checked"], min(len(verdicts), limit))
        partial = limit < len(verdicts)
        self.assertEqual(report["truncated"], partial)
        self.assertEqual(report["full_status"], None if partial else verdicts[frozenset(domain)])
        found = []
        for row in report["conflicts"]:
            members = frozenset(row["members"])
            found.append(members)
            self.assertIn(members, expected)
            self.assertEqual(row["without"], {m: verdicts[members - {m}] for m in members})
            for tree, literal in zip(row["proofs"], (query, flip(query)), strict=True):
                self.check_tree(tree, literal, members, trials)
            mediated = any("rule" in t for t in row["proofs"])
            self.assertEqual(row["kind"], "rule-mediated" if mediated else "direct")
        self.assertEqual(len(found), len(set(found)))
        if not partial:
            self.assertEqual(set(found), expected)
        return report

    def test_count_and_controls(self):
        report = self.exhaustive(TWO, ["681", "2014"], {"One": ONE})
        self.assertEqual(len(report["conflicts"]), 2)
        output = self.cli(TWO, "--doc", "681", "--assume", "One=" + ONE, "--max-checks", "4")
        for fragment in ("rule-mediated", "naturalwillsOneExcludesTwo",
                         "hypothetical assumption One", "Exposition, natural volitions and action"):
            self.assertIn(fragment, output)
        self.assertEqual(self.exhaustive(TWO, ["325", "Arius"], {})["full_status"], "open")
        self.assertEqual(self.exhaustive(TWO, ["681"], {})["full_status"], "supported")

    def test_signed_and_different_sizes(self):
        trials = {"Deny": "!theotokos(mary)", "Title": "theotokos(mary)",
                  "Child": "born(child,mary,human)", "Identity": "sameperson(child,word)"}
        report = self.exhaustive("!theotokos(mary)", ["325"], trials)
        self.assertEqual([len(c["members"]) for c in report["conflicts"]], [2, 4])
        report = self.exhaustive("!fusion", [], {"A": "fusion", "B": "fusion", "C": "!fusion"})
        self.assertEqual(len(report["conflicts"]), 2)

    def test_cutoff(self):
        with patch.object(self.module, "build_graph", wraps=self.module.build_graph) as graph:
            report = self.exhaustive(PRIOR, ["325", "Arius"], {"Extra": "fusion"}, 5)
            self.assertEqual(graph.call_count, 5)
        self.assertEqual(len(report["conflicts"]), 1)
        output = self.cli(PRIOR, "--doc", "325", "--doc", "Arius", "--max-checks", "3")
        self.assertIn("INCOMPLETE", output)
        self.assertNotIn("No conflict", output)

    def test_errors(self):
        for args in (("--doc", "325"), ("--max-checks", "2"),
                     ("--doc", "seven", "--max-checks", "2"),
                     ("--doc", "325", "--max-checks", "0"),
                     ("--assume", "X=fusion", "--assume", "X=!fusion", "--max-checks", "4"),
                     ("--assume", "=fusion", "--max-checks", "2"),
                     ("--assume", "Trial=mind(icon)", "--max-checks", "2")):
            with self.subTest(args=args):
                self.assertIn("error:", self.cli(PRIOR, *args, code=2))
        self.cli("one will", "--doc", "681", "--max-checks", "2", code=2)
