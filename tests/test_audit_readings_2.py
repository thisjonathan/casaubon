from contextlib import redirect_stderr, redirect_stdout
import inspect
import io
import json
import unittest

from casaubon import readings


class DirectVerdictTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("direct", inspect.signature(readings.reading_table).parameters)

    def cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            readings.main(args)
        return output.getvalue()

    def test_wills_by_document(self):
        table = readings.reading_table("one will", ["681", "2014", "681"], direct=True)
        self.assertEqual(table["documents"], ["681", "2014"])
        self.assertEqual({
            (row["sense"], cell["document"]): (cell["direct_verdict"], cell["verdict"])
            for row in table["rows"] for cell in row["cells"]
        }, {
            ("natural", "681"): ("open", "opposed"),
            ("natural", "2014"): ("open", "opposed"),
            ("personal", "681"): ("open", "open"),
            ("personal", "2014"): ("supported", "supported"),
        })
        report = self.cli("one will", "681", "--direct")
        self.assertIn("681  direct OPEN  closure OPPOSED", report)
        self.assertIn("681  direct OPEN  closure OPEN", report)
        self.assertEqual(report.replace("direct OPEN  closure ", ""),
                         self.cli("one will", "681"))

    def test_suffering_in_both_directions_keeps_proofs_and_credits(self):
        docs = ["Cyril12", "Leo28"]
        for phrase, verdict in (("God suffered", "supported"), ("!God suffered", "opposed")):
            with self.subTest(phrase=phrase):
                table = readings.reading_table(phrase, docs, direct=True, credits=True,
                                               reading="flesh")
                self.assertEqual(json.loads(self.cli(phrase, *docs, "--direct", "--credits",
                                                     "--reading", "flesh", "--json")), table)
                flesh, divine = table["rows"]
                self.assertEqual(flesh["sense"], "flesh")
                self.assertEqual([(c["direct_verdict"], c["verdict"]) for c in flesh["cells"]],
                                 [(verdict, verdict), ("open", verdict)])
                self.assertEqual([c["direct_verdict"] for c in divine["cells"]], ["open", "open"])
                for row in table["rows"]:
                    for cell in row["cells"]:
                        del cell["direct_verdict"]
                self.assertEqual(table, readings.reading_table(phrase, docs, credits=True,
                                                              reading="flesh"))

    def test_cost_remains_closure_only(self):
        err = io.StringIO()
        with redirect_stderr(err), self.assertRaises(SystemExit) as caught:
            self.cli("one will", "681", "--cost", "--direct")
        self.assertEqual(caught.exception.code, 2)
        self.assertIn("--cost cannot be combined with --direct", err.getvalue())
