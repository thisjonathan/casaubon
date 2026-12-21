"""Gregory of Nazianzus, Oration 27, local oration-27 §9 (Mason, 1899).

Unchanged numeral from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The reading view collapses whitespace within paragraphs.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
import io
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics


class Oration27DivisionTests(unittest.TestCase):
    def missing_section(self, edition, reference):
        out = io.StringIO()
        err = io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as exit_status:
            patristics.main([edition, reference])
        self.assertEqual(exit_status.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
        return err.getvalue().splitlines()[-1]

    def test_missing_ten_points_to_inline_numeral(self):
        diagnostic = self.missing_section("oration-27", "10")
        self.assertIn("No section 10 in oration-27.", diagnostic)
        self.assertIn("“10.” appears inline in the second paragraph of section 9.", diagnostic)

    def test_all_sections_match_encoded_paragraphs(self):
        xml = ET.parse(patristics.ROOT / "tlg2022.tlg007.1st1K-grc1.xml")
        chapters = xml.findall(".//{*}body/{*}div/{*}div[@subtype='chapter']")
        sections = patristics.read_edition("oration-27")[2]
        self.assertEqual(list(sections), [chapter.attrib["n"] for chapter in chapters])
        for chapter in chapters:
            ref = chapter.attrib["n"]
            with self.subTest(reference=ref):
                # Keep text following each footnote, including the prose in §9.
                for note in chapter.findall(".//{*}note"):
                    tail = note.tail
                    note.clear()
                    note.tail = tail
                paragraphs = [" ".join("".join(p.itertext()).split())
                              for p in chapter.findall("{*}p")]
                self.assertEqual(sections[ref], "\n".join(paragraphs))

    def test_section_nine_and_search(self):
        title, urn, sections = patristics.read_edition("oration-27")
        self.assertEqual(list(sections), [str(n) for n in range(1, 10)])
        paragraphs = sections["9"].split("\n")
        self.assertEqual([len(p) for p in paragraphs], [847, 1497])
        self.assertEqual(paragraphs[1][217:220], "10.")
        for args in (["9"], ["--search", "10."]):
            with self.subTest(args=args):
                out = io.StringIO()
                with redirect_stdout(out):
                    patristics.main(["oration-27", *args])
                self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[9] {sections['9']}\n")

    def test_other_missing_sections_keep_the_ordinary_error(self):
        for edition, reference in (("oration-27", "11"), ("flacillus", "10")):
            with self.subTest(edition=edition, reference=reference):
                diagnostic = self.missing_section(edition, reference)
                self.assertTrue(diagnostic.endswith(f"No section {reference} in {edition}."))
