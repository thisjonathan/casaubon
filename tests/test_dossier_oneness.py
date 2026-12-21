"""Bright, Against the Arians III §§17, 20. Short unchanged excerpts from
Open Greek and Latin, First1KGreek (CC BY-SA 4.0). See docs/history/oneness.md.
"""
from hashlib import sha256
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


class OnenessTests(unittest.TestCase):
    def setUp(self):
        self.path = ROOT / "docs/history/oneness.md"
        self.assertTrue(self.path.is_file(), self.path)
        self.study = self.path.read_text(encoding="utf-8")

    def test_route_and_quoted_voices(self):
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/oneness.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 325–382")[2].split("\n## ")[0])
        for target in re.findall(r"\]\(([^)#]+)", self.study):
            if "://" not in target:
                self.assertTrue((self.path.parent / target).is_file(), target)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", self.study)
        self.assertIn("](../studies/02-hypostasis.md", self.study)
        directory = ROOT / "sources/_texts/first1k"
        manifest = json.loads((directory / "editions.json").read_text(encoding="utf-8"))
        entry = manifest["editions"]["arians-3"]
        filename = entry["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2035/tlg132/{filename}", self.study)
        raw = (directory / filename).read_bytes()
        self.assertEqual(sha256(raw).hexdigest(), entry["sha256"])
        xml = ET.fromstring(raw)
        lines = raw.decode().splitlines()
        sections = patristics.read_edition("arians-3")[2]
        for ref, phrases in [
            ("17", ("οἱ Ἀρειανοί φασιν", "ἵνα ὦσιν ἓν, καθὼς καὶ ἡμεῖς ἕν ἐσμεν",
                    "ἢ κἀκεῖνον ἀλλότριον εἶναι")),
            ("20", ("φύσει καὶ ἀληθείᾳ ἓν", "μία πάντων ἀνθρώπων ἡ φύσις",
                    "ἓν πρὸς ἀλλήλους τῇ διαθέσει")),
        ]:
            chapter = xml.find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{ref}']")
            self.assertIsNotNone(chapter)
            anchor = re.search(re.escape(f"[III §{ref}](../../sources/_texts/first1k/{filename}")
                               + r"#L(\d+)-L(\d+)\)", self.study)
            self.assertIsNotNone(anchor)
            start, end = map(int, anchor.groups())
            cited = "\n".join(lines[start - 1:end])
            for phrase in phrases:
                self.assertIn(phrase, "".join(chapter.itertext()))
                self.assertIn(phrase, cited)
                self.assertIn(phrase, sections[ref])
                self.assertIn(phrase, self.study)
            self.assertIn(f"python3.12 -B -m casaubon.patristics arians-3 {ref}\n", self.study)
            if ref == "17":
                notes = chapter.findall(".//{*}note[@type='marginal']")
                self.assertIn("Ib. 20—23", [note.text for note in notes])
                self.assertNotIn("Ib. 20—23", sections[ref])

    def test_counts_cannot_recover_the_relation(self):
        self.assertNotIn("arians-3", DOCS)
        counts = ("count(essences,one)", "count(hypostases,three)")
        relation = "sameessence(word,father)"
        self.assertEqual(set(DOCS["362"].claims), {*counts, relation})
        self.assertNotIn(relation, {rule.conclusion.lstrip("!") for rule in dialogue.RULES.values()})
        question = f"R ? {relation}"
        moves = [*(f"R + {p}" for p in counts), question, "push",
                 f"R - {relation}", question, "pop", "R uses 362", question]
        self.assertIn("\n".join(moves), self.study)
        session = dialogue.run(moves, quiet=True)
        trials = [s[:4] for s in session.samples if s[2] == relation]
        self.assertEqual(trials, [((), counts, relation, "open"),
                                  ((), (*counts, "!" + relation), relation, "opposed"),
                                  (("362",), counts, relation, "supported")])
        expected = {*counts, "!count(essences,two)", "!count(essences,three)",
                    "!count(hypostases,one)", "!count(hypostases,two)"}
        for docs, local, _, verdict in trials:
            closure = dialogue.close(docs, dict.fromkeys(local, "trial"))
            self.assertEqual({p for p in closure if p.lstrip("!").startswith("count(")},
                             expected, verdict)
