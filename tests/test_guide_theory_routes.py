"""Follow the theory paper from the two passages to the limits of replacement."""
import json
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


class TheoryRoutes(unittest.TestCase):
    def test_opening_routes_from_cyril_and_gregory(self):
        paper = ROOT / "docs/research/theory.md"
        self.assertTrue(paper.is_file())
        text = paper.read_text(encoding="utf-8")
        sections = dict(headings(text))
        pooling = "which-distinctions-between-presentations-matter-under-which-operations"
        self.assertIn(pooling, sections)
        links = re.findall(r"\]\(([^)]+)\)", text[:sections[pooling]])
        for anchor in (
            pooling,
            "when-is-a-particular-comparison-safe",
            "what-if-the-inference-itself-is-in-dispute",
            "one-theorem-about-all-selections",
        ):
            with self.subTest(anchor=anchor):
                self.assertIn("#" + anchor, links)
                self.assertIn(anchor, sections)

        catalog = paper.parent / "../../sources/catalog.json"
        self.assertTrue(catalog.is_file())
        source = catalog.read_text(encoding="utf-8")
        lines = source.splitlines()
        passages = []
        for link in links:
            match = re.fullmatch(r"\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)", link)
            if match:
                start, end = map(int, match.groups())
                self.assertTrue(1 <= start <= end <= len(lines))
                passages.append("\n".join(lines[start - 1:end]))
        entries = {entry["id"]: entry for entry in json.loads(source)}
        for key in ("cyril-cross", "gregory-passion"):
            with self.subTest(passage=key):
                self.assertIn(key, entries)
                self.assertTrue(any(entries[key]["excerpt"] in p for p in passages), key)
