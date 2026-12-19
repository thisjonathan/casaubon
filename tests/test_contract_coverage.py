"""Check worklist attribution when the selected document already has links."""
import unittest

from casaubon import catalog, coverage, dialogue


class CoverageContractTests(unittest.TestCase):
    def test_covered_first_witness_preserves_uncovered_alternative(self):
        # Both councils grant the denial. Keep only Nicaea's catalog links.
        passages = [p for p in catalog.load() if p.document == "325"]
        samples = dialogue.run(["use 325 381", "A ? created(word)"], quiet=True).samples
        rows = coverage.worklist(passages, samples)["worklist"]
        gaps = {r["document"]: r for r in rows if r["grant"] == "!created(word)"}

        self.assertNotIn("325", gaps)
        self.assertIn("381", gaps)
        row = gaps["381"]
        self.assertEqual((row["judgments"], row["proof_routes"], row["routes"]), (0, 0, []))
        self.assertEqual(
            [(ref["sample"], ref["selected_document"]) for ref in row["alternative_witnesses"]],
            [(1, "325")],
        )
