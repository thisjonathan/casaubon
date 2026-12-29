"""Eusebius, Against Marcellus 2.3.29, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
XML = "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"


class ImageTests(unittest.TestCase):
    def test_explanations_follow_genesis_within_nr_84(self):
        from casaubon import patristics

        key, ref = "marcellus", "2.3.29"
        passage = patristics.read_edition(key)[2][ref]
        outer = patristics.quotation_spans(key, ref)
        self.assertEqual(outer, [(19, 413)])
        start, end = outer[0]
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
