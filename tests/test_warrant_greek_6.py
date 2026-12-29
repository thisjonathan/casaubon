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

        for name in ("read_edition", "lookup_phrase", "arians_2_page"):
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
        self.assertIn("ἄλλως γὰρ οὐκ ἂν γένοιντο υἱοὶ, ὄντες φύσει κτίσματα, εἰ μὴ", reduced)
        self.assertIn("οὐδὲν ἧττόν εἰσι πάλιν οἱ ἄνθρωποι ποιήματα κατὰ φύσιν", reduced)

        section = article.read_text(encoding="utf-8").partition(
            "### When do we become sons?")[2].split("\n#", 1)[0]
        discussion = " ".join(section.split())
        xml = "../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml"
        locations = {"58": (128, "L2536-L2556"), "59": (130, "L2607-L2617")}
        for hit in result["hits"][1:]:
            ref = hit["reference"]
            page, lines = locations[ref]
            with self.subTest(chapter=ref, page=page):
                self.assertTrue(any(
                    chapter == ref and start <= hit["start"] < hit["end"] <= end
                    for chapter, start, end in patristics.arians_2_page(page)
                ))
                self.assertIn(f"[II §{ref}, p. {page}]({xml}#{lines})", discussion)
        for cue in ("arians-2 58", "arians-2 59", "Deuteronomy 32:6", "Πατὴρ ἐκτήσατό σε",
                    "order of Moses’ sayings", "sons from the outset", "independent testimony",
                    "when the description applies", "πρόφασιν", "μετὰ ταῦτα ἔφησε",
                    "πατὴρ κατὰ χάριν ὕστερον γίνεται", "works by nature"):
            self.assertIn(cue, discussion)

        # Withhold Malachi independently of the Genesis example on p. 130.
        malachi = reply[1352:1742]
        self.assertTrue(any(ref == "59" and lo <= 1352 < 1742 <= hi
                            for ref, lo, hi in patristics.arians_2_page(129)))
        self.assertTrue(malachi.startswith("Ταύτην τὴν διάνοιαν καὶ παρὰ Μαλαχίου"))
        quotation = "‘Οὐχὶ Θεὸς εἷς ἔκτισεν ὑμᾶς; οὐχὶ πάντων ὑμῶν εἷς πατήρ;’"
        gloss = "Καὶ ἐνταῦθα γὰρ πάλιν πρῶτον τὸ ‘ἔκτισε καὶ δεύτερον τὸ ‘πατὴρ’ ἔθηκεν"
        self.assertIn(f"{quotation} {gloss}", malachi)
        self.assertTrue(malachi.endswith(
            "ὕστερον δὲ υἱοποιούμεθα, καὶ λοιπὸν ὁ κτίστης Θεὸς γίνεται καὶ πατὴρ ἡμῶν. "))
        reduced = reply[:1352] + reply[1742:]
        self.assertNotIn(quotation, reduced)
        self.assertNotIn(gloss, reduced)
        self.assertIn("πατὴρ κατὰ χάριν ὕστερον γίνεται· γίνεται δὲ, ὅταν οἱ κτισθέντες "
                      "ἄνθρωποι, ὡς εἶπεν ὁ ἀπόστολος, λάβωσιν ‘εἰς τὰς καρδίας ἑαυτῶν "
                      "τὸ Πνεῦμα τοῦ Υἱοῦ αὐτοῦ", reduced)
        self.assertIn(example, reduced)
        self.assertTrue(reduced.endswith(
            "οὐδὲν ἧττόν εἰσι πάλιν οἱ ἄνθρωποι ποιήματα κατὰ φύσιν."))
        self.assertIn(f"[II §59, p. 129]({xml}#L2590-L2597)", discussion)
        for cue in ("Malachi 2:10", "πρῶτον", "δεύτερον", "ὕστερον δὲ υἱοποιούμεθα"):
            self.assertIn(cue, discussion)
