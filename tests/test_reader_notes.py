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
    def test_edit_note_centers_editor_after_textarea_focus(self):
        edit = re.search(r"function editNote\(id\) \{(.*?)\n\}", reader.render(), re.DOTALL)
        self.assertIsNotNone(edit, "missing note editor handler")
        self.assertRegex(edit[1], r'note\.focus\(\);\s*editor\.scrollIntoView\(\{block:"center"\}\);')

    def latin_prefix_matches(self, steps, ids):
        # Earlier searches can also focus the results. Only follow Latin + Unlinked.
        filters = [i for i, step in enumerate(steps)
                   if step.get("focus") == "document" and step["keys"] == ["Tab", "l", "Tab", "u"]]
        self.assertEqual(len(filters), 1)
        result = steps[filters[0] + 1]
        self.assertEqual(result.get("focus"), "matches")
        keys = result["keys"]
        start = 0
        while start < len(keys) and keys[start] == "Tab":
            start += 1
        self.assertGreater(start, 0)
        typed = keys[start:]
        self.assertTrue(typed and all(len(k) == 1 and k.isprintable() for k in typed))
        prefix = "".join(typed)
        return [key for key in ids if key.startswith(prefix)]

    def test_keyboard_guide_matches_snapshot(self):
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        rows = snapshot(reader.render())
        latin = [r["passage"] for r in rows
                 if r["passage"]["language"] == "la" and r["mapping"] is None]
        plans = [json.loads(block) for block in re.findall(
            r"```json\n(\{.*?\})\n```", guide, re.DOTALL)]
        self.assertEqual([plan["width"] for plan in plans], [320, 1280])
        total = [f"{len(rows)} passages"]
        for plan in plans:
            steps = plan["steps"]
            with self.subTest(width=plan["width"]):
                self.assertEqual(steps[0].get("expect", {}).get("#count"), total)
                resets = [s for s in steps if s["keys"] == ["Tab"] * 3 + ["Enter"]
                          and s.get("focus") == "query"]
                self.assertEqual([s["expect"]["#count"] for s in resets], [total])

        examples = re.findall(r"`([a-z-]+)` \((John 1:[^)]+)\)", guide)
        self.assertEqual(examples, [(p["id"], p["locator"]) for p in latin])
        first, selected = latin
        ids = [p["id"] for p in latin]
        self.assertEqual(self.latin_prefix_matches(plans[1]["steps"], ids), [selected["id"]])
        desktop = {s.get("focus"): s["expect"] for s in plans[1]["steps"] if "expect" in s}
        self.assertEqual(desktop["document"]["#count"], [f"{len(latin)} passages"])
        for focus, passage in (("document", first), ("matches", selected)):
            self.assertEqual(desktop[focus]["#preview"],
                             [f"Latin · {passage['work']} · {passage['locator']}"])
        self.assertEqual(desktop["B"]["#B a"], ["#" + selected["id"]])
        self.assertEqual(desktop["B"]["#B aside div:nth-of-type(2)"], [selected["locator"]])
        self.assertEqual(desktop["listStatus"]["#entries b"], [selected["id"]])

    def test_latin_typeahead_after_another_search(self):
        ids = ["john-word-la", "john-flesh-la"]
        for tabs in (4, 5):
            for prefix, expected in (("john-f", [ids[1]]), ("v", []),
                                     ("john-", ids), ("john-w", [ids[0]])):
                with self.subTest(tabs=tabs, prefix=prefix):
                    steps = [
                        {"focus": "matches", "keys": ["Tab", "g"]},
                        {"focus": "document", "keys": ["Tab", "l", "Tab", "u"]},
                        {"focus": "matches", "keys": ["Tab"] * tabs + list(prefix)},
                    ]
                    self.assertEqual(self.latin_prefix_matches(steps, ids), expected)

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
