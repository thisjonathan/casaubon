"""Printed pages in Gregory of Nazianzus, Oration 28 (Mason, 1899).

The search term from §28 is accent-folded. Open Greek and Latin,
First1KGreek, CC BY-SA 4.0.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg008/tlg2022.tlg008.1st1K-grc1.xml
"""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
import unittest
from xml.parsers import expat

from casaubon import patristics


XML = (Path(__file__).resolve().parents[1] / "sources" / "_texts" / "first1k"
       / "tlg2022.tlg008.1st1K-grc1.xml")


def xml_pages():
    """Assign each visible character to its preceding milestone in document order."""
    pages = {}
    sections = {}
    path = []
    paragraph = ["TEI", "text", "body", "div", "div", "p"]
    page = ref = None
    ordinal = 0
    pending_space = False

    def start(tag, attrs):
        nonlocal page, ref, ordinal, pending_space
        path.append(tag)
        if tag == "pb":
            page = int(attrs["n"])
            pages[page] = []
        elif path == paragraph[:-1]:
            ref = attrs["n"]
            sections[ref] = []
            ordinal = 0
        elif path == paragraph:
            if ordinal:
                sections[ref].append("\n")
            ordinal += 1
            pending_space = False

    def characters(data):
        nonlocal pending_space
        # Only direct p text is visible here. Expat resumes it after notes.
        if path != paragraph:
            return
        text = sections[ref]
        rows = pages[page]
        for char in data:
            if char.isspace():
                pending_space = bool(text) and text[-1] != "\n"
                continue
            if pending_space:
                text.append(" ")
                pending_space = False
            if not rows or rows[-1][:2] != [ref, ordinal]:
                rows.append([ref, ordinal, len(text), None])
            text.append(char)
            rows[-1][3] = len(text)

    parser = expat.ParserCreate()
    parser.StartElementHandler = start
    parser.EndElementHandler = lambda tag: path.pop()
    parser.CharacterDataHandler = characters
    parser.Parse(XML.read_bytes(), True)
    return pages, {ref: "".join(chars) for ref, chars in sections.items()}


class Oration28LocatorTests(unittest.TestCase):
    def test_chapter_and_printed_page(self):
        self.assertTrue(hasattr(patristics, "oration_28_page"))
        self.assertEqual(patristics.oration_28_page(28), [("5", 1, 46, 800)])
        title, urn, sections = patristics.read_edition("oration-28")
        out = StringIO()
        with redirect_stdout(out):
            patristics.main(["oration-28", "28"])
        self.assertEqual(out.getvalue(), f"{title}\n{urn}\n\n[28] {sections['28']}\n")

        rows = patristics.oration_28_page(65)
        self.assertEqual(rows, [("28", 1, 318, 1341)])
        result = patristics.concordance("εκπορευεται", edition="oration-28", limit=1, width=11)
        self.assertFalse(result["truncated"])
        hit, = result["hits"]
        self.assertEqual((hit["reference"], hit["start"], hit["end"]), ("28", 963, 974))
        self.assertTrue(rows[0][2] <= hit["start"] < hit["end"] <= rows[0][3])

    def test_no_page_fallback(self):
        out, err = StringIO(), StringIO()
        with redirect_stdout(out), redirect_stderr(err), self.assertRaises(SystemExit) as error:
            patristics.main(["oration-28", "65"])
        self.assertEqual(error.exception.code, 2)
        self.assertEqual(out.getvalue(), "")
        self.assertIn("No section 65 in oration-28.", err.getvalue())

    def test_chapter_and_paragraph_boundaries(self):
        self.assertTrue(hasattr(patristics, "oration_28_page"))
        # The milestone for 35 follows the last paragraph inside §8.
        self.assertEqual(patristics.oration_28_page(35), [("9", 1, 0, 741)])
        self.assertEqual(patristics.oration_28_page(36), [
            ("9", 1, 742, 1681), ("9", 2, 1682, 1706), ("10", 1, 0, 13),
        ])

    def test_absent_pages(self):
        self.assertTrue(hasattr(patristics, "oration_28_page"))
        for page in (20, 73):
            with self.subTest(page=page), self.assertRaisesRegex(ValueError, f"No page {page}"):
                patristics.oration_28_page(page)
        with self.assertRaisesRegex(ValueError, "integer"):
            patristics.oration_28_page(28.0)

    def test_all_printed_pages(self):
        self.assertTrue(hasattr(patristics, "oration_28_page"))
        pages, sections = xml_pages()
        self.assertEqual(list(pages), list(range(21, 73)))
        self.assertEqual(sum(map(len, pages.values())), 81)
        self.assertEqual(patristics.read_edition("oration-28")[2], sections)
        for page, rows in pages.items():
            with self.subTest(page=page):
                self.assertEqual(patristics.oration_28_page(page), list(map(tuple, rows)))
