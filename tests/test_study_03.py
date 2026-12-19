"""Check the evidence and replay the Constantinople guide as printed."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/03-constantinople.md"


class ConstantinopleStudyTests(unittest.TestCase):
    def test_local_evidence(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passage = next(p for p in catalog.load() if p.id == "constantinople-spirit")
        for detail in (passage.id, passage.locator, passage.excerpt, passage.gloss,
                       passage.url, *passage.grants, "Exposition of the 150, Spirit",
                       "Letter to the western bishops, confession of the Trinity"):
            self.assertIn(detail, guide)

    def test_worked_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = blocks[0].splitlines()
        samples = dialogue.run(lines, quiet=True).samples
        creed, letter = ("381",), ("382",)
        worship, creation = "coworship(spirit)", "created(spirit)"
        expected = [
            (creed, (), "proceeds(spirit,father)", "supported"),
            (creed, (), worship, "supported"),
            (creed, (), "proceeds(spirit,word)", "open"),
            (creed, (), "soleorigin(spirit,father)", "open"),
            (creed, (), "created(word)", "opposed"),
            (creed, (), creation, "open"),
            (creed, (), "!" + creation, "open"),
            (letter, (), worship, "open"),
            (letter, (), creation, "opposed"),
            (letter, (), "!" + creation, "supported"),
            (creed + letter, (), creation, "opposed"),
            (creed, (), creation, "open"),
            ((), (), worship, "open"),
            ((), (worship,), creation, "open"),
        ]
        self.assertEqual([sample[:4] for sample in samples], expected)
        comments = [line.partition("#")[2].strip() for line in lines
                    if " ? " in line or " + " in line]
        self.assertEqual(comments, [row[3].upper() for row in expected])
