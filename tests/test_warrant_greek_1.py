"""Section boundaries in the pinned Greek Against Marcellus."""
import unittest

from casaubon import patristics


class QuotationChainTests(unittest.TestCase):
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
