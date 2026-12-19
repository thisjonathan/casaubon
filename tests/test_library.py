"""Offline integrity, citation and navigation checks for the two witnesses of John."""

import json
from hashlib import sha256
from unittest import TestCase

from casaubon import library
from casaubon.catalog import fold, load
from tests.test_sources import invoke


class Library(TestCase):
    def test_complete_witnesses(self):
        for key, digest in (
            ("wh", "d9fc63faef60148b8f6dd734263a3a45194f978f72db445ae642e51e026323c3"),
            ("clementine", "6632021cd5ac6acff526d8f5a439183fe1c229462cd82813866bb398e1174993"),
        ):
            data = (library.ROOT / library.BOOKS[key][0]).read_bytes()
            self.assertEqual(sha256(data).hexdigest(), digest)
            book = library.read_book(key)
            self.assertEqual(len(book), 879)
            self.assertEqual({int(ref.split(":")[0]) for ref in book}, set(range(1, 22)))
            self.assertTrue(book["1:1"] and book["21:25"])

    def test_edition_boundaries(self):
        self.assertEqual(library.lookup("5:4", edition="wh")[0]["text"], "")
        self.assertTrue(library.lookup("5:4", edition="clementine")[0]["text"])
        self.assertEqual([r["edition"] for r in library.lookup("6:72")], ["clementine"])
        self.assertEqual([r["edition"] for r in library.lookup("11:57")], ["wh"])
        for bad in ("1:", "1:01", "22:1", "../", "01", "1:0", "1:2:3"):
            with self.assertRaises(ValueError):
                library.lookup(bad)

    def test_local_parallel_wording(self):
        refs = {"word": "1:1", "flesh": "1:14", "spirit": "15:26"}
        excerpts = {p.id: p for p in load()}
        for noun, ref in refs.items():
            for lang, ed in (("grc", "wh"), ("la", "clementine")):
                key = f"john-{noun}-{lang}"
                if key == "john-spirit-la":
                    key = "john-spirit"
                (row,) = library.lookup(ref, edition=ed)
                self.assertIn(fold(excerpts[key].excerpt), fold(row["text"]))

    def test_search(self):
        results = json.loads(invoke("-m", "casaubon.library", "1", "--search", "ΛΌΓΟΣ", "--json"))
        self.assertIn("1:14", {r["reference"] for r in results})
        self.assertEqual({r["edition"] for r in results}, {"wh"})
        self.assertIn("15:26", invoke("-m", "casaubon.library", "--search", "a Patre procedit"))
        self.assertNotIn("Traceback", invoke("-m", "casaubon.library", "20:99", ok=False))
