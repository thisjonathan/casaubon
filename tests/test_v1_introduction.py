"""Follow each reading route to its study and local evidence."""
import json
import re
import unittest

from casaubon.registry import ROOT


class FirstReading(unittest.TestCase):
    def test_studies_and_evidence(self):
        guide = ROOT / "docs/research/first-reading.md"
        self.assertTrue(guide.is_file(), guide)
        sections = re.split(r"^## +", guide.read_text(encoding="utf-8"), flags=re.M)[1:]
        greek = "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"
        dossier = "sources/_reception/command-and-touch.json"
        edition = "sources/_editions/alternative.json"
        routes = [
            ("docs/research/agreement-topology.md", {"cyril-cross": "Cyril12"}),
            ("docs/history/gregory-and-vincent.md",
             {"E04": "Gregory101", "vincent-union": "Vincent14"}),
            ("docs/history/divine-plurals.md", {greek: 2}),
            ("docs/history/command-and-touch.md", {dossier: 4}),
            ("docs/research/editorial-invariance.md",
             {"E06": "Gregory101", "E08": "553", "E12": "Gregory101",
              edition: {"553", "Gregory101", "681", "1994"}}),
        ]
        self.assertEqual(len(sections), len(routes))
        for section, (study, expected) in zip(sections, routes):
            with self.subTest(study=study):
                links = set()
                evidence = {}
                for href in re.findall(r"\]\(([^)]+)\)", section):
                    name, _, anchor = href.partition("#")
                    path = (guide.parent / name).resolve()
                    self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), href)
                    target = path.relative_to(ROOT).as_posix()
                    links.add(target)
                    if not anchor and target not in (dossier, edition):
                        continue
                    content = path.read_text(encoding="utf-8")
                    if target == dossier:
                        record = json.loads(content)
                        self.assertIn("one kindred operation", record["source"]["excerpt"])
                        evidence[target] = len(record["acts"])
                    elif target == edition:
                        evidence[target] = set(json.loads(content))
                    else:
                        span = re.fullmatch(r"L(\d+)(?:-L(\d+))?", anchor)
                        self.assertIsNotNone(span, href)
                        start, end = int(span[1]), int(span[2] or span[1])
                        lines = content.splitlines()
                        self.assertTrue(1 <= start <= end <= len(lines), href)
                        passage = "\n".join(lines[start - 1:end])
                        if target == greek:
                            evidence[target] = passage.count("ποιήσωμεν")
                        elif target == "sources/12-gregory/dialogue.txt":
                            self.assertEqual(passage.strip(), "Author ? suffered(word,human)")
                        elif target == "docs/history/divine-plurals.md":
                            self.assertIn("Genesis Rabbah 8.9", passage.replace("*", ""))
                        elif path.suffix == ".json":
                            row = json.loads(passage.rstrip(","))
                            self.assertIn(row, json.loads(content))
                            self.assertTrue(row["excerpt"] and row["url"] and row["locator"])
                            evidence[row["id"]] = row["document"]
                self.assertEqual(links & {page for page, _ in routes}, {study})
                for key, value in expected.items():
                    self.assertEqual(evidence.get(key), value, key)
