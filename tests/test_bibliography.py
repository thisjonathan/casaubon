"""Check the two bibliography views against the catalog and registry."""

import json
import unittest
from dataclasses import replace
from importlib.util import find_spec

from casaubon import catalog, registry
from casaubon.registry import DOCS
from tests.test_sources import invoke


class BibliographyTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.bibliography"), "missing bibliography")
        from casaubon import bibliography
        self.assertTrue(hasattr(bibliography, "build"))
        self.assertTrue(hasattr(bibliography, "format_markdown"))
        self.bib = bibliography

    def test_catalog_and_registry(self):
        data = json.loads(invoke("-B", "-m", "casaubon.bibliography", "--json"))
        markdown = invoke("-B", "-m", "casaubon.bibliography")
        self.assertEqual(data["schema"], "casaubon.bibliography.v1")
        passages = catalog.load()
        self.assertEqual(data, self.bib.build(dict(reversed(DOCS.items())), reversed(passages)))
        self.assertEqual(markdown, self.bib.format_markdown(data) + "\n")
        editions = data["editions"]
        self.assertEqual(len(editions), len({e["key"] for e in editions}))
        self.assertEqual(len(editions), len({(p.work, p.language, p.edition, p.url)
                                             for p in passages}))
        entries = [(r["id"], e, r) for e in editions for r in e["excerpts"]]
        self.assertCountEqual([i for i, _, _ in entries], [p.id for p in passages])
        by_id = {i: (e, r) for i, e, r in entries}
        for p in passages:
            e, r = by_id[p.id]
            self.assertEqual((e["work"], e["language"], e["edition"], e["url"]),
                             (p.work, p.language, p.edition, p.url))
            self.assertEqual((r["locator"], r["document"], r["grants"], r["reading"]),
                             (p.locator, p.document, list(p.grants), p.reading))
            for value in (p.id, p.url, e["key"]):
                self.assertIn(value, markdown)
        for label in ("Only the indexed passage was accessible", "Catalog only",
                      "No catalog excerpts", "No excerpt link"):
            self.assertIn(label, markdown)
        self.assertEqual(by_id["nicaea-son"][0]["key"], "ed-ed1eca3fd10a7d73a81a")
        self.assertEqual(by_id["nicaea-latin"][0]["key"], "ed-ab891b76661f975d61e5")
        self.assertEqual(by_id["nicaea-son"][0], by_id["nicaea-before"][0])
        self.assertCountEqual([d["key"] for d in data["documents"]], DOCS.keys())
        for d in data["documents"]:
            key = d["key"]
            doc = DOCS[key]
            self.assertEqual((d["title"], d["url"], d["mapping"]),
                             (doc.title, doc.url, f"sources/{doc.case}/case.json"))
            self.assertIn(doc.url, markdown)
            linked = [p for p in passages if p.document == key]
            self.assertEqual(d["excerpt_ids"], sorted(p.id for p in linked))
            self.assertCountEqual([(g["grant"], g["locator"]) for g in d["grants"]],
                                  doc.claims.items())
            for g in d["grants"]:
                self.assertEqual(g["excerpt_ids"],
                                 sorted(p.id for p in linked if g["grant"] in p.grants))

    def test_literal_registry_locators(self):
        doc = DOCS["325"]
        for locator in ("+ Profession §1", "- Profession §1", "1. Introduction",
                        "    2) Section", "\t- Section"):
            with self.subTest(locator=locator):
                record = dict(title=doc.title, url=doc.url,
                              passages={locator: ["!created(word)"]})
                validated = registry._document("325", record, registry.CASES["01"].folder)
                data = self.bib.build({"325": validated}, [])
                row = json.loads(json.dumps(data))["documents"][0]["grants"][0]
                self.assertEqual(row["locator"], locator)
                visible = locator.replace("    ", "&#160;" * 4).replace("\t", r"\\t")
                self.assertIn(f"- Locator · {visible} · `!created(word)` · No excerpt link",
                              self.bib.format_markdown(data).splitlines())

    def test_internal_spaces_in_registry_locators(self):
        doc = DOCS["325"]
        rows = []
        for locator in ("A B", "A  B"):
            record = dict(title=doc.title, url=doc.url,
                          passages={locator: ["!created(word)"]})
            validated = registry._document("325", record, registry.CASES["01"].folder)
            data = self.bib.build({"325": validated}, [])
            decoded = json.loads(json.dumps(data))
            self.assertEqual(decoded["documents"][0]["grants"][0]["locator"], locator)
            rows.append(next(line for line in self.bib.format_markdown(data).splitlines()
                             if line.startswith("- Locator · ")))
        self.assertIn("· A B ·", rows[0])
        self.assertIn("· A &#160;B ·", rows[1])

    def test_literal_backslashes_and_nonprintable_characters(self):
        def export(locator="Profession §1", url=DOCS["325"].url):
            record = dict(title=DOCS["325"].title, url=url,
                          passages={locator: ["!created(word)"]})
            doc = registry._document("325", record, registry.CASES["01"].folder)
            data = self.bib.build({"325": doc}, [])
            lines = self.bib.format_markdown(data).splitlines()
            decoded = json.loads(json.dumps(data))["documents"][0]
            self.assertEqual(decoded["grants"][0]["locator"], locator)
            self.assertEqual(decoded["url"], url)
            return lines

        with self.subTest(field="locator"):
            rows = [next(line for line in export(locator=value) if line.startswith("- Locator · "))
                    for value in ("\t- Section", r"\t- Section")]
            self.assertNotEqual(*rows)
            self.assertIn(r"· \\t- Section ·", rows[0])
            self.assertIn(r"· \\\\t- Section ·", rows[1])

        with self.subTest(field="url"):
            prefix = "https://example.org/a``"
            rows = [next(line for line in export(url=prefix + value + "`")
                         if line.startswith("Document URL · "))
                    for value in ("\u200b", r"\u200b")]
            self.assertNotEqual(*rows)
            self.assertEqual(rows, [f"Document URL · ``` {prefix}{value}` ```"
                                    for value in (r"\u200b", r"\\u200b")])

    def test_identity_gaps_and_escaping(self):
        p = catalog.load()[0]
        hostile = 'ἄλφα <img src=x> & [link](x) | **bold** ``'
        doc = replace(DOCS[p.document], title=hostile + "\r\n# injected",
                      url="https://example.org/end`",
                      claims={p.grants[0]: hostile})
        docs = {p.document: doc}
        base = replace(p, work=hostile, grants=(), locator=hostile,
                       url="https://example.org/a`b?x=1&y=2")
        extra = [replace(base, id="other-" + field, document=None, **{field: value})
                 for field, value in (("work", "Other"), ("edition", "Other"),
                                      ("language", "la"), ("url", p.url))]
        data = self.bib.build(docs, [base, *extra])
        self.assertEqual(len(data["editions"]), 5)
        alone = self.bib.build(docs, [replace(base, id="renamed", locator="elsewhere")])
        keys = {e["excerpts"][0]["id"]: e["key"] for e in data["editions"]}
        self.assertEqual(keys[base.id], alone["editions"][0]["key"])
        self.assertEqual(data["documents"][0]["excerpt_ids"], [base.id])
        self.assertEqual(data["documents"][0]["grants"][0]["excerpt_ids"], [])
        self.assertEqual(json.loads(json.dumps(data))["documents"][0]["title"], doc.title)
        md = self.bib.format_markdown(data)
        for unsafe in ("<img", "[link](x)", "**bold**", "\n# injected", "\r"):
            self.assertNotIn(unsafe, md)
        self.assertIn("ἄλφα", md)
        self.assertIn("``" + base.url + "``", md)
        self.assertIn("`` " + doc.url + " ``", md)
        self.assertIn("No direct grants linked", md)
        self.assertIn("No excerpt link", md)

    def test_mismatched_inputs(self):
        p = catalog.load()[0]
        with self.assertRaisesRegex(ValueError, "duplicate excerpt"):
            self.bib.build(DOCS, [p, p])
        with self.assertRaisesRegex(ValueError, "missing document"):
            self.bib.build({}, [p])
        with self.assertRaisesRegex(ValueError, "missing grant"):
            self.bib.build({p.document: replace(DOCS[p.document], claims={})}, [p])
