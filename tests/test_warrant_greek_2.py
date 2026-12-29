"""Eusebius, Against Marcellus 1.4.39–41, 45–46, 53–54 and 59–62, ed. Klostermann.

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

    def _checked_extracts(self, sections):
        """Build expected chains from the TEI before comparing the reader."""
        path = ROOT / "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"
        self.assertTrue(path.is_file())
        ns = {"": "http://www.tei-c.org/ns/1.0"}
        chapter = ET.parse(path).find(
            ".//div[@subtype='book'][@n='1']/div[@subtype='chapter'][@n='4']", ns)
        self.assertIsNotNone(chapter)

        def visible(node):
            return " ".join("".join(node.itertext()).split())

        reading = patristics.read_edition("marcellus")[2]
        extracts = {}
        openings = {}
        for n in sections:
            ref = f"1.4.{n}"
            paragraph, = chapter.findall(f"div[@n='{n}']/p", ns)
            raw = visible(paragraph)
            self.assertEqual(reading[ref], raw)
            quotes = paragraph.findall("quote", ns)
            self.assertEqual(len(quotes), 2 if n in (41, 61, 62) else 1)
            expected = []
            for i, quote in enumerate(quotes):
                words = visible(quote)
                self.assertEqual(raw.count(words), 1)
                start = raw.index(words)
                end = start + len(words)
                extracts[n, i] = words
                if n in (41, 46, 54, 60, 61, 62) and i == 0:
                    self.assertEqual(quote.get("rend"), "blockquote; merge")
                    self.assertIsNone(quote.find("label", ns))
                    self.assertEqual(start, 0)
                    expected.append(openings[n - 1] + ((ref, start, end, ()),))
                else:
                    label, = quote.findall("label", ns)
                    self.assertTrue(words.startswith(visible(label)))
                    row = (ref, start, end, ((start, start + len(visible(label))),))
                    expected.append((row,))
            if n in (40, 45, 53, 59, 60, 61):
                self.assertEqual(end, len(raw))
                openings[n] = expected[-1]
            self.assertEqual(patristics.marcellus_quotation_chains(ref), expected)
        return reading, extracts

    def test_charge_and_supplied_wording(self):
        reading, extracts = self._checked_extracts((39, 40, 41, 45, 46, 53, 54))
        after = reading["1.4.39"].partition(extracts[39, 0])[2]
        self.assertIn("ἀπὸ τοῦ Ναρκίσσου ἐπὶ τὸν Εὐσέβιον μεταβαίνει", after)
        self.assertIn("ἕτερον θεὸν τὸν λόγον ὀνομάσαι, οὐσίᾳ τε καὶ δυνάμει",
                      extracts[40, 0])
        intro = "γέγραφεν δ’ αὐταῖς λέξεσιν οὕτως· "
        self.assertTrue(extracts[41, 0].startswith(intro))
        image = extracts[41, 0][len(intro):]
        self.assertIn("ἡ εἰκὼν καὶ τὸ οὗ ἐστιν ἡ εἰκὼν", image)
        self.assertIn("δύο μὲν οὐσίαι καὶ δύο πράγματα καὶ δύο δυνάμεις", image)
        self.assertEqual(image.count("δύο"), 3)
        self.assertNotIn("θεο", image)
        self.assertTrue(extracts[41, 1].startswith("(Nr. 75)"))
        self.assertIn("μηδὲ δύο οὐσίας τε καὶ πράγματα καὶ δυνάμεις καὶ θεοὺς",
                      extracts[46, 0])
        self.assertIn("πρῶτον εἶναι θεὸν καὶ δεύτερον, ὡς Νάρκισσος αὐταῖς λέξεσιν",
                      extracts[53, 0])
        self.assertLess(extracts[54, 0].index("δύο εἰσίν"),
                        extracts[54, 0].index("εἰ τοίνυν Νάρκισσος"))

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Which invitation belongs to the reply?")[2].split("\n## ", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for cues in (("§41", "image", "§46", "θεοὺς"),
                     ("Narcissus’s words extend through", "δύο εἰσίν",
                      "Marcellus concedes", "where the inner report ends")):
            with self.subTest(cues=cues):
                self.assertTrue(any(all(cue in p for cue in cues) for p in paragraphs),
                                f"No paragraph connects {cues}")

    def test_what_the_appellations_count(self):
        reading, extracts = self._checked_extracts((39, 40, 41))
        self.assertIn("ἀπὸ τοῦ Ναρκίσσου ἐπὶ τὸν Εὐσέβιον",
                      reading["1.4.39"].partition(extracts[39, 0])[2])
        self.assertTrue(extracts[40, 0].startswith("(Nr. 72)"))
        self.assertTrue(extracts[41, 1].startswith("(Nr. 75)"))
        intro, marker, image = extracts[41, 0].partition("οὕτως· ")
        self.assertEqual(intro + marker, "γέγραφεν δ’ αὐταῖς λέξεσιν οὕτως· ")
        self.assertEqual(re.findall(r"δύο (?:μὲν )?(\w+)", image),
                         ["οὐσίαι", "πράγματα", "δυνάμεις"])
        self.assertTrue(image.endswith("ὡς καὶ τοσαῦται προσηγορίαι."))
        # The acute of isolated θεόν becomes grave before τὸν λόγον in §40.
        charge = r"ἕτερον θε[όὸ]ν"
        self.assertRegex(extracts[40, 0], charge)
        self.assertNotRegex(image, charge)

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Which invitation belongs to the reply?")[2].split("\n## ", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for cues in (("§41", "τοσαῦται προσηγορίαι", "appellations", "ἕτερον θεὸν"),
                     ("§53", "a first god and a second", "§41", "οὕτως"),
                     ("Narcissus’s words extend through", "δύο εἰσίν",
                      "Marcellus concedes", "where the inner report ends")):
            with self.subTest(cues=cues):
                self.assertTrue(any(all(cue in p for cue in cues) for p in paragraphs),
                                f"No paragraph connects {cues}")

    def test_return_to_the_charge(self):
        reading, extracts = self._checked_extracts((40, 41, 59, 60, 61, 62))
        self.assertTrue(extracts[61, 1].startswith("(Nr. 91)"))
        self.assertIn("Εὐσέβιος μόνον ἄνθρωπον", extracts[61, 1])
        self.assertTrue(extracts[62, 0].startswith("οὐ φανερῶς"))
        first, later = extracts[40, 0], extracts[62, 1]
        frame = reading["1.4.62"].removeprefix(extracts[62, 0]).removesuffix(later)
        self.assertIn("τὸν αὐτὸν κατεμέμφετο ὡς θεὸν ἀναγορεύοντα τὸν υἱόν", frame)
        self.assertTrue(frame.rstrip().endswith("γράφων οὕτως"))
        for charge in (first, later):
            self.assertTrue(charge.startswith("(Nr. 72) διελεῖν γὰρ τὸν λόγον"))
        self.assertIn("τολμήσας καὶ ἕτερον θεὸν τὸν λόγον ὀνομάσαι", first)
        self.assertIn("τολμήσας, καὶ ἕτερον θεὸν τὸν λόχον ὀνομάσας", later)
        self.assertTrue(later.endswith("ἐκπέπτωκεν."))
        self.assertIn("ἐκπέπτωκεν ἔνεστιν σαφῶς", first)
        self.assertIn("ἡ εἰκὼν", extracts[41, 0])

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Which invitation belongs to the reply?")[2].split("\n## ", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for cues in (("§62", "Nr. 91", "κατεμέμφετο", "Nr. 72"),
                     ("§40", "τὸν λόγον ὀνομάσαι", "§62", "τὸν λόχον ὀνομάσας",
                      "ἐκπέπτωκεν", "no independent evidence of Eusebius’s wording")):
            with self.subTest(cues=cues):
                self.assertTrue(any(all(cue in p for cue in cues) for p in paragraphs),
                                f"No paragraph connects {cues}")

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
