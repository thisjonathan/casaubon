"""Replay the printed Constantinople II reading exercise."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/06-one-nature.md"


class OneNatureStudyTests(unittest.TestCase):
    def test_local_evidence(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = catalog.load()
        self.assertFalse(any(p.document == "553" for p in passages))
        comparison = next(p for p in passages if p.id == "chalcedon-natures")
        for detail in (comparison.id, comparison.document, comparison.locator,
                       comparison.url, comparison.excerpt, comparison.gloss,
                       DOCS["553"].url, "Anathemas 4–5", "Anathemas 7–8"):
            self.assertIn(detail, guide)

    def test_printed_readings(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = blocks[0].splitlines()
        moves = [line.partition("#")[0].strip() for line in lines]
        original = ROOT / "sources/06-one-nature/dialogue.txt"
        self.assertEqual(moves[:10], original.read_text(encoding="utf-8").splitlines()[1:11])
        self.assertEqual(moves[-4:], ["A ? one nature", "B ? one nature",
                                      "C ? one incarnate nature", "A ? divided"])

        session = dialogue.Session()
        for number, line in enumerate(lines):
            reply = session.turn(line)
            if " ? " in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip(), line)
            if number == 1:
                self.assertTrue(reply[0].startswith("AMBIGUOUS"))
                self.assertEqual(session.samples, [])

        readings = [("united", "supported"), ("fusion", "opposed"),
                    ("count(natures,one)", "opposed")]
        counts = [("count(natures,two)", "supported"), ("count(subjects,two)", "opposed")]
        expected = readings + counts + readings + [("divided", "opposed")]
        self.assertEqual([row[:4] for row in session.samples],
                         [(("553",), (), claim, status) for claim, status in expected])
        self.assertFalse(session.stack)
