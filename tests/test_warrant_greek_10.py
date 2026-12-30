"""Eusebius, Against Marcellus 1.2.3, 2.2.15–16, 37–38 and 2.3.29, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
ARTICLE = ROOT / "docs/history/divine-plurals.md"
REPORT = "ποιήσωμεν ἄνθρωπον« ἔφη »κατ’ εἰκόνα ἡμετέραν καὶ ὁμοίωσιν"
ADDRESS = "πρὸς ὃν ὁ πατὴρ"
WISDOM = "τῇ ἑαυτοῦ διαπλάττων σοφίᾳ"
DESIGN = "τῇ ἑαυτοῦ προτυπώσας διανοίᾳ"
POWER = "δύναμις τοῦ πατρὸς ὁ λόγος"


class InterruptedReportTests(unittest.TestCase):
    def reader(self):
        for name in ("casaubon/patristics.py", "sources/_texts/first1k/editions.json",
                     "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"):
            self.assertTrue((ROOT / name).is_file(), name)
        from casaubon import patristics

        for name in ("read_edition", "concordance", "quotation_spans"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)
        return patristics

    def test_same_report_in_two_quotations(self):
        patristics = self.reader()
        readings = patristics.read_edition("marcellus")[2]
        expected = [
            ("2.2.37", 67, 125, (0, 369, ()), ADDRESS),
            ("2.3.29", 243, 301, (19, 413, ((19, 27),)), WISDOM),
        ]
        self.assertEqual(len(REPORT), 58)
        for whole_words in (False, True):
            result = patristics.concordance(
                REPORT, edition="marcellus", whole_words=whole_words,
                include_quote=True, limit=2)
            self.assertFalse(result["truncated"])
            self.assertEqual(
                [(h["reference"], h["start"], h["end"], h["enclosing_quote"])
                 for h in result["hits"]],
                [(ref, a, b, quote) for ref, a, b, quote, _ in expected])

        for ref, a, b, quote, clause in expected:
            text = readings[ref]
            self.assertEqual(text[a:b], REPORT)
            self.assertTrue(text[quote[0]:a].endswith(clause + " »"), ref)
            self.assertEqual(patristics.quotation_spans(
                "marcellus", ref, include_labels=True), [quote])
        self.assertEqual(readings["2.3.29"][19:27], "(Nr. 84)")

    def test_datives_before_interrupted_speech(self):
        readings = self.reader().read_edition("marcellus")[2]
        mary = readings["1.2.3"]
        wisdom = readings["2.3.29"]
        self.assertEqual(mary[447:459], "»ὁ ἄγγελος« ")
        self.assertEqual(mary[459:468], "τῇ Μαριὰμ")
        self.assertEqual(mary[468:480], " »μὴ φοβοῦ« ")
        self.assertTrue(mary.startswith("ἔφη »εὗρες γὰρ χάριν", 480))
        self.assertEqual(wisdom[215:241], WISDOM)
        self.assertEqual(wisdom[241:263], " »ποιήσωμεν ἄνθρωπον« ")
        self.assertTrue(wisdom.startswith("ἔφη »κατ’ εἰκόνα", 263))

    def test_power_and_wisdom_across_the_section_break(self):
        reader = self.reader()
        chains = getattr(reader, "marcellus_quotation_chains", None)
        self.assertTrue(callable(chains))
        self.assertEqual(chains("2.2.16"), [
            (("2.2.15", 35, 401, ((35, 43),)), ("2.2.16", 0, 516, ()))])
        readings = reader.read_edition("marcellus")[2]
        self.assertEqual(readings["2.2.15"][35:43], "(Nr. 64)")
        self.assertEqual(readings["2.2.15"][374:401], POWER + ".")
        self.assertEqual(readings["2.2.16"][:73],
                         "» θεοῦ « γὰρ αὐτὸν » δύναμιν καὶ θεοῦ σοφίαν « "
                         "ἀξιόπιστος εἴρηκεν μάρτυς.")
        self.assertEqual(readings["2.2.38"][419:447], DESIGN)

    def sculptor_section(self):
        self.assertTrue(ARTICLE.is_file())
        return ARTICLE.read_text(encoding="utf-8").partition(
            "## The sculptor’s self-address")[2].split("\n#", 1)[0]

    def test_wisdom_in_the_sculptor_discussion(self):
        section = self.sculptor_section()
        comparison = next((" ".join(p.split()) for p in section.split("\n\n")
                           if "marcellus 2.3.29" in p), "")
        for cue in ("Nr. 84", "marcellus 2.2.37", ADDRESS, WISDOM,
                    "by his own wisdom", "leaves the addressee unnamed",
                    "with *ἔφη*", "to his own wisdom",
                    "could have the same interlocutor"):
            self.assertIn(cue, comparison)

    def test_grounds_for_identification_and_attachment(self):
        discussion = self.sculptor_section().partition("marcellus 2.3.29")[2]
        section = " ".join(discussion.split("\n\n", 3)[:3])
        section = " ".join(section.split())
        for cue in ("Nr. 64", "marcellus 2.2.15–16", POWER, "αὐτὸν",
                    "God’s power and God’s wisdom", "addressing the Word",
                    "marcellus 2.2.38", DESIGN, "before he speaks",
                    "with *διαπλάττων*", "even if Wisdom is the Word"):
            self.assertIn(cue, section, cue)

    def test_mary_as_a_control_for_the_recipient_reading(self):
        section = self.sculptor_section()
        control = next((" ".join(p.split()) for p in section.split("\n\n")
                        if "marcellus 1.2.3" in p), "")
        for cue in ("τῇ Μαριὰμ", "μὴ φοβοῦ", "ἔφη", "εὗρες",
                    "recipient", "Nr. 84", "no participle", "διαπλάττων"):
            self.assertIn(cue, control)
