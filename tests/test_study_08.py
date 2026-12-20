"""Check the evidence and replay the Nicaea II reading guide."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/08-images.md"


class ImagesStudyTests(unittest.TestCase):
    def test_hypothetical_prototype_control(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```dialogue\n(.*?)^```$", guide, re.M | re.S)
        self.assertEqual(len(blocks), 1)
        session = dialogue.Session()
        replies = [session.turn(line) for line in blocks[0].splitlines() if line.strip()]
        base = ("permitted(veneration,icon)", "depictable(word,human)")
        representation = "represents(icon,word)"
        conclusion = "honourreaches(icon,word)"
        self.assertEqual(len(replies), 9)
        self.assertEqual(replies[2], [f"BLOCKED  honour needs {representation}"])
        self.assertEqual(replies[3], [f"OPEN  {conclusion}"])
        self.assertEqual(replies[6][0], "APPLIES  honour")
        self.assertEqual(replies[6][-1], f"SUPPORTED  {conclusion}")
        self.assertEqual(replies[8], [f"OPEN  {conclusion}"])
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), base[0], "open"),
            ((), base[:1], base[1], "open"),
            ((), base, conclusion, "open"),
            ((), base, representation, "open"),
            ((), base + (representation,), conclusion, "supported"),
            ((), base, conclusion, "open"),
        ])
        self.assertFalse(session.stack)

    def test_representation_and_personal_identity(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        link = "04-ephesus.md"
        self.assertIn(link, re.findall(r"\]\(([^)]+)\)", guide))
        related = GUIDE.parent / link
        self.assertTrue(related.is_file(), related)
        ephesus = related.read_text(encoding="utf-8")

        for key, conclusion, premises in (
            ("431", "suffered(word,human)",
             {"sameperson(child,word)", "suffered(child,human)"}),
            ("787", "honourreaches(icon,word)",
             {"represents(icon,word)", "permitted(veneration,icon)"}),
        ):
            with self.subTest(document=key):
                for claim in premises | {conclusion}:
                    self.assertIn(f"`{claim}`", guide)
                    if key == "431":
                        self.assertIn(f"`{claim}`", ephesus)
                proof = dialogue.close([key])[conclusion]
                self.assertEqual({p.claim for p in proof.premises}, premises)

    def test_local_mapping(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        self.assertFalse(any(p.document == "787" for p in catalog.load()))
        doc = DOCS["787"]
        self.assertIn(doc.url, guide)
        for claim, locator in doc.claims.items():
            self.assertIn(locator, guide)
            self.assertIn(f"`{claim}`", guide)

    def test_printed_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = [line for line in blocks[0].splitlines() if line.strip()]
        original = ROOT / "sources/08-images/dialogue.txt"
        moves = [line.partition("#")[0].strip() for line in lines]
        self.assertEqual(moves[:8], original.read_text(encoding="utf-8").splitlines()[1:])
        session = dialogue.Session()
        diagnostics = []
        for move, line in zip(moves, lines):
            reply = session.turn(line)
            if reply[0].startswith("ILL-TYPED"):
                diagnostics.append(reply[0])
            if move == "A by honour":
                self.assertEqual(reply[0], "APPLIES  honour")
                self.assertEqual(reply[-1], "SUPPORTED  honourreaches(icon,word)")
            if move.startswith("A "):
                expected = line.partition("#")[2].strip()
                self.assertEqual(reply[0].rsplit("  ", 1)[0], expected, line)

        self.assertEqual(diagnostics, [
            "ILL-TYPED  sameperson argument 1 needs Person, got icon (Image).",
            "ILL-TYPED  suffered argument 1 needs Person, got icon (Image).",
            "ILL-TYPED  permitted argument 2 needs Image, got word (Person).",
        ])
        trial = ("represents(icon,father)",)
        self.assertEqual([row[:4] for row in session.samples], [
            (("787",), (), "!depictable(word,human)", "opposed"),
            (("787",), (), "permitted(veneration,icon)", "supported"),
            (("787",), (), "permitted(latria,icon)", "opposed"),
            (("787",), (), "honourreaches(icon,word)", "supported"),
            (("787",), (), "honourreaches(icon,father)", "open"),
            (("787",), (), "represents(icon,father)", "open"),
            (("787",), trial, "honourreaches(icon,father)", "open"),
            (("787",), trial, "honourreaches(icon,word)", "supported"),
        ])
        self.assertFalse(session.stack)
        self.assertFalse(session.voices["A"].claims)
