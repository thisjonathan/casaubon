"""Check the article against the reader and independently against the TEI.

Greek excerpts from Eusebius, Against Marcellus 2.2.31–32, 36–41, ed. Klostermann,
Open Greek and Latin, First1KGreek, CC BY-SA 4.0. See sources/_texts/first1k/README.md.
"""
import inspect
import re
import unittest
from unittest.mock import patch
from xml.etree import ElementTree as ET

from casaubon import patristics
from casaubon.registry import ROOT


class SculptorTests(unittest.TestCase):
    def test_guillemets_inside_the_report(self):
        spans = getattr(patristics, "punctuation_spans", None)
        self.assertTrue(callable(spans))
        self.assertIn("guillemets", inspect.signature(spans).parameters)
        for ref in ("2.2.37", "2.2.38"):
            self.assertEqual(spans("marcellus", ref), [])
        marked = spans("marcellus", "2.2.38", guillemets=True)
        self.assertEqual(marked, [(836, 854)])
        result = patristics.concordance(
            "ποιήσωμεν", edition="marcellus", reference="2.2.38",
            whole_words=True, include_quote=True, limit=2)
        self.assertFalse(result["truncated"])
        hits = result["hits"]
        self.assertEqual([h["enclosing_quote"] for h in hits], [(0, 922, ())] * 2)
        self.assertEqual([any(a <= h["start"] and h["end"] <= b for a, b in marked)
                          for h in hits], [False, True])

        split = spans("marcellus", "2.2.37", guillemets=True)
        self.assertEqual(split[:2], [(67, 85), (92, 125)])
        text = patristics.read_edition("marcellus")[2]["2.2.37"]
        self.assertEqual(text[split[0][1]:split[1][0]], "« ἔφη »")

        body = ET.fromstring(f'<div xmlns="{patristics.TEI[1:-1]}">'
                             '<div n="1"><p>‘a’»b«»c</p></div>'
                             '<div n="2"><p>d«</p></div></div>')
        with patch.object(patristics, "_load_edition", return_value=("", body)):
            self.assertEqual(spans("marcellus", "1"), [(1, 2)])
            self.assertEqual(spans("marcellus", "1", guillemets=True), [(4, 5)])
            self.assertEqual(spans("marcellus", "2", guillemets=True), [])
            with self.assertRaises(ValueError):
                spans("marcellus", "3", guillemets=True)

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

    def chapter_quotes(self):
        path = ROOT / "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        chapter = ET.parse(path).find(
            ".//div[@subtype='book'][@n='2']/div[@subtype='chapter'][@n='2']", ns)
        quotes = {}
        for n in range(36, 42):
            quote, = chapter.findall(f"div[@n='{n}']/p/quote", ns)
            quotes[n] = quote
        return chapter, quotes, ns

    def test_frame_in_the_edition(self):
        chapter, quotes, ns = self.chapter_quotes()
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

    def test_gods_thought_and_the_words_preparation(self):
        chapter, _, ns = self.chapter_quotes()
        previous, opening = chapter.findall("div[@n='31']/p/quote", ns)
        continuation, following = chapter.findall("div[@n='32']/p/quote", ns)
        self.assertEqual(opening.findtext("label", namespaces=ns), "(Nr. 53)")
        self.assertEqual(continuation.get("rend"), "blockquote, merge")
        self.assertIsNone(continuation.find("label", ns))
        self.assertEqual(following.findtext("label", namespaces=ns), "(Nr. 56)")

        chain, other = patristics.marcellus_quotation_chains("2.2.32")
        self.assertEqual(chain, (("2.2.31", 263, 415, ((263, 271),)),
                                 ("2.2.32", 0, 179, ())))
        self.assertEqual(other, (("2.2.32", 292, 387, ((292, 300),)),))
        texts = patristics.read_edition("marcellus")[2]
        thought = "ἐν τῇ αὐτοῦ διανοίᾳ"
        wisdom = "χωρὶς λόγου καὶ τῆς προσούσης τῷ λόγῳ σοφίας"
        for (ref, start, end, _), quote, phrase in zip(
                chain, (opening, continuation), (thought, wisdom)):
            raw = " ".join("".join(quote.itertext()).split())
            self.assertEqual(texts[ref][start:end], raw)
            self.assertIn(phrase, raw)
        self.assertEqual(texts["2.2.31"][180:263].strip(), previous.tail.strip())
        self.assertEqual(texts["2.2.32"][179:292].strip(), continuation.tail.strip())

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        paragraphs = article.read_text(encoding="utf-8").split("\n\n")
        comparison = next((" ".join(p.split()) for p in paragraphs
                           if "marcellus 2.2.31–32" in p), "")
        for anchor in ("Nr. 53", thought, wisdom, "heaven", "§40", "Nr. 54",
                       "the Word’s preparation", "how God plans"):
            self.assertIn(anchor, comparison)

    def test_word_prepares_and_makes_the_world(self):
        _, quotes, ns = self.chapter_quotes()
        quote = quotes[40]
        self.assertEqual(quote.findtext("label", namespaces=ns), "(Nr. 54)")
        self.assertEqual(quote.get("rend"), "blockquote")
        raw = " ".join("".join(quote.itertext()).split())
        text = patristics.read_edition("marcellus")[2]["2.2.40"]
        spans = patristics.quotation_spans("marcellus", "2.2.40", include_labels=True)
        self.assertEqual(spans, [(53, 432, ((53, 61),))])
        self.assertEqual(text[53:432], raw)
        self.assertEqual(text[53:61], "(Nr. 54)")
        phrases = ("τοῦ κόσμου ποιητής", "ἔνδον νοητῶς")
        for phrase in phrases:
            result = patristics.concordance(
                phrase, edition="marcellus", reference="2.2.40", whole_words=True,
                include_quote=True, limit=1)
            self.assertFalse(result["truncated"])
            self.assertEqual(len(result["hits"]), 1)
            hit = result["hits"][0]
            self.assertEqual(hit["enclosing_quote"], spans[0])
            self.assertEqual(raw[hit["start"] - 53:hit["end"] - 53], phrase)

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        paragraphs = article.read_text(encoding="utf-8").split("\n\n")
        comparison = next((" ".join(p.split()) for p in paragraphs
                           if "marcellus 2.2.40" in p), "")
        for anchor in ("marcellus 2.2.40", "Nr. 54", "§38", "sculptor", "Word",
                       "world", "ἑτοιμάζων", *phrases,
                       "../studies/11-counterpositions.md#does-marcellus-supply-collapses-premise"):
            self.assertIn(anchor, comparison)
