"""Exercise the standalone reader and its offline snapshot."""
import json
import subprocess
import sys
import unittest
from dataclasses import asdict, replace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from casaubon import catalog
from casaubon.registry import DOCS, ROOT


def snapshot(html):
    return json.loads(html.split('<script type="application/json" id="catalog">')[1]
                     .split("</script>")[0])


class ReaderTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon" / "reader.py").is_file(), "missing reader")

    def test_catalog_and_direct_links(self):
        from casaubon import reader

        rows = snapshot(reader.render())
        self.assertEqual([r["passage"] for r in rows],
                         json.loads(json.dumps([asdict(p) for p in catalog.load()])))
        for row in rows:
            passage = row["passage"]
            if passage["document"] is None:
                self.assertIsNone(row["mapping"])
                continue
            doc = DOCS[passage["document"]]
            self.assertEqual(row["mapping"], {
                "path": f"sources/{doc.case}/case.json",
                "title": doc.title,
                "locators": {g: doc.claims[g] for g in passage["grants"]},
            })

    def test_markup_in_catalog_and_registry_is_data(self):
        from casaubon import reader

        attack = '</ScRiPt><img src="https://invalid/" onerror="alert(1)">'
        passage = replace(catalog.load()[0], gloss=attack)
        doc = replace(DOCS[passage.document], title=attack,
                      claims={passage.grants[0]: attack})
        with patch.object(catalog, "load", return_value=[passage]), \
                patch.dict(DOCS, {passage.document: doc}):
            page = reader.render()
        self.assertNotIn(attack, page)
        self.assertNotIn("innerHTML", page)
        row, = snapshot(page)
        self.assertEqual(row["passage"]["gloss"], attack)
        self.assertEqual(row["mapping"]["locators"][passage.grants[0]], attack)

    def test_cli_creates_once(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "ἀρχή desk.html"
            command = [sys.executable, "-B", "-m", "casaubon.reader", "--output", str(path)]
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(snapshot(path.read_text(encoding="utf-8"))), len(catalog.load()))
            path.write_bytes(b"keep")
            result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            self.assertEqual(path.read_bytes(), b"keep")
