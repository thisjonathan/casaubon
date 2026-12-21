"""Gregory of Nazianzus, Oration 28, local oration-28 §§1, 5, 28 (Mason, 1899).

Short unchanged excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
The reading view collapses whitespace within paragraphs and omits notes.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

from contextlib import redirect_stdout
import io
from pathlib import Path
import re
import unittest
from unittest.mock import patch
from xml.parsers import expat

from casaubon import patristics


XML = (Path(__file__).resolve().parents[1] / "sources" / "_texts" / "first1k"
       / "tlg2022.tlg008.1st1K-grc1.xml")


def chapter_paragraphs():
    chapters = []
    path = []
    fragments = []
    chapter = ["TEI", "text", "body", "div", "div"]
    paragraph = chapter + ["p"]

    def start(tag, attrs):
        path.append(tag)
        if path == chapter and attrs.get("subtype") == "chapter":
            chapters.append((attrs["n"], []))

    def characters(data):
        # In this edition the only children of p are notes and empty lb/pb.
        # After each closing event, character data belongs to p again.
        if path == paragraph:
            fragments.append(data)

    def end(tag):
        if path == paragraph:
            chapters[-1][1].append(re.sub(r"\s+", " ", "".join(fragments).strip()))
            fragments.clear()
        path.pop()

    parser = expat.ParserCreate()
    parser.StartElementHandler = start
    parser.CharacterDataHandler = characters
    parser.EndElementHandler = end
    parser.Parse(XML.read_bytes(), True)
    return chapters


class Oration28DivisionTests(unittest.TestCase):
    def assert_reading(self, chapters, sections):
        self.assertEqual(list(sections), [ref for ref, _ in chapters])
        for ref, paragraphs in chapters:
            self.assertEqual(sections[ref], "\n".join(paragraphs), f"§{ref}")

    def test_ordered_chapters_and_paragraphs(self):
        chapters = chapter_paragraphs()
        self.assertEqual([ref for ref, _ in chapters], [str(i) for i in range(1, 32)])
        self.assertEqual(sum(len(ps) for _, ps in chapters), 33)
        sections = patristics.read_edition("oration-28")[2]
        self.assert_reading(chapters, sections)
        breaks = [(ref, i) for ref, text in sections.items()
                  for i, char in enumerate(text) if char == "\n"]
        self.assertEqual(breaks, [("9", 1681), ("24", 1296)])

    def test_line_break_tail_and_variant_note(self):
        lines = XML.read_text(encoding="utf-8").splitlines()
        sections = patristics.read_edition("oration-28")[2]
        self.assertEqual(lines[163 - 1], '<lb n="5"/> παράδοξον.</p>')
        self.assertTrue(sections["1"].endswith(" παράδοξον."))
        self.assertIn('<note type="footnte">', lines[555 - 1])
        self.assertIn("of course indicates", lines[555 - 1])
        self.assertNotIn("of course indicates", sections["5"])

    def test_final_character_loss_escapes_count_and_search(self):
        title, urn, sections = patristics.read_edition("oration-28")
        chapters = chapter_paragraphs()
        self.assert_reading(chapters, sections)
        shortened = sections.copy()
        shortened["1"] = sections["1"][:-1]
        for reading in (sections, shortened):
            self.assertEqual(sum(len(s.splitlines()) for s in reading.values()), 33)
            out = io.StringIO()
            with patch.object(patristics, "read_edition", return_value=(title, urn, reading)):
                with redirect_stdout(out):
                    patristics.main(["oration-28", "--search", "ἐκπορεύεται"])
            self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[28] {sections['28']}\n")
        with self.assertRaisesRegex(AssertionError, "§1"):
            self.assert_reading(chapters, shortened)

    def test_each_paragraph_break_rejects_a_space(self):
        chapters = chapter_paragraphs()
        sections = patristics.read_edition("oration-28")[2]
        self.assert_reading(chapters, sections)
        for ref, offset in (("9", 1681), ("24", 1296)):
            with self.subTest(ref=ref, offset=offset):
                text = sections[ref]
                self.assertEqual(text[offset], "\n")
                flattened = sections.copy()
                flattened[ref] = text[:offset] + " " + text[offset + 1:]
                with self.assertRaisesRegex(AssertionError, f"§{ref}"):
                    self.assert_reading(chapters, flattened)
