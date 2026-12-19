from contextlib import redirect_stdout
from dataclasses import replace
import inspect
import io
import json
import unittest
from unittest.mock import patch

from casaubon import catalog, dialogue, readings


class ReadingPassageTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("with_passages", inspect.signature(readings.reading_table).parameters)

    def cli(self, *args):
        output = io.StringIO()
        with redirect_stdout(output):
            readings.main(args)
        return output.getvalue()

    def test_flesh_links_only_the_grant_used_in_each_proof(self):
        docs = ["Cyril12", "Leo28"]
        args = ("!God suffered", *docs, "--reading", "flesh")
        table = readings.reading_table(args[0], docs, reading="flesh", with_passages=True)
        self.assertEqual(json.loads(self.cli(*args, "--with-passages", "--json")), table)
        flesh, divine = table["rows"]
        self.assertEqual(flesh["claim"], "!suffered(word,human)")
        self.assertEqual([c["verdict"] for c in flesh["cells"]], ["opposed", "opposed"])
        cyril, leo = (c["proofs"][0] for c in flesh["cells"])
        self.assertEqual(cyril["claim"], "suffered(word,human)")
        self.assertEqual(cyril["premises"], [])
        self.assertTrue(leo["origin"].startswith("cross ·"))
        self.assertNotIn("passages", leo)
        premise, = leo["premises"]
        self.assertEqual(premise["claim"], "crucified(word,human)")
        report = self.cli(*args, "--with-passages")
        sources = {p.id: p for p in catalog.load()}
        for leaf, key in [(cyril, "cyril-cross"), (premise, "leo-cross")]:
            passage, = leaf["passages"]
            self.assertEqual(passage["id"], key)
            for field in ("excerpt", "reading"):
                self.assertEqual(passage[field], getattr(sources[key], field))
                self.assertIn(passage[field], report)
            self.assertEqual(report.count(key), 1)
        self.assertEqual([c["proofs"] for c in divine["cells"]], [[], []])
        del cyril["passages"], premise["passages"]
        with patch.object(catalog, "load", side_effect=AssertionError):
            self.assertEqual(readings.reading_table(args[0], docs, reading="flesh"), table)
            self.assertNotIn("cyril-cross", self.cli(*args))

    def test_catalog_order_and_exact_sign_with_hypothetical_conflict(self):
        source = next(p for p in catalog.load() if p.id == "chalcedon-natures")
        # Hypothetical second transcription and contrary grant, in memory only.
        with patch.object(catalog, "load", return_value=(source, replace(source, id="another"))), \
                patch.dict(dialogue.DOCS["451"].claims, {"fusion": "trial"}):
            table = readings.reading_table("!one nature", "451", with_passages=True)
        cell, = table["rows"][1]["cells"]
        denial, affirmation = cell["proofs"]
        self.assertEqual(cell["verdict"], "both")
        self.assertEqual([p["id"] for p in denial["passages"]], [source.id, "another"])
        self.assertEqual(affirmation["passages"], [])

    def test_unlinked_grant_remains_distinct_from_open(self):
        table = readings.reading_table("one will", "681", with_passages=True)
        natural, personal = (r["cells"][0] for r in table["rows"])
        self.assertEqual(natural["verdict"], "opposed")
        self.assertEqual(natural["proofs"][0]["premises"][0]["passages"], [])
        self.assertEqual(personal, {"document": "681", "verdict": "open", "proofs": []})
        report = self.cli("one will", "681", "--with-passages")
        self.assertEqual(report.count("No linked transcription"), 1)
        self.assertIn("OPEN", report)


class ReadingDeltaTests(unittest.TestCase):
    def test_will_keeps_original_occurrences_and_skips_controls(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        questions = ["count(naturalwills,two)", " One   WILL ", "one nature",
                     "!two wills", " One   WILL "]
        left, right = {"will": "natural"}, {"will": "personal"}
        rows = readings.reading_delta(questions, "681", left, right)
        self.assertEqual([(r["position"], r["question"]) for r in rows],
                         [(2, " One   WILL "), (4, "!two wills"), (5, " One   WILL ")])
        self.assertEqual(rows[0]["left"], {"claim": "count(naturalwills,one)",
                                          "verdict": "opposed", "ambiguous": False})
        self.assertEqual(rows[0]["right"], {"claim": "count(personalwills,one)",
                                           "verdict": "open", "ambiguous": False})
        self.assertEqual(rows[1]["left"]["claim"], "!count(naturalwills,two)")
        self.assertEqual(rows[1]["left"]["verdict"], "opposed")
        self.assertEqual(rows[1]["right"]["claim"], "!count(personalwills,two)")
        self.assertEqual(readings.reading_delta(questions, "681", left, left), [])

    def test_nature_changes_even_with_equal_verdicts(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        fusion = {"nature": "fusion"}
        row, = readings.reading_delta(["one nature"], "553", fusion, {"nature": "number"})
        self.assertEqual([(row[s]["claim"], row[s]["verdict"]) for s in ("left", "right")],
                         [("fusion", "opposed"), ("count(natures,one)", "opposed")])
        row, = readings.reading_delta(["one incarnate nature"], "553",
                                      {"nature": "union"}, fusion)
        self.assertEqual(row["left"]["claim"], "united")
        self.assertEqual(row["left"]["verdict"], "supported")

    def test_missing_reading_on_either_side_is_distinct_from_open(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        left, right = {"nature": "union"}, {"will": "personal"}
        will, nature = readings.reading_delta(["one will", "one nature"], "681", left, right)
        unresolved = {"claim": None, "verdict": None, "ambiguous": True}
        self.assertEqual(will["left"], unresolved)
        self.assertEqual(will["right"]["verdict"], "open")
        self.assertEqual(nature["right"], unresolved)
        self.assertEqual((left, right), ({"nature": "union"}, {"will": "personal"}))
        cairo, = readings.reading_delta(["one will"], "2014", {}, right)
        self.assertEqual(cairo["right"]["verdict"], "supported")

    def test_validate_both_environments_even_for_unused_axes(self):
        self.assertTrue(hasattr(readings, "reading_delta"))
        for bad in ({"wills": "natural"}, {"nature": "personal"}, {"will": None}):
            for left, right in ((bad, {}), ({}, bad)):
                with self.subTest(left=left, right=right), self.assertRaises(ValueError):
                    readings.reading_delta(["one will"], "681", left, right)
        for questions, document in [(["one will"], "missing"), (["mind(icon)"], "681"),
                                    ("one will", "681"), ([None], "681")]:
            with self.subTest(questions=questions, document=document), self.assertRaises(ValueError):
                readings.reading_delta(questions, document, {}, {})
