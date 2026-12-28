"""Check the article against the reader and independently against the TEI.

Greek excerpts from Eusebius, Against Marcellus 2.2.36–41, ed. Klostermann,
Open Greek and Latin, First1KGreek, CC BY-SA 4.0. See sources/_texts/first1k/README.md.
"""
import re
import unittest
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.registry import ROOT


class SculptorTests(unittest.TestCase):
    def test_two_exhortations_one_quotation(self):
        def search(term):
            result = patristics.concordance(
                term, edition="marcellus", reference="2.2.38", whole_words=True,
                include_quote=True, limit=2)
            self.assertFalse(result["truncated"])
            return result["hits"]

        hits = search("ποιήσωμεν")
        spans = [(h["start"], h["end"]) for h in hits]
        self.assertEqual(spans, [(679, 688), (836, 845)])
        self.assertEqual([h["enclosing_quote"] for h in hits], [(0, 922, ())] * 2)
        citation = search("ποιήσωμεν ἄνθρωπον")
        self.assertEqual([(h["start"], h["end"]) for h in citation], [(836, 854)])

        text = patristics.read_edition("marcellus")[2]["2.2.38"]
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        study = " ".join(article.read_text(encoding="utf-8").split())
        self.assertIn("marcellus 2.2.38", study)
        for (start, end), speech in zip(spans, (
                "ἄγε ποιήσωμεν, ἄγε πλάσωμεν ἀνδριάντα", "ποιήσωμεν ἄνθρωπον")):
            self.assertEqual(text[start:end], "ποιήσωμεν")
            self.assertEqual(text.index(speech) + speech.index("ποιήσωμεν"), start)
            self.assertIn(speech, study)
            self.assertIn(f"[{start}:{end}]", study)
        for phrase in ("πρὸς αὐτὸν ὡς πρὸς ἕτερον", "οὐκ ἄλλῳ τινὶ ἀλλὰ τῷ ἑαυτοῦ λόγῳ"):
            self.assertIn(phrase, text)
            self.assertIn(phrase, study)
        self.assertIn("συμπαρών τε καὶ συμπλάττων", study)
        self.assertIn("count every addressee who contributes as an external helper", study)

    def test_frame_in_the_edition(self):
        path = ROOT / "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        chapter = ET.parse(path).find(
            ".//div[@subtype='book'][@n='2']/div[@subtype='chapter'][@n='2']", ns)
        quotes = {}
        for n in range(36, 42):
            quote, = chapter.findall(f"div[@n='{n}']/p/quote", ns)
            quotes[n] = quote
        self.assertEqual([q.findtext("label", namespaces=ns) for q in quotes.values()],
                         ["(Nr. 52)", None, None, "(Nr. 108)", "(Nr. 54)", "(Nr. 34)"])
        for n in (37, 38):
            self.assertEqual(quotes[n].get("rend"), "blockquote, merge")
        self.assertIn("συμπαρών τε καὶ συμπλάττων", quotes[37].text)
        self.assertIn("οὐκ ὄντος ἑτέρου θεοῦ", quotes[37].text)
        self.assertIn("Μάρκελλος", quotes[41].tail)
        self.assertEqual(chapter.findall("div[@n='42']//quote", ns), [])

        # In this quote only a page break interrupts the running text.
        raw = " ".join("".join(quotes[38].itertext()).split())
        self.assertEqual(raw, patristics.read_edition("marcellus")[2]["2.2.38"])
        self.assertEqual([m.span() for m in re.finditer(r"\bποιήσωμεν\b", raw)],
                         [(679, 688), (836, 845)])
