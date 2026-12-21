"""Eusebius, Letter to Flacillus, local flacillus 1 (Klostermann, 1906).

Unchanged short label from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The reading view collapses whitespace within paragraphs.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg008/tlg2018.tlg008.1st1K-grc1.xml
"""

from contextlib import redirect_stdout
from hashlib import sha256
import inspect
import io
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class FlacillusDivisionTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        self.assertIn("include_labels", inspect.signature(patristics.quotation_spans).parameters)

    def test_letter_and_commentary(self):
        xml = ET.parse(patristics.ROOT / "tlg2018.tlg008.1st1K-grc1.xml")
        edition = xml.find(".//{*}body/{*}div")
        first, last = edition.findall("./{*}div[@n='1']/{*}p")
        page, quote = first
        self.assertEqual(page.get("n"), "48v")
        self.assertTrue(first.text.endswith(" ") and page.tail.startswith(" "))
        text = "\n".join(" ".join("".join(p.itertext()).split()) for p in (first, last))
        title = xml.findtext(".//{*}titleStmt/{*}title")
        urn = edition.get("n")
        self.assertEqual(patristics.read_edition("flacillus"), (title, urn, {"1": text}))
        self.assertEqual(len(text), 1101)
        self.assertEqual(sha256(text.encode("utf-8")).hexdigest(),
                         "cb5e1220b14d0011a2545a5687b99d50ebc9fe468e6de187483dbc0fd40c4d02")
        self.assertEqual(text[317:523], " " + page.tail.lstrip())
        self.assertEqual(text[1040:], "\n" + last.text)
        spans = patristics.quotation_spans("flacillus", "1", include_labels=True)
        self.assertEqual(spans, [(523, 559, ((523, 532),))])
        self.assertEqual(patristics.quotation_spans("flacillus", "1"), [(523, 559)])
        self.assertEqual(text[523:532], quote.findtext("{*}label"))
        self.assertEqual(text[523:559], "".join(quote.itertext()))
        self.assertEqual(text[559:1040], quote.tail)
        hits = patristics.concordance("(Nr. 115)")["hits"]
        self.assertEqual([(h["edition"], h["reference"], h["start"], h["end"]) for h in hits],
                         [("flacillus", "1", 523, 532)])
        for args in (["flacillus"], ["flacillus", "1"], ["flacillus", "--search", "(Nr. 115)"]):
            out = io.StringIO()
            with redirect_stdout(out):
                patristics.main(args)
            self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[1] {text}\n")

    def reading(self, paragraphs):
        body = ET.fromstring(
            f'<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test">'
            f'<div n="1">{paragraphs}</div></div>'
        )
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            text = patristics.read_edition("test")[2]["1"]
            return text, patristics.quotation_spans("test", "1", include_labels=True)

    def test_same_reading_different_boundaries(self):
        self.assertEqual(self.reading("<p><quote>a</quote>b</p>"), ("ab", [(0, 1, ())]))
        self.assertEqual(self.reading("<p><quote>ab</quote></p>"), ("ab", [(0, 2, ())]))
        self.assertEqual(self.reading("<p><quote>a</quote>c</p>"), ("ac", [(0, 1, ())]))
        self.assertEqual(self.reading("<p><quote><label>a</label>b</quote></p>"),
                         ("ab", [(0, 2, ((0, 1),))]))

    def test_label_after_page_and_paragraph_breaks(self):
        self.assertEqual(self.reading(
            "<p>a <pb/> b</p><p><label>a</label> <quote><label> a </label>"
            "<note><label>x</label></note>b<label>c</label></quote>d</p>"),
            ("a b\na a bcd", [(6, 10, ((6, 7), (9, 10)))]))

    def test_labels_with_rend_and_digest_check(self):
        self.assertEqual(patristics.quotation_spans("flacillus", "1", include_rend=True,
                                                   include_labels=True),
                         [(523, 559, "blockquote", ((523, 532),))])
        with patch.object(patristics.Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.quotation_spans("flacillus", "1", include_labels=True)
