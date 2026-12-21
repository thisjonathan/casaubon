"""Unchanged Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Robertson §§19.3, 20.4, 20.6. Edition links in docs/history/incarnation-agency.md.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


class IncarnationAgencyTests(unittest.TestCase):
    def setUp(self):
        self.page = ROOT / "docs/history/incarnation-agency.md"
        self.assertTrue(self.page.is_file(), self.page)
        self.study = self.page.read_text(encoding="utf-8")

    def test_history_to_greek_and_quotation_boundary(self):
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/incarnation-agency.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 431–553")[2].split("\n## ")[0])
        for target in re.findall(r"\]\(([^)#]+)", self.study):
            if "://" not in target:
                self.assertTrue((self.page.parent / target).is_file(), target)
        self.assertIn("](../studies/04-ephesus.md)", self.study)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", self.study)
        folder = ROOT / "sources/_texts/first1k"
        manifest = json.loads((folder / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["incarnation"]["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2035/tlg002/{filename}", self.study)
        raw = (folder / filename).read_text(encoding="utf-8")
        tree = ET.fromstring(raw)
        sections = patristics.read_edition("incarnation")[2]
        for ref, line, phrases in [
            ("19.3", 351, ["τὸν ἐν τῷ σώματι γνωριζόμενον καὶ πάσχοντα", "Θεοῦ Υἱὸν"]),
            ("20.4", 363, ["Τὸ μὲν οὖν σῶμα", "σῶμα γὰρ ἦν ἀνθρώπινον", "καὶ ἀπέθνησκε"]),
            ("20.6", 367, ["ὁ Λόγος", "ἀθάνατος γὰρ ἦν", "αὐτὸ προσενέγκῃ",
                           "ὡς αὐτὸς ὑπὲρ πάντων πάσχων", "καταργήσῃ"]),
        ]:
            chapter, section = ref.split(".")
            para = tree.find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{chapter}']/"
                             f"{{*}}div[@n='{section}']/{{*}}p")
            self.assertIsNotNone(para)
            self.assertIn(f"{filename}#L{line-1}-L{line})", self.study)
            self.assertIn(f"python3.12 -B -m casaubon.patristics incarnation {ref}\n", self.study)
            for phrase in phrases:
                self.assertIn(phrase, raw.splitlines()[line-1])
                self.assertIn(phrase, "".join(para.itertext()))
                self.assertIn(phrase, sections[ref])
                self.assertIn(phrase, self.study)
            if ref == "20.6":
                self.assertIn(phrases[3], para.text)
                self.assertTrue(para.findtext("{*}q").startswith(phrases[4]))

    def test_two_assignments_before_and_after_leo(self):
        self.assertNotIn("incarnation", DOCS)
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        self.assertEqual(set(DOCS["Leo28"].claims), {"crucified(word,human)"})
        blocks = re.findall(r"```text\n(.*?)\n```", self.study, re.S)
        self.assertEqual(len(blocks), 1)
        session = dialogue.run(blocks[0].splitlines(), quiet=True)
        self.assertEqual([sample[:4] for sample in session.samples], [
            ((), (), human, "open"),  # A's standing before the commitment
            ((), (human,), human, "supported"),
            ((), (), human, "open"),
            ((), (human,), divine, "open"),
            ((), (), divine, "open"),
            (("Leo28",), (human,), human, "supported"),
            (("Leo28",), (), human, "supported"),
            (("Leo28",), (human,), divine, "open"),
            (("Leo28",), (), divine, "open"),
        ])
        leo = dialogue.close(("Leo28",))
        with_grant = dialogue.close(("Leo28",), {human: "A"})
        self.assertEqual(set(leo), set(with_grant))
        self.assertTrue(leo[human].origin.startswith("cross"))
        self.assertEqual(with_grant[human].origin, "A")
        with self.assertRaises(ValueError):
            dialogue.typed("suffered(body,human)")
