"""Printed pages and chapters of Athanasius, Against the Arians II (Bright, 1884)."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics


class AriansTwoLocatorTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "arians_2_page"))
        self.page = patristics.arians_2_page

    def test_page_and_chapter_73(self):
        self.assertEqual(self.page(73), [
            ("4", 2765, 2870), ("5", 0, 1772), ("6", 0, 175)])
        title, urn, chapters = patristics.read_edition("arians-2")
        with redirect_stdout(StringIO()) as out:
            patristics.main(["arians-2", "73"])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[73] {chapters['73']}\n")

    def test_page_boundaries(self):
        self.assertEqual(self.page(68), [("1", 0, 1426)])
        self.assertEqual(self.page(83), [("14", 1536, 2767), ("15", 0, 881)])
        self.assertEqual(self.page(84), [("16", 0, 2124)])
        self.assertEqual(self.page(138)[-1], ("68", 0, 1286))
        self.assertEqual(self.page(139)[0], ("68", 1287, 2075))
        for page in (67, 154, "73", 73.0, True):
            with self.subTest(page=page), self.assertRaises(ValueError):
                self.page(page)

    def test_all_pages_against_xml(self):
        path = Path(__file__).resolve().parents[1] / "sources" / "_texts" / "first1k"
        root = ET.parse(path / "tlg2035.tlg131.1st1K-grc1.xml")
        tei = "{http://www.tei-c.org/ns/1.0}"
        body = root.find(".//{*}body/{*}div")
        chapters = patristics.read_edition("arians-2")[2]
        expected = {}
        for node in body:
            if node.tag == tei + "pb":
                page = int(node.attrib["n"])
            elif node.tag == tei + "div":
                ref = node.attrib["n"]
                paragraph, = node.findall("{*}p")
                # Each inline child is a break or a marginal note. Keep
                # tails, discarding the entire note including any deletion.
                chunks = {page: paragraph.text or ""}
                for child in paragraph:
                    if child.tag == tei + "pb":
                        page = int(child.attrib["n"])
                        chunks[page] = ""
                    else:
                        self.assertEqual(child.tag, tei + "note")
                        self.assertEqual(child.get("type"), "marginal")
                    chunks[page] += child.tail or ""
                pieces = []
                start = 0
                for number, raw in chunks.items():
                    piece = " ".join(raw.split())
                    pieces.append(piece)
                    end = start + len(piece)
                    expected.setdefault(number, []).append((ref, start, end))
                    start = end + 1
                self.assertEqual(" ".join(pieces), chapters[ref])

        self.assertEqual(list(expected), list(range(68, 154)))
        self.assertEqual(sum(map(len, expected.values())), 164)
        for number, rows in expected.items():
            with self.subTest(page=number):
                self.assertEqual(self.page(number), rows)
