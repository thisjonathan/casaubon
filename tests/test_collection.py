"""Check collection coverage against the registry and interpreter."""
from contextlib import contextmanager
from html import escape, unescape
from io import StringIO
import os
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from dataclasses import replace
from pathlib import Path

from casaubon import catalog, dialogue, index
from casaubon.registry import CASES, DOCS, ROOT


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue((ROOT / "casaubon/collection.py").is_file(), "missing collection")
        from casaubon import collection
        self.collection = collection

    def test_complete_reciprocal_views(self):
        page = self.collection.render()
        self.assertEqual(page, self.collection.render())
        ids = re.findall(r' id="([^"]+)"', page)
        self.assertEqual(len(ids), len(set(ids)))
        self.assertLessEqual(set(re.findall(r'href="#([^"]+)"', page)), set(ids))
        cards = dict(re.findall(r'<article id="([^"]+)"[^>]*>(.*?)</article>', page, re.S))
        expected = set()
        for n, case in CASES.items():
            key = "case-" + n
            expected.add(key)
            self.assertIn(escape(case.question), cards[key])
            docs = index.selections(case.path.read_text(encoding="utf-8").splitlines())
            self.assertEqual(set(re.findall(r'href="#document-(\w+)"', cards[key])),
                             docs.union(case.books))
        for k, doc in DOCS.items():
            key = "document-" + k
            expected.add(key)
            for p in dialogue.close([k]):
                expected.add("claim-" + p)
                self.assertIn(f'href="#claim-{p}"', cards[key])
                if p in doc.claims:
                    self.assertIn(escape(doc.claims[p]), cards[key])
        for p in catalog.load():
            key = "transcription-" + p.id
            expected.add(key)
            for value in (p.excerpt, p.locator, p.gloss, p.reading, p.url):
                self.assertIn(escape(value), cards[key])
            if p.document is None:
                self.assertIn("Catalog only", cards[key])
                self.assertNotIn('href="#document-', cards[key])
            else:
                self.assertIn(f'href="#document-{p.document}"', cards[key])
            self.assertCountEqual(re.findall(r'href="#claim-([^"]+)"', cards[key]), p.grants)
        for n, case in CASES.items():
            for _, _, p, _, _ in dialogue.replay(case.path, quiet=True).samples:
                expected.add("claim-" + p)
                self.assertIn(f'href="#claim-{p}"', cards["case-" + n])
        self.assertEqual(set(cards), expected)
        owners = {target: key for key, body in cards.items()
                  for target in re.findall(r' id="([^"]+)"', body)}
        links = {key: {owners.get(other, other) for other in re.findall(r'href="#([^"]+)"', body)}
                 for key, body in cards.items()}
        for key, destinations in links.items():
            self.assertIn(f'href="#{key}"', page.split("<article")[0])
            for other in destinations:
                self.assertIn(key, links[other], (key, other))

    def test_judgments_link_to_original_turns(self):
        page = self.collection.render()
        cards = dict(re.findall(r'<article id="([^"]+)"[^>]*>(.*?)</article>', page, re.S))
        claim = "count(personalwills,one)"
        links = re.findall(r'href="#([^"]+)">07-wills · line (11|14)</a> · B \? one will · (\w+)',
                           cards["claim-" + claim])
        self.assertEqual(links, [("case-07-line-11", "11", "OPEN"),
                                 ("case-07-line-14", "14", "SUPPORTED")])
        turns = dict(re.findall(r'<li id="([^"]+)" tabindex="-1">(.*?)</li>',
                                cards["case-07"], re.S))
        for target, line, verdict in links:
            self.assertIn(target, turns)
            self.assertIn(f"<b>{line}</b> <code>B ? one will</code>", turns[target])
            self.assertIn(f'href="#claim-{claim}"', turns[target])
            self.assertIn(f"<pre>{verdict}  {claim}", turns[target])
        guide = ROOT / "docs/collection/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("collection.html#case-07-line-11", guide.read_text(encoding="utf-8"))

    def test_transcription_search_boundaries(self):
        page = self.collection.render()
        cards = re.findall(r'<article id="transcription-([^"]+)"[^>]*>(.*?)</article>',
                           page, re.S)
        # Model textContent without inserting separators of our own.
        texts = {key: unescape(re.sub(r"<[^>]+>", "", body)) for key, body in cards}
        ages = texts["arius-ages"]
        passage = next(p for p in catalog.load() if p.id == "arius-ages")
        for value in (passage.excerpt, passage.locator, passage.edition, passage.url,
                      "Editorial gloss", passage.gloss, passage.reading,
                      DOCS["Arius"].title, "beforeages(word)"):
            self.assertIn(value, ages)
        self.assertNotIn("sh", ages.lower())
        self.assertEqual(sum("sh" in text.lower() for text in texts.values()), 16)
        self.assertEqual([key for key, text in texts.items() if "she" in text.lower()],
                         ["arius-before"])

    def test_local_john_context(self):
        from casaubon import library
        page = self.collection.render()
        cards = dict(re.findall(r'<article id="([^"]+)"[^>]*>(.*?)</article>', page, re.S))
        for pid, ref in library.JOHN_REFS.items():
            body = cards["transcription-" + pid]
            self.assertIn(f"Read John {ref} offline", body)
            for verse in library.lookup(ref):
                self.assertIn(escape(verse["text"]), body)
                self.assertIn(escape(verse["label"]), body)

    def test_exercises_and_missing_transcriptions(self):
        page = self.collection.render()
        cards = dict(re.findall(r'<article id="([^"]+)"[^>]*>(.*?)</article>', page, re.S))
        self.assertIn("No transcription", cards["document-681"])
        self.assertIn("Constructed exercise", cards["case-10"])
        self.assertIn("A&amp;B ? theotokos(mary)", cards["case-10"])
        self.assertNotIn('href="#document-', cards["case-10"])
        self.assertIn('href="#document-381"', cards["case-09"])
        self.assertIn('href="#case-09"', cards["document-381"])
        self.assertIn("naturalwillsTwoExcludesOne", cards["case-07"])
        self.assertIn("No direct grants", cards["claim-count(naturalwills,one)"])

    def test_catalog_only_and_escaping(self):
        attack = '</article><img src="x">'
        p = replace(catalog.load()[0], document=None, grants=(), gloss=attack)
        with patch.object(catalog, "load", return_value=[p]):
            page = self.collection.render()
        self.assertIn("Catalog only", page)
        self.assertIn(escape(attack), page)
        self.assertNotIn(attack, page)

    def test_create_once_and_documented_example(self):
        guide = ROOT / "docs/collection/README.md"
        self.assertTrue(guide.is_file())
        self.assertIn("#transcription-nicaea-son", guide.read_text(encoding="utf-8"))
        with TemporaryDirectory() as folder:
            path = Path(folder) / "collection.html"
            args = ["--output", str(path)]
            self.collection.main(args)
            self.assertEqual(path.read_text(encoding="utf-8"), self.collection.render())
            path.write_text("keep", encoding="utf-8")
            with patch("sys.stderr"), self.assertRaises(SystemExit):
                self.collection.main(args)
            self.assertEqual(path.read_text(encoding="utf-8"), "keep")
            self.assertEqual(path.read_bytes(), b"keep")
            self.assertEqual(list(path.parent.iterdir()), [path])

    def test_failed_output_can_be_retried(self):
        expected = self.collection.render().encode("utf-8")
        original_open = Path.open

        @contextmanager
        def limited_open(path, mode="r", **kwargs):
            nonlocal write_returned
            if "x" not in mode:
                with original_open(path, mode, **kwargs) as stream:
                    yield stream
                return
            size = len(expected) + 1 if buffered else 8192
            with original_open(path, mode, buffering=size, **kwargs) as stream:
                raw = stream.buffer.raw
                write = raw.write

                def fail(data):
                    write(data[:limit])
                    raise OSError("output limit reached")

                raw.write = fail
                yield stream
                # With the larger buffer, write returns before close flushes it.
                self.assertEqual(path.stat().st_size, 0)
                write_returned = True

        for limit, buffered, alias in ((0, False, False), (1, False, False),
                                       (1, True, False), (1, True, True)):
            with self.subTest(limit=limit, buffered=buffered, alias=alias), TemporaryDirectory() as folder:
                root = Path(folder)
                parent = root
                path = root / "collection.html"
                if alias:
                    parent = root / "real"
                    (parent / "sub").mkdir(parents=True)
                    (root / "alias").symlink_to("real/sub", target_is_directory=True)
                    path = root / "alias" / ".." / "page"
                before = set(parent.iterdir())
                destination = parent / path.name
                args = ["--output", str(path)]
                write_returned = False
                err = StringIO()
                with patch.object(Path, "open", limited_open), patch("sys.stderr", err):
                    with self.assertRaises(SystemExit) as failure:
                        self.collection.main(args)
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("output limit reached", err.getvalue())
                self.assertEqual(write_returned, buffered)
                self.assertFalse(destination.exists())
                self.assertEqual(set(parent.iterdir()), before)
                self.collection.main(args)
                self.assertEqual(destination.read_bytes(), expected)
                self.assertEqual(set(parent.iterdir()), before | {destination})

    def test_short_write_does_not_publish(self):
        original_open = Path.open

        def short_open(path, mode="r", **kwargs):
            stream = original_open(path, mode, **kwargs)
            if "x" in mode:
                write = stream.write
                stream.write = lambda text: write(text[:1])
            return stream

        for existing in (False, True):
            with self.subTest(existing=existing), TemporaryDirectory() as folder:
                path = Path(folder) / "collection.html"
                args = ["--output", str(path)]
                if existing:
                    path.write_bytes(b"keep")
                err = StringIO()
                with patch.object(Path, "open", short_open), patch("sys.stderr", err):
                    with self.assertRaises(SystemExit) as failure:
                        self.collection.main(args)
                self.assertEqual(failure.exception.code, 2)
                self.assertIn("incomplete collection", err.getvalue())
                self.assertEqual(list(path.parent.iterdir()), [path] if existing else [])
                if existing:
                    self.assertEqual(path.read_bytes(), b"keep")
                else:
                    self.collection.main(args)
                    self.assertEqual(path.read_bytes(), self.collection.render().encode("utf-8"))

    def test_existing_destination_through_symlink_parent(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            real = root / "real"
            (real / "sub").mkdir(parents=True)
            (root / "alias").symlink_to("real/sub", target_is_directory=True)
            path = root / "alias" / ".." / "page"
            sentinel = b"existing\x00\xff"
            (real / "page").write_bytes(sentinel)
            with patch("sys.stderr"), self.assertRaises(SystemExit) as failure:
                self.collection.main(["--output", str(path)])
            self.assertEqual(failure.exception.code, 2)
            self.assertEqual((real / "page").read_bytes(), sentinel)
            self.assertCountEqual(real.iterdir(), [real / "sub", real / "page"])
            self.assertCountEqual(root.iterdir(), [real, root / "alias"])

    def test_destination_created_at_publication(self):
        link = os.link
        sentinel = b"other writer\x00\xff"
        with TemporaryDirectory() as folder:
            path = Path(folder) / "collection.html"

            def competing_link(source, target):
                self.assertFalse(path.exists())
                path.write_bytes(sentinel)
                link(source, target)

            with patch("os.link", competing_link), patch("sys.stderr"):
                with self.assertRaises(SystemExit) as failure:
                    self.collection.main(["--output", str(path)])
            self.assertEqual(failure.exception.code, 2)
            self.assertEqual(path.read_bytes(), sentinel)
            self.assertEqual(list(path.parent.iterdir()), [path])
