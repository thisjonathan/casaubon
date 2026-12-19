import json
import unittest
from dataclasses import asdict, replace
from unittest.mock import patch

from casaubon import atlas, catalog
from tests.test_atlas import snapshot


class AtlasPassagesTests(unittest.TestCase):
    def test_exact_document_and_signed_grant(self):
        page = atlas.render()
        docs = snapshot(page)["documents"]
        rows = catalog.load()
        for key, doc in docs.items():
            with self.subTest(document=key):
                self.assertIn("passages", doc)
                expected = {}
                for grant in doc["grants"]:
                    matches = list(catalog.search(rows, document=key, grant=grant))
                    if matches:
                        expected[grant] = [asdict(p) for p in matches]
                self.assertEqual(doc["passages"], json.loads(json.dumps(expected)))
        for row in rows:
            if row.document is None:
                self.assertNotIn(row.id, page)

    def test_direct_and_derived_routes(self):
        docs = snapshot(atlas.render())["documents"]
        self.assertIn("passages", docs["325"])
        for grant in ("!created(word)", "sameessence(word,father)"):
            self.assertEqual([p["language"] for p in docs["325"]["passages"][grant]],
                             ["grc", "la"])
        self.assertEqual(docs["362"]["passages"], {})
        suffering = "suffered(word,human)"
        cross = "crucified(word,human)"
        leo, cyril = docs["Leo28"], docs["Cyril12"]
        self.assertEqual(leo["proofs"][suffering]["premises"], [cross])
        self.assertNotIn(suffering, leo["passages"])
        self.assertEqual(leo["passages"][cross][0]["id"], "leo-cross")
        self.assertEqual(cyril["proofs"][suffering]["kind"], "Direct grant")
        self.assertEqual(cyril["passages"][suffering][0]["id"], "cyril-cross")

    def test_hostile_transcription_is_text(self):
        hostile = '</ScRiPt><img src=x onerror="alert(1)"> & Ω'
        row = replace(catalog.load()[0], excerpt=hostile, reading=hostile)
        with patch.object(catalog, "load", return_value=(row,)):
            page = atlas.render()
        self.assertNotIn(hostile, page)
        self.assertNotIn("innerHTML", page)
        doc = snapshot(page)["documents"][row.document]
        self.assertIn("passages", doc)
        passage = doc["passages"][row.grants[0]][0]
        self.assertEqual(passage["excerpt"], hostile)
        self.assertEqual(passage["reading"], hostile)
