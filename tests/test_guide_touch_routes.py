"""Follow the hand from the project guide to the evidence and its limits."""
from pathlib import Path
import re
import unittest

from tests.test_guide_history_routes import anchors


ROOT = Path(__file__).resolve().parents[1]


def links(text):
    return set(re.findall(r"\]\(([^)]+)\)", text))


class TouchRoutes(unittest.TestCase):
    def test_from_readme_to_early_and_late_readings_and_objection(self):
        route = "docs/history/command-and-touch.md"
        self.assertIn(route, links((ROOT / "README.md").read_text(encoding="utf-8")))
        paper = ROOT / route
        self.assertTrue(paper.is_file())
        text = paper.read_text(encoding="utf-8")
        opening = re.split(r"^##\s+", text, maxsplit=1, flags=re.MULTILINE)[0]
        destinations = links(opening)
        dossier = "../../sources/_reception/command-and-touch.json"
        self.assertIn(dossier, destinations)
        self.assertTrue((paper.parent / dossier).is_file())

        sections = set(anchors(text))
        for fragment in (
            "iron-and-fire-about-640",
            "the-hardest-passage-642",
            "the-later-distinction-645-and-646648",
            "how-much-does-the-reply-concede",
            "which-inference-changes-the-comparison",
        ):
            with self.subTest(fragment=fragment):
                self.assertIn("#" + fragment, destinations)
                self.assertIn(fragment, sections)
