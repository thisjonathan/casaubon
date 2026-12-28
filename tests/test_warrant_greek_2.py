"""Eusebius, Against Marcellus 1.4.53–54, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.registry import ROOT


class NarcissusTests(unittest.TestCase):
    def test_invitation_in_the_rejoinder(self):
        path = ROOT / "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"
        self.assertTrue(path.is_file())
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        chapter = ET.parse(path).find(
            ".//div[@subtype='book'][@n='1']/div[@subtype='chapter'][@n='4']", ns)
        self.assertIsNotNone(chapter)
        previous, = chapter.findall("div[@n='53']/p/quote", ns)
        self.assertIn("πρῶτον εἶναι θεὸν καὶ δεύτερον", "".join(previous.itertext()))
        paragraph, = chapter.findall("div[@n='54']/p", ns)
        quote, = paragraph.findall("quote", ns)
        self.assertEqual(quote.get("rend"), "blockquote; merge")
        # The page break splits the quotation across two XML text nodes.
        raw = " ".join("".join(quote.itertext()).split())
        self.assertEqual(raw, " ".join("".join(paragraph.itertext()).split()))
        ref = "1.4.54"
        self.assertEqual(patristics.read_edition("marcellus")[2][ref], raw)
        frame = (0, len(raw))
        self.assertEqual(frame, (0, 441))
        self.assertEqual(patristics.quotation_spans("marcellus", ref), [frame])

        plural = "ποιήσωμεν ἄνθρωπον κατ’ εἰκόνα ἡμετέραν καὶ καθ’ ὁμοίωσιν"
        singular = "καὶ ἐποίησεν ὁ θεὸς τὸν ἄνθρωπον"
        invitations = [(28, 85), (331, 388)]
        narration = [(407, 439)]
        for phrase, expected in ((plural, invitations), (singular, narration)):
            spans = [m.span() for m in re.finditer(re.escape(phrase), raw)]
            self.assertEqual(spans, expected)
            result = patristics.concordance(
                phrase, edition="marcellus", reference=ref, whole_words=True,
                include_quote=True, limit=3)
            self.assertFalse(result["truncated"])
            self.assertEqual([(h["start"], h["end"]) for h in result["hits"]], spans)
            for hit in result["hits"]:
                self.assertEqual(hit["enclosing_quote"], (*frame, ()))

        condition = "εἰ τοίνυν Νάρκισσος διὰ τοῦτο διαιρεῖν δυνάμει τὸν λόγον τοῦ πατρὸς ἐθέλοι"
        self.assertEqual(raw.count(condition), 1)
        start = raw.index(condition)
        self.assertEqual(start, 204)
        marked = patristics.punctuation_spans("marcellus", ref, guillemets=True)
        self.assertEqual(marked, invitations + narration)
        self.assertEqual([(a, b) for a, b in marked if a >= start + len(condition)
                          and raw[a:b] == plural], [invitations[1]])
        self.assertIn("αὐτὸς γέγραφεν", raw[invitations[1][1]:narration[0][0]])

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Which invitation belongs to the reply?")[2].split("\n## ", 1)[0]
        self.assertTrue(section, "Missing discussion of the two invitations in 1.4.54")
        discussion = " ".join(section.split())
        for cue in ("marcellus 1.4.54", plural, singular, "εἰ τοίνυν Νάρκισσος",
                    "division in power", "first god and a second", "Genesis Rabbah",
                    "8.9", "multiple deities", "only the second", "αὐτὸς γέγραφεν"):
            self.assertIn(cue, discussion)
        for a, b in [frame, *marked]:
            self.assertIn(f"[{a}:{b}]", discussion)

    def test_power_and_the_visitors_question(self):
        text = patristics.read_edition("marcellus")[2]
        # The narrator changes targets outside Nr. 71. The charge is in Nr. 72.
        (_, end), = patristics.quotation_spans("marcellus", "1.4.39")
        self.assertIn("ἀπὸ τοῦ Ναρκίσσου ἐπὶ τὸν Εὐσέβιον", text["1.4.39"][end:])
        (start, end), = patristics.quotation_spans("marcellus", "1.4.40")
        charge = text["1.4.40"][start:end]
        for phrase in ("ἕτερον θεὸν", "οὐσίᾳ τε καὶ δυνάμει"):
            self.assertIn(phrase, charge)
        chain, = patristics.marcellus_quotation_chains("1.4.54")
        self.assertEqual([row[0] for row in chain], ["1.4.53", "1.4.54"])

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Which invitation belongs to the reply?")[2].split("\n## ", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for cues in (
            ("[28:85]", "[331:388]", "only the second", "204"),
            ("§§39–40", "from Narcissus to Eusebius", "ἕτερον θεὸν",
             "οὐσίᾳ τε καὶ δυνάμει", "§53"),
            ("division in power", "visitors", "several gods", "paraphrase", "8.9"),
        ):
            with self.subTest(cues=cues):
                self.assertTrue(any(all(cue in p for cue in cues) for p in paragraphs),
                                f"No paragraph connects {cues}")
