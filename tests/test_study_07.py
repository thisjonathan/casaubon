"""Check the historical references and replay the printed wills exercise."""
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/07-wills.md"


class WillsStudyTests(unittest.TestCase):
    def test_dialogue_phrase_citation(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        link = re.search(
            r"\[dialogue phrases\]\((\.\./\.\./casaubon/dialogue\.py)#L(\d+)-L(\d+)\)",
            GUIDE.read_text(encoding="utf-8"),
        )
        self.assertIsNotNone(link, "Missing dialogue phrase citation")
        target = GUIDE.parent / link[1]
        self.assertTrue(target.is_file(), target)
        lines = target.read_text(encoding="utf-8").splitlines()
        start, end = int(link[2]), int(link[3])
        self.assertTrue(1 <= start <= end <= len(lines), link[0])
        cited = [line.strip() for line in lines[start - 1:end]]
        for entry in (
            '"will": {',
            '"natural": "count(naturalwills,{n})",',
            '"personal": "count(personalwills,{n})",',
            '"one will": ("will", "one"),',
            '"two wills": ("will", "two"),',
        ):
            self.assertIn(entry, cited, link[0])

    def test_chalcedon_comparison(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        study = GUIDE.with_name("05-chalcedon.md")
        self.assertIn(study.name, re.findall(r"\]\(([^)]+)\)", GUIDE.read_text(encoding="utf-8")))
        self.assertTrue(study.is_file(), study)
        passage = next(p for p in catalog.load() if p.id == "chalcedon-natures")
        self.assertIn(passage.excerpt, study.read_text(encoding="utf-8"))

        excerpt = dialogue.close(local=dict.fromkeys(passage.grants, passage.id))
        wider = dialogue.close((passage.document,))
        self.assertEqual(dialogue.status(excerpt, "count(subjects,one)"), "open")
        self.assertEqual(dialogue.status(wider, "count(subjects,one)"), "supported")
        for reading in (excerpt, wider):
            self.assertEqual(dialogue.status(reading, "count(natures,two)"), "supported")
            self.assertEqual(dialogue.status(reading, "count(naturalwills,two)"), "open")
            self.assertEqual(dialogue.status(reading, "count(personalwills,one)"), "open")

    def test_evidence_and_comparison(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        passages = catalog.load()
        self.assertFalse(any(p.document in ("681", "2014") for p in passages))
        greek = next(p for p in passages if p.id == "chalcedon-natures")
        for detail in (greek.id, greek.document, greek.locator, greek.excerpt,
                       greek.gloss, greek.url, "§8, p. 5", "07-wills/README.md"):
            self.assertIn(detail, guide)
        for key in ("681", "2014"):
            self.assertIn(DOCS[key].url, guide)
            for locator in set(DOCS[key].claims.values()):
                self.assertIn(locator, guide)
        chalcedon = dialogue.close(("451",))
        self.assertEqual(dialogue.status(chalcedon, "count(natures,two)"), "supported")
        self.assertEqual(dialogue.status(chalcedon, "count(naturalwills,two)"), "open")
        common = dialogue.close(("681",)).keys() & dialogue.close(("2014",)).keys()
        self.assertIn("count(naturalwills,two)", common)
        self.assertNotIn("count(personalwills,one)", common)

    def test_printed_dialogue(self):
        self.assertTrue(GUIDE.is_file(), GUIDE)
        guide = GUIDE.read_text(encoding="utf-8")
        blocks = re.findall(r"^```text\n(.*?)^```$", guide, re.MULTILINE | re.DOTALL)
        self.assertEqual(len(blocks), 1)
        lines = [line for line in blocks[0].splitlines() if line.strip()]
        original = ROOT / "sources/07-wills/dialogue.txt"
        source = original.read_text(encoding="utf-8").splitlines()
        moves = [line.partition("#")[0].strip() for line in lines]
        kept = (2, 3, 4, 5, 10, 11, 13, 14, 15, 16, 17)
        self.assertEqual(moves[:11], [source[i - 1] for i in kept])
        self.assertEqual(moves[11:], [
            "A ? count(personalwills,one)", "B ? two wills", "use none",
            "B ? one will", "B ? two wills", "B ? count(naturalwills,two)",
            "B ? count(naturalwills,one)",
        ])
        session = dialogue.Session()
        for number, line in enumerate(lines, start=1):
            reply = session.turn(line)
            if " ? " in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip(), line)
            if number == 2:
                self.assertTrue(reply[0].startswith("AMBIGUOUS"))
                self.assertEqual(session.samples, [])

        council, both, cairo = ("681",), ("681", "2014"), ("2014",)
        personal = "count(personalwills,one)"
        natural = "count(naturalwills,two)"
        self.assertEqual([row[:4] for row in session.samples], [
            (council, (), "count(naturalwills,one)", "opposed"),
            (council, (), personal, "open"),
            (both, (), personal, "supported"),
            (both, (), natural, "supported"),
            (both, (), personal, "supported"),
            (both, (), natural, "supported"),
            (council, (), personal, "open"),
            (both, (), "count(personalwills,two)", "opposed"),
            (cairo, (), personal, "supported"),
            (cairo, (), "count(personalwills,two)", "opposed"),
            (cairo, (), natural, "supported"),
            (cairo, (), "count(naturalwills,one)", "opposed"),
        ])
