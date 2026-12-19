"""Read the exported profile independently with ElementTree."""

import importlib.util
import subprocess
import sys
import unittest
import xml.etree.ElementTree as ET
from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory

from casaubon import catalog
from casaubon.registry import DOCS, ROOT


T = "{http://www.tei-c.org/ns/1.0}"
XML = "{http://www.w3.org/XML/1998/namespace}"
ID = XML + "id"


class TeiTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.tei"), "missing TEI exporter")
        from casaubon import tei
        self.tei = tei

    def test_full_catalog(self):
        rows = catalog.load()
        root = ET.fromstring(self.tei.render(rows))
        self.assertEqual(root.tag, T + "TEI")
        self.assertTrue(all(e.tag.startswith(T) for e in root.iter()))
        desc = root.find(f"{T}teiHeader/{T}fileDesc")
        for field in ("titleStmt", "publicationStmt", "sourceDesc"):
            self.assertIsNotNone(desc.find(T + field))
        editor = desc.find(f"{T}titleStmt/{T}respStmt/{T}name")
        self.assertEqual(editor.get(ID), "local.editor")
        ids = [e.get(ID) for e in root.iter() if ID in e.attrib]
        self.assertEqual(len(ids), len(set(ids)))
        for key in ids:
            self.assertRegex(key, r"^[A-Za-z_][A-Za-z0-9_.-]*$")
        targets = {"#" + key for key in ids}
        for e in root.iter():
            for attr in ("resp", "corresp"):
                if attr in e.attrib:
                    self.assertIn(e.get(attr), targets)
        docs = root.findall(f"{T}text/{T}back/{T}div/{T}listBibl/{T}bibl")
        self.assertCountEqual([d.get("n") for d in docs], {p.document for p in rows if p.document})
        for d in docs:
            key = d.get("n")
            self.assertEqual(d.get(ID), "doc." + key)
            self.assertEqual(d.findtext(T + "title"), DOCS[key].title)
            self.assertEqual(d.find(T + "ptr").get("target"), DOCS[key].url)
            self.assertEqual(d.findtext(f"{T}note[@type='mapping']"),
                             f"sources/{DOCS[key].case}/case.json")

        entries = root.findall(f"{T}text/{T}body/{T}div")
        self.assertEqual([e.get(ID) for e in entries], [p.id for p in rows])
        for entry, p in zip(entries, rows):
            with self.subTest(passage=p.id):
                self.assertEqual(entry.get("corresp"), "#doc." + p.document if p.document else None)
                cit = entry.find(f"{T}p/{T}cit")
                (quote,) = cit.findall(T + "quote")
                self.assertEqual(len(quote), 0)
                self.assertEqual((quote.get(XML + "lang"), quote.text), (p.language, p.excerpt))
                bibl = cit.find(T + "bibl")
                self.assertEqual(bibl.findtext(T + "title"), p.work)
                self.assertEqual(bibl.findtext(T + "edition"), p.edition)
                self.assertEqual(bibl.findtext(T + "citedRange"), p.locator)
                self.assertEqual(bibl.find(T + "ptr").get("target"), p.url)
                notes = entry.findall(f"{T}p/{T}note")
                self.assertEqual([n.get("type") for n in notes],
                                 ["gloss", "reading"] + ["grant"] * len(p.grants))
                self.assertTrue(all(n.get("resp") == "#local.editor" for n in notes))
                self.assertEqual([n.text for n in notes[:2]], [p.gloss, p.reading])
                for note, claim in zip(notes[2:], p.grants):
                    self.assertEqual(note.findtext(T + "code"), claim)
                    self.assertEqual(note.findtext(f"{T}seg[@type='locator']"),
                                     DOCS[p.document].claims[claim])

    def test_escaping_and_unlinked_subset(self):
        text = '  ἄνθρωπος & <note/> "é" ]]>  '
        url = 'https://example.invalid/?q="α"&n=1'
        row = replace(catalog.load()[0], excerpt=text, gloss=text, url=url,
                      document=None, grants=())
        root = ET.fromstring(self.tei.render([row]))
        self.assertEqual(root.findtext(".//" + T + "quote"), text)
        self.assertEqual(root.findtext(f".//{T}note[@type='gloss']"), text)
        self.assertEqual(root.find(".//" + T + "ptr").get("target"), url)
        self.assertIsNone(root.find(".//*[@corresp]"))
        self.assertIsNone(root.find(".//" + T + "back"))
        self.assertIsNone(root.find(f".//{T}note[@type='grant']"))

    def test_cli_creates_only_new_files(self):
        def run(*args):
            return subprocess.run([sys.executable, "-B", "-m", "casaubon.tei", *args],
                                  cwd=ROOT, capture_output=True)

        expected = self.tei.render(catalog.load())
        self.assertIn("ὁμοούσιον".encode(), expected)
        self.assertEqual(run().stdout, expected)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "κατάλογος.xml"
            result = run("--output", path)
            self.assertEqual((result.returncode, result.stdout, result.stderr), (0, b"", b""))
            self.assertEqual(path.read_bytes(), expected)
            path.write_bytes(b"keep")
            link = path.with_suffix(".link")
            link.symlink_to(path)
            dangling = path.with_suffix(".dangling")
            absent = path.with_suffix(".absent")
            dangling.symlink_to(absent)
            missing = path.parent / "missing" / "file"
            for target in (path, link, dangling, missing, path.parent):
                result = run("--output", target)
                self.assertNotEqual(result.returncode, 0)
                self.assertTrue(result.stderr)
                self.assertNotIn(b"Traceback", result.stderr)
                self.assertEqual(path.read_bytes(), b"keep")
            self.assertFalse(missing.parent.exists())
            self.assertFalse(absent.exists())
