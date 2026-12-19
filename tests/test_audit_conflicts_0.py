"""Check pooling explanations against separate dialogue closures."""
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts
from casaubon.dialogue import close, flip


TITLE = "theotokos(mary)"
TRIALS = {"Birth": "born(word,mary,human)", "God": "god(word)", "Deny": "!" + TITLE}


class PoolingTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("explain_pooling", signature(conflicts.analyze).parameters)

    def test_separate_closures_and_cutoffs(self):
        docs = ["681", "431"]
        separate = {"doc:" + d: set(close([d])) for d in docs}
        separate.update({"trial:" + n: set(close([], {p: n})) for n, p in TRIALS.items()})
        expected = [
            (["doc:431", "trial:Deny"], "rule-mediated", []),
            (["doc:681", "trial:Deny"], "direct", []),
            (["trial:Birth", "trial:Deny", "trial:God"], "rule-mediated", [TITLE]),
        ]
        for query in (TITLE, flip(TITLE)):
            for limit, count in ((5, 0), (16, 2), (26, 3), (32, 3)):
                with self.subTest(query=query, limit=limit):
                    options = dict(docs=docs, assumptions=TRIALS.items(), max_checks=limit)
                    default = conflicts.analyze(query, **options)
                    with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph, \
                            patch.object(conflicts, "close", wraps=close) as closure:
                        report = conflicts.analyze(query, **options, explain_pooling=True)
                    self.assertEqual(graph.call_count, limit)
                    closure.assert_not_called()
                    self.assertEqual(report["checked"], limit)
                    self.assertEqual(report["truncated"], limit < 32)
                    self.assertEqual(report["full_status"], None if limit < 32 else "both")
                    rows = report["conflicts"]
                    self.assertEqual([(r["members"], r["kind"], r["requires_pooling"])
                                      for r in rows], expected[:count])
                    for row in rows:
                        union = set().union(*(separate[m] for m in row["members"]))
                        self.assertEqual(row.pop("requires_pooling"),
                                         [p for p in (query, flip(query)) if p not in union])
                    self.assertEqual(report, default)

    def test_cli(self):
        args = [TITLE, "--max-checks", "8"]
        for name, literal in TRIALS.items():
            args.extend(["--assume", name + "=" + literal])

        def run(*flags):
            output = StringIO()
            with redirect_stdout(output):
                conflicts.main(args + list(flags))
            return output.getvalue()

        explained = run("--explain-pooling")
        line = "  Requires pooling: theotokos(mary)\n"
        self.assertIn(line, explained)
        self.assertEqual(explained.replace(line, ""), run())
        report = json.loads(run("--explain-pooling", "--json"))
        self.assertEqual(report["conflicts"][0].pop("requires_pooling"), [TITLE])
        self.assertEqual(report, json.loads(run("--json")))
        self.assertIn("  Requires pooling: none\n", run("--doc", "431", "--explain-pooling"))

    def test_explanation_modes(self):
        for flags in ([TITLE, "--explain"], ["--repairs", "--explain-pooling"]):
            with redirect_stderr(StringIO()), self.assertRaises(SystemExit) as error:
                conflicts.main([*flags, "--doc", "431", "--max-checks", "2"])
            self.assertEqual(error.exception.code, 2)
