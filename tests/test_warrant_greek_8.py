"""Athanasius, Against the Arians III §§61, 66, ed. Bright.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
XML = "sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml"


class MakersWillTests(unittest.TestCase):
    def test_origin_and_willing_in_the_hearer_discussion(self):
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "### Does a hearer have to answer?")[2].split("\n#", 1)[0]
        discussion = " ".join(section.split())
        for ref, lines in (("61", "2543-L2550"), ("66", "2787-L2790")):
            self.assertIn(f"[III §{ref}](../../{XML}#L{lines})", discussion)
            self.assertIn(f"`arians-3 {ref}`", discussion)
        for cue in ("οὐ προβουλεύεται", "prior deliberation", "ὁ Πατὴρ θέλει τὸν Υἱὸν",
                    "the Father wills the Son", "editor’s permission"):
            self.assertIn(cue, discussion)

    def test_sayings_and_the_contrast_with_begetting(self):
        for path in (XML, "sources/_texts/first1k/editions.json", "casaubon/patristics.py"):
            self.assertTrue((ROOT / path).is_file(), path)
        from casaubon import patristics

        for name in ("read_edition", "punctuation_spans"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)
        chapters = patristics.read_edition("arians-3")[2]
        passage = chapters["61"]
        sayings = ("Γενηθήτω φῶς", "Ἐξαγαγέτω ἡ γῆ", "Ποιήσωμεν ἄνθρωπον")
        starts = [passage.find(saying) for saying in sayings]
        self.assertEqual(starts, [507, 527, 548])
        cursor = starts[-1] + len(sayings[-1])
        for cue in ("τῆς βουλήσεως τοῦ ποιοῦντος", "ὁ Δημιουργὸς βουλεύεται ποιῆσαι",
                    "τὸν δὲ ἴδιον Λόγον ἐξ αὐτοῦ φύσει γεννώμενον", "οὐ προβουλεύεται",
                    "ἐν τούτῳ γὰρ ὁ Πατὴρ τὰ ἄλλα, ὅσα βουλεύεται, ποιεῖ",
                    "καὶ δημιουργεῖ ἐν τούτῳ"):
            position = passage.find(cue, cursor)
            self.assertGreaterEqual(position, cursor, cue)
            cursor = position + len(cue)
        self.assertIn("θελόμενός ἐστιν ὁ Υἱὸς παρὰ τοῦ Πατρὸς", chapters["66"])
        self.assertIn("ὁ Πατὴρ θέλει τὸν Υἱὸν", chapters["66"])

        scan = patristics.punctuation_spans
        for spans, expected in ((scan("arians-3", "61"), [548]),
                                (scan("arians-3", "61", modifier_apostrophe=True), [507, 548])):
            self.assertEqual([lo for lo, hi in spans if lo in starts], expected)
