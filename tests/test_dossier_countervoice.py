"""Short unchanged excerpts from Open Greek and Latin, First1KGreek.
Bright I §§11, 20, CC BY-SA 4.0. See docs/history/countervoice.md for links.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/countervoice.md"
CLAUSE = "οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ"


class CountervoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        self.study = STUDY.read_text(encoding="utf-8")

    def test_route_to_two_signed_sources(self):
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/countervoice.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 325–382")[2].split("\n## ")[0])
        for path in re.findall(r"\]\(([^)#]+)", self.study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("](../studies/01-nicaea.md)", self.study)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", self.study)
        self.assertNotIn("arians-1", DOCS)
        rows = json.loads((ROOT / "sources/catalog.json").read_text(encoding="utf-8"))
        question = "priorabsence(word)"
        for key, doc, grant, verdict in [
            ("arius-before", "Arius", question, "supported"),
            ("nicaea-before", "325", "!" + question, "opposed"),
        ]:
            row = next(r for r in rows if r["id"] == key)
            self.assertEqual((row["document"], row["grants"]), (doc, [grant]))
            self.assertNotIn(CLAUSE, row["excerpt"])
            for token in (key, f"`{grant}`", f"`{verdict.upper()}`"):
                self.assertIn(token, self.study)
            self.assertEqual(dialogue.status(dialogue.close((doc,)), question), verdict)

    def test_same_words_different_frames(self):
        root = ROOT / "sources/_texts/first1k"
        manifest = json.loads((root / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["arians-1"]["file"]
        self.assertIn(f"/{manifest['commit']}/data/tlg2035/tlg130/{filename}", self.study)
        source = (root / filename).read_text(encoding="utf-8")
        xml = ET.fromstring(source)
        report = xml.find(".//{*}body/{*}div/{*}div[@n='11']")
        self.assertIsNotNone(report)
        self.assertIn("De Syn. 17.", [n.text for n in report.findall(".//{*}note[@type='marginal']")])
        frames = [
            ("11", "γράφοντες εἰρήκατε,", "ταὐτόν ἐστι λέγειν ὑμᾶς"),
            ("20", "Εἰ γὰρ", "οὐκ ἦν ἀεὶ ἐν τῷ Θεῷ ἡ ἀλήθεια. Ἀλλὰ τοῦτο λέγειν οὐ θέμις"),
        ]
        for ref, before, after in frames:
            chapter = xml.find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{ref}']")
            self.assertIsNotNone(chapter)
            raw = " ".join("".join(chapter.itertext()).split())
            self.assertIn(f"{before} ‘ {CLAUSE},ʼ", raw)
            self.assertIn(after, raw.split(CLAUSE, 1)[1])
            link = f"[I §{ref}](../../sources/_texts/first1k/{filename}"
            citation = re.search(re.escape(link) + r"#L(\d+)-L(\d+)\)", self.study)
            self.assertIsNotNone(citation)
            start, end = map(int, citation.groups())
            cited = " ".join(" ".join(source.splitlines()[start - 1:end]).split())
            self.assertIn(f"{before} ‘ {CLAUSE},ʼ", cited)
            self.assertIn(after, cited)
            self.assertIn(f"casaubon.patristics arians-1 {ref}\n", self.study)
            for phrase in (before.rstrip(","), *after.split(". ")):
                self.assertIn(phrase, self.study)
        self.assertIn("De Syn. 17.", self.study)
        for width in (26, 180):
            self.assertIn(f"--concordance '{CLAUSE}' --width {width} --limit 3", self.study)
            result = patristics.concordance(CLAUSE, width=width, limit=3)
            self.assertFalse(result["truncated"])
            self.assertEqual([(h["edition"], h["reference"], h["start"], h["end"])
                              for h in result["hits"]],
                             [("arians-1", "11", 756, 782), ("arians-1", "20", 1114, 1140)])
            for hit, (_, before, after) in zip(result["hits"], frames):
                if width == 26:
                    self.assertEqual(hit["context"], CLAUSE)
                else:
                    self.assertIn(before, hit["context"])
                    self.assertIn(after, hit["context"])
                    self.assertNotIn("De Syn. 17.", hit["context"])
