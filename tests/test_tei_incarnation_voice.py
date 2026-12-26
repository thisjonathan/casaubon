"""TEI q and quote mark passages without identifying their speakers."""

from collections import Counter
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


def reconstruct(paragraph):
    # In this edition every q is a paragraph child. Internal page-break
    # tails belong to its content, but its own tail resumes the prose.
    prefix = paragraph.text or ""
    spans = []
    for child in paragraph:
        content = "".join(child.itertext())
        prefix += content
        if child.tag == "{http://www.tei-c.org/ns/1.0}q":
            end = len(" ".join(prefix.split()))
            spans.append((end - len(" ".join(content.split())), end))
        prefix += child.tail or ""
    return spans


class IncarnationVoiceTests(unittest.TestCase):
    def test_marked_and_unmarked_sections(self):
        self.assertEqual(patristics.quotation_spans("incarnation", "53.4"), [(327, 366)])
        self.assertEqual(patristics.quotation_spans("incarnation", "1.1"), [])

    def test_all_marked_passages(self):
        xml = ET.parse(patristics.ROOT / "tlg2035.tlg002.1st1K-grc1.xml")
        edition = xml.find(".//{*}body/{*}div")
        readings = patristics.read_edition("incarnation")[2]
        self.assertEqual(len(edition.findall(".//{*}q/{*}pb")), 8)
        expected = {}
        for chapter in edition.findall("{*}div"):
            for section in chapter.findall("{*}div"):
                ref = chapter.get("n") + "." + section.get("n")
                paragraph, = section.findall("{*}p")
                text = " ".join("".join(paragraph.itertext()).split())
                self.assertEqual(readings[ref], text, ref)
                expected[ref] = reconstruct(paragraph)

        self.assertEqual(len(expected), 331)
        self.assertEqual(list(readings), list(expected))
        self.assertEqual(sum(map(len, expected.values())), 75)
        self.assertEqual(Counter(map(len, expected.values())), {0: 278, 1: 36, 2: 12, 3: 5})
        for ref, spans in expected.items():
            with self.subTest(ref=ref):
                self.assertEqual(patristics.quotation_spans("incarnation", ref), spans)

    def test_same_reading_different_markup(self):
        for markup, expected in [
            ("<q>x</q>", [(0, 1)]),
            ("<quote>x</quote>", [(0, 1)]),
            ("x", []),
            ("<note><q>a</q></note>x<del><quote>b</quote></del>", []),
            ("<q><note>a</note>x<del>b</del></q>", [(0, 1)]),
        ]:
            body = ET.fromstring(
                '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test">'
                f'<div n="1"><p>{markup}</p></div></div>')
            with self.subTest(markup=markup), patch.object(
                    patristics, "_load_edition", return_value=("Test", body)):
                self.assertEqual(patristics.read_edition("test")[2], {"1": "x"})
                self.assertEqual(patristics.quotation_spans("test", "1"), expected)
