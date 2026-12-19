import importlib.util
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import dialogue
from casaubon.registry import DOCS, ROOT


class ReadingTableTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.readings"),
                             "The reading table module must be available")
        from casaubon.readings import reading_table
        self.table = reading_table

    def cli(self, *args):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.readings", *args],
                              cwd=ROOT, capture_output=True, encoding="utf-8")

    def test_will_axes_stay_separate(self):
        result = self.table("  One   WILL ", ["681", "2014", "681"])
        self.assertEqual(result["documents"], ["681", "2014"])
        self.assertIsNone(result["reading"])
        self.assertEqual(result["status"], "ambiguous")
        natural, personal = result["rows"]
        self.assertEqual(natural["claim"], "count(naturalwills,one)")
        self.assertEqual(personal["claim"], "count(personalwills,one)")
        self.assertEqual([c["verdict"] for c in natural["cells"]], ["opposed", "opposed"])
        self.assertEqual([c["verdict"] for c in personal["cells"]], ["open", "supported"])
        self.assertEqual(personal["cells"][0]["proofs"], [])
        denial, = natural["cells"][0]["proofs"]
        self.assertEqual(denial["claim"], "!count(naturalwills,one)")
        self.assertEqual(denial["premises"][0]["origin"],
                         "681 · Exposition, natural volitions and action")

    def test_every_signed_reading_matches_live_questions(self):
        for phrase, (key, _) in dialogue.PHRASES.items():
            for sign in ("", "!"):
                query = sign + phrase
                result = self.table(query, DOCS)
                self.assertEqual(result["key"], key)
                self.assertEqual([r["sense"] for r in result["rows"]], list(dialogue.READINGS[key]))
                self.assertEqual(result["status"], "ambiguous")
                for index, doc in enumerate(DOCS):
                    session = dialogue.Session()
                    session.turn(f"use {doc}")
                    self.assertTrue(session.turn(f"A ? {query}")[0].startswith("AMBIGUOUS"))
                    for row in result["rows"]:
                        with self.subTest(query=query, doc=doc, sense=row["sense"]):
                            session.turn(f"A read {key} {row['sense']}")
                            response = session.turn(f"A ? {query}")
                            cell = row["cells"][index]
                            self.assertEqual(response[0], f"{cell['verdict'].upper()}  {row['claim']}")
                            self.assertEqual(cell["document"], doc)
                            self.assertEqual([p["origin"] for p in cell["proofs"]],
                                             [line.split("←  ")[1] for line in response[1:]
                                              if not line.startswith("    ")])

    def test_explicit_reading_keeps_alternatives(self):
        result = self.table("! one nature", ["553"], reading="fusion")
        self.assertEqual(result["reading"], "fusion")
        self.assertEqual(result["status"], "resolved")
        self.assertEqual([(r["claim"], r["cells"][0]["verdict"]) for r in result["rows"]],
                         [("!united", "opposed"), ("!fusion", "supported"),
                          ("!count(natures,one)", "supported")])

    def test_both_shows_query_proof_first(self):
        # Temporary conflicting grant in memory only.
        with patch.dict(DOCS["553"].claims, {"fusion": "trial affirmation"}):
            row = self.table("!one nature", "553")["rows"][1]
        cell, = row["cells"]
        self.assertEqual(cell["verdict"], "both")
        self.assertEqual([(p["claim"], p["origin"]) for p in cell["proofs"]],
                         [("!fusion", "553 · Anathemas 7–8"), ("fusion", "553 · trial affirmation")])

    def test_missing_registry_and_invalid_input(self):
        for senses in ({}, {"will": {}}):
            with patch.object(dialogue, "READINGS", senses):
                with self.assertRaisesRegex(ValueError, "No readings"):
                    self.table("one will", ["681"])
        with self.assertRaises(ValueError):
            self.table("one will", [])
        for args in [("fusion", "553"), ("unknown phrase", "681"), ("one will", "missing"),
                     ("one will", "681", "--reading", "union"), ("one will",)]:
            result = self.cli("--json", *args)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, "")
            self.assertNotIn("Traceback", result.stderr)

    def test_suffering_cli(self):
        args = ("!God suffered", "Leo28", "Cyril12", "431", "Leo28")
        result = self.cli(*args, "--json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), self.table(args[0], args[1:]))
        self.assertEqual(result.stdout, self.cli("--json", *args).stdout)
        report = self.cli(*args)
        self.assertEqual(report.returncode, 0, report.stderr)
        for fragment in ("AMBIGUOUS", "!suffered(word,human)", "!suffered(word,divine)",
                         "OPPOSED", "OPEN", "SUPPORTED", "cross ·", "Leo28 · Letter 28",
                         "Cyril12 · Twelve Anathemas", "passion ·", "431 · Cyril II"):
            self.assertIn(fragment, report.stdout)
