"""Section boundaries in the pinned Greek Against Marcellus."""
import unittest

from casaubon import patristics
from casaubon.registry import ROOT


class QuotationChainTests(unittest.TestCase):
    def test_cooperation_before_exhortation_and_the_critics_charge(self):
        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        text = patristics.read_edition("marcellus")[2]
        quotes = {}
        for section, expected in (
            (36, (73, 205, "blockquote", ((73, 81),))),
            (37, (0, 369, "blockquote, merge", ())),
            (38, (0, 922, "blockquote, merge", ())),
            (39, (32, 587, "blockquote", ((32, 41),))),
            (41, (36, 489, "blockquote", ((36, 44),))),
        ):
            ref = f"2.2.{section}"
            spans = patristics.quotation_spans(
                "marcellus", ref, include_rend=True, include_labels=True)
            self.assertEqual(spans, [expected], ref)
            start, end = expected[:2]
            quotes[section] = text[ref][start:end]

        self.assertTrue(quotes[36].startswith("(Nr. 52)"))
        self.assertTrue(quotes[39].startswith("(Nr. 108)"))
        self.assertIn("μεθ’ ἕτερα", text["2.2.39"][:32])
        shaping = "συμπαρών τε καὶ συμπλάττων"
        cooperation = "συνειδώς τε ἑαυτῷ συνεργεῖν τὸν λόγον"
        exhortation = "παρακελεύεται λέγων"
        self.assertIn(shaping, quotes[37])
        self.assertEqual(quotes[38].count(exhortation), 2)
        artist, god, speech = quotes[38].split(exhortation)
        self.assertIn(cooperation, artist)
        self.assertIn("ἀνδριάντα", god)
        self.assertIn("τῷ ἑαυτοῦ λόγῳ", god)
        self.assertIn("ποιήσωμεν ἄνθρωπον", speech)
        charge = "τὸν υἱὸν τοῦ θεοῦ ἐξωμόσατο"
        self.assertNotIn("Μάρκελλος", quotes[41])
        self.assertIn("Μάρκελλος", text["2.2.41"][489:])
        self.assertIn(charge, text["2.2.41"][489:])

        study = article.read_text(encoding="utf-8")
        section = study.partition("## The sculptor’s self-address")[2].split("\n## ", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for phrase, context in ((cooperation, exhortation), (shaping, "§37"),
                                (charge, "Μάρκελλος")):
            with self.subTest(phrase=phrase):
                paragraph = next((p for p in paragraphs if phrase in p), "")
                self.assertIn(phrase, paragraph)
                self.assertIn(context, paragraph)

    def test_labelled_continuations(self):
        chains = getattr(patristics, "marcellus_quotation_chains", None)
        self.assertTrue(callable(chains))
        text = patristics.read_edition("marcellus")[2]

        def label(chain):
            ref, _, _, ((start, end),) = chain[0]
            return text[ref][start:end]

        sculptor, = chains("2.2.38")
        self.assertEqual(sculptor, (
            ("2.2.36", 73, 205, ((73, 81),)),
            ("2.2.37", 0, 369, ()),
            ("2.2.38", 0, 922, ()),
        ))
        self.assertEqual(label(sculptor), "(Nr. 52)")
        self.assertEqual(chains("2.2.37"), [sculptor[:-1]])
        self.assertEqual(patristics.quotation_spans("marcellus", "2.2.38"),
                         [(0, 922)])
        following, = chains("2.2.39")
        self.assertEqual(following, (("2.2.39", 32, 587, ((32, 41),)),))
        self.assertEqual(label(following), "(Nr. 108)")

        first, second = chains("2.2.31")
        self.assertEqual(first, (
            ("2.2.29", 222, 588, ((222, 230),)),
            ("2.2.30", 0, 199, ()),
            ("2.2.31", 0, 180, ()),
        ))
        self.assertEqual(second, (("2.2.31", 263, 415, ((263, 271),)),))
        self.assertEqual((label(first), label(second)), ("(Nr. 55)", "(Nr. 53)"))
        self.assertEqual(chains("2.2.32")[0], second + (("2.2.32", 0, 179, ()),))
        self.assertEqual(patristics.quotation_spans(
            "marcellus", "2.2.31", include_rend=True, include_labels=True), [
                (0, 180, "blockquote, merge", ()),
                (263, 415, "blockquote", ((263, 271),)),
            ])
        self.assertEqual(chains("1.2.4")[0][0][0], "1.2.3")
        self.assertEqual(chains("2.2.42"), [])
        with self.assertRaises(ValueError):
            chains("2.2.999")
