"""Check the reading paths against the catalog and single-document answers."""
from dataclasses import replace
from html import escape
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import catalog, collection
from casaubon.registry import ROOT


class TourTests(unittest.TestCase):
    def test_close_error_after_full_write_allows_retry(self):
        expected = collection.render().encode("utf-8")
        original_open = Path.open

        def failing_open(path, mode="r", **kwargs):
            stream = original_open(path, mode, **kwargs)
            if "x" in mode:
                close = stream.close

                def fail_close():
                    close()
                    self.assertEqual(path.read_bytes(), expected)
                    raise OSError("close failed")

                stream.close = fail_close
            return stream

        with TemporaryDirectory() as folder:
            output = Path(folder) / "reading tours.html"
            args = ["--output", str(output)]
            err = StringIO()
            with patch.object(Path, "open", failing_open), patch("sys.stderr", err):
                with self.assertRaises(SystemExit) as failure:
                    collection.main(args)
            self.assertEqual(failure.exception.code, 2)
            self.assertIn(str(output), err.getvalue())
            self.assertIn("close failed", err.getvalue())
            self.assertFalse(output.exists())
            self.assertEqual(list(output.parent.iterdir()), [])
            collection.main(args)
            self.assertEqual(output.read_bytes(), expected)
            self.assertEqual(list(output.parent.iterdir()), [output])

    def test_existing_output_survives_invalid_and_valid_arguments(self):
        with TemporaryDirectory() as folder:
            output = Path(folder) / "reading tours.html"
            sentinel = b"existing\x00\xff"
            output.write_bytes(sentinel)
            for extra in (["--tour", "person"], []):
                with self.subTest(extra=extra):
                    err = StringIO()
                    with patch("sys.stderr", err), self.assertRaises(SystemExit) as failure:
                        collection.main(["--output", str(output), *extra])
                    self.assertEqual(failure.exception.code, 2)
                    self.assertIn("--tour" if extra else str(output), err.getvalue())
                    self.assertEqual(output.read_bytes(), sentinel)
                    self.assertEqual(list(output.parent.iterdir()), [output])

    def test_write_error_identifies_output_and_allows_retry(self):
        expected = collection.render().encode("utf-8")
        original_open = Path.open

        def failing_open(path, mode="r", **kwargs):
            stream = original_open(path, mode, **kwargs)
            if "x" in mode:
                def fail(text):
                    stream.buffer.write(text.encode("utf-8")[:limit])
                    stream.flush()
                    self.assertEqual(path.stat().st_size, limit)
                    raise OSError("output limit reached")

                stream.write = fail
            return stream

        for limit in (0, 17):
            with self.subTest(limit=limit), TemporaryDirectory() as folder:
                output = Path(folder) / "reading tours.html"
                args = ["--output", str(output)]
                err = StringIO()
                with patch.object(Path, "open", failing_open), patch("sys.stderr", err):
                    with self.assertRaises(SystemExit) as failure:
                        collection.main(args)
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("output limit reached", err.getvalue())
                self.assertFalse(output.exists())
                self.assertEqual(list(output.parent.iterdir()), [])
                collection.main(args)
                self.assertEqual(output.read_bytes(), expected)
                self.assertEqual(list(output.parent.iterdir()), [output])
                self.assertIn(str(output), err.getvalue())

    def test_tours_entry_scrolls_the_focused_heading_into_view(self):
        page = collection.render()
        self.assertIn('<h2 id="tour-title" tabindex="-1">Reading tours</h2>', page)
        entry = page.partition("else if (!initial || location.hash) {")[2].partition("\n  }")[0]
        self.assertRegex(entry,
                         r"heading\)\.focus\(.*?\);\s*"
                         r"if \(current === tours\) heading\.scrollIntoView\(.*?\);\s*"
                         r"else window\.scrollTo\(0, 0\);")

    def outline(self):
        page = collection.render()
        self.assertIn('href="#tours"', page[:page.index("<main>")])
        return page.split('<aside id="tours"', 1)[1].split("</aside>", 1)[0]

    def test_ordered_originals_and_answers(self):
        outline = self.outline()
        passages = {p.id: p for p in catalog.load()}
        paths = {
            "person": ("suffered(word,human)", [
                ("nestorius-passion", "OPEN"), ("cyril-cross", "SUPPORTED · direct"),
                ("leo-cross", "SUPPORTED · inferred by cross")]),
            "nature": ("count(natures,two)", [
                ("vincent-union", "OPEN"), ("chalcedon-natures", "SUPPORTED · direct")]),
            "procession": ("proceeds(spirit,word)", [
                ("john-spirit", "OPEN"), ("quicumque-spirit", "SUPPORTED · direct"),
                ("augustine-principle", "SUPPORTED · inferred by jointson")]),
        }
        for topic, (claim, expected) in paths.items():
            path = outline.split(f'id="tour-{topic}"')[1].split("</ol>")[0]
            stops = re.findall(r'<li id="stop-([^"]+)" tabindex="-1">(.*?)</li>', path, re.S)
            self.assertEqual([key for key, _ in stops], [key for key, _ in expected])
            for (key, body), (_, answer) in zip(stops, expected, strict=True):
                p = passages[key]
                for value in (escape(p.excerpt), escape(p.locator), answer,
                              f'href="#transcription-{key}"', f'href="#document-{p.document}"',
                              f'href="#claim-{claim}"', f'href="#stop-{key}"'):
                    self.assertIn(value, body)
        self.assertIn("@media print", collection.render())
        guide = (ROOT / "docs/collection/README.md").read_text(encoding="utf-8")
        self.assertIn("collection.html#stop-augustine-principle", guide)

    def leo_stop(self, passages):
        with patch.object(catalog, "load", return_value=passages):
            outline = self.outline()
        self.assertIn('id="stop-leo-cross"', outline)
        stop = outline.split('id="stop-leo-cross"', 1)[1].split("</li>", 1)[0]
        self.assertIn('href="#stop-leo-cross"', stop)
        self.assertIn("Unavailable", stop)
        self.assertNotIn('href="#document-', stop)
        self.assertNotRegex(stop, r"\b(OPEN|SUPPORTED|OPPOSED|BOTH)\b")
        return stop

    def test_unmapped_original_cannot_borrow_a_document_answer(self):
        passages = catalog.load()
        leo = next(p for p in passages if p.id == "leo-cross")
        unmapped = replace(leo, document=None, grants=(),
                           excerpt=leo.excerpt + " <&>", locator=leo.locator + ' "&"')
        stop = self.leo_stop([unmapped if p == leo else p for p in passages])
        self.assertIn('href="#transcription-leo-cross"', stop)
        self.assertIn(escape(unmapped.excerpt), stop)
        self.assertIn(escape(unmapped.locator), stop)

    def test_missing_original_keeps_only_the_stop_link(self):
        stop = self.leo_stop([p for p in catalog.load() if p.id != "leo-cross"])
        self.assertNotIn('href="#transcription-', stop)
        self.assertIn("transcription missing", stop)
