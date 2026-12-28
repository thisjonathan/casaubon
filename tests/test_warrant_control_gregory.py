"""Separate the two readings of Leo from the trial grant in Letter 101."""
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT
from casaubon.standpoints import Reader, compare


K = "crucified(word,human)"
P = "suffered(word,human)"


class GregoryControl(unittest.TestCase):
    def test_passages_in_comparison(self):
        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        section = path.read_text(encoding="utf-8").partition(
            "### What would we have to read differently?")[2].partition("\n### ")[0]
        entries = {entry.id: entry for entry in catalog.load()}
        self.assertIn("τὸν ἐσταυρωμένον", section)
        for key in ("leo-cross", "gregory-passion"):
            self.assertIn(entries[key].excerpt, section)
        self.assertIn("report alone", section)

    def test_leo_and_gregory(self):
        leo = Reader(DOCS["Leo28"].claims, RULES)
        gregory = Reader(DOCS["Gregory101"].claims, RULES)
        council = Reader(DOCS["553"].claims, RULES)
        self.assertEqual(leo.grants, {K})
        # A report alone contributes no event premise in this language.
        report = Reader(leo.grants - {K}, RULES)
        self.assertEqual([dialogue.status(report.closure(), q) for q in (K, P)],
                         ["open", "open"])
        trace = dialogue.close(["Leo28"])
        self.assertEqual(trace[P].origin.split(" · ")[0], "cross")
        self.assertEqual(trace[P].premises, (trace[K],))
        self.assertEqual(compare(leo, gregory, P),
                         dict(editor="open", left="supported", right="supported", shared="open"))

        fuller = Reader(leo.grants | {P}, RULES)
        self.assertEqual(fuller.closure(), leo.closure())
        self.assertEqual(fuller.common(gregory).grants, {P})
        self.assertEqual(compare(fuller, gregory, P)["shared"], "supported")

        trial = Reader(gregory.grants | {K}, RULES)
        self.assertEqual([dialogue.status(r.closure(), K) for r in (gregory, trial)],
                         ["open", "supported"])
        self.assertEqual(compare(gregory, council, P)["shared"], "open")
        self.assertEqual(compare(trial, council, P)["shared"], "supported")
        common = trial.common(council)
        self.assertIn(K, common.grants)
        self.assertNotIn(P, common.grants)
        self.assertNotIn(P, Reader(common.grants, RULES.keys() - {"cross"}).closure())
