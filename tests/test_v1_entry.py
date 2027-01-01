"""Follow the reading route and the comparisons beside the reference studies."""
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


def links(text):
    return set(re.findall(r"\]\(([^)]+)\)", text))


class EntryRoutes(unittest.TestCase):
    def test_openings_reach_both_guides(self):
        for directory, prefix in ((ROOT, "docs/"), (ROOT / "docs", "")):
            page = directory / "README.md"
            opening = page.read_text(encoding="utf-8").partition("\n## ")[0]
            for essay in ("first-reading", "what-survives"):
                with self.subTest(page=page, essay=essay):
                    target = f"{prefix}research/{essay}.md"
                    self.assertIn(target, links(opening))
                    self.assertTrue((directory / target).is_file())

    def test_reference_examples_link_to_their_edition_comparisons(self):
        front = (ROOT / "README.md").read_text(encoding="utf-8")
        paragraphs = [links(p) for p in front.split("\n\n")]
        paper = "docs/research/editorial-invariance.md"
        anchors = dict(headings((ROOT / paper).read_text(encoding="utf-8")))
        for study, anchor in (
            ("research/agreement-topology.md", "two-ways-to-lose-the-same-agreement"),
            ("research/witnesses.md", "why-the-price-of-losing-a-witness-rises"),
            ("history/gregory-and-vincent.md", "what-can-a-pool-still-reveal"),
        ):
            with self.subTest(study=study):
                self.assertIn(anchor, anchors)
                pair = {"docs/" + study, paper + "#" + anchor}
                self.assertTrue(any(pair <= block for block in paragraphs), pair)
