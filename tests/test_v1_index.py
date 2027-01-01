"""Follow the research index to the parallel readings and their evidence."""
import json
import re
import unittest

from casaubon.registry import ROOT
from tests.test_guide_research_routes import headings


class EditorialRoutes(unittest.TestCase):
    def test_parallel_readings_and_controls(self):
        guide = ROOT / "docs/research/README.md"
        routes = {}
        for url in re.findall(r"\]\(([^)]+)\)", guide.read_text(encoding="utf-8")):
            page, _, fragment = url.partition("#")
            if page and not page.startswith("https://"):
                routes.setdefault((guide.parent / page).resolve(), set()).add(fragment)
        packet = ROOT / "sources/_editions"
        for target in (
            guide.with_name("editorial-invariance.md"),
            guide.with_name("triangle-evidence.md"),
            guide.with_name("parallel-passages.md"),
            packet / "index.md", packet / "comparison.md", packet / "gregory.md",
            packet / "council.md", packet / "parallel.md", packet / "evidence.md",
        ):
            with self.subTest(page=target.name):
                self.assertIn(target, routes, f"No route to {target}")
                self.assertTrue(target.is_file())
                anchors = dict(headings(target.read_text(encoding="utf-8")))
                for fragment in routes[target] - {""}:
                    self.assertIn(fragment, anchors)

        # A line range can still resolve after the exhibits have changed places.
        index = (packet / "index.md").read_text(encoding="utf-8")
        lines = (packet / "passages.json").read_text(encoding="utf-8").splitlines()
        exhibits = {}
        for label, start, end in re.findall(r"\[(E\d+)\]\(passages\.json#L(\d+)-L(\d+)\)", index):
            record = json.loads("\n".join(lines[int(start) - 1:int(end)]).rstrip(","))
            self.assertEqual(record["id"], label)
            exhibits[label] = record
        for key, numbers in (("451", [1]), ("681", [2]), ("1994", [3]),
                             ("Gregory101", [4, 5, 6, 12]), ("553", range(7, 12))):
            for number in numbers:
                code = f"E{number:02}"
                with self.subTest(exhibit=code):
                    self.assertIn(code, exhibits)
                    self.assertEqual(exhibits[code]["document"], key)
                    for field in ("excerpt", "context", "locator", "url"):
                        self.assertTrue(exhibits[code][field].strip())
