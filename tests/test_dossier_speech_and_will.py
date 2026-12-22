"""Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Unchanged excerpts
from De decretis 1.2 and Oration 30 §12, editions in the linked study.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/speech-and-will.md"
TEXTS = ROOT / "sources/_texts/first1k"


class SpeechAndWillTests(unittest.TestCase):
    def test_route_and_subjects_in_paragraphs(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        history = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/speech-and-will.md)"
        self.assertEqual(history.count(link), 1)
        self.assertIn(link, history.partition("## 680–787")[2].split("\n## ")[0])
        paper = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", paper):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("first1k/README.md#editions-and-reuse", paper)
        manifest = json.loads((TEXTS / "editions.json").read_text(encoding="utf-8"))
        for key, ref, phrases in (
            ("decrees-grc", "1.2", ("ἡ γὰρ βούλησις", "πράττει τε καὶ διοικεῖ")),
            ("decrees-lat", "1.2", ("Voluntas enim", "et agit et administrat")),
            ("oration-30", "12", ("ποιῇ τὸ θέλημα", "τὸ γὰρ ἐκείνου θέλειν",
                                  "ὃ ἐγὼ θέλω", "τὸ σὸν", "ἰσχυέτω θέλημα",
                                  "τὸ κοινὸν ἐμοῦ τε καὶ σοῦ", "μία θεότης", "βούλησις")),
        ):
            self.assertNotIn(key, DOCS)
            filename = manifest["editions"][key]["file"]
            folder = "/".join(filename.split(".")[:2])
            self.assertIn(f"/{manifest['commit']}/data/{folder}/{filename}", paper)
            self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", paper)
            raw = (TEXTS / filename).read_bytes()
            division = ET.fromstring(raw).find(".//{*}body/{*}div")
            for part in ref.split("."):
                division = division.find(f"{{*}}div[@n='{part}']")
            prose = " ".join(s for p in division.findall("{*}p")
                             for s in (p.text, *(c.tail for c in p)) if s)
            spans = re.findall(r"first1k/" + re.escape(filename) + r"#L(\d+)-L(\d+)", paper)
            lines = raw.decode().splitlines()
            linked = "\n".join(line for a, b in spans for line in lines[int(a)-1:int(b)])
            reading = patristics.read_edition(key)[2][ref]
            for phrase in phrases:
                with self.subTest(key=key, phrase=phrase):
                    self.assertIn(phrase, prose)
                    self.assertIn(phrase, linked)
                    self.assertIn(phrase, reading)
                    self.assertIn(f"“{phrase}”", paper)
            if key == "oration-30":
                notes = [" ".join("".join(n.itertext()).split())
                         for n in division.iterfind(".//{*}note")]
                for phrase in ("it ceased to struggle", "the cry in the Garden."):
                    self.assertTrue(any(phrase in note for note in notes))
                    self.assertIn(phrase, " ".join(linked.split()))
                    self.assertIn(phrase, paper)
                    self.assertNotIn(phrase, prose)
                    self.assertNotIn(phrase, reading)

    def test_opposition_changes_without_a_new_count(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        paper = STUDY.read_text(encoding="utf-8")
        questions = ["B ? opposition", "B ? count(naturalwills,one)",
                     "B ? count(personalwills,one)"]
        trial = ["use 681", *questions, "B + opposition", *questions]
        self.assertIn("\n".join(trial), paper)
        for move, expected in [("B ~ opposition", "opposed"), ("B + opposition", "both")]:
            session = dialogue.run(["use 681", *questions, move, *questions], quiet=True)
            answers = [sample[3] for sample in session.samples]
            self.assertEqual(answers[:3], ["opposed", "opposed", "open"])
            self.assertEqual(answers[-3:], [expected, "opposed", "open"])
