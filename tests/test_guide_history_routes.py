"""Follow the local links in the historical essays guide."""
from pathlib import Path
import re
import unittest

from casaubon import patristics


HISTORY = Path(__file__).resolve().parents[1] / "docs/history"


def anchors(text):
    for title in re.findall(r"^#+ +(.+)$", text, re.MULTILINE):
        yield re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


class HistoryRoutes(unittest.TestCase):
    def setUp(self):
        guide = HISTORY / "README.md"
        self.assertTrue(guide.is_file())
        self.text = guide.read_text(encoding="utf-8")
        self.links = set(re.findall(r"\]\(([^)]+)\)", self.text))

    def test_sculptor_to_greek_and_two_readings(self):
        edition = patristics.ROOT / patristics.editions()["marcellus"]["file"]
        self.assertTrue(edition.is_file())
        lines = edition.read_text(encoding="utf-8").splitlines()
        # Locate both invitations independently of the guide's line number.
        hits = [i for i, line in enumerate(lines, 1)
                if "ἄγε ποιήσωμεν" in line and "»ποιήσωμεν ἄνθρωπον«" in line]
        self.assertEqual(len(hits), 1)
        greek = f"../../sources/_texts/first1k/{edition.name}#L"
        self.assertIn(f"{greek}{hits[0]}", self.links)
        self.assertIn("divine-plurals.md#the-sculptors-self-address", self.links)
        self.assertIn("two-speakers.md#where-the-quotation-begins", self.links)

        # The critic names Marcellus outside the quotation.
        comments = [i for i, line in enumerate(lines, 1)
                    if "</quote> διὰ τοσούτων Μάρκελλος" in line]
        self.assertEqual(len(comments), 1)
        self.assertIn(f"{greek}{comments[0]}", {link.partition("-L")[0] for link in self.links})

    def test_essay_index_and_incoming_routes(self):
        essays = {p.name for p in HISTORY.glob("*.md") if p.name != "README.md"}
        self.assertFalse(essays - {link.split("#")[0] for link in self.links})
        for link in self.links:
            if "://" in link:
                continue
            with self.subTest(link=link):
                name, _, fragment = link.partition("#")
                path = HISTORY / name
                self.assertTrue(path.is_file())
                if fragment and path.suffix == ".md":
                    self.assertIn(fragment, set(anchors(path.read_text(encoding="utf-8"))))
                elif fragment:
                    self.assertRegex(fragment, r"^L\d+(-L\d+)?$")
                    numbers = [int(n) for n in re.findall(r"\d+", fragment)]
                    self.assertTrue(1 <= numbers[0] <= numbers[-1])
                    self.assertLessEqual(numbers[-1], len(path.read_text(encoding="utf-8").splitlines()))
        self.assertLessEqual({
            "how-readers-made-arguments-out-of-texts",
            "why-would-one-maker-say-let-us",
            "what-counts-as-a-witness",
            "how-far-does-a-quotation-carry",
            "does-a-change-of-question-change-the-reading",
        }, set(anchors(self.text)))
