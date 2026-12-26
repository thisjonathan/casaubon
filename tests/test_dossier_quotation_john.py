"""Short unchanged First1KGreek excerpts, Open Greek and Latin, CC BY-SA 4.0.
See docs/history/quotation-john.md for editions, sections and upstream links.
"""
from hashlib import sha256
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


class QuotationJohnTests(unittest.TestCase):
    def setUp(self):
        self.page = ROOT / "docs/history/quotation-john.md"
        self.assertTrue(self.page.is_file(), self.page)
        self.study = self.page.read_text(encoding="utf-8")

    def test_route_and_prologue(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/quotation-john.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        for path in re.findall(r"\]\(([^)#]+)", self.study):
            if "://" not in path:
                self.assertTrue((self.page.parent / path).is_file(), path)
        self.assertIn("../../sources/_texts/first1k/README.md#editions-and-reuse", self.study)
        self.assertIn("../../sources/_texts/john-wh.txt#L1-L3", self.study)
        verse = (ROOT / "sources/_texts/john-wh.txt").read_text(encoding="utf-8").splitlines()[2]
        clause = "παντα δι αυτου εγενετο"
        self.assertTrue(verse.startswith("1:3 " + clause + " "))
        self.assertIn(clause, self.study)

    def test_restatements_and_editorial_references(self):
        directory = ROOT / "sources/_texts/first1k"
        manifest = json.loads((directory / "editions.json").read_text(encoding="utf-8"))
        for key, ref, kind, note, phrases in [
            ("arians-3", "64", "marginal", "John i. 3.",
             ("πάντα δὲ διὰ τοῦ Λόγου γέγονεν", "ζῶσα βουλὴ τοῦ Πατρὸς",
              "διʼ ἑαυτοῦ γεγονέναι")),
            ("oration-31", "12", "footnote", "John i 3.",
             ("πάντα διὰ τοῦ υἱοῦ", "γεγονέναι λέγεσθαι", "πάντα γὰρ ὅσα γέγονεν",
              "οὐδὲ γὰρ ὁ πατήρ", "δείξας οὖν ὅτι γέγονε")),
        ]:
            entry = manifest["editions"][key]
            name = entry["file"]
            author, work = name.split(".")[:2]
            self.assertIn(f"/{manifest['commit']}/data/{author}/{work}/{name}", self.study)
            raw = (directory / name).read_bytes()
            self.assertEqual(sha256(raw).hexdigest(), entry["sha256"])
            chapter = ET.fromstring(raw).find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{ref}']")
            self.assertIsNotNone(chapter)
            notes = chapter.findall(f".//{{*}}note[@type='{kind}']")
            self.assertTrue(any(note in "".join(n.itertext()) for n in notes))
            anchor = re.search(re.escape("../../sources/_texts/first1k/" + name)
                               + r"#L(\d+)-L(\d+)\)", self.study)
            self.assertIsNotNone(anchor)
            start, end = map(int, anchor.groups())
            cited = "\n".join(raw.decode().splitlines()[start - 1:end])
            self.assertIn(note, cited)
            reading = patristics.read_edition(key)[2][ref]
            self.assertNotIn(note, reading)
            if key == "oration-31":
                variant = "δείξας] δεῖξον df"
                self.assertIn(variant, cited)
                self.assertNotIn("δεῖξον", reading)
                self.assertIn("δεῖξον", self.study)
            self.assertNotIn(key, DOCS)
            self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", self.study)
            for phrase in phrases:
                self.assertIn(phrase, cited)
                self.assertIn(phrase, "".join(chapter.itertext()))
                self.assertIn(phrase, reading)
                self.assertIn(phrase, self.study)

    def test_adopting_the_objection_changes_the_answer(self):
        word, spirit = "created(word)", "created(spirit)"
        moves = ["A uses 381", f"A ? {word}", f"A ? {spirit}", f"A + {spirit}", f"A ? {spirit}"]
        self.assertIn("\n".join(moves), self.study)
        self.assertIn("!" + word, DOCS["381"].claims)
        self.assertEqual([s[:4] for s in dialogue.run(moves, quiet=True).samples], [
            (("381",), (), word, "opposed"),
            (("381",), (), spirit, "open"),
            (("381",), (), spirit, "open"),
            (("381",), (spirit,), spirit, "supported"),
        ])
        self.assertFalse({word, spirit} & {r.conclusion.lstrip("!") for r in dialogue.RULES.values()})
