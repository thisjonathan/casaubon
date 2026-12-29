"""Eusebius, Against Marcellus 2.3.29, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
XML = "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"


class ImageTests(unittest.TestCase):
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
