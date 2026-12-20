"""Check transcription spacing in the generated reading desk."""
import json
import unittest
from dataclasses import asdict
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from casaubon import catalog, reader
from tests.test_reader import snapshot


class ReaderTranscriptionTests(unittest.TestCase):
    def test_transcription_preserves_consecutive_spaces_and_wraps(self):
        self.assertTrue(callable(getattr(reader, "render", None)))
        passage = next(p for p in catalog.load() if p.id == "nicaea-son")
        with TemporaryDirectory() as folder:
            path = Path(folder) / "catalog.json"
            path.write_text(json.dumps([{**asdict(passage), "excerpt": "x  y"}]), encoding="utf-8")
            with patch.object(catalog, "load", return_value=catalog.load(path)):
                page = reader.render()

        row, = snapshot(page)
        self.assertEqual(row["passage"]["excerpt"], "x  y")
        self.assertIn('add(card, "blockquote", p.excerpt)', page)
        style = page.partition("<style>")[2].partition("</style>")[0]
        self.assertRegex(style, r"(?m)^blockquote\s*\{[^}]*\bwhite-space:\s*pre-wrap\s*[;}]")
