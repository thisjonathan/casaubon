"""One document, both signs, and only the excerpts used by the selected proof."""
from dataclasses import replace
from hashlib import sha256
from html import escape
from importlib.util import find_spec
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import catalog
from casaubon.commands import command_inventory
from casaubon.registry import ROOT


class CitationExportTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.citation_export"))
        from casaubon import citation_export
        self.assertTrue(callable(getattr(citation_export, "render", None)))
        self.render = citation_export.render

    def test_reviewed_cli_bytes_and_guide(self):
        name = "casaubon.citation_export"
        rows = {r["name"]: r for r in command_inventory()}
        self.assertIn(name, rows)
        self.assertEqual(rows[name]["formats"], ("text", "html"))
        path = ROOT / rows[name]["guide"]
        self.assertTrue(path.is_file())
        guide = path.read_text("utf-8")
        self.assertIn("citation-export/README.md", (ROOT / "docs/README.md").read_text("utf-8"))
        output = subprocess.check_output(
            [sys.executable, "-B", "-m", name, "325", "created(word)", "--html"], cwd=ROOT)
        digest = "268400e82b60e2c9afdf3e27858bd33c368c8a515117ea0b6f77df61a3011eee"
        self.assertEqual(sha256(output).hexdigest(), digest)
        self.assertIn(digest, guide)
        self.assertIn("159.0.8154.108", guide)
        self.assertIn("325 'created(word)' --html", guide)

    def test_two_editions_one_signed_step(self):
        text = self.render("325", "!created(word)")
        self.assertIn("SUPPORTED · !created(word)", text)
        self.assertIn("Catalog · nicaea-son, nicaea-latin", text)
        self.assertEqual(text.count("Direct grant · Step 1 · !created(word)"), 2)
        self.assertNotIn("Step 2", text)
        self.assertNotIn("nicaea-before", text)
        for p in catalog.load():
            if p.id in ("nicaea-son", "nicaea-latin"):
                for value in (p.language, p.work, p.locator, p.excerpt, p.gloss,
                              p.reading, p.edition, p.url):
                    self.assertIn(value, text)

    def test_inference_and_uncovered_leaves(self):
        text = self.render("Leo28", "suffered(word,human)")
        self.assertIn("Step 2 · Inference · suffered(word,human)", text)
        self.assertIn("Rule · cross ·", text)
        self.assertIn("Premises · Step 1 · crucified(word,human)", text)
        self.assertIn("leo-cross", text)
        self.assertNotIn("cyril-cross", text)
        text = self.render("431", "theotokos(mary)")
        self.assertIn("Question · theotokos(mary) — Step 5", text)
        self.assertIn("Premises · Step 3 · born(word,mary,human), Step 4 · god(word)", text)
        self.assertEqual(text.count("UNCOVERED"), 3)
        self.assertNotIn("cyril-birth", text)

    def test_open_and_invalid_inputs(self):
        for html in (False, True):
            result = self.render("Nestorius", "theotokos(mary)", html=html)
            self.assertIn("OPEN · theotokos(mary)", result)
            self.assertEqual(result.count("absent in this fragment"), 2)
            for token in ("UNCOVERED", "Step 1", "<article>"):
                self.assertNotIn(token, result)
        with self.assertRaises(ValueError):
            self.render("325 Arius", "created(word)")
        with self.assertRaises(ValueError):
            self.render("325", "created(human)")

    def test_html_treats_metadata_as_text(self):
        p = next(p for p in catalog.load() if p.id == "leo-cross")
        data = '</span><img src="x">&'
        with patch.object(catalog, "load", return_value=[replace(
                p, language=data, excerpt=data, edition=data, reading=data)]):
            page = self.render("Leo28", "suffered(word,human)", html=True)
            self.assertIn(f'<span lang="{escape(data)}">{escape(data)}</span>', page)
            self.assertNotIn("<img", page)
            self.assertNotIn("<script", page)
            self.assertIn("break-before: page", page)
            self.assertIn(data, self.render("Leo28", "suffered(word,human)"))
