"""Check collection coverage against the registry and interpreter."""
from html import escape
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
        for key, body in cards.items():
            self.assertIn(f'href="#{key}"', page.split("<article")[0])
            for other in re.findall(r'href="#([^"]+)"', body):
                self.assertIn(f'href="#{key}"', cards[other], (key, other))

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
