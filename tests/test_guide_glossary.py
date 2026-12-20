"""Check the guide's two readings against each witness separately."""
import unittest

from casaubon import dialogue
from casaubon.registry import ROOT


class GlossaryGuideTests(unittest.TestCase):
    def test_hypostasis_readings_by_witness(self):
        guide = ROOT / "docs/glossary/README.md"
        self.assertTrue(guide.is_file())
        rows = [
            [cell.strip(" `") for cell in line.strip("|").split("|")]
            for line in guide.read_text(encoding="utf-8").splitlines()
            if line.startswith("|")
        ]
        documents = ("362", "Tert25")
        headers = [row for row in rows if set(documents).issubset(row)]
        self.assertTrue(headers, "Missing comparison of Alexandria and Tertullian")
        header = headers[0]
        for phrase in ("one hypostasis", "three hypostases"):
            for sense in ("essence", "person"):
                with self.subTest(phrase=phrase, sense=sense):
                    claim = dialogue.elaborate(phrase, {"hypostasis": sense})
                    matches = [row for row in rows if phrase in row and sense in row]
                    self.assertEqual(len(matches), 1)
                    row = matches[0]
                    self.assertIn(claim, row)
                    for key in documents:
                        verdict = dialogue.status(dialogue.close([key]), claim)
                        self.assertEqual(row[header.index(key)], verdict.upper())
