"""Follow the opening of the Genesis essay to the arguments it compares."""
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


class GenesisRoutes(unittest.TestCase):
    def test_opening_links_to_readings_and_babel(self):
        essay = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(essay.is_file())
        text = essay.read_text(encoding="utf-8")
        sections = dict(headings(text))
        sculptor = "the-sculptors-self-address"
        self.assertIn(sculptor, sections)
        opening = text[:sections[sculptor]]
        links = set(re.findall(r"\]\(([^)]+)\)", opening))
        for target in (
            f"#{sculptor}",
            "#why-would-a-creator-employ-help",
            "#what-does-consultation-settle",
            "#what-did-the-visitors-hear",
            "babel.md#which-verb-does-the-reader-choose",
        ):
            with self.subTest(target=target):
                self.assertIn(target, links)
                page, anchor = target.split("#")
                destination = essay.parent / page if page else essay
                self.assertTrue(destination.is_file())
                self.assertIn(anchor, dict(headings(destination.read_text(encoding="utf-8"))))
