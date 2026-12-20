"""Check the Nicaea study against the TEI and replay its hypothetical reader."""

import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import dialogue
from casaubon.registry import ROOT


STUDY = ROOT / "docs/studies/01-nicaea.md"
EDITIONS = ROOT / "sources/_texts/first1k"


class NicaeaContextTests(unittest.TestCase):
    def test_report_across_page_break_in_chapter_eleven(self):
        manifest = json.loads((EDITIONS / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["arians-1"]["file"]
        self.assertEqual(filename, "tlg2035.tlg130.1st1K-grc1.xml")
        xml = ET.parse(EDITIONS / filename)
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}author"), "Athanasius")
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}title"), "Oratio I contra Arianos")
        self.assertEqual(xml.findtext(".//{*}imprint/{*}date"), "1884")
        self.assertEqual(xml.findtext(".//{*}publicationStmt/{*}date"), "2018")
        chapter = xml.find(".//{*}body/{*}div/{*}div[@n='11']")
        self.assertIsNotNone(chapter)
        self.assertEqual(chapter.get("subtype"), "chapter")
        page = chapter.find("./{*}p/{*}pb[@n='12']")
        self.assertIsNotNone(page)
        # Unchanged excerpts from Open Greek and Latin, First1KGreek, Bright I §11,
        # CC BY-SA 4.0. The study links the pinned upstream file checked below.
        frame = "γράφοντες εἰρήκατε"
        report = "οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ"
        comparison = "ταὐτόν ἐστι λέγειν ὑμᾶς"
        alternative = "ἦν ποτε ὅτε οὐκ ἦν"
        self.assertIn(f"{frame}, ‘ {report}", "".join(chapter.itertext()))
        self.assertIn(f"{comparison}, ‘{alternative}", page.tail)
        self.assertIn("πρὸ τοῦ Λόγου σημαίνει", page.tail)

        study = STUDY.read_text(encoding="utf-8")
        locator = f"../../sources/_texts/first1k/{filename}#L508-L530"
        self.assertIn(f"[*Against the Arians* I, §11]({locator})", study)
        section = study.split(locator, 1)[1].split("\n## ", 1)[0]
        upstream = ("https://github.com/OpenGreekAndLatin/First1KGreek/blob/"
                    f"{manifest['commit']}/data/tlg2035/tlg130/{filename}#L508-L530")
        self.assertIn(f"({upstream})", section)
        self.assertIn("(../../sources/_texts/first1k/README.md)", section)
        self.assertIn("casaubon.patristics arians-1 11", section)
        for phrase in (frame, report, comparison, alternative):
            self.assertIn(phrase, section)

        # One match spans printed lines 516–517. Count the entire chapter,
        # including text beyond the study's citation and after the page break.
        text = " ".join("".join(chapter.itertext()).split())
        short = "οὐκ ἦν"
        catalog = json.loads((ROOT / "sources/catalog.json").read_text(encoding="utf-8"))
        clauses = [row["excerpt"] for row in catalog if row["id"] == "nicaea-before"]
        self.assertEqual(len(clauses), 1)
        self.assertEqual(text.count(short), 7)
        self.assertEqual(text.count(clauses[0]), 0)
        self.assertIn(
            f"Within §11 a search for {short} finds seven occurrences. "
            "The whole Nicene clause finds none.",
            " ".join(section.split()),
        )

    def test_report_does_not_add_a_second_sign_to_the_anathema(self):
        claim = "priorabsence(word)"
        for act, expected in (("~", "opposed"), ("+", "both")):
            with self.subTest(act=act):
                session = dialogue.Session()
                session.turn("Defender uses 325")
                session.turn(f"Defender {act} {claim}")
                session.turn(f"Defender ? {claim}")
                self.assertEqual(session.samples[-1][:4],
                                 (("325",), () if act == "~" else (claim,), claim, expected))

    def test_documented_report_and_temporary_assent(self):
        study = STUDY.read_text(encoding="utf-8")
        blocks = re.findall(r"^```plaintext\n(.*?)^```$", study, re.MULTILINE | re.DOTALL)
        trials = [block for block in blocks if "Defender ~ priorabsence(word)" in block]
        self.assertEqual(len(trials), 1, "Missing or duplicate §11 trial")
        moves = list(dialogue.iter_history(trials[0].splitlines()))
        self.assertEqual([m.op for m in moves], ["uses", "~", "?", "push", "+", "?", "pop", "?"])
        claim = "priorabsence(word)"
        self.assertEqual(moves[1].reply[0], f"REPORTED  {claim}  (no commitment)")
        self.assertEqual(moves[4].reply[0], f"BEFORE COMMITMENT  OPPOSED  {claim}")
        for move in moves:
            if move.actors:
                self.assertEqual(move.actors, ("Defender",))
            if move.samples or move.op == "~":
                actual = move.reply[0].removeprefix("BEFORE COMMITMENT  ").split()[0]
                self.assertEqual(move.text.partition("#")[2].strip(), actual, move.text)
        opposed = (("325",), (), claim, "opposed")
        both = (("325",), (claim,), claim, "both")
        # Assent also reports the newly introduced conflict on the same turn.
        self.assertEqual([[s[:4] for s in m.samples] for m in moves], [
            [], [], [opposed], [], [opposed, both], [both], [], [opposed],
        ])
        self.assertEqual(moves[-1].post_context(), (("325",), {}))
