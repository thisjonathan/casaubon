"""Witnessed signs can precede the first minimal conflict."""
from contextlib import redirect_stderr, redirect_stdout
from inspect import signature
from io import StringIO
from itertools import permutations
import json
import unittest
from unittest.mock import patch

from casaubon import conflicts


PRIOR = "priorabsence(word)"
DENIAL = "!" + PRIOR


class KnownSignsTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("known_signs", signature(conflicts.analyze).parameters)

    def test_cutoffs_and_query_order(self):
        for docs, trials in [(("325", "Arius"), ()), (("Arius", "325"), ()),
                             (("325",), (("Trial", PRIOR),))]:
            for query, opposite in ((PRIOR, DENIAL), (DENIAL, PRIOR)):
                both = [query, opposite]
                for limit, expected in enumerate(([], [DENIAL], both, both), 1):
                    with self.subTest(docs=docs, query=query, limit=limit):
                        options = dict(docs=docs, assumptions=trials, max_checks=limit)
                        default = conflicts.analyze(query, **options)
                        self.assertNotIn("known_signs", default)
                        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph:
                            report = conflicts.analyze(query, known_signs=True, **options)
                        self.assertEqual(graph.call_count, limit)
                        self.assertEqual(report["checked"], limit)
                        self.assertEqual(report.pop("known_signs"), expected)
                        self.assertEqual(report, default)
                        self.assertEqual(report["truncated"], limit < 4)
                        if limit < 4:
                            self.assertIsNone(report["full_status"])
                            self.assertEqual(report["conflicts"], [])
                        else:
                            self.assertEqual(report["full_status"], "both")
                            row, = report["conflicts"]
                            other = "trial:Trial" if trials else "doc:Arius"
                            self.assertEqual(row["members"], ["doc:325", other])

    def test_pooled_inference_before_conflict(self):
        title = "theotokos(mary)"
        trials = [("Birth", "born(word,mary,human)"), ("God", "god(word)"), ("Deny", "!" + title)]
        for order in permutations(trials):
            for limit, signs in ((5, ["!" + title]), (6, [title, "!" + title])):
                options = dict(assumptions=order, max_checks=limit, max_pairs=1,
                               explain_pooling=True, full_without=True)
                report = conflicts.analyze(title, known_signs=True, **options)
                self.assertEqual(report.pop("known_signs"), signs)
                self.assertEqual(report["conflicts"], [])
                self.assertEqual(report, conflicts.analyze(title, **options))

    def test_cli(self):
        args = [PRIOR, "--doc", "325", "--doc", "Arius", "--max-checks"]

        def output(*flags, limit="3"):
            with redirect_stdout(StringIO()) as stream:
                conflicts.main(args + [limit, *flags])
            return stream.getvalue()

        report = json.loads(output("--known-signs", "--json"))
        self.assertEqual(report.pop("known_signs"), [PRIOR, DENIAL])
        self.assertEqual(report, json.loads(output("--json")))
        line = f"Known signs: {PRIOR}, {DENIAL}\n"
        shown = output("--known-signs")
        self.assertIn(line, shown)
        self.assertEqual(shown.replace(line, ""), output())
        partial = output("--known-signs", limit="1")
        self.assertIn("Known signs: none witnessed", partial)
        self.assertIn("Unwitnessed signs remain unresolved", partial)
        with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit) as caught:
            conflicts.main(["--repairs", "--known-signs", "--doc", "325", "--max-checks", "1"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("--known-signs requires", err.getvalue())
