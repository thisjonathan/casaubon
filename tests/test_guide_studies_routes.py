"""Check the paths offered before the numbered inventory."""
import re
import unittest

from casaubon.registry import ROOT


def sections(text):
    # GitHub drops punctuation here but keeps spaces on both sides of ·.
    return {
        re.sub(r"[^\w -]", "", match[1].strip().lower()).replace(" ", "-"): match.start()
        for match in re.finditer(r"^#+[ \t]+(.+)$", text, re.M)
    }


class StudiesRoutesTests(unittest.TestCase):
    def test_from_genesis_to_first_cases_and_worked_proof(self):
        guide = ROOT / "docs/studies/README.md"
        text = guide.read_text(encoding="utf-8")
        headings = sections(text)
        self.assertIn("studies-by-question", headings)
        opening = text[:headings["studies-by-question"]]
        links = set(re.findall(r"\]\(([^)]+)\)", opening))
        for target in (
            "../history/README.md#why-would-one-maker-say-let-us",
            "../history/babel.md#which-verb-does-the-reader-choose",
            "01-nicaea.md#the-voice-in-the-anathema",
            "02-hypostasis.md#362--athanasius-and-the-alexandrian-synod",
            "#route-1-from-greek-to-a-certificate",
        ):
            with self.subTest(target=target):
                self.assertIn(target, links)
                relative, anchor = target.split("#")
                page = guide.parent / relative if relative else guide
                self.assertTrue(page.is_file(), page)
                self.assertIn(anchor, sections(page.read_text(encoding="utf-8")), page)
