"""Check the offline map data, keyboard bindings and export recovery."""
from contextlib import redirect_stderr
from errno import EIO, ENOSPC
from io import StringIO
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import pattern_atlas


class ExportTests(unittest.TestCase):
    def assert_rejected(self, path):
        errors = StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as stopped:
            pattern_atlas.main(["--output", str(path)])
        self.assertEqual(stopped.exception.code, 2)
        self.assertIn(str(path), errors.getvalue())
        self.assertNotIn("Traceback", errors.getvalue())
        return errors.getvalue()

    def test_retry_after_partial_write(self):
        expected = pattern_atlas.render().encode("utf-8")
        original_open = Path.open

        def faulty_open(path, *args, **kwargs):
            stream = original_open(path, *args, **kwargs)
            if not stream.writable():
                return stream
            write, close = stream.write, stream.close

            def write_prefix(page):
                count = write(page[:128])
                stream.flush()
                self.assertEqual(path.read_bytes(), page[:128].encode("utf-8"))
                self.assertFalse(target.exists())
                if fault == "write failure":
                    raise OSError(ENOSPC, fault)
                # A buffered stream can report success until close.
                return count if fault == "short write" else len(page)

            def fail_close():
                close()
                raise OSError(ENOSPC, fault)

            stream.write = write_prefix
            if fault == "close failure":
                stream.close = fail_close
            return stream

        for fault in ("write failure", "short write", "close failure"):
            with self.subTest(fault=fault), TemporaryDirectory() as folder:
                target = Path(folder) / "Δ atlas.html"
                with patch.object(Path, "open", faulty_open):
                    self.assertIn(fault, self.assert_rejected(target))
                self.assertEqual(list(target.parent.iterdir()), [])
                pattern_atlas.main(["--output", str(target)])
                self.assertEqual(target.read_bytes(), expected)
                self.assert_rejected(target)
                self.assertEqual(target.read_bytes(), expected)

    def test_replacement_at_failed_write_cleanup(self):
        original_open, unlink = Path.open, os.unlink

        def faulty_open(path, *args, **kwargs):
            stream = original_open(path, *args, **kwargs)
            write = stream.write

            def fail(page):
                write(page[:128])
                stream.flush()
                raise OSError(ENOSPC, "write failure")

            stream.write = fail
            return stream

        def replace_before_unlink(path, *args, **kwargs):
            # Interleave the other writer at the last possible moment.
            if not target.exists():
                target.touch(exist_ok=False)
            replacement.replace(target)
            if cleanup_fails:
                raise OSError(EIO, "cleanup failure")
            unlink(path, *args, **kwargs)

        for cleanup_fails in (False, True):
            with self.subTest(cleanup_fails=cleanup_fails), TemporaryDirectory() as folder:
                target = Path(folder) / "patterns.html"
                replacement = Path(folder) / "other.html"
                replacement.write_bytes(b"sentinel")
                with patch.object(Path, "open", faulty_open), patch.object(
                        os, "unlink", replace_before_unlink):
                    message = self.assert_rejected(target)
                self.assertTrue(target.is_file())
                self.assertEqual(target.read_bytes(), b"sentinel")
                self.assertIn("write failure", message)
                if cleanup_fails:
                    self.assertIn("cleanup failure", message)
                else:
                    self.assertEqual(list(target.parent.iterdir()), [target])

    def test_cleanup_error_identifies_completed_export(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "patterns.html"
            with patch.object(os, "unlink", side_effect=OSError(EIO, "cleanup failure")):
                message = self.assert_rejected(target)
            self.assertEqual(target.read_bytes(), pattern_atlas.render().encode("utf-8"))
            self.assertIn("published", message)
            self.assertIn("cleanup failure", message)

    def test_another_writer_can_claim_the_destination(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "patterns.html"
            original_open = Path.open

            def competing_open(path, mode="r", *args, **kwargs):
                stream = original_open(path, mode, *args, **kwargs)
                if mode == "x":
                    with original_open(target, "xb") as other:
                        other.write(b"another export")
                return stream

            with patch.object(Path, "open", competing_open):
                self.assert_rejected(target)
            self.assertEqual(target.read_bytes(), b"another export")
            self.assertEqual(list(target.parent.iterdir()), [target])


def missing(trial, changes):
    images = [changes.get(i, slot["image"]) for i, slot in enumerate(trial["slots"])]
    failures = []
    for key, row in trial["facts"]:
        mapped = [images[i] for i in row]
        if [key, mapped] not in trial["allowed"]:
            failures.append((key, row, mapped))
    return failures


class MapTests(unittest.TestCase):
    def setUp(self):
        self.page = pattern_atlas.render()

    def data(self, key):
        marker = f'<script type="application/json" id="{key}">'
        self.assertIn(marker, self.page)
        return json.loads(self.page.split(marker)[1].split("</script>")[0])

    def test_boundary_keys_do_not_restart_trial(self):
        # Home/Up at the first trial and End/Down at the last must skip change.
        handler = self.page.partition("control.onkeydown =")[2].partition("};\n}")[0]
        self.assertIn("event.preventDefault()", handler)
        self.assertIn("const i = control.selectedIndex", handler)
        self.assertRegex(handler, r"control\.selectedIndex = Math\.max\(0, Math\.min\(target,last\)\);"
                         r"\s*if \(control\.selectedIndex !== i\) change\(\);")
        self.assertEqual(handler.count("change()"), 1)
        self.assertIn("navigate(trial,startMap)", self.page)
        self.assertIn('byId("reset").onclick = resetMap', self.page)

    def test_edit_after_page_down_restores_visibility(self):
        handler = self.page.partition("control.onkeydown =")[2].partition("};\n}")[0]
        self.assertIn("keepVisible()", handler)
        visibility = self.page.partition("function keepVisible() {")[2].partition("\n  }")[0]
        self.assertIn('control.scrollIntoView({block:"center"})', visibility)
        self.assertIn("navigate(imageSelect,", self.page)

    def test_native_type_ahead_restores_visibility_after_change(self):
        # Native type-ahead bypasses the Home/End and arrow-key handler.
        native = self.page.partition("control.onchange")[2].partition("control.onkeydown")[0]
        self.assertRegex(native, r"^\s*=\s*\(\) => \{\s*change\(\);\s*keepVisible\(\);")

    def test_native_change_rechecks_after_scroll_until_navigation_or_blur(self):
        navigate = self.page.partition("function navigate(control,change) {")[2]
        setup, _, native = navigate.partition("control.onchange =")
        # Tab's scroll can finish before PageDown's, consuming a one-shot listener.
        self.assertIn('document.addEventListener("scrollend",keepVisible)',
                      native.partition("\n  };")[0])
        self.assertIn('const cancelReveal = () => document.removeEventListener("scrollend",keepVisible)',
                      setup)
        for event in ("keydown", "blur"):
            self.assertIn(f'control.addEventListener("{event}",cancelReveal)', setup)

    def test_product_assignments(self):
        self.assertEqual(self.page, pattern_atlas.render())
        cases = self.data("data")
        self.assertEqual(len(cases), 12)
        for case in cases:
            self.assertIn("trial", case)
            trial = case["trial"]
            source, target = case["product"], case["core"]
            vertices, targets = source["vertices"], target["vertices"]
            self.assertEqual(trial["targets"], targets)
            self.assertEqual(len(trial["slots"]), len(vertices))
            for i, slot in enumerate(trial["slots"]):
                self.assertEqual(slot["vertex"], vertices[i])
                self.assertEqual(targets[slot["image"]], case["images"][i])
                names = [k for k, x in source["names"].items() if x == vertices[i]]
                self.assertEqual(slot["names"], names)
                for name in names:
                    self.assertEqual(targets[slot["image"]], target["names"][name])
                self.assertEqual(slot["choices"], [slot["image"]] if names
                                 else list(range(len(targets))))
            for key, graph in (("facts", source), ("allowed", target)):
                self.assertEqual(trial[key], [["E", [graph["vertices"].index(x) for x in e]]
                                              for e in graph["edges"]])
            self.assertEqual(missing(trial, {}), [])

        product = cases[0]["trial"]
        self.assertEqual(missing(product, {1: 0, 2: 3}),
                         [("E", [1, 5], [0, 3]), ("E", [1, 8], [0, 3])])
        self.assertEqual(missing(product, {2: 3}), [])

    def test_sorted_and_repeated_coordinates(self):
        typed, loop = self.data("examples")
        self.assertEqual([(s["sort"], s["choices"]) for s in typed["slots"]],
                         [("person", [0, 2]), ("text", [1]), ("person", [0, 2])])
        self.assertEqual(missing(typed, {}), [("S", [1, 0], [1, 0])])
        self.assertEqual(missing(typed, {0: 2}), [("R", [0, 1], [2, 1])])
        self.assertEqual(loop["slots"][0]["names"], ["root"])
        self.assertEqual(loop["slots"][0]["choices"], [0])
        self.assertEqual(missing(loop, {}), [])
        self.assertIn(("E", [1, 1], [0, 0]), missing(loop, {1: 0}))
