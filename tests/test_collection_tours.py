"""Check the reading paths against the catalog and single-document answers."""
from dataclasses import replace
from html import escape
import re
import unittest
from unittest.mock import patch

from casaubon import catalog, collection
from casaubon.registry import ROOT


class TourTests(unittest.TestCase):
    def outline(self):
        page = collection.render()
        self.assertIn('href="#tours"', page[:page.index("<main>")])
        return page.split('<aside id="tours"', 1)[1].split("</aside>", 1)[0]

    def test_ordered_originals_and_answers(self):
        outline = self.outline()
        passages = {p.id: p for p in catalog.load()}
        paths = {
            "person": ("suffered(word,human)", [
                ("nestorius-passion", "OPEN"), ("cyril-cross", "SUPPORTED · direct"),
                ("leo-cross", "SUPPORTED · inferred by cross")]),
            "nature": ("count(natures,two)", [
                ("vincent-union", "OPEN"), ("chalcedon-natures", "SUPPORTED · direct")]),
            "procession": ("proceeds(spirit,word)", [
                ("john-spirit", "OPEN"), ("quicumque-spirit", "SUPPORTED · direct"),
                ("augustine-principle", "SUPPORTED · inferred by jointson")]),
        }
        for topic, (claim, expected) in paths.items():
            path = outline.split(f'id="tour-{topic}"')[1].split("</ol>")[0]
            stops = re.findall(r'<li id="stop-([^"]+)" tabindex="-1">(.*?)</li>', path, re.S)
            self.assertEqual([key for key, _ in stops], [key for key, _ in expected])
            for (key, body), (_, answer) in zip(stops, expected, strict=True):
                p = passages[key]
                for value in (escape(p.excerpt), escape(p.locator), answer,
                              f'href="#transcription-{key}"', f'href="#document-{p.document}"',
                              f'href="#claim-{claim}"', f'href="#stop-{key}"'):
                    self.assertIn(value, body)
        self.assertIn("@media print", collection.render())
        guide = (ROOT / "docs/collection/README.md").read_text(encoding="utf-8")
        self.assertIn("collection.html#stop-augustine-principle", guide)

    def test_unmapped_original_cannot_borrow_a_document_answer(self):
        p = next(p for p in catalog.load() if p.id == "leo-cross")
        with patch.object(catalog, "load", return_value=[replace(p, document=None, grants=())]):
            outline = self.outline()
        self.assertIn('id="stop-leo-cross"', outline)
        self.assertIn("Unavailable", outline)
        self.assertNotIn("SUPPORTED", outline)
        self.assertNotIn('href="#document-Leo28"', outline)
        self.assertNotIn('href="#transcription-john-spirit"', outline)
