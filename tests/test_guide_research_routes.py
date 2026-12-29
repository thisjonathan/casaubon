"""Follow the research guide from GitHub to the three worked results."""
import re
import unittest

from casaubon.registry import ROOT


def headings(text):
    # The target headings use plain words and punctuation.
    for match in re.finditer(r"^#{1,6} +(.+)$", text, re.MULTILINE):
        yield re.sub(r"[^\w -]", "", match[1].lower()).replace(" ", "-"), match.start()


class ResearchRoutes(unittest.TestCase):
    def test_opening_links_to_worked_results(self):
        guide = ROOT / "docs/research/README.md"
        self.assertTrue(guide.is_file())
        root = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("](docs/research/README.md)", root)
        text = guide.read_text(encoding="utf-8")
        sections = dict(headings(text))
        argument = "what-does-agreement-on-a-doctrine-tell-us-about-its-grounds"
        self.assertIn(argument, sections)
        links = re.findall(r"\]\(([^)]+)\)", text[:sections[argument]])
        for page, anchor in (
            ("agreement-topology.md", "when-one-triangle-replaces-another"),
            ("witnesses.md", "why-two-become-five"),
            ("hidden-bridges.md", "what-the-singletons-establish"),
        ):
            with self.subTest(page=page):
                self.assertIn(f"{page}#{anchor}", links)
                destination = guide.parent / page
                self.assertTrue(destination.is_file())
                self.assertIn(anchor, dict(headings(destination.read_text(encoding="utf-8"))))
