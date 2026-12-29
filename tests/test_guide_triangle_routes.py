"""Follow the short route from Cyril's two clauses to the replacement loop."""
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


class TriangleRoutes(unittest.TestCase):
    def test_opening_reaches_witnesses_edits_and_replacement(self):
        paper = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(paper.is_file())
        text = paper.read_text(encoding="utf-8")
        starts = dict(headings(text))
        first = "three-witnesses-three-grounds"
        self.assertIn(first, starts)
        opening = re.findall(r"\]\(([^)]+)\)", text[:starts[first]])
        for anchor, evidence in (
            (first, ("../../sources/catalog.json", "../studies/12-gregory.md")),
            ("what-the-editor-can-change", ("../../sources/04-ephesus/README.md#god-suffered",)),
            ("what-did-the-council-itself-say", ("../../sources/06-one-nature/case.json",)),
            ("when-one-triangle-replaces-another", (
                "../../sources/04-ephesus/case.json",
                "../../sources/05-chalcedon/case.json",
                "../../sources/06-one-nature/case.json",
            )),
        ):
            with self.subTest(anchor=anchor):
                self.assertIn("#" + anchor, opening)
                self.assertIn(anchor, starts)
                start = starts[anchor]
                end = next((i for i in starts.values() if i > start), len(text))
                links = re.findall(r"\]\(([^)]+)\)", text[start:end])
                for target in evidence:
                    self.assertIn(target, links)
                    name, _, fragment = target.partition("#")
                    path = paper.parent / name
                    self.assertTrue(path.is_file(), target)
                    if fragment:
                        self.assertIn(fragment, dict(headings(path.read_text(encoding="utf-8"))))
