"""Follow the opening comparison in the research guide."""
import unittest

from casaubon import dialogue, standpoints, theory
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT


class GroundsDistinctions(unittest.TestCase):
    def test_reading_route(self):
        guide = ROOT / "docs/research/README.md"
        self.assertTrue(guide.is_file())
        opening = guide.read_text(encoding="utf-8").split(
            "## What can a reader recover from a damaged record?", 1)[0]
        for target in (
            "../atlas.html",
            "../visualize.md#from-the-passage-to-a-comparison",
            "theory.md#when-is-a-particular-comparison-safe",
            "agreement-topology.md#which-proofs-travel-together",
            "../visualize.md#what-fills-the-triangle",
            "theory.md#what-if-the-inference-itself-is-in-dispute",
            "reading-test.md",
        ):
            self.assertIn(f"]({target})", opening)
        self.assertIn("Record only crucifixion", opening)

    def test_what_survives_abbreviation(self):
        p = "suffered(word,human)"
        full = set(DOCS["Cyril12"].claims)
        short = full - {p}
        self.assertEqual(short, {"crucified(word,human)"})
        gregory = set(DOCS["Gregory101"].claims)

        def close(grants):
            return set(dialogue.close(local=dict.fromkeys(grants, "trial")))

        self.assertEqual(close(full), close(short))
        for witness, expected in (
            (gregory, ("supported", "open")),
            (gregory - {p}, ("open", "open")),
            (set(DOCS["553"].claims), ("supported", "supported")),
        ):
            with self.subTest(common=full & witness):
                self.assertEqual(close(full | witness), close(short | witness))
                self.assertEqual("cross" in theory.intersection_failures(witness),
                                 expected[0] != expected[1])
                self.assertEqual(tuple(dialogue.status(close(x & witness), p)
                                       for x in (full, short)), expected)
        self.assertIn(p, close(short) & close(gregory))

        for record, shared in ((full, "supported"), (short, "open")):
            a = standpoints.Reader(record, RULES)
            b = standpoints.Reader(record, RULES.keys() - {"cross"})
            self.assertEqual(standpoints.compare(a, b, p), dict(
                editor="supported", left="supported", right=shared, shared=shared))
