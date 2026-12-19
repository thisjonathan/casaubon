"""Check the portable reading list embedded in the offline desk."""
import hashlib
import json
import re
import unittest
from dataclasses import replace
from unittest.mock import patch

from casaubon import catalog, reader
from casaubon.registry import DOCS, ROOT
from tests.test_reader import snapshot


class ReadingListTests(unittest.TestCase):
    def references(self, page):
        marker = '<script type="application/json" id="references">'
        self.assertIn(marker, page)
        return json.loads(page.split(marker)[1].split("</script>")[0])

    def test_version_token_before_numeric_rounding(self):
        # Exercise the emitted guard using the common subset of JS and Python regex.
        page = reader.render()
        guard = re.search(r'!(/[^/\n]+/)\.test\(source\)', page)
        self.assertIsNotNone(guard, "missing raw version check")
        pattern = re.compile(guard[1][1:-1], re.ASCII)
        for token in ("1", " \n1\t", "1.0000000000000001", "0.99999999999999999",
                      "1e0", "1.0", '"1"', "2", "true"):
            with self.subTest(token=token):
                source = f'["casaubon-reading-list",{token},[["x,1,","y","z"]]]'
                self.assertEqual(bool(pattern.search(source)), token.strip() == "1")
        self.assertIsNone(pattern.search('["casaubon-reading-list",1.0000000000000001,[]]'))

    def test_exact_references_and_offline_controls(self):
        page = reader.render()
        refs = self.references(page)
        rows = snapshot(page)
        self.assertEqual(list(refs), [row["passage"]["id"] for row in rows])
        for row in rows:
            data = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            self.assertEqual(refs[row["passage"]["id"]], hashlib.sha256(data.encode()).hexdigest())
        self.assertNotEqual(refs["nicaea-son"], refs["nicaea-latin"])
        for control in ("note", "saveNote", "exportList", "listFile", "importList"):
            self.assertIn(f'id="{control}"', page)
        self.assertNotIn("innerHTML", page)

    def test_same_id_changed_source_or_grant_locator_invalidates_reference(self):
        passage = catalog.load()[0]
        doc = DOCS[passage.document]
        original = self.references(reader.render())[passage.id]
        with patch.object(catalog, "load", return_value=[passage]):
            self.assertEqual(self.references(reader.render()), {passage.id: original})
        with patch.object(catalog, "load", return_value=[replace(passage, excerpt="…")]):
            self.assertNotEqual(self.references(reader.render())[passage.id], original)
        changed = dict(doc.claims)
        changed[passage.grants[0]] += " (changed)"
        with patch.dict(DOCS, {passage.document: replace(doc, claims=changed)}):
            self.assertNotEqual(self.references(reader.render())[passage.id], original)

    def test_portable_example_matches_desk(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        marker = '```json\n["casaubon-reading-list"'
        self.assertIn(marker, guide)
        example = guide[guide.index(marker):].split("```json\n")[1].split("```")[0]
        refs = self.references(reader.render())
        self.assertEqual(json.loads(example), [
            "casaubon-reading-list", 1,
            [["nicaea-son", refs["nicaea-son"], "Compare ὁμοούσιον with the Latin."]],
        ])
