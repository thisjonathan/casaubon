"""Unchanged excerpts from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
Mason, Oration 27 §§3–4. Edition and reuse links in the study below.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/reasoning-about-god.md"
XML = "tlg2022.tlg007.1st1K-grc1.xml"


class ReasoningAboutGodTests(unittest.TestCase):
    def test_route_and_sections(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/reasoning-about-god.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in target:
                self.assertTrue((STUDY.parent / target).is_file(), target)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        self.assertIn("](../studies/03-constantinople.md", study)
        raw = (ROOT / "sources/_texts/first1k" / XML).read_text(encoding="utf-8")
        anchors = re.findall(r"\]\(\.\./\.\./sources/_texts/first1k/" + re.escape(XML)
                             + r"#L(\d+)-L(\d+)\)", study)
        lines = raw.splitlines()
        linked = ["\n".join(lines[int(a) - 1:int(b)]) for a, b in anchors]
        body = ET.fromstring(raw).find(".//{*}body/{*}div")
        _, urn, sections = patristics.read_edition("oration-27")
        self.assertEqual(urn, body.get("n"))
        excerpts = {
            "3": ("Οὐ παντός", "τὸ περὶ θεοῦ φιλοσοφεῖν", "καθαιρομένων",
                  "οὐδὲ πάντοτε", "τίσι δέ;", "ὅσα ἡμῖν ἐφικτά", "τοῦ ἀκούοντος"),
            "4": ("μνημονευτέον γὰρ θεοῦ", "ἀσεβές", "τὴν ἀκαιρίαν", "τὴν ἀμετρίαν"),
        }
        for ref, phrases in excerpts.items():
            self.assertIn(f"python3.12 -B -m casaubon.patristics oration-27 {ref}\n", study)
            chapter = body.find(f"{{*}}div[@n='{ref}']")
            # Only direct paragraph text and tails, never a footnote's contents.
            runs = [s for p in chapter.findall("{*}p")
                    for s in (p.text, *(child.tail for child in p)) if s]
            for phrase in phrases:
                self.assertTrue(any(phrase in s for s in runs), phrase)
                self.assertTrue(any(phrase in s for s in linked), phrase)
                self.assertIn(phrase, sections[ref])
                self.assertIn(f"*{phrase}*", study)
        variant = "εὐσεβὲς acd"
        self.assertTrue(any(variant in (n.text or "") for n in
                            body.findall("{*}div[@n='5']/{*}p/{*}note")))
        self.assertIn(variant, study)
        self.assertTrue(any(variant in s for s in linked))
        self.assertNotIn(variant, "\n".join(sections.values()))

    def test_mistiming_as_a_denial(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        q = "proceeds(spirit,father)"
        self.assertNotIn("oration-27", DOCS)
        self.assertEqual(DOCS["381"].claims[q], "Exposition of the 150, Spirit")
        trial = study.partition("```text\n")[2].partition("\n```")[0].splitlines()
        self.assertEqual(trial, ["use 381", f"A ? {q}", f"A - {q}", f"A ? {q}"])
        moves = list(dialogue.iter_history(trial))
        self.assertEqual(moves[1].reply[0], f"SUPPORTED  {q}")
        self.assertEqual(moves[-1].reply[0], f"BOTH  {q}")
        self.assertEqual(moves[-1].samples[0][:2], (("381",), ("!" + q,)))
        self.assertEqual(re.findall(r"`(SUPPORTED|BOTH)`", study), ["SUPPORTED", "BOTH"])
