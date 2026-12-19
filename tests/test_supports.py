"""Check document supports independently with forward closure and strict subsets."""
from dataclasses import replace
from importlib.util import find_spec
from inspect import signature
import json
import unittest
from unittest.mock import patch

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, flip, status
from tests.test_sources import invoke


HUMAN = "suffered(word,human)"
PRIOR = "priorabsence(word)"


class SupportTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.supports"), "missing support search")
        from casaubon import supports
        self.assertTrue(callable(getattr(supports, "analyze", None)))
        self.api = supports

    def replay(self, graph, root, members):
        needed = {root}
        pending = [root]
        while pending:
            claim = pending.pop()
            steps = graph[claim]
            self.assertTrue(steps)
            for step in steps:
                if "document" in step:
                    key = step["document"]
                    self.assertIn(key, members)
                    self.assertEqual(step, dict(document=key, locator=DOCS[key].claims[claim],
                                                url=DOCS[key].url))
                else:
                    rule = RULES[step["rule"]]
                    self.assertEqual(rule.conclusion, claim)
                    self.assertEqual(step["premises"], list(rule.premises))
                    self.assertEqual(step["reason"], rule.reason)
                    for p in rule.premises:
                        if p not in needed:
                            needed.add(p)
                            pending.append(p)
        self.assertEqual(set(graph), needed)

    def exhaustive(self, query, docs, limit):
        pool = sorted(set(docs))
        known = {}
        for mask in range(1 << len(pool)):
            subset = tuple(d for i, d in enumerate(pool) if mask & (1 << i))
            known[subset] = close(subset)
        prefix = sorted(known, key=lambda s: (len(s), s))[:limit]
        with patch.object(self.api, "build_graph", wraps=self.api.build_graph) as build:
            report = self.api.analyze(query, docs=iter(docs), max_checks=limit)
        self.assertEqual([call.args[0] for call in build.call_args_list], prefix)
        self.assertEqual(report["documents"], pool)
        self.assertEqual(report["checked"], len(prefix))
        partial = len(prefix) < len(known)
        self.assertEqual(report["truncated"], partial)
        self.assertEqual(report["full_status"], None if partial else status(known[tuple(pool)], query))
        self.assertEqual(list(report["supports"]), [query, flip(query)])
        for sign, rows in report["supports"].items():
            expected = [s for s in prefix if sign in known[s] and
                        not any(set(t) < set(s) and sign in k for t, k in known.items())]
            self.assertEqual([tuple(r["documents"]) for r in rows], expected)
            for row in rows:
                self.replay(row["graph"], sign, row["documents"])
        return report

    def test_alternative_proofs_and_cli(self):
        docs = ["Leo28", "431", "Cyril12", "Leo28"]
        report = self.exhaustive(HUMAN, docs, 8)
        rows = report["supports"][HUMAN]
        self.assertEqual([r["documents"] for r in rows], [["431"], ["Cyril12"], ["Leo28"]])
        direct, cross = rows[1]["graph"][HUMAN]
        self.assertEqual((direct["document"], cross["rule"]), ("Cyril12", "cross"))
        args = ("-B", "-m", "casaubon.supports", HUMAN, "--doc", "Leo28", "--doc", "431",
                "--doc", "Cyril12", "--max-checks", "8")
        self.assertEqual(json.loads(invoke(*args, "--json")), report)
        output = invoke(*args)
        for phrase in ("SUPPORTED", "passion", "Twelve Anathemas, 12", "cross", DOCS["Leo28"].url):
            self.assertIn(phrase, output)

    def test_excerpt_references_on_direct_steps_only(self):
        self.assertIn("excerpts", signature(self.api.analyze).parameters)
        docs = ["431", "Cyril12", "Leo28"]
        baseline = self.exhaustive(HUMAN, docs, 8)
        report = self.api.analyze(HUMAN, docs=docs, max_checks=8, excerpts=True)
        args = ("-B", "-m", "casaubon.supports", HUMAN, "--doc", "431", "--doc",
                "Cyril12", "--doc", "Leo28", "--max-checks", "8")
        self.assertEqual(json.loads(invoke(*args, "--excerpts", "--json")), report)
        output = invoke(*args, "--excerpts")
        self.assertEqual(output.count("no linked excerpt"), 2)
        self.assertEqual(output.count("leo-cross (la)"), 1)
        self.assertEqual(output.count("cyril-cross (grc)"), 2)
        self.assertNotIn("excerpt", invoke(*args))

        crucified = "crucified(word,human)"
        expected = {
            ("431", "sameperson(child,word)"): [],
            ("431", "suffered(child,human)"): [],
            ("Cyril12", HUMAN): ["cyril-cross"],
            ("Cyril12", crucified): ["cyril-cross"],
            ("Leo28", crucified): ["leo-cross"],
        }
        for row in report["supports"][HUMAN]:
            for claim, steps in row["graph"].items():
                for step in steps:
                    if "rule" in step:
                        self.assertNotIn("excerpts", step)
                    else:
                        refs = step.pop("excerpts")
                        self.assertEqual([ref["id"] for ref in refs],
                                         expected.pop((step["document"], claim)))
        self.assertFalse(expected)
        self.assertEqual(report, baseline)

    def test_excerpt_order_and_document_scope_at_cutoff(self):
        self.assertIn("excerpts", signature(self.api.analyze).parameters)
        report = self.api.analyze("created(word)", docs=["381", "325"],
                                  max_checks=3, excerpts=True)
        self.assertTrue(report["truncated"])
        self.assertIsNone(report["full_status"])
        self.assertEqual(report["checked"], 3)
        denial = "!created(word)"
        first, second = report["supports"][denial]
        refs = first["graph"][denial][0]["excerpts"]
        self.assertEqual([(p["id"], p["language"]) for p in refs],
                         [("nicaea-son", "grc"), ("nicaea-latin", "la")])
        self.assertEqual(second["graph"][denial][0]["excerpts"], [])

    def test_hypothetical_split_grants(self):
        # Split 431's identity and suffering into separate trial documents.
        trials = {key: replace(DOCS["431"], claims={p: "hypothetical"})
                  for key, p in [("Identity", "sameperson(child,word)"),
                                 ("Child", "suffered(child,human)")]}
        with patch.dict(DOCS, trials):
            report = self.exhaustive(HUMAN, ["Leo28", *trials], 8)
            self.assertEqual([r["documents"] for r in report["supports"][HUMAN]],
                             [["Leo28"], ["Child", "Identity"]])

    def test_opposition_and_cutoffs(self):
        for limit in range(1, 10):
            report = self.exhaustive("!" + PRIOR, ["Arius", "381", "325"], limit)
        self.assertEqual(report["full_status"], "both")
        self.assertEqual(self.exhaustive(PRIOR, ["325"], 2)["full_status"], "opposed")
        self.assertEqual(self.exhaustive("fusion", [], 1)["supports"], {"fusion": [], "!fusion": []})
        self.assertEqual(self.exhaustive("fusion", ["325", "Arius"], 4)["full_status"], "open")
        output = invoke("-B", "-m", "casaubon.supports", PRIOR, "--doc", "325", "--max-checks", "1")
        self.assertIn("TRUNCATED", output)
        self.assertNotIn("OPEN", output)

    def test_validation_before_cutoff(self):
        for bound in (False, True, 0, -1, 1.5):
            with self.assertRaises(ValueError):
                self.api.analyze(PRIOR, docs=["325"], max_checks=bound)
        for query, docs in [(PRIOR, ["325", "seven"]), ("one will", ["681"]),
                            ("mind(icon)", ["431"]), (PRIOR, "325")]:
            with self.assertRaises(ValueError):
                self.api.analyze(query, docs=docs, max_checks=1)
        for args in [(), ("--doc", "325"), ("--max-checks", "1"),
                     ("--doc", "none", "--max-checks", "1")]:
            self.assertIn("error:", invoke("-B", "-m", "casaubon.supports", PRIOR, *args, ok=False))
