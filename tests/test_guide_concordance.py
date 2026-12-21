"""Follow the guide's Greek query from John into Gregory's text and apparatus."""
import re
import unittest

from casaubon import catalog, library, patristics
from casaubon.registry import ROOT


class ConcordanceGuideTests(unittest.TestCase):
    def test_john_and_gregory_reading_text_and_omission(self):
        guide = ROOT / "docs/concordance/README.md"
        self.assertTrue(guide.is_file())
        text = guide.read_text(encoding="utf-8")
        words = set(re.findall(r"catalog --word (\w+)", text))
        gospel = set(re.findall(r"casaubon\.library --edition wh --search (\w+)", text))
        orations = set(re.findall(r"casaubon\.patristics --concordance (\w+)", text))
        term = "εκπορευεται"
        self.assertIn(term, words & gospel & orations)

        row, = catalog.concordance(catalog.load(), term)
        hit, = row["occurrences"]
        self.assertEqual(hit["id"], "john-spirit-grc")
        verse, = library.lookup(edition="wh", search=term)
        self.assertEqual(verse["reference"], library.JOHN_REFS[hit["id"]])
        self.assertIn(term, verse["text"].split())
        self.assertNotEqual(hit["form"], term)
        self.assertEqual(catalog.fold(hit["form"]), term)

        result = patristics.concordance(term)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["edition"], h["reference"]) for h in result["hits"]],
                         [("oration-28", "28"), ("oration-31", "8"), ("oration-31", "8")])
        edition = patristics.editions()["oration-31"]["file"]
        link = re.search(r"\(\.\./\.\./sources/_texts/first1k/" + re.escape(edition)
                         + r"#L(\d+)-L(\d+)\)", text)
        self.assertIsNotNone(link)
        start, end = map(int, link.groups())
        lines = (patristics.ROOT / edition).read_text(encoding="utf-8").splitlines()
        passage = "\n".join(lines[start - 1:end])
        body, _, notes = passage.partition("<note")
        form = result["hits"][-1]["form"]
        self.assertEqual(body.count(form), 2)
        self.assertIn(f"om {form} f", notes)
