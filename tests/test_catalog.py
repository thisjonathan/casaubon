"""Check passage lookup, provenance and the three Latin readings."""

import json
import unicodedata
import unittest
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from casaubon import catalog, dialogue
from casaubon.registry import CASES, DOCS, SOURCES
from tests.test_sources import invoke


class CatalogTests(unittest.TestCase):
    def test_search_preserves_polytonic_text(self):
        passages = catalog.load()
        query = "ὁμοούσιον"
        for form in (query, "ΟΜΟΟΥΣΙΟΝ", unicodedata.normalize("NFD", query)):
            (match,) = catalog.search(passages, form, document="325")
            self.assertEqual(match.id, "nicaea-son")
            self.assertIn(query, match.excerpt)
            self.assertEqual(match.case, "01-nicaea")
        self.assertEqual(catalog.fold("φύσις"), catalog.fold("ΦΥΣΙΣ"))

    def test_filters_and_textual_polarity(self):
        def records(*args):
            return json.loads(invoke("-m", "casaubon", "catalog", "--json", *args))

        matches = {p["document"]: p["grants"] for p in records("ουκ ην", "--case", "01")}
        self.assertEqual(matches, {"Arius": ["priorabsence(word)"], "325": ["!priorabsence(word)"]})
        (latin,) = records("--language", "la", "--grant", "!created(word)", "--document", "325")
        self.assertEqual(latin["case"], "01-nicaea")
        self.assertIn("natum non factum", latin["excerpt"])
        self.assertEqual(records("--document", "Leo28", "--grant", "suffered(word,human)"), [])
        self.assertEqual(records("--language", "grc", "--case", "procession"), [])
        for args in (("--case", "missing"), ("--document", "unknown"), ("--grant", "mind(icon)")):
            error = invoke("-m", "casaubon", "catalog", *args, ok=False)
            self.assertNotIn("Traceback", error)
            self.assertTrue(error.strip())

    def test_linked_and_unlinked(self):
        text = invoke("-m", "casaubon", "catalog", "--document", "Leo28")
        self.assertIn(DOCS["Leo28"].claims["crucified(word,human)"], text)
        self.assertIn("sources/04-ephesus/case.json", text)
        unlinked = replace(catalog.load()[0], document=None, grants=())
        self.assertIn("Catalog only", catalog.format_passage(unlinked))
        for p in catalog.load():
            self.assertEqual(unicodedata.normalize("NFC", p.excerpt), p.excerpt)
            if p.document:
                self.assertTrue(set(p.grants) <= DOCS[p.document].claims.keys())
            else:
                self.assertEqual(p.grants, ())

    def test_bad_records_fail_with_location(self):
        row = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))[0]
        with TemporaryDirectory() as folder:
            path = Path(folder) / "trial.json"
            for change in (
                {"extra": True},
                {"id": "bad id"},
                {"language": []},
                {"url": "http://example.com"},
                {"url": "https://user@host"},
                {"excerpt": " "},
                {"document": ["325"]},
                {"grants": [{}]},
                {"document": None, "grants": ["union"]},
                {"document": "unknown"},
                {"document": "Leo28", "grants": ["suffered(word,human)"]},
                {"grants": ["mind(icon)"]},
                {"grants": ["union", "union"]},
            ):
                with self.subTest(change=change):
                    path.write_text(json.dumps([{**row, **change}]), encoding="utf-8")
                    with self.assertRaisesRegex(ValueError, "trial.json.*entry 1"):
                        catalog.load(path)
            for data in ('[{"id":"one","id":"two"}]', json.dumps([row, row])):
                path.write_text(data, encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "duplicate"):
                    catalog.load(path)


class ProcessionTests(unittest.TestCase):
    def test_relations_and_count(self):
        queries = (
            "proceeds(spirit,father)",
            "proceeds(spirit,word)",
            "jointorigin(spirit,father,word)",
            "count(principles,two)",
        )
        for code, answers in (
            ("John1526", ("supported", "open", "open", "open")),
            ("Quicumque", ("supported", "supported", "open", "open")),
            ("Augustine5", ("supported", "supported", "supported", "opposed")),
        ):
            known = dialogue.close((code,))
            self.assertEqual(tuple(dialogue.status(known, q) for q in queries), answers)
            (p,) = catalog.search(catalog.load(), document=code)
            self.assertEqual(p.url, DOCS[code].url)
            self.assertEqual(set(p.grants), set(DOCS[code].claims))
        self.assertFalse(dialogue.close(("Quicumque",))[queries[1]].premises)
        self.assertTrue(dialogue.close(("Augustine5",))[queries[1]].origin.startswith("jointson "))

    def test_pooled_count_restored(self):
        trial = dialogue.replay(CASES["13"].path, quiet=True)
        self.assertEqual([s[3] for s in trial.samples[-3:]], ["open", "both", "opposed"])
        self.assertEqual(trial.samples[-2][1], ("count(principles,two)",))
        self.assertEqual(trial.samples[-1][1], ())
