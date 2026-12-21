"""Oration 28 §§5–6, Mason, Open Greek and Latin First1KGreek, CC BY-SA 4.0.
Unchanged excerpts and edition links in docs/history/negative-language.md.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue, patristics
from casaubon.registry import DOCS, ROOT


STUDY = ROOT / "docs/history/negative-language.md"
XML = "tlg2022.tlg008.1st1K-grc1.xml"


class NegativeLanguageTests(unittest.TestCase):
    def test_history_route_and_mason(self):
        guide = (ROOT / "docs/history.md").read_text(encoding="utf-8")
        link = "](history/negative-language.md)"
        self.assertEqual(guide.count(link), 1)
        self.assertIn(link, guide.partition("## 325–382")[2].split("\n## ")[0])
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        for path in re.findall(r"\]\(([^)#]+)", study):
            if "://" not in path:
                self.assertTrue((STUDY.parent / path).is_file(), path)
        self.assertIn("](../../sources/_texts/first1k/README.md#editions-and-reuse)", study)
        raw = (ROOT / "sources/_texts/first1k" / XML).read_bytes()
        body = ET.fromstring(raw).find(".//{*}body/{*}div")
        lines = raw.decode().splitlines()
        spans = re.findall(r"\]\(../../sources/_texts/first1k/" + re.escape(XML)
                           + r"#L(\d+)-L(\d+)\)", study)
        linked = ["\n".join(lines[int(a)-1:int(b)]) for a, b in spans]
        _, urn, sections = patristics.read_edition("oration-28")
        self.assertEqual(urn, body.get("n"))
        for ref, phrases in {
            "5": ("τὸ δὲ ἡμέτερον", "ἄληπτός τε καὶ ἀπερίληπτος",
                  "οὐχ ὅτι ἔστιν, ἀλλ’ ἥτις ἐστίν", "ὑπερέχει πάντα νοῦν"),
            "6": ("τὸν τῆς κιθάρας δημιουργὸν", "διανοίᾳ περιλαμβάνηται"),
        }.items():
            self.assertIn(f"python3.12 -B -m casaubon.patristics oration-28 {ref}\n", study)
            chapter = body.find(f"{{*}}div[@n='{ref}']")
            runs = [s for p in chapter.findall("{*}p")
                    for s in (p.text, *(child.tail for child in p)) if s]
            for phrase in phrases:
                self.assertTrue(any(phrase in s for s in runs), phrase)
                self.assertTrue(any(phrase in s for s in linked), phrase)
                self.assertIn(phrase, sections[ref])
                self.assertIn(f"*{phrase}*", study)
        note = "may be taken either with"
        self.assertTrue(any(note in (n.text or "") for n in
                            body.findall("{*}div[@n='5']/{*}p/{*}note")))
        self.assertTrue(any(note in s for s in linked))
        self.assertNotIn(note, sections["5"])

    def test_mason_on_creation_in_section_six(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        raw = (ROOT / "sources/_texts/first1k" / XML).read_text(encoding="utf-8")
        chapter = ET.fromstring(raw).find(".//{*}body/{*}div/{*}div[@n='6']")
        notes = [n.text for n in chapter.findall("{*}p/{*}note") if n.text]
        reading = patristics.read_edition("oration-28")[2]["6"]
        for start, end, phrase in (
            (675, 680, "beyond that, we have no certainty"),
            (754, 793, "creative power, rational method"),
            (754, 793, "God with what we have imagined"),
        ):
            with self.subTest(phrase=phrase):
                link = f"](../../sources/_texts/first1k/{XML}#L{start}-L{end})"
                self.assertIn(link, study)
                span = "\n".join(raw.splitlines()[start - 1:end])
                self.assertTrue(any(note in span and phrase in " ".join(note.split())
                                    for note in notes))
                self.assertNotIn(phrase, reading)

    def test_denial_with_and_without_nicaea(self):
        self.assertTrue(STUDY.is_file(), STUDY)
        study = STUDY.read_text(encoding="utf-8")
        q = "sameessence(word,father)"
        self.assertNotIn("oration-28", DOCS)
        self.assertEqual(DOCS["325"].claims[q], "Profession §1")
        trial = study.partition("```text\n")[2].partition("\n```")[0].splitlines()
        self.assertEqual(trial, [f"A ? {q}", f"A ? !{q}", f"A - {q}", f"A ? {q}",
                                 "B uses 325", f"B ? {q}", f"B - {q}", f"B ? {q}"])
        moves = list(dialogue.iter_history(trial))
        denial = ("!" + q,)
        expected = [((), (), q, "open"), ((), (), "!" + q, "open"),
                    ((), denial, q, "opposed"), (("325",), (), q, "supported"),
                    (("325",), denial, q, "both")]
        self.assertEqual([moves[i].samples[0][:4] for i in (0, 1, 3, 5, 7)], expected)
        self.assertEqual(re.findall(r"`(OPEN|OPPOSED|SUPPORTED|BOTH)`", study),
                         ["OPEN", "OPPOSED", "SUPPORTED", "BOTH"])
