"""Trace John 15:26 from the bibliography to the two local reading texts."""
import json
import re
import unittest

from casaubon import bibliography, catalog, dialogue, library, registry


class BibliographyGuideTests(unittest.TestCase):
    def test_john_citations_and_local_verses(self):
        page = registry.ROOT / "docs/bibliography/README.md"
        self.assertTrue(page.is_file())
        guide = page.read_text(encoding="utf-8")
        passages = catalog.load()
        index = bibliography.build(registry.DOCS, passages)
        citations = {row["id"]: edition for edition in index["editions"]
                     for row in edition["excerpts"]}
        lines = (registry.ROOT / index["catalog"]).read_text(encoding="utf-8").splitlines()
        by_id = {p.id: p for p in passages}
        for key, book in (("john-spirit-grc", "wh"), ("john-spirit", "clementine")):
            with self.subTest(excerpt=key):
                passage = by_id[key]
                rows = [line for line in guide.splitlines() if f"`{key}`" in line
                        and line.startswith("|")]
                self.assertEqual(len(rows), 1, key)
                row = rows[0]
                link = re.search(r"\(\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)\)", row)
                self.assertIsNotNone(link)
                start, end = map(int, link.groups())
                record = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
                self.assertEqual(record["id"], key)
                self.assertIn(citations[key]["key"], row)
                self.assertIn(passage.edition, row)
                self.assertIn(f"]({passage.url})", row)

                ref = library.JOHN_REFS[key]
                path = library.ROOT / library.BOOKS[book][0]
                verse = library.read_book(book)[ref]
                records = path.read_text(encoding="utf-8").splitlines()
                number = records.index(f"{ref} {verse}") + 1
                self.assertIn(f"](../../{path.relative_to(registry.ROOT)}#L{number})", row)
                self.assertIn(catalog.fold(passage.excerpt), catalog.fold(verse))
                self.assertEqual(passage.excerpt in verse, book == "clementine")

        self.assertIsNone(by_id["john-spirit-grc"].document)
        latin = by_id["john-spirit"]
        self.assertEqual(latin.document, "John1526")
        self.assertEqual(latin.grants, ("proceeds(spirit,father)",))
        known = dialogue.close([latin.document])
        query = "soleorigin(spirit,father)"
        self.assertIn(f"source {latin.document} '{query}'", guide)
        self.assertEqual(dialogue.status(known, query), "open")
