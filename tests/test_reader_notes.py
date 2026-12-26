"""Check the portable reading list embedded in the offline desk."""
import hashlib
import json
import os
import re
import unittest
from contextlib import redirect_stderr
from dataclasses import replace
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from casaubon import catalog, reader
from casaubon.registry import DOCS, ROOT
from tests.test_reader import snapshot


def keyboard_plans(guide):
    return [json.loads(block) for block in re.findall(
        r"```json\n(\{.*?\})\n```", guide, re.DOTALL)]


class DeskOutputTests(unittest.TestCase):
    def assert_cli_error(self, destination, message, *extra):
        errors = StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as caught:
            reader.main(["--output", str(destination), *extra])
        self.assertEqual(caught.exception.code, 2)
        diagnostic = errors.getvalue()
        self.assertIn("error: " + message, diagnostic)
        self.assertNotIn("Traceback", diagnostic)
        self.assertEqual(len(diagnostic.splitlines()), 2)
        return diagnostic

    def test_failed_write_leaves_name_free_for_retry(self):
        original_open = Path.open
        page = reader.render()
        for size in (1, 0):
            with self.subTest(size=size), TemporaryDirectory() as folder:
                destination = Path(folder) / "desk.html"
                prefixes = []

                def failing_open(path, mode="r", *args, **kwargs):
                    stream = original_open(path, mode, *args, **kwargs)
                    if mode == "x":
                        write = stream.write

                        def fail(text):
                            write(text[:size])
                            stream.flush()
                            prefixes.append(path.read_bytes())
                            raise OSError("disk full")

                        stream.write = fail
                    return stream

                with patch.object(Path, "open", failing_open):
                    diagnostic = self.assert_cli_error(destination, "disk full")
                self.assertEqual(prefixes, [b"<"[:size]])
                self.assertFalse(destination.exists())
                self.assertEqual(list(Path(folder).iterdir()), [])
                reader.main(["--output", str(destination)])
                self.assertEqual(destination.read_text(encoding="utf-8"), page)
                self.assertEqual(destination.read_bytes(), page.encode("utf-8"))
                self.assertIn(str(destination), diagnostic)

    def test_close_error_names_output_and_allows_retry(self):
        original_open = Path.open
        with TemporaryDirectory() as folder:
            destination = Path(folder) / "reading desk.html"

            def failing_open(path, mode="r", *args, **kwargs):
                stream = original_open(path, mode, *args, **kwargs)
                if mode == "x":
                    close = stream.close

                    def fail_close():
                        close()
                        raise OSError("disk full on close")

                    stream.close = fail_close
                return stream

            with patch.object(Path, "open", failing_open):
                diagnostic = self.assert_cli_error(destination, "disk full on close")
            self.assertFalse(destination.exists())
            self.assertEqual(list(Path(folder).iterdir()), [])
            reader.main(["--output", str(destination)])
            self.assertEqual(destination.read_bytes(), reader.render().encode("utf-8"))
            self.assertIn(str(destination), diagnostic)

    def test_existing_desk_and_argument_precedence(self):
        with TemporaryDirectory() as folder:
            destination = Path(folder) / "desk.html"
            destination.write_bytes(b"keep")
            self.assert_cli_error(destination, "unrecognized arguments: --bad", "--bad")
            self.assertEqual(destination.read_bytes(), b"keep")
            self.assert_cli_error(destination, "refusing to overwrite")
            self.assertEqual(destination.read_bytes(), b"keep")

    def test_another_writer_claims_name_before_publication(self):
        with TemporaryDirectory() as folder:
            destination = Path(folder) / "desk.html"
            link = os.link

            def publish_after_competitor(source, target):
                with destination.open("xb") as other:
                    other.write(b"keep")
                link(source, target)

            with patch.object(os, "link", publish_after_competitor):
                self.assert_cli_error(destination, "refusing to overwrite")
            self.assertEqual(destination.read_bytes(), b"keep")
            self.assertEqual(list(Path(folder).iterdir()), [destination])


class ReadingListTests(unittest.TestCase):
    def test_edit_note_centers_editor_after_textarea_focus(self):
        edit = re.search(r"function editNote\(id\) \{(.*?)\n\}", reader.render(), re.DOTALL)
        self.assertIsNotNone(edit, "missing note editor handler")
        self.assertRegex(edit[1], r'note\.focus\(\);\s*editor\.scrollIntoView\(\{block:"center"\}\);')

    def test_keyboard_routes_past_search_controls(self):
        # The filters precede both the card links and the note buttons.
        # Derive the distances from the rendered controls so a new checkbox
        # cannot silently invalidate the guide's keyboard instructions.
        page = reader.render()
        filters = page.split('<section aria-label="Find passages">', 1)[1].split("</section>", 1)[0]
        controls = re.findall(r'<(?:input|select|button)\b[^>]*\bid="([^"]+)"', filters)
        guide = (ROOT / "docs/reader/README.md").read_text(encoding="utf-8")
        narrow, wide = (plan["steps"] for plan in keyboard_plans(guide))

        def route(steps, start, target, tail, prefix=()):
            origin = controls.index(start) if start else -1
            distance = controls.index(target) - origin
            keys = ["Tab" if distance > 0 else "Shift+Tab"] * abs(distance)
            self.assertIn([*prefix, *keys, *tail], [step["keys"] for step in steps])

        route(narrow, "document", "plain", ["Enter"])
        route(narrow, "query", "matches", list("arius-b") + ["Tab", "Enter"])
        route(narrow, "query", "openA", ["Enter"], prefix=["Enter"])
        route(wide, None, "grant", list("pri"))
        route(wide, "matches", "query", list("zzz"))
        route(wide, "document", "matches", list("john-f"))

        # On the fresh desk the two card links and Back to search intervene.
        first = len(controls) + 4
        prose = " ".join(guide.split())
        self.assertIn(f"Press Tab {first} times for **Add or edit A**", prose)
        self.assertIn(f"with {first + 1} Tabs for **Add or edit B**", prose)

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
        plans = keyboard_plans(guide)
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
