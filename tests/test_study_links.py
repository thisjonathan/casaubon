"""Keep the reading directory navigable offline as the collection grows."""
from pathlib import Path
import re
import unittest

from casaubon import catalog, dialogue
from casaubon.registry import CASES, DOCS


ROOT = Path(__file__).resolve().parents[1]
DIRECTORY = ROOT / "docs/studies/README.md"


class StudyLinksTests(unittest.TestCase):
    def directory(self):
        self.assertTrue(DIRECTORY.is_file(), DIRECTORY)
        return DIRECTORY.read_text(encoding="utf-8")

    def test_study_and_tool_inventory(self):
        links = set(re.findall(r"\]\(([^)#]+)\)", self.directory()))
        for link in links:
            path = (DIRECTORY.parent / link).resolve()
            self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), link)
        for case in CASES.values():
            self.assertIn(f"{case.name}.md", links)
        self.assertIn("../README.md", links)
        guides = ROOT / "docs/README.md"
        targets = set(re.findall(r"\]\(([^)#]+)", guides.read_text(encoding="utf-8")))
        for path in guides.parent.glob("*/README.md"):
            self.assertIn(path.relative_to(guides.parent).as_posix(), targets)
        for path in (guides.parent / "laws").glob("*.md"):
            self.assertIn(path.relative_to(guides.parent).as_posix(), targets)
        self.assertIn("../../agda/README.md", links)

    def test_historical_sequence_includes_the_whole_collection(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        articles = set(re.findall(r"\]\(studies/([0-9]{2}-[^)]+\.md)\)", guide))
        self.assertEqual(articles, {f"{case.name}.md" for case in CASES.values()})

    def test_routes_distinguish_grants_from_inferences(self):
        guide = self.directory()
        front = (ROOT / "README.md").read_text(encoding="utf-8")
        routes = re.findall(r"^### (Route [^\n]+)\n(.*?)(?=^##|\Z)", guide, re.M | re.S)
        expected = [
            ("nicaea-son", "325", "!created(word)", True,
             {"325": "opposed"}),
            ("cyril-birth", "431", "theotokos(mary)", False,
             {"431": "supported", "Nestorius": "open"}),
            ("augustine-principle", "Augustine5", "proceeds(spirit,word)", False,
             {"Quicumque": "supported", "Augustine5": "supported"}),
        ]
        self.assertEqual(len(routes), len(expected))
        for (heading, body), (pid, key, claim, direct, verdicts) in zip(routes, expected):
            with self.subTest(route=heading):
                anchor = heading.lower().replace(" ", "-")
                self.assertIn(f"](docs/studies/README.md#{anchor})", front)
                query = re.search(r"^python3\.12 -B -m casaubon catalog '([^']+)'$", body, re.M)
                self.assertIsNotNone(query)
                phrase = query.group(1)
                hits = {p.id: p for p in catalog.search(catalog.load(), phrase)}
                self.assertIn(pid, hits)
                passage = hits[pid]
                self.assertIn(phrase, passage.excerpt)
                self.assertEqual(passage.document, key)
                self.assertEqual(claim in passage.grants, direct)
                self.assertEqual(claim in DOCS[key].claims, direct)
                self.assertIn(claim, dialogue.close([key]))
                self.assertIn(f"`{pid}`", body)
                self.assertIn(f"`{claim}`", body)

                # All three routes ask the affirmative question, even for a denial.
                question = dialogue.typed(claim.removeprefix("!"))
                commands = re.findall(
                    r"^python3\.12 -B -m casaubon source (\S+) '([^'\n]+)'$", body, re.M
                )
                self.assertEqual(commands, [(doc, question) for doc in verdicts])
                for doc, verdict in verdicts.items():
                    self.assertIn(doc, DOCS)
                    self.assertEqual(dialogue.status(dialogue.close([doc]), question), verdict, doc)
