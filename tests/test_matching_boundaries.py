"""Comparison keys and original spellings at the catalog boundary."""

import json
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from casaubon import catalog
from casaubon.registry import SOURCES


class MatchingBoundaryTests(unittest.TestCase):
    def test_edition_url_validation_and_spelling(self):
        rows = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))
        self.assertEqual([(p.id, p.url) for p in catalog.load()],
                         [(row["id"], row["url"]) for row in rows])
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.json"
            for url in ("https://a..example/x", "https://example.org:/x",
                        "https://127.1/x", r"https://example.org/x\y"):
                with self.subTest(url=url):
                    path.write_text(json.dumps([rows[0], {**rows[1], "url": url}]),
                                    encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, r"trial\.json.*entry 2\b.*HTTPS edition URL"):
                        catalog.load(path)

            url = "HTTPS://ExAmPle.org:443/θέλημα?q=%2f#Part"
            path.write_text(json.dumps([{**rows[0], "url": url}]), encoding="utf-8")
            self.assertEqual(catalog.load(path)[0].url, url)

    def test_shared_lookup_key(self):
        self.assertTrue(Path(catalog.__file__).with_name("matching.py").is_file())
        from casaubon import matching

        self.assertTrue(hasattr(matching, "fold"))
        self.assertIs(catalog.fold, matching.fold)
        for form, key in (
            ("φύσις", "φυσισ"), ("ΦΥΣΙΣ", "φυσισ"),
            ("τῷ", "τω"), ("ΤΩΙ", "τωι"),
            ("DÉUS", "deus"), ("De\u0301us", "deus"),
        ):
            with self.subTest(form=form):
                self.assertEqual(matching.fold(form), key)

    def test_original_spans_after_folding(self):
        passage = replace(catalog.load()[0], excerpt="De\u0301us, τῷ τωι")
        (hit,) = catalog.phrase_windows([passage], "DEUS ΤΩΙ", caseless=True)["hits"]
        self.assertEqual(hit["tokens"], [
            {"start": 0, "end": 5, "form": "De\u0301us"},
            {"start": 7, "end": 9, "form": "τῷ"},
        ])
        self.assertEqual(hit["context"], passage.excerpt)
        rows = catalog.concordance([passage], "τω", caseless=True)
        self.assertEqual(rows, [{"word": "τω", "count": 1, "occurrences": [
            {"id": passage.id, "start": 7, "end": 9, "form": "τῷ"},
        ]}])
