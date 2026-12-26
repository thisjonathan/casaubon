"""Section references and facsimile milestones in On the Incarnation."""

from contextlib import redirect_stdout
from inspect import signature
from io import StringIO
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics


class IncarnationLocatorTests(unittest.TestCase):
    def test_occupied_facsimiles(self):
        self.assertTrue(hasattr(patristics, "incarnation_locator"))
        locate = patristics.incarnation_locator
        self.assertIn("include_occupied", signature(locate).parameters)
        for ref, occupied in (
            ("10.0", ("552464779_0029",)),
            ("10.2", ("552464779_0029", "552464779_0030")),
            ("11.7", ("552464779_0032",)),
            ("12.5", ("552464779_0033", "552464779_0034")),
        ):
            with self.subTest(ref=ref):
                self.assertEqual(locate(ref, include_occupied=True), (*locate(ref), occupied))
        for ref in ("10.7", "11:7", "11/7"):
            with self.assertRaisesRegex(ValueError, "No section"):
                locate(ref, include_occupied=True)

    def test_exact_section(self):
        self.assertTrue(hasattr(patristics, "incarnation_locator"))
        locate = patristics.incarnation_locator
        self.assertEqual(locate("10.0"), (
            "urn:cts:greekLit:tlg2035.tlg002.1st1K-grc1:10.0", "552464779_0029", ()))
        for ref in ("10.7", "10"):
            with self.assertRaisesRegex(ValueError, "No section"):
                locate(ref)
        with patch.object(patristics.Path, "read_bytes", return_value=b"<TEI/>"):
            with self.assertRaisesRegex(ValueError, "Unexpected bytes"):
                locate("10.0")

    def test_terminal_coincident_and_quoted_breaks(self):
        self.assertTrue(hasattr(patristics, "incarnation_locator"))
        locate = patristics.incarnation_locator
        self.assertEqual(len(patristics.read_edition("incarnation")[2]["11.7"]), 256)
        self.assertEqual(locate("11.7")[1:], ("552464779_0032", ((256, "552464779_0033"),)))
        self.assertEqual(locate("12.5")[1:], (
            "552464779_0033", ((326, "552464779_0033"), (326, "552464779_0034"))))
        self.assertEqual(locate("10.2")[2], ((479, "552464779_0030"),))
        self.assertIn((386, 546), patristics.quotation_spans("incarnation", "10.2"))

    def test_all_sections_and_display(self):
        self.assertTrue(hasattr(patristics, "incarnation_locator"))
        xml = ET.parse(patristics.ROOT / "tlg2035.tlg002.1st1K-grc1.xml")
        edition = xml.find(".//{*}body/{*}div")
        urn = edition.attrib["n"]
        opening, = edition.findall("{*}pb")
        current = opening.attrib["facs"]
        self.assertEqual(current, "552464779_0016")
        readings = {}
        count = 0
        for chapter in edition.findall("{*}div"):
            for section in chapter.findall("{*}div"):
                ref = chapter.attrib["n"] + "." + section.attrib["n"]
                paragraph, = section.findall("{*}p")
                inherited = current
                events = []
                # A NUL cannot occur in XML. Insert one at each empty milestone
                # in this private tree to split even nested quotation text.
                breaks = paragraph.findall(".//{*}pb")
                for marker in breaks:
                    self.assertIsNone(marker.text)
                    marker.text = "\0"
                chunks = "".join(paragraph.itertext()).split("\0")
                prefix = chunks[0]
                for marker, tail in zip(breaks, chunks[1:], strict=True):
                    current = marker.attrib["facs"]
                    events.append((len(" ".join(prefix.split())), current))
                    prefix += tail
                readings[ref] = " ".join(prefix.split())
                count += len(events)
                self.assertEqual(patristics.incarnation_locator(ref),
                                 (f"{urn}:{ref}", inherited, tuple(events)), ref)
        self.assertEqual((len(readings), count), (331, 86))
        self.assertEqual(len(xml.findall(".//{*}pb")), count + 1)
        title = xml.findtext(".//{*}titleStmt/{*}title")
        self.assertEqual(patristics.read_edition("incarnation"), (title, urn, readings))
        with redirect_stdout(StringIO()) as output:
            patristics.main(["incarnation"])
        display = "".join(f"\n[{ref}] {text}\n" for ref, text in readings.items())
        self.assertEqual(output.getvalue(), f"{title}\n{urn}\n" + display)
