"""Read the local TEI profile without changing the catalog."""

from codecs import BOM_UTF8
from dataclasses import replace
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET

from casaubon import catalog, tei
from casaubon.corpus import SEVEN
from casaubon.registry import ROOT


class RoundTripTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(tei, "parse", None)), "missing TEI reader")
        self.rows = catalog.load()
        self.by_id = {p.id: p for p in self.rows}

    def test_records_and_order(self):
        self.assertEqual(tei.parse(tei.render(self.rows)), self.rows)
        greek = self.by_id["nicaea-son"]
        latin = self.by_id["nicaea-latin"]
        alone = self.by_id["tertullian-unity"]
        edited = replace(greek, excerpt="  " + greek.excerpt + " & < >  ",
                         grants=greek.grants[::-1], url=greek.url + "?a=1&b=2")
        for rows in ((alone,), (latin, alone, edited), (replace(greek, grants=()),)):
            tree = ET.fromstring(tei.render(rows))
            ET.indent(tree, space="    ")
            self.assertEqual(tei.parse(ET.tostring(tree, encoding="utf-8")), rows)

    def test_render_rejects_duplicate_passage_ids(self):
        greek = self.by_id["nicaea-son"]
        latin = self.by_id["nicaea-latin"]
        for rows in ((greek, greek), (greek, latin, replace(greek, gloss="Edited"))):
            with self.subTest(rows=len(rows)):
                with self.assertRaisesRegex(ValueError, "duplicate.*nicaea-son"):
                    tei.render(iter(rows))

    def test_render_shared_document_in_input_order(self):
        greek = self.by_id["nicaea-son"]
        latin = self.by_id["nicaea-latin"]
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        for rows in ((greek, latin), (latin, greek)):
            with self.subTest(first=rows[0].id):
                data = tei.render(iter(rows))
                self.assertEqual(tei.parse(data), rows)
                root = ET.fromstring(data)
                entries = root.findall("text/back/div/listBibl/bibl", ns)
                self.assertEqual([entry.get("n") for entry in entries], ["325"])

    def test_documented_unlinked_passage(self):
        guide = ROOT / "docs" / "tei" / "README.md"
        self.assertTrue(guide.is_file())
        examples = re.findall(r"Catalog-only entries such as\s+`([^`]+)`",
                              guide.read_text(encoding="utf-8"))
        self.assertEqual(examples, ["john-word-la"])
        self.assertIn(examples[0], self.by_id)
        passage = self.by_id[examples[0]]
        self.assertIsNone(passage.document)
        self.assertEqual(passage.grants, ())

        ns = {"": "http://www.tei-c.org/ns/1.0"}
        data = tei.render((passage,))
        self.assertEqual(tei.parse(data), (passage,))
        root = ET.fromstring(data)
        self.assertIsNone(root.find(".//*[@corresp]"))
        self.assertIsNone(root.find(".//note[@type='grant']", ns))
        self.assertIsNone(root.find("text/back", ns))

        linked = self.by_id["tertullian-unity"]
        self.assertEqual(linked.document, "Tert25")
        self.assertEqual(linked.grants, ("count(essences,one)",))
        root = ET.fromstring(tei.render((linked,)))
        self.assertIsNotNone(root.find("text/body/div[@corresp='#doc.Tert25']", ns))
        self.assertEqual(root.findtext(".//note[@type='grant']/code", namespaces=ns),
                         "count(essences,one)")
        self.assertIsNotNone(root.find("text/back/div/listBibl/bibl[@n='Tert25']", ns))

    def test_reject_inconsistent_profile(self):
        xml = tei.render((self.by_id["nicaea-son"], self.by_id["nicaea-latin"])).decode()
        for old, new, context in (
            ("nicaea-latin", "nicaea-son", "duplicate"),
            ('xml:id="doc.325"', 'xml:id="local.editor"', "duplicate"),
            ("#doc.325", "#doc.999", "nicaea-son"),
            ("#doc.325", "doc.325", "corresp"),
            ('xml:id="doc.325"', 'xml:id="doc.999"', "bibl"),
            (' corresp="#doc.325"', "", "unlinked"),
            ("#local.editor", "#other", "note"),
            ("Profession §1", "Profession §2", "seg"),
            ("!created(word)", "created(word)", "nicaea-son"),
            ("!created(word)", "sameessence(word,father)", "repeated grant"),
            ("01-nicaea", "wrong", "mapping|note"),
            ('n="325"', 'n="other"', "bibl"),
            ("grc", "en", "nicaea-son"),
            ("https://", "http://", "nicaea-son"),
            ("ὁμοούσιον", "ο\u0314μοούσιον", "NFC"),
            ("</quote>", "<hi/></quote>", "quote"),
            ("</cit>", "</cit>extra", "cit"),
            ("<p>", '<p extra="1">', "p"),
            ("<text>", "<text><!--extra-->", "comment"),
            ("<body>", "<?test x?><body>", "instruction"),
            ("<TEI ", "<!DOCTYPE TEI><TEI ", "DOCTYPE"),
            ("version='1.0'", "version='1.1'", "XML 1.0"),
            ("encoding='utf-8'", "encoding='latin-1'", "UTF-8"),
            ("http://www.tei-c.org/ns/1.0", "urn:other", "TEI"),
            ("</back>", "</back><back/>", "text"),
            ("</TEI>", "", "line"),
        ):
            with self.subTest(old=old, new=new):
                self.assertIn(old, xml)
                with self.assertRaisesRegex(ValueError, context):
                    tei.parse(xml.replace(old, new, 1).encode())
        with self.assertRaisesRegex(ValueError, "body"):
            tei.parse(tei.render([]))
        with self.assertRaisesRegex(ValueError, "UTF-8"):
            tei.parse(b"\xff")
        with self.assertRaisesRegex(ValueError, "text"):
            tei.parse((xml.split("<back>")[0] + "</text></TEI>").encode())

    def inspect_file(self, path, *args, env=None):
        return subprocess.run([sys.executable, "-B", "-m", "casaubon.tei",
                               "--inspect", path, *args], cwd=ROOT, capture_output=True, env=env)

    def test_document_rejects_catalog_collections(self):
        self.assertEqual(tuple(catalog.search(self.rows, document="seven")),
                         tuple(p for p in self.rows if p.document in SEVEN))
        self.assertEqual(tuple(catalog.search(self.rows, document="none")), ())
        with TemporaryDirectory() as folder:
            for key in ("seven", "none"):
                path = Path(folder) / f"{key}.xml"
                for output in ((), ("--output", path)):
                    with self.subTest(key=key, output=output):
                        result = subprocess.run(
                            [sys.executable, "-B", "-m", "casaubon.tei", "--document", key, *output],
                            cwd=ROOT, capture_output=True)
                        self.assertEqual(result.returncode, 2, result.stderr)
                        self.assertIn(f"unknown document {key!r}".encode(), result.stderr)
                        self.assertEqual(result.stdout, b"")
                        self.assertFalse(path.exists())

    def test_document_325_catalog_comparison(self):
        expected = tuple(p for p in self.rows if p.document == "325")
        self.assertEqual([p.id for p in expected], ["nicaea-son", "nicaea-latin", "nicaea-before"])
        with TemporaryDirectory() as folder:
            path = Path(folder) / "325.xml"
            export = subprocess.run([sys.executable, "-B", "-m", "casaubon.tei",
                                     "--document", "325", "--output", path],
                                    cwd=ROOT, capture_output=True)
            self.assertEqual(export.returncode, 0, export.stderr)
            self.assertEqual(tei.parse(path.read_bytes()), expected)
            result = self.inspect_file(path, "--compare-catalog")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.decode(), "".join(
                catalog.format_passage(p) + "\n\n" for p in expected))

    def test_inspect_utf8_stdout(self):
        passage = self.by_id["constantinople-spirit"]
        expected = (catalog.format_passage(passage) + "\n\n").encode("utf-8")
        with TemporaryDirectory() as folder:
            path = Path(folder) / "381.xml"
            export = subprocess.run([sys.executable, "-B", "-m", "casaubon.tei",
                                     "--document", "381", "--output", path],
                                    cwd=ROOT, capture_output=True)
            self.assertEqual(export.returncode, 0, export.stderr)
            data = path.read_bytes()
            self.assertEqual(tei.parse(data), (passage,))
            for encoding in ("ascii:replace", "ascii:strict", "utf-8"):
                env = dict(os.environ, PYTHONIOENCODING=encoding)
                for flags in ((), ("--compare-catalog",)):
                    with self.subTest(encoding=encoding, flags=flags):
                        result = self.inspect_file(path, *flags, env=env)
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(result.stdout, expected)
                        self.assertIn(passage.excerpt.encode("utf-8"), result.stdout)
                        self.assertEqual(path.read_bytes(), data)

    def check_invalid_file(self, path, data):
        path.write_bytes(data)
        failed = self.inspect_file(path)
        self.assertEqual(failed.returncode, 2, failed.stderr)
        self.assertEqual(failed.stdout, b"")
        self.assertIn(path.name.encode(), failed.stderr)
        self.assertNotIn(b"Traceback", failed.stderr)
        self.assertEqual(path.read_bytes(), data)

    def test_utf8_bom_and_declaration(self):
        rows = (self.by_id["tertullian-unity"],)
        data = tei.render(rows)
        self.assertEqual(tei.parse(data), rows)
        self.assertEqual(tei.parse(BOM_UTF8 + data), rows)
        with TemporaryDirectory() as folder:
            path = Path(folder) / "duplicate-bom.xml"
            for xml in (data, data.replace(b"1.0", b"1.1", 1),
                        data.replace(b"utf-8", b"latin-1", 1)):
                with self.subTest(declaration=xml.splitlines()[0]):
                    if xml != data:
                        with self.assertRaisesRegex(ValueError, "declaration"):
                            tei.parse(BOM_UTF8 + xml)
                    invalid = BOM_UTF8 * 2 + xml
                    self.check_invalid_file(path, invalid)
                    with self.assertRaisesRegex(ValueError, "BOM"):
                        tei.parse(invalid)

    def test_inspect_is_read_only_and_atomic(self):
        with TemporaryDirectory() as folder:
            path = Path(folder) / "selection.xml"
            rows = self.rows[:2][::-1]
            data = tei.render(rows)
            path.write_bytes(data)
            result = self.inspect_file(path)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(result.stdout.decode(), "".join(
                catalog.format_passage(p) + "\n\n" for p in rows))
            conflict = self.inspect_file(path, "--output", path.with_suffix(".out"))
            self.assertNotEqual(conflict.returncode, 0)
            self.assertEqual(list(path.parent.iterdir()), [path])
            self.assertEqual(path.read_bytes(), data)
            self.check_invalid_file(path, data.replace(b"</TEI>", b""))

    def test_compare_catalog(self):
        command = [sys.executable, "-B", "-m", "casaubon.tei"]
        help_result = subprocess.run([*command, "--help"], cwd=ROOT, capture_output=True)
        self.assertIn(b"--compare-catalog", help_result.stdout)

        latin = self.by_id["nicaea-latin"]
        greek = self.by_id["nicaea-son"]
        changed = replace(latin, excerpt=latin.excerpt.replace("non factum", "factum"))
        unknown = replace(latin, id="trial-latin")
        edited = replace(greek, gloss=greek.gloss + "?", grants=greek.grants[::-1])
        source = ROOT / "sources" / "catalog.json"
        original = source.read_bytes()
        with TemporaryDirectory() as folder:
            path = Path(folder) / "selection.xml"
            for rows, errors in (
                ((latin, greek), ()),
                ((greek, changed), ("nicaea-latin", "excerpt")),
                ((unknown,), ("trial-latin", "unknown")),
                ((changed, edited), ("nicaea-latin", "excerpt", "nicaea-son", "gloss", "grants")),
            ):
                with self.subTest(errors=errors):
                    data = tei.render(rows)
                    path.write_bytes(data)
                    ordinary = self.inspect_file(path)
                    self.assertEqual(ordinary.returncode, 0, ordinary.stderr)
                    self.assertEqual(ordinary.stdout.decode(), "".join(
                        catalog.format_passage(p) + "\n\n" for p in rows))
                    result = self.inspect_file(path, "--compare-catalog")
                    if errors:
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, b"")
                        for fragment in (path.name, *errors):
                            self.assertIn(fragment.encode(), result.stderr)
                    else:
                        self.assertEqual(result.returncode, 0, result.stderr)
                        self.assertEqual(result.stdout, ordinary.stdout)
                    self.assertEqual(path.read_bytes(), data)
                    self.assertEqual(source.read_bytes(), original)
            output = path.with_suffix(".out")
            invalid = subprocess.run([*command, "--compare-catalog", "--output", output],
                                     cwd=ROOT, capture_output=True)
            self.assertEqual(invalid.returncode, 2)
            self.assertIn(b"--inspect", invalid.stderr)
            self.assertEqual(list(path.parent.iterdir()), [path])
