from contextlib import redirect_stderr, redirect_stdout
import io
import json
import unittest

from casaubon import readings


class RepeatedReadingTests(unittest.TestCase):
    def test_unavailable_reading_at_any_position(self):
        for invalid in ("union", ""):
            for senses in ((invalid, "personal"), ("natural", invalid, "personal"),
                           ("natural", invalid)):
                for equals in (False, True):
                    with self.subTest(senses=senses, equals=equals):
                        args = ["one will", "681"]
                        for sense in senses:
                            args.extend([f"--reading={sense}"] if equals else ["--reading", sense])
                        out, err = io.StringIO(), io.StringIO()
                        with (redirect_stdout(out), redirect_stderr(err),
                              self.assertRaises(SystemExit) as caught):
                            readings.main(args)
                        self.assertEqual(caught.exception.code, 2)
                        self.assertEqual(out.getvalue(), "")
                        self.assertIn(f"Unknown reading {invalid!r} for will", err.getvalue())

    def test_valid_repeats_select_last_and_keep_alternatives(self):
        for first, last in (("personal", "personal"), ("natural", "personal"),
                            ("personal", "natural")):
            with self.subTest(first=first, last=last):
                out = io.StringIO()
                with redirect_stdout(out):
                    readings.main(["one will", "2014", "--reading", first, "681", "2014",
                                   f"--reading={last}", "--json"])
                table = json.loads(out.getvalue())
                self.assertEqual(table, readings.reading_table("one will", ["2014", "681"],
                                                              reading=last))
                self.assertEqual(table["reading"], last)
                self.assertEqual(table["documents"], ["2014", "681"])
                natural, personal = table["rows"]
                self.assertEqual([natural["sense"], personal["sense"]], ["natural", "personal"])
                denial, = natural["cells"][1]["proofs"]
                self.assertEqual(denial["claim"], "!count(naturalwills,one)")
                self.assertEqual(denial["premises"][0]["origin"],
                                 "681 · Exposition, natural volitions and action")

    def test_signed_phrase_keeps_passage_labels(self):
        out = io.StringIO()
        with redirect_stdout(out):
            readings.main(["!God suffered", "Leo28", "Cyril12", "Leo28",
                           "--reading=divinity", "--reading", "flesh", "--credits"])
        report = out.getvalue()
        for label in ("flesh (selected)  →  !suffered(word,human)",
                      "divinity  →  !suffered(word,divine)",
                      "suffered(word,human)  ←  cross ·", "[leo-cross · la]", "[cyril-cross · grc]",
                      "Work ·", "Edition ·", "Gloss ·", "Editorial reading ·"):
            self.assertIn(label, report)
