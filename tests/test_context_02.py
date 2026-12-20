"""Check the voices in Oration 31 §18 and replay the Alexandrian count trials."""
import json
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon.dialogue import Session
from casaubon.registry import DOCS, ROOT


class HypostasisContextTests(unittest.TestCase):
    def setUp(self):
        study = ROOT / "docs/studies/02-hypostasis.md"
        self.assertTrue(study.is_file())
        self.study = study.read_text(encoding="utf-8")

    def test_objection_and_reply_in_chapter_18(self):
        base = "sources/_texts/first1k"
        manifest = json.loads((ROOT / base / "editions.json").read_text(encoding="utf-8"))
        filename = manifest["editions"]["oration-31"]["file"]
        self.assertEqual(filename, "tlg2022.tlg011.1st1K-grc1.xml")
        xml = ET.parse(ROOT / base / filename)
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}author"), "Gregory of Nazianzus")
        self.assertEqual(xml.findtext(".//{*}titleStmt/{*}title"), "De Spiritu Sancto (Orat. 31)")
        self.assertEqual(xml.findtext(".//{*}imprint/{*}date"), "1899")
        self.assertEqual(xml.findtext(".//{*}publicationStmt/{*}date"), "2014")
        chapter = xml.find(".//{*}body/{*}div[@type='edition']/{*}div[@subtype='chapter'][@n='18']")
        self.assertIsNotNone(chapter)
        paragraph = chapter.find("{*}p")
        self.assertIsNotNone(paragraph)
        # The reply spans a printed line break before the first apparatus note.
        self.assertEqual(paragraph[0].tag, "{http://www.tei-c.org/ns/1.0}lb")
        self.assertEqual(paragraph[0].get("n"), "15")
        opening = " ".join((paragraph.text + paragraph[0].tail).split())
        objection = "Συναριθμεῖται, φής, τὰ ὁμοούσια·"
        reply = ("πᾶς ἀριθμὸς τῆς ποσότητος τῶν ὕπο κε ὑποκειμένων μέν ὢν ἐστὶ δηλωτικός, "
                 "οὐ τῆς φύσεως τῶν πραγμάτων ;")
        self.assertTrue(opening.startswith(objection))
        self.assertIn("ἢ ἀγνοεῖς, ὅτι " + reply, opening)
        self.assertIn("Oration 31 §18", self.study)
        self.assertIn(f"../../{base}/{filename}#L1537", self.study)
        self.assertIn(f"../../{base}/README.md", self.study)
        self.assertIn(f"/blob/{manifest['commit']}/data/tlg2022/tlg011/{filename}", self.study)
        self.assertIn("casaubon.patristics oration-31 18", self.study)
        quotes = [line[2:] for line in self.study.splitlines() if line.startswith("> ")]
        self.assertIn(objection, quotes)
        self.assertIn(reply, quotes)
        self.assertLess(quotes.index(objection), quotes.index(reply))

    def test_withhold_only_the_personal_count(self):
        retained = ("count(essences,one)", "sameessence(word,father)")
        three = "count(hypostases,three)"
        one = "count(hypostases,one)"
        self.assertEqual(set(DOCS["362"].claims), {*retained, three})
        self.assertNotIn("oration-31", DOCS)
        trials = [block for block in re.findall(r"```dialogue\n(.*?)\n```", self.study, re.S)
                  if "A + sameessence(word,father)" in block]
        self.assertEqual(len(trials), 1)
        session = Session()
        for line in trials[0].splitlines():
            reply = session.turn(line)
            if "?" in line:
                self.assertEqual(reply[0].split()[0], line.partition("#")[2].strip())
        self.assertEqual([row[:4] for row in session.samples], [
            ((), (), retained[0], "open"),
            ((), retained[:1], retained[1], "open"),
            ((), retained, three, "open"),
            ((), retained, one, "open"),
            (("362",), retained, three, "supported"),
            (("362",), retained, one, "opposed"),
        ])
        self.assertEqual(session.voices["A"].lexicon, {"hypostasis": "person"})
        self.assertIn("hypostasesThreeExcludesOne", " ".join(reply))

    def test_pool_continues_the_two_witness_session(self):
        question = "T&A ? count(hypostases,three)"
        before, marker, _ = self.study.partition(f"`{question}`")
        self.assertTrue(marker)
        # Follow the reader's most recent session, including any intervening trial.
        blocks = re.findall(r"```(?:text|dialogue)\n(.*?)\n```", before, re.S)
        self.assertTrue(blocks)
        session = Session()
        for line in blocks[-1].splitlines():
            session.turn(line)
        self.assertEqual(set(session.voices), {"T", "A"})
        self.assertIn(blocks[-1], before.rsplit("\n### ", 1)[-1])
        reply = session.turn(question)
        self.assertEqual(session.samples[-1][:4],
                         (("Tert25", "362"), (), "count(hypostases,three)", "supported"))
        self.assertIn("←  362 ·", reply[1])
        self.assertEqual(session.turn("T ? three hypostases")[0].split()[0], "OPEN")
        self.assertEqual(session.turn("A ? three hypostases")[0].split()[0], "SUPPORTED")
