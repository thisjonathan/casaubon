"""Structural boundaries in Gregory of Nazianzus, Oration 30 (Mason, 1899).

Local oration-30 §§2, 4, 9, Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The comparison collapses whitespace in lines 957–959.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml
"""

import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration30DivisionTests(unittest.TestCase):
    def test_direct_paragraph_note_tails(self):
        self.assertTrue(hasattr(patristics, "note_tail_spans"))
        xml = patristics.ROOT / "tlg2022.tlg010.1st1K-grc1.xml"
        lines = xml.read_text(encoding="utf-8").splitlines()
        expected = " ".join(" ".join(lines[956:959]).split())
        spans = patristics.note_tail_spans("oration-30")
        self.assertEqual(spans, [("9", 43, 143)])
        ref, start, end = spans[0]
        sections = patristics.read_edition("oration-30")[2]
        self.assertEqual(sections[ref][start:end], expected)

        root = ET.parse(xml)
        for ref, tag in (("2", "note"), ("4", "lb")):
            with self.subTest(section=ref):
                nested = root.find(f".//{{*}}div[@n='{ref}']/{{*}}p/{{*}}note/{{*}}{tag}")
                self.assertIsNotNone(nested)
                self.assertTrue((nested.tail or "").strip())
                self.assertNotIn(ref, [section for section, _, _ in spans])
