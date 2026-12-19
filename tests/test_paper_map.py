"""Follow the research map from Augustine's excerpt to the emitted answer."""
import json
import re
import unittest

from casaubon import catalog, crosswalk, dialogue
from casaubon.registry import ROOT


class ResearchMapTests(unittest.TestCase):
    def test_augustine_route_and_count_only_trial(self):
        page = ROOT / "docs/README.md"
        self.assertTrue(page.is_file(), page)
        self.assertIn("](docs/README.md)", (ROOT / "README.md").read_text(encoding="utf-8"))
        guide = page.read_text(encoding="utf-8")
        links = re.findall(r"\]\(([^)]+)\)", guide)
        for link in links:
            path = (page.parent / link.partition("#")[0]).resolve()
            self.assertTrue(path.is_relative_to(ROOT) and path.is_file(), link)

        passage, = catalog.search(catalog.load(), "unum principium", document="Augustine5")
        record = re.search(rf"\[{passage.id}\]\(\.\./sources/catalog.json#L(\d+)-L(\d+)\)", guide)
        self.assertIsNotNone(record)
        start, end = map(int, record.groups())
        lines = (ROOT / "sources/catalog.json").read_text(encoding="utf-8").splitlines()
        linked = json.loads("\n".join(lines[start - 1:end]).rstrip(","))
        self.assertEqual((linked["id"], linked["excerpt"]), (passage.id, passage.excerpt))
        question = "proceeds(spirit,word)"
        row, = [r for r in crosswalk.build("13")["rows"]
                if r["text"] == f"A ? {question}"]
        self.assertIn(f"../sources/{row['case']}/dialogue.txt#L{row['line']}", links)
        answer, = row["answers"]
        self.assertIn(f"[{answer['scope']}.{answer['name']}]"
                      f"(../agda/Sessions.agda#L{answer['agda_line']})", guide)
        self.assertEqual((answer["documents"], answer["verdict"]), ([passage.document], "supported"))
        steps = {s["name"]: s for s in answer["lemmas"]}
        root = steps[answer["left"]]
        self.assertEqual((root["literal"], root["constructor"]), (question, "rule-jointson"))
        premise, = root["premises"]
        leaf = steps[premise]
        self.assertIn(passage.id, leaf["excerpts"])
        self.assertEqual(leaf["literal"], "jointorigin(spirit,father,word)")
        self.assertNotIn(question, passage.grants)

        trial = re.search(r"^```text\n(.*?)^```$", guide, re.M | re.S)
        self.assertIsNotNone(trial)
        session = dialogue.Session()
        for line in trial.group(1).splitlines():
            session.turn(line)
        count = "count(principles,one)"
        self.assertEqual([sample[:4] for sample in session.samples], [
            ((), (), count, "open"),
            ((), (count,), question, "open"),
            ((), (count,), "count(principles,two)", "opposed"),
        ])
