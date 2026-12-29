"""Follow the theory paper from the two passages to the limits of replacement."""
import json
import re
import unittest
from itertools import product

from casaubon import reception
from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


class TheoryRoutes(unittest.TestCase):
    def test_partial_response_messages(self):
        works = ("op8", "op7", "pyrrhus", "op9")
        self.assertEqual(set(reception.acts()), set(works))
        readers = {"A": set(), "B": {"essential-is-human"}, "C": {"power-as-referent"}}
        offers = (set(), {"essential-is-divine"})

        def answer(permissions):
            return tuple(reception.read(work, bridges=permissions, trial=True)["divine-referent"]
                         for work in works)

        rows = {}
        for name, initial in readers.items():
            rows[name] = {0: answer(initial | offers[0])}
            if name == "B":
                with self.assertRaisesRegex(ValueError, "at most one reading"):
                    answer(initial | offers[1])
            else:
                rows[name][1] = answer(initial | offers[1])

        baseline = ("open", "open", "supported", "supported")
        for row in rows.values():
            self.assertEqual(row[0], baseline)
        differences = {w: (a, c) for w, a, c in zip(works, rows["A"][1], rows["C"][1])
                       if a != c}
        self.assertEqual(differences, {"op7": ("open", "supported")})

        def minimum(report_domain):
            for size in range(1, len(rows) + 1):
                for messages in product(range(size), repeat=len(rows)):
                    table = {}
                    for message, row in zip(messages, rows.values()):
                        for offer in range(len(offers)):
                            if offer in row or report_domain:
                                table.setdefault((message, offer), set()).add(row.get(offer))
                    if all(len(values) == 1 for values in table.values()):
                        return size

        self.assertEqual(minimum(report_domain=False), 2)
        self.assertEqual(minimum(report_domain=True), 3)

    def test_response_bound_reaches_historical_comparison(self):
        paper = ROOT / "docs/research/theory.md"
        self.assertTrue(paper.is_file())
        text = paper.read_text(encoding="utf-8")
        sections = dict(headings(text))
        start = "what-if-a-reader-cannot-accept-a-test"
        end = "what-if-the-inference-itself-is-in-dispute"
        self.assertIn(start, sections)
        self.assertIn(end, sections)
        page = "../history/command-and-touch.md"
        anchor = "can-a-third-reader-vouch-for-agreement"
        self.assertIn(f"]({page}#{anchor})", text[sections[start]:sections[end]])
        destination = paper.parent / page
        self.assertTrue(destination.is_file())
        self.assertIn(anchor, dict(headings(destination.read_text(encoding="utf-8"))))

    def test_opening_routes_from_cyril_and_gregory(self):
        paper = ROOT / "docs/research/theory.md"
        self.assertTrue(paper.is_file())
        text = paper.read_text(encoding="utf-8")
        sections = dict(headings(text))
        pooling = "which-distinctions-between-presentations-matter-under-which-operations"
        self.assertIn(pooling, sections)
        links = re.findall(r"\]\(([^)]+)\)", text[:sections[pooling]])
        for anchor in (
            pooling,
            "when-is-a-particular-comparison-safe",
            "what-if-the-inference-itself-is-in-dispute",
            "one-theorem-about-all-selections",
        ):
            with self.subTest(anchor=anchor):
                self.assertIn("#" + anchor, links)
                self.assertIn(anchor, sections)

        catalog = paper.parent / "../../sources/catalog.json"
        self.assertTrue(catalog.is_file())
        source = catalog.read_text(encoding="utf-8")
        lines = source.splitlines()
        passages = []
        for link in links:
            match = re.fullmatch(r"\.\./\.\./sources/catalog\.json#L(\d+)-L(\d+)", link)
            if match:
                start, end = map(int, match.groups())
                self.assertTrue(1 <= start <= end <= len(lines))
                passages.append("\n".join(lines[start - 1:end]))
        entries = {entry["id"]: entry for entry in json.loads(source)}
        for key in ("cyril-cross", "gregory-passion"):
            with self.subTest(passage=key):
                self.assertIn(key, entries)
                self.assertTrue(any(entries[key]["excerpt"] in p for p in passages), key)
