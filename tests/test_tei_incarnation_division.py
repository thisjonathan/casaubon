"""Athanasius, On the Incarnation, local incarnation §§14.2 and 35.6.

Short unchanged excerpts from Robertson (1893), Open Greek and Latin,
First1KGreek, CC BY-SA 4.0. The reader collapses paragraph whitespace.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml
"""

from contextlib import redirect_stdout
import io
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class IncarnationDivisionTests(unittest.TestCase):
    def test_quotation_boundaries(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        spans = patristics.quotation_spans("incarnation", "35.6")
        self.assertEqual(spans, [(188, 193), (206, 279)])
        readings = patristics.read_edition("incarnation")[2]
        self.assertEqual(readings["35.6"][193:206], " γάρ, φησιν, ")
        spans = patristics.quotation_spans("incarnation", "10.2")
        self.assertEqual(spans, [(123, 333), (386, 546)])
        xml = ET.parse(patristics.ROOT / "tlg2035.tlg002.1st1K-grc1.xml")
        second = xml.find(".//{*}div[@n='10']/{*}div[@n='2']/{*}p/{*}q[2]")
        start, end = spans[1]
        self.assertEqual(readings["10.2"][start:end], " ".join("".join(second.itertext()).split()))
        self.assertEqual(readings["10.2"][end - 66:end], second.find("{*}pb").tail.strip())
        self.assertEqual(patristics.quotation_spans("incarnation", "14.2"),
                         [(245, 282), (317, 339)])
        self.assertIn("εἰκὼν ὦν τοῦ Πατρός", readings["14.2"][:245])
        self.assertEqual(len(readings["10.0"]), 71)
        self.assertEqual(patristics.quotation_spans("incarnation", "10.0"), [])
        self.assertEqual(patristics.quotation_spans("incarnation", "1.1"), [])

    def test_reading_and_display(self):
        self.assertTrue(hasattr(patristics, "quotation_spans"))
        xml = ET.parse(patristics.ROOT / "tlg2035.tlg002.1st1K-grc1.xml")
        edition = xml.find(".//{*}body/{*}div")
        expected = {}
        for chapter in edition.findall("{*}div"):
            for section in chapter.findall("{*}div"):
                ref = chapter.get("n") + "." + section.get("n")
                paragraph, = section.findall("{*}p")
                expected[ref] = " ".join("".join(paragraph.itertext()).split())
        title, urn, readings = patristics.read_edition("incarnation")
        self.assertEqual(title, xml.findtext(".//{*}titleStmt/{*}title"))
        self.assertEqual(urn, edition.get("n"))
        self.assertEqual(len(expected), 331)
        self.assertEqual(list(readings.items()), list(expected.items()))
        out = io.StringIO()
        with redirect_stdout(out):
            patristics.main(["incarnation"])
        display = "".join(f"\n[{ref}] {text}\n" for ref, text in expected.items())
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n" + display)
        with patch.object(patristics.Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                patristics.quotation_spans("incarnation", "35.6")
