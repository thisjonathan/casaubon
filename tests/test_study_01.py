"""Replay the worked Nicaea reading directly from the guide."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import ROOT


GUIDE = ROOT / "docs/studies/01-nicaea.md"


class NicaeaStudyTests(unittest.TestCase):
    def test_passages(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        for passage in catalog.search(catalog.load(), case="01"):
            with self.subTest(passage=passage.id):
                self.assertIn(passage.id, guide)
                self.assertIn(passage.excerpt, guide)
                self.assertIn(passage.gloss, guide)
                self.assertIn(passage.url, guide)

    def test_worked_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = blocks[0].splitlines()
        samples = dialogue.run(lines, quiet=True).samples
        letter, creed = ("Arius",), ("325",)
        ages, absence = "beforeages(word)", "priorabsence(word)"
        expected = [
            (letter, (), "begotten(word,father)", "supported"),
            (creed, (), "begotten(word,father)", "supported"),
            (letter, (), ages, "supported"),
            (creed, (), ages, "open"),
            (letter, (), absence, "supported"),
            (creed, (), absence, "opposed"),
            (creed, (), "!" + absence, "supported"),
            (letter, (), "created(word)", "open"),
            (creed, (), "created(word)", "opposed"),
            (creed, (), "sameessence(word,father)", "supported"),
            (letter + creed, (), absence, "both"),
            ((), (), ages, "open"),
            ((), (ages,), absence, "open"),
        ]
        self.assertEqual([sample[:4] for sample in samples], expected)
        annotations = [line.partition("#")[2].strip() for line in lines
                       if " ? " in line or " + " in line]
        self.assertEqual(annotations, [row[3].upper() for row in expected])
