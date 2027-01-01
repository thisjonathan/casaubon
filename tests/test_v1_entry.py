"""Check local reading paths independently of the wording and order of the guides."""
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


def links(page):
    for href in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
        path, _, fragment = href.partition("#")
        if "://" not in path:
            yield (page.parent / path).resolve() if path else page, fragment


class EntryRoutes(unittest.TestCase):
    def test_studies_reachable_from_project(self):
        # Readers can follow either a direct link or a directory on the front page.
        direct = {p for p, _ in links(ROOT / "README.md")}
        self.assertIn(ROOT / "docs/README.md", direct)
        reached = direct | {p for guide in direct if guide.name == "README.md"
                            for p, _ in links(guide)}
        for name in ("research/first-reading", "research/what-survives",
                     "research/agreement-topology", "research/witnesses",
                     "research/editorial-invariance", "history/gregory-and-vincent",
                     "history/divine-plurals", "history/command-and-touch",
                     "studies/02-hypostasis", "studies/07-wills", "cli/README"):
            with self.subTest(guide=name):
                self.assertIn(ROOT / f"docs/{name}.md", reached)

    def test_links_and_edition_comparisons(self):
        found = set()
        for name in ("README.md", "docs/README.md", "docs/studies/README.md",
                     "docs/research/README.md", "docs/research/first-reading.md",
                     "docs/research/what-survives.md"):
            for path, fragment in links(ROOT / name):
                with self.subTest(page=name, target=path, fragment=fragment):
                    self.assertTrue(path.is_relative_to(ROOT) and path.is_file())
                    if not fragment:
                        continue
                    content = path.read_text(encoding="utf-8")
                    lines = re.fullmatch(r"L(\d+)(?:-L(\d+))?", fragment)
                    if lines:
                        start, end = int(lines[1]), int(lines[2] or lines[1])
                        self.assertTrue(1 <= start <= end <= len(content.splitlines()))
                    else:
                        self.assertIn(fragment, dict(headings(content)))
                    if path == ROOT / "docs/research/editorial-invariance.md":
                        found.add(fragment)
        self.assertLessEqual({"two-ways-to-lose-the-same-agreement",
                              "why-the-price-of-losing-a-witness-rises",
                              "what-can-a-pool-still-reveal"}, found)
