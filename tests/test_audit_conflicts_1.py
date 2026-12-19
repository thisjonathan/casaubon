"""Distinguish deletions from the full pool and from a minimal conflict."""
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts


TWO = "count(naturalwills,two)"
ONE = "count(naturalwills,one)"


class FullDeletionTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("full_without", signature(conflicts.analyze).parameters)

    def test_alternative_documents_and_cutoff(self):
        for docs in (["681", "2014"], ["681", "381", "2014"]):
            total = 2 ** (len(docs) + 1)
            for query, positive, negative in ((TWO, "supported", "opposed"),
                                              ("!" + TWO, "opposed", "supported")):
                for limit in (total - 1, total):
                    with self.subTest(docs=docs, query=query, limit=limit):
                        options = dict(docs=docs, assumptions=[("One", ONE)], max_checks=limit,
                                       explain_pooling=True, max_pairs=1)
                        default = conflicts.analyze(query, **options)
                        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph, \
                                patch.object(conflicts, "close", wraps=conflicts.close) as closure:
                            report = conflicts.analyze(query, full_without=True, **options)
                        self.assertEqual(graph.call_count, limit)
                        closure.assert_not_called()
                        self.assertEqual(report["checked"], limit)
                        self.assertEqual(report["truncated"], limit < total)
                        self.assertEqual([r["without"] for r in report["conflicts"]], [
                            {"doc:2014": negative, "trial:One": positive},
                            {"doc:681": negative, "trial:One": positive},
                        ])
                        deletions = report.pop("full_without")
                        if limit < total:
                            self.assertIsNone(deletions)
                        else:
                            self.assertEqual(list(deletions.items()),
                                             [("doc:" + d, "both") for d in sorted(docs)]
                                             + [("trial:One", positive)])
                        self.assertEqual(report, default)

    def test_singleton_without_conflict(self):
        report = conflicts.analyze(TWO, docs=["681", "681"], max_checks=2, full_without=True)
        self.assertEqual(report["full_without"], {"doc:681": "open"})

    def test_cli(self):
        def run(limit, *flags):
            output = StringIO()
            with redirect_stdout(output):
                conflicts.main([TWO, "--doc", "681", "--doc", "2014", "--assume", "One=" + ONE,
                                "--max-checks", str(limit), *flags])
            return output.getvalue()

        for limit, extra in (
            (7, "Full-pool deletions unavailable (incomplete search).\n"),
            (8, "Full pool without doc:2014: BOTH\nFull pool without doc:681: BOTH\n"
                "Full pool without trial:One: SUPPORTED\n"),
        ):
            self.assertEqual(run(limit, "--full-without"), run(limit) + extra)
            report = json.loads(run(limit, "--full-without", "--json"))
            self.assertEqual(report.pop("full_without"), None if limit == 7 else
                             {"doc:2014": "both", "doc:681": "both", "trial:One": "supported"})
            self.assertEqual(report, json.loads(run(limit, "--json")))
        with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as error:
            conflicts.main(["--repairs", "--doc", "681", "--max-checks", "2", "--full-without"])
        self.assertEqual(error.exception.code, 2)
