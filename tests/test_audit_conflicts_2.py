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


class FirstWitnessTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("first_witnesses", signature(conflicts.analyze).parameters)

    def witnesses(self, query, limit, **options):
        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as original:
            baseline = conflicts.analyze(query, max_checks=limit, **options)
        self.assertNotIn("first_witnesses", baseline)
        with patch.object(conflicts, "build_graph", wraps=conflicts.build_graph) as graph:
            report = conflicts.analyze(query, max_checks=limit, first_witnesses=True, **options)
        self.assertEqual(graph.call_count, report["checked"])
        self.assertEqual(graph.call_args_list, original.call_args_list)
        self.assertEqual(report["checked"], limit)
        rows = report.pop("first_witnesses")
        self.assertEqual(report, baseline)
        if report["truncated"]:
            self.assertIsNone(report["full_status"])
            self.assertEqual(report["conflicts"], [])
        return rows

    def test_separate_document_proofs(self):
        positive = dict(members=["doc:Arius"], proof=dict(
            claim=PRIOR, document="Arius", locator="Church History I.4, close of letter",
            url="https://www.newadvent.org/fathers/27021.htm"))
        negative = dict(members=["doc:325"], proof=dict(
            claim=DENIAL, document="325", locator="Closing anathemas §2",
            url="https://www.papalencyclicals.net/councils/ecum01.htm"))
        for docs in permutations(["325", "Arius"]):
            for query, both in [(PRIOR, [positive, negative]), (DENIAL, [negative, positive])]:
                for limit, expected in enumerate([[], [negative], both, both], 1):
                    self.assertEqual(self.witnesses(query, limit, docs=docs), expected)

    def test_hypothetical_title(self):
        title = "theotokos(mary)"
        trials = [("Birth", "born(word,mary,human)"), ("God", "god(word)"), ("Deny", "!" + title)]
        denial = dict(members=["trial:Deny"], proof=dict(claim="!" + title, assumption="Deny"))
        for order in permutations(trials):
            options = dict(assumptions=order, known_signs=True, full_without=True,
                           explain_pooling=True, max_pairs=1)
            self.assertEqual(self.witnesses(title, 5, **options), [denial])
            positive, negative = self.witnesses(title, 6, **options)
            self.assertEqual(negative, denial)
            self.assertEqual(positive["members"], ["trial:Birth", "trial:God"])
            proof = positive["proof"]
            self.assertEqual((proof["claim"], proof["rule"]), (title, "title"))
            self.assertEqual(proof["premises"], [dict(claim=p, assumption=n) for n, p in trials[:2]])

    def test_first_of_alternative_grounds(self):
        rows = self.witnesses(PRIOR, 4, assumptions=[("Z", PRIOR), ("A", PRIOR)])
        self.assertEqual(rows, [dict(members=["trial:A"], proof=dict(claim=PRIOR, assumption="A"))])

    def test_witness_cli(self):
        args = [PRIOR, "--doc", "325", "--doc", "Arius", "--max-checks", "3", "--first-witnesses"]

        def output(*argv):
            with redirect_stdout(StringIO()) as stream:
                conflicts.main(list(argv))
            return stream.getvalue()

        report = json.loads(output(*args, "--json"))
        self.assertTrue(report["truncated"])
        self.assertIsNone(report["full_status"])
        self.assertEqual(report["conflicts"], [])
        self.assertEqual(report["first_witnesses"], self.witnesses(PRIOR, 3, docs=["325", "Arius"]))
        shown = output(*args)
        self.assertLess(shown.index("doc:Arius"), shown.index("doc:325"))
        self.assertIn(f"{DENIAL} ← 325 · Closing anathemas §2", shown)
        self.assertIn("INCOMPLETE", shown)
        trial = output("theotokos(mary)", "--assume", "Birth=born(word,mary,human)",
                       "--assume", "God=god(word)", "--assume", "Deny=!theotokos(mary)",
                       "--max-checks", "6", "--first-witnesses")
        for name in ("Birth", "God", "Deny"):
            self.assertIn("← hypothetical assumption " + name, trial)
        with redirect_stdout(StringIO()) as help_text, self.assertRaises(SystemExit) as help_exit:
            conflicts.main(["--help"])
        self.assertEqual(help_exit.exception.code, 0)
        self.assertIn("--max-checks 3 --first-witnesses --json", help_text.getvalue())
        self.assertIn("omits alternative grounds", help_text.getvalue())
        with redirect_stderr(StringIO()) as err, self.assertRaises(SystemExit) as caught:
            conflicts.main(["--repairs", "--first-witnesses", "--doc", "325", "--max-checks", "1"])
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("--first-witnesses requires", err.getvalue())
