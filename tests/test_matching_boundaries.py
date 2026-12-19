"""Comparison keys and original spellings at the catalog boundary."""

import unittest
from dataclasses import replace
from pathlib import Path

from casaubon import catalog


class MatchingBoundaryTests(unittest.TestCase):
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
