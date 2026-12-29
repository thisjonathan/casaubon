"""Athanasius, Against the Arians II §§58–59, ed. Bright.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


class HumanSonshipTests(unittest.TestCase):
    def test_moses_sayings_and_the_time_of_sonship(self):
        root = Path(__file__).resolve().parents[1]
        article = root / "docs/history/divine-plurals.md"
        editions = root / "sources/_texts/first1k"
        for path in (article, root / "casaubon/patristics.py", editions / "editions.json",
                     editions / "tlg2035.tlg131.1st1K-grc1.xml"):
            self.assertTrue(path.is_file(), path)
        from casaubon import patristics

        for name in ("read_edition", "lookup_phrase"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)
        chapters = patristics.read_edition("arians-2")[2]
        phrase = "Ποιήσωμεν ἄνθρωπον"
        result = patristics.lookup_phrase("arians-2", phrase)
        self.assertFalse(result["truncated"])
        self.assertEqual([(h["reference"], h["start"], h["end"]) for h in result["hits"]],
                         [("31", 1057, 1075), ("58", 1269, 1287), ("59", 2316, 2334)])
        report, reply = chapters["58"], chapters["59"]
        self.assertEqual(report[1269:1287], phrase)
        self.assertEqual(reply[2316:2334], phrase)

        attribution = "Ταὐτὸν γὰρ τὸ γέννημα καὶ τὸ ποίημα σημαίνειν φάσκετε"
        father = "Πατὴρ ἐκτήσατό σε, καὶ ἐποίησέ σε, καὶ ἔκτισέ σε"
        self.assertIn(attribution, report[:1104])
        before, begot, _ = report[:1104].partition("Θεὸν τὸν γεννήσαντά σε")
        self.assertTrue(begot)
        self.assertIn(father, before)
        proposal = report[1104:1427]
        self.assertIn("πρόφασιν εὕρωσιν οὗτοι λέγειν", proposal)
        self.assertIn(f"εἰρηκέναι τὸν Θεὸν, “{phrase},” αὐτὸς δὲ μετὰ ταῦτα ἔφησε", proposal)
        self.assertTrue(proposal.endswith("ταὐτὸν γὰρ τὸ γέννημα καὶ ποίημά ἐστιν.᾿ "))
        reduced = report[:1104] + report[1427:]
        self.assertNotIn(phrase, reduced)
        self.assertIn(attribution, reduced)
        self.assertIn("μετὰ τὸ κτίσαι αὐτοὺς φιλανθρωπίαν", reduced)

        example = reply[2242:2420]
        self.assertIn(f"οὐ πρῶτον γεννώμεθα, ἀλλὰ ποιούμεθα· γέγραπται γὰρ, ‘{phrase}", example)
        self.assertIn("ὕστερον δὲ, δεξάμενοι τὴν τοῦ Πνεύματος χάριν, λεγόμεθα", example)
        reduced = reply[:2242] + reply[2420:]
        self.assertNotIn(phrase, reduced)
        self.assertIn("πατὴρ κατὰ χάριν ὕστερον γίνεται", reduced)
        self.assertIn("οὐδὲν ἧττόν εἰσι πάλιν οἱ ἄνθρωποι ποιήματα κατὰ φύσιν", reduced)

        section = article.read_text(encoding="utf-8").partition(
            "### When do we become sons?")[2].split("\n#", 1)[0]
        discussion = " ".join(section.split())
        for cue in ("arians-2 58", "arians-2 59", "Deuteronomy 32:6", "Πατὴρ ἐκτήσατό σε",
                    "order of Moses’ sayings", "sons from the outset", "independent testimony",
                    "when the description applies", "πρόφασιν", "μετὰ ταῦτα ἔφησε",
                    "πατὴρ κατὰ χάριν ὕστερον γίνεται", "works by nature"):
            self.assertIn(cue, discussion)
