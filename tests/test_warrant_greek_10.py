"""Eusebius, Against Marcellus 2.2.37 and 2.3.29, ed. Klostermann.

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


class InterruptedReportTests(unittest.TestCase):
    def test_same_report_in_two_quotations(self):
        for name in ("casaubon/patristics.py", "sources/_texts/first1k/editions.json",
                     "sources/_texts/first1k/tlg2018.tlg007.1st1K-grc1.xml"):
            self.assertTrue((ROOT / name).is_file(), name)
        from casaubon import patristics

        for name in ("read_edition", "concordance", "quotation_spans"):
            self.assertTrue(callable(getattr(patristics, name, None)), name)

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

    def test_wisdom_in_the_sculptor_discussion(self):
        self.assertTrue(ARTICLE.is_file())
        section = ARTICLE.read_text(encoding="utf-8").partition(
            "## The sculptor’s self-address")[2].split("\n#", 1)[0]
        comparison = next((" ".join(p.split()) for p in section.split("\n\n")
                           if "marcellus 2.3.29" in p), "")
        for cue in ("Nr. 84", "marcellus 2.2.37", ADDRESS, WISDOM,
                    "by his own wisdom", "leaves the addressee unnamed",
                    "with *ἔφη*", "to his own wisdom",
                    "could have the same interlocutor"):
            self.assertIn(cue, comparison)
