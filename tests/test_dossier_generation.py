"""Unchanged excerpts from Open Greek and Latin, First1KGreek (CC BY-SA 4.0).
Mason, Oration 29 §3 and Bright, Against the Arians I §§22, 25.
Edition and reuse links in docs/history/generation.md.
"""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/generation.md"


class GenerationTests(unittest.TestCase):
    def test_route_to_questions_in_context(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/generation.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in target:
                self.assertTrue((STUDY.parent / target).is_file(), target)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        root = ROOT / "sources/_texts/first1k"
        manifest = json.loads((root / "editions.json").read_text(encoding="utf-8"))
        for key, ref, phrases in [
            ("oration-29", "3", ("ὑπὲρ τὸ πότε ταῦτα", "πάλιν ἐρώτα με",
                                 "πότε ὁ υἱὸς γεγέννηται;", "ὅτε ὁ πατὴρ οὐ γεγέννηται",
                                 "ἀχρόνως")),
            ("arians-1", "22", ("Εἰ εἶχες υἱὸν πρὶν τέκῃς ;", "ὥσπερ δὲ οὐκ εἶχες",
                                "οὕτω καὶ ὁ τοῦ Θεοῦ Υἱὸς οὐκ ἦν, πρὶν γεννηθῇ")),
            ("arians-1", "25", ("ἔξωθεν ἐπινοεῖ", "ἐρωτᾷ, πότε, καὶ ποῦ",
                                "καὶ εἰ πεποίηται", "Οὐκ ἦν πρὶν γεννηθῇ")),
        ]:
            with self.subTest(key=key, ref=ref):
                self.assertNotIn(key, DOCS)
                self.assertIn(f"python3.12 -B -m casaubon.patristics {key} {ref}\n", study)
                filename = manifest["editions"][key]["file"]
                path = "/".join(filename.split(".")[:2] + [filename])
                self.assertIn(f"/{manifest['commit']}/data/{path}", study)
                raw = (root / filename).read_text(encoding="utf-8")
                chapter = ET.fromstring(raw).find(f".//{{*}}body/{{*}}div/{{*}}div[@n='{ref}']")
                self.assertIsNotNone(chapter)
                # Direct paragraph text and tails exclude editorial notes.
                runs = [s for p in chapter.findall("{*}p")
                        for s in (p.text, *(child.tail for child in p)) if s]
                reading = patristics.read_edition(key)[2][ref]
                link = f"§{ref}](../../sources/_texts/first1k/{filename}"
                citation = re.search(re.escape(link) + r"#L(\d+)-L(\d+)\)", study)
                self.assertIsNotNone(citation)
                start, end = map(int, citation.groups())
                excerpt = "\n".join(raw.splitlines()[start - 1:end])
                for phrase in phrases:
                    self.assertTrue(any(phrase in run for run in runs), phrase)
                    self.assertIn(phrase, excerpt)
                    self.assertIn(phrase, reading)
                    self.assertIn(f"*{phrase}*", study)
                if key == "oration-29":
                    note = "11. ταῦτα] sc."
                    self.assertTrue(any(note in (n.text or "") for n in
                                        chapter.findall(".//{*}note[@type='footnote']")))
                    self.assertIn(note, excerpt)
                    self.assertNotIn(note, reading)

    def test_making_does_not_supply_prior_absence(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        q = "priorabsence(word)"
        for doc, sign, verdict in (("Arius", q, "supported"), ("325", "!" + q, "opposed")):
            self.assertIn("begotten(word,father)", DOCS[doc].claims)
            self.assertIn(sign, DOCS[doc].claims)
            self.assertEqual(dialogue.status(dialogue.close((doc,)), q), verdict)
            self.assertIn(f"`{verdict.upper()}`", study)
        trial = ["R + begotten(word,father)", f"R ? {q}", "R + created(word)",
                 f"R ? {q}", f"R + {q}", f"R ? {q}"]
        self.assertIn("```text\n" + "\n".join(trial) + "\n```", study)
        moves = list(dialogue.iter_history(trial))
        self.assertEqual([moves[i].samples[0][2:4] for i in (1, 3, 5)],
                         [(q, "open"), (q, "open"), (q, "supported")])
