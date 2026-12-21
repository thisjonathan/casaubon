"""Quotation boundaries in Eusebius, Against Marcellus, Klostermann (1906).

Local marcellus 2.2.41, short unchanged label from Open Greek and Latin,
First1KGreek, CC BY-SA 4.0. Reading text collapses paragraph whitespace.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml
"""

from contextlib import redirect_stdout
import inspect
import io
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


def normalized(text):
    return re.sub(r"\s+", " ", text.strip())


def reconstruct(section):
    # In this witness all quotes are immediate paragraph children. Measure
    # the prefix through each closing tag before adding the child's tail.
    lines, spans = [], []
    offset = 0
    for paragraph in section.findall("{*}p"):
        prefix = paragraph.text or ""
        for child in paragraph:
            content = "".join(child.itertext())
            prefix += content
            if child.tag == "{http://www.tei-c.org/ns/1.0}quote":
                end = offset + len(normalized(prefix))
                spans.append((end - len(normalized(content)), end))
            prefix += child.tail or ""
        lines.append(normalized("".join(paragraph.itertext())))
        offset += len(lines[-1]) + 1
    return "\n".join(lines), spans


class MarcellusDivisionTests(unittest.TestCase):
    def spans_with_rend(self, key, ref):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        self.assertIn("include_rend", inspect.signature(patristics.quotation_spans).parameters)
        return patristics.quotation_spans(key, ref, include_rend=True)

    def test_period_outside_quote_preserves_reading(self):
        self.assertEqual(self.spans_with_rend("marcellus", "2.2.41"),
                         [(36, 489, "blockquote")])
        original = patristics.read_edition("marcellus")
        title, body = patristics._load_edition("marcellus")
        quote = body.find("./{*}div[@n='2']/{*}div[@n='2']/{*}div[@n='41']/{*}p/{*}quote")
        # The final period follows the page break inside the quotation.
        page = quote.find("{*}pb")
        self.assertTrue(page.tail.endswith("."))
        page.tail = page.tail[:-1]
        quote.tail = "." + quote.tail
        with patch.object(patristics, "_load_edition", return_value=(title, body)):
            self.assertEqual(patristics.read_edition("marcellus"), original)
            self.assertEqual(self.spans_with_rend("marcellus", "2.2.41"),
                             [(36, 488, "blockquote")])
            self.assertEqual(patristics.quotation_spans("marcellus", "2.2.41"), [(36, 488)])

    def test_rend_uses_pinned_edition(self):
        self.assertEqual(self.spans_with_rend("flacillus", "1"), [(523, 559, "blockquote")])
        with patch.object(patristics.Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                self.spans_with_rend("marcellus", "2.2.41")

    def test_quotation_boundaries(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        spans = patristics.quotation_spans("marcellus", "2.2.41")
        self.assertEqual(spans, [(36, 489)])
        text = patristics.read_edition("marcellus")[2]["2.2.41"]
        start, end = spans[0]
        self.assertTrue(text[start:end].startswith("(Nr. 34)"))
        self.assertEqual(text[end - 1], ".")
        self.assertEqual(patristics.quotation_spans("marcellus", "1.2.24"),
                         [(24, 135), (178, 222)])
        self.assertEqual(patristics.quotation_spans("marcellus", "2.2.42"), [])
        with self.assertRaisesRegex(ValueError, "No section"):
            patristics.quotation_spans("marcellus", "2.2.99")

    def test_repeated_text_after_a_paragraph_break(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        body = ET.fromstring(
            '<div xmlns="http://www.tei-c.org/ns/1.0" n="urn:test"><div n="1">'
            '<p>a\u0301b <note><quote>hidden</quote></note></p>'
            '<p> a\u0301b <quote> a\u0301<del>x</del>b </quote><quote>a\u0301b</quote>!</p>'
            '</div></div>'
        )
        with patch.object(patristics, "_load_edition", return_value=("Test", body)):
            self.assertEqual(patristics.read_edition("test")[2]["1"], "a\u0301b\na\u0301b a\u0301b a\u0301b!")
            self.assertEqual(patristics.quotation_spans("test", "1"), [(8, 11), (12, 15)])
            self.assertEqual(self.spans_with_rend("test", "1"), [(8, 11, None), (12, 15, None)])

    def test_all_sections_and_display(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        xml = ET.parse(patristics.ROOT / "tlg2018.tlg007.1st1K-grc1.xml")
        edition = xml.find(".//{*}body/{*}div")
        title, urn, readings = patristics.read_edition("marcellus")
        self.assertEqual(title, xml.findtext(".//{*}titleStmt/{*}title"))
        self.assertEqual(urn, edition.get("n"))
        expected = {}
        count = 0
        quoted_sections = 0
        for book in edition.findall("{*}div"):
            for chapter in book.findall("{*}div"):
                for section in chapter.findall("{*}div"):
                    ref = ".".join(node.get("n") for node in (book, chapter, section))
                    expected[ref], spans = reconstruct(section)
                    self.assertEqual(patristics.quotation_spans("marcellus", ref), spans, ref)
                    quotes = section.findall("{*}p/{*}quote")
                    detailed = [(a, b, q.get("rend")) for (a, b), q in zip(spans, quotes, strict=True)]
                    self.assertEqual(self.spans_with_rend("marcellus", ref), detailed, ref)
                    if quotes:
                        quoted_sections += 1
                    if ref == "2.2.41":
                        tail = section.find("{*}p/{*}quote").tail
                        self.assertEqual(readings[ref][489:].strip(), normalized(tail))
                    count += len(spans)
        self.assertEqual((len(expected), count), (284, 186))
        self.assertEqual(quoted_sections, 155)
        self.assertEqual(sum(t.count("\n") for t in expected.values()), 9)
        self.assertEqual(list(readings.items()), list(expected.items()))
        out = io.StringIO()
        with redirect_stdout(out):
            patristics.main(["marcellus"])
        display = "".join(f"\n[{ref}] {text}\n" for ref, text in expected.items())
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n" + display)
