"""Eusebius, Against Marcellus 2.3.25–29, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
XML = "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"


class ImageTests(unittest.TestCase):
    def test_nr_83_qualifies_the_flesh_in_the_reply_to_section_25(self):
        from casaubon import patristics

        chains = patristics.marcellus_quotation_chains
        readings = patristics.read_edition("marcellus")[2]
        first = ("2.3.27", 46, 379, ((46, 54),))
        self.assertEqual(chains("2.3.27"), [(first,)])
        self.assertEqual(chains("2.3.28"), [(first, ("2.3.28", 0, 241, ()))])
        self.assertEqual(chains("2.3.29"), [(("2.3.29", 19, 413, ((19, 27),)),)])
        # Read across the section break, stopping before Eusebius introduces Nr. 84.
        nr83, = chains("2.3.28")
        nr84, = chains("2.3.29")
        self.assertEqual([readings[ref][lo:hi] for ref, _, _, labels in nr83 + nr84
                          for lo, hi in labels], ["(Nr. 83)", "(Nr. 84)"])
        self.assertEqual([readings[ref][:start] for ref, start, _, _ in nr83[1:] + nr84],
                         ["", "καὶ πάλιν ἐπιφέρει "])
        self.assertEqual(readings["2.3.29"][19:27], "(Nr. 84)")
        passage = readings["2.3.27"]
        self.assertEqual(patristics.quotation_spans("marcellus", "2.3.27"), [(46, 379)])
        self.assertEqual(patristics.quotation_spans("marcellus", "2.3.28"), [(0, 241)])
        self.assertEqual(passage[46:54], "(Nr. 83)")
        self.assertEqual(passage[76:99], "εἰκόνα τοῦ ἀοράτου θεοῦ")
        self.assertEqual(passage[133:164], "τὴν προσγενομένην τῷ λόγῳ σάρκα")
        self.assertEqual(passage[166:208],
                         "ἵνα διὰ τοῦ ὁρατοῦ καὶ τὸ ἀόρατον φαίνηται")
        self.assertEqual(passage[267:289], "νῦν δηλονότι, ὁπηνίκα ")
        self.assertEqual(passage[289:339],
                         "τὴν κατ’ εἰκόνα τοῦ θεοῦ γενομένην ἀνείληφεν σάρκα")
        self.assertEqual(passage[341:378], "εἰκὼν ἀληθὴς τοῦ ἀοράτου θεοῦ γέγονεν")
        # The unity saying has a closing guillemet but no paired opener.
        self.assertEqual(patristics.punctuation_spans(
            "marcellus", "2.3.28", guillemets=True), [])
        self.assertEqual(readings["2.3.28"][100:148],
                         "διὰ τῆς εἰκόνος λέγοντι ἐγὼ καὶ ὁ πατὴρ ἕν ἐσμεν")
        self.assertEqual(readings["2.3.28"][151:195],
                         "οὕτε γὰρ τὸν λόγον οὕτε τὸν πατέρα τοῦ λόγου")
        self.assertEqual(readings["2.3.28"][196:241],
                         "χωρὶς τῆς εἰκόνος ταύτης γνῶναί τινα δυνατόν.")

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        comparison = article.read_text(encoding="utf-8").partition(
            "`marcellus 2.3.25`")[2].split("Cyril’s reading of “our”", 1)[0]
        discussion = " ".join(comparison.split())
        for cue in ("Nr. 83", passage[133:164], "the Word has become",
                    "a true image", "knowledge", "embodied humanity"):
            self.assertIn(cue, discussion)

    def test_nr_83_limits_the_son_alone_counterexample(self):
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## What can a comparison carry across?")[2].split("\n#", 1)[0]
        comparison = section.partition("who reserved the image for the Son alone.")[2]
        discussion = " ".join(comparison.partition("`marcellus 2.3.25`")[0].split())
        for cue in (f"[§27](../../{XML}#L895)", f"[§28](../../{XML}#L898)",
                    "Nr. 83", "a true image of the invisible God",
                    "the Word and his Father are the two objects of knowledge",
                    "the Son alone as the model in Nr. 84",
                    "what the Genesis explanation requires",
                    "contradict Cyril while leaving the reason given in Nr. 84 intact",
                    "the invisible might appear through the visible",
                    "“I and the Father are one”",
                    "whether their unity makes this image of the Son an image of the Father too",
                    "if “image of” has the same sense in both passages",
                    "and “the invisible God” means the Father, §27",
                    "§27 already calls the flesh itself his image",
                    "“of his own Word” by itself cannot secure Cyril’s conclusion"):
            self.assertIn(cue, discussion)

    def test_nr_83_distinguishes_knowledge_from_exclusive_image_bearing(self):
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## What can a comparison carry across?")[2].split("\n#", 1)[0]
        reply = section.partition("`marcellus 2.3.25`")[2].partition(
            "Cyril’s reading of “our”")[0]
        self.assertIn("`marcellus 2.3.27`", reply)
        discussion = " ".join(reply.split())
        self.assertIn("necessary for anyone to know the Word or his Father", discussion)
        self.assertIn("does not say that only flesh assumed by the Word "
                      "can bear the image", discussion)

    def test_image_links_distinguish_the_preceding_quotation_from_nr_84(self):
        from casaubon import patristics

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## What can a comparison carry across?")[2].split("\n#", 1)[0]
        self.assertIn("`marcellus 2.3.28`", section)
        _, _, readings = patristics.read_edition("marcellus")
        for label, ref, line in (("§27", "2.3.27", 895), ("§28", "2.3.28", 898),
                                 ("Nr. 84", "2.3.29", 901)):
            target = f"../../{XML}"
            self.assertIn(f"[{label}]({target}#L{line})", section)
            source = (article.parent / target).resolve()
            self.assertTrue(source.is_file())
            # These anchors point to single-line paragraphs in the pinned TEI.
            row = source.read_text(encoding="utf-8").splitlines()[line - 1]
            paragraph = ElementTree.fromstring(row.split("</p>", 1)[0] + "</p>")
            self.assertEqual(" ".join("".join(paragraph.itertext()).split()), readings[ref])

        self.assertEqual(patristics.quotation_spans(
            "marcellus", "2.3.28", include_rend=True),
            [(0, len(readings["2.3.28"]), "blockquote, merge")])
        self.assertTrue(readings["2.3.28"].endswith(
            "οὕτε γὰρ τὸν λόγον οὕτε τὸν πατέρα τοῦ λόγου "
            "χωρὶς τῆς εἰκόνος ταύτης γνῶναί τινα δυνατόν."))

    def test_explanations_follow_genesis_within_nr_84(self):
        from casaubon import patristics

        key, ref = "marcellus", "2.3.29"
        passage = patristics.read_edition(key)[2][ref]
        outer = patristics.quotation_spans(key, ref)
        self.assertEqual(outer, [(19, 413)])
        start, end = outer[0]
        self.assertEqual(passage[:start], "καὶ πάλιν ἐπιφέρει ")
        self.assertEqual(passage[348:369], "ἥδει γὰρ ἀκριβῶς ὅτι ")
        self.assertEqual(end, len(passage))
        self.assertTrue(passage[start:end].startswith("(Nr. 84)"))
        inner = patristics.punctuation_spans(key, ref, guillemets=True)
        self.assertEqual(inner, [(91, 126), (243, 261), (268, 301)])
        self.assertEqual([passage[a:b] for a, b in inner[1:]], [
            "ποιήσωμεν ἄνθρωπον", "κατ’ εἰκόνα ἡμετέραν καὶ ὁμοίωσιν"])
        for lo, hi, clause in (
            (310, 346, "τὴν ἀνθρωπίνην σάρκα ὀνομάζων εἰκόνα"),
            (369, 412, "εἰκὼν ἔσται μικρὸν ὕστερον τοῦ ἑαυτοῦ λόγου"),
        ):
            self.assertEqual(passage[lo:hi], clause)
            self.assertTrue(start <= lo < hi <= end)
            self.assertGreaterEqual(lo, inner[-1][1])

    def test_image_comparison_beside_cyril(self):
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## What can a comparison carry across?")[2].split("\n#", 1)[0]
        discussion = " ".join(section.split())
        for cue in (f"[Nr. 84](../../{XML}#L901)", "`marcellus 2.3.29`",
                    "human flesh", "a little later", "his own Word",
                    "embodied humanity", "agree on the bearer",
                    "still leaves the model undecided", "Eusebius objects",
                    "`marcellus 2.3.25`", "local paraphrase", "I.32",
                    "the Father to the exclusion of the Son"):
            self.assertIn(cue, discussion)
