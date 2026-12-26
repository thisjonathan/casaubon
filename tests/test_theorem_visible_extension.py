"""A book can add a proof without changing the observed signs."""
from pathlib import Path
import unittest

from casaubon.dialogue import run


ROOT = Path(__file__).resolve().parents[1]
EVENT = "suffered(word,human)"
CROSS = "crucified(word,human)"


class VisibleExtensionTests(unittest.TestCase):
    def test_reflection_in_the_article(self):
        module = ROOT / "agda/KnowledgeOrder.agda"
        guide = ROOT / "docs/laws/KnowledgeOrder.md"
        self.assertTrue(module.is_file())
        self.assertTrue(guide.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "module VisibleExtension where")
        self.assertTrue(marker, "Missing VisibleExtension")
        article = guide.read_text(encoding="utf-8")
        for name in ("forward", "equal-iff-reflected", "strict", "unchanged", "changed"):
            self.assertIn(f"  {name} :", body)
            self.assertIn(f"`VisibleExtension.{name}`", article)

        trial = [f"B + {EVENT}", f"B ? {EVENT}", f"B ? {CROSS}", "B uses Leo28",
                 f"B ? {EVENT}", f"B ? {CROSS}", f"B - {EVENT}", f"B ? {EVENT}"]
        self.assertIn("\n".join(trial), article)

        rows = run(trial, quiet=True).samples
        self.assertEqual([(p, v) for _, _, p, v, *_ in rows], [
            (EVENT, "open"), (EVENT, "supported"), (CROSS, "open"),
            (EVENT, "supported"), (CROSS, "supported"), ("!" + EVENT, "opposed"),
            (EVENT, "both"), (EVENT, "both")])

        def closure(row):
            books, local = row[:2]
            # Only Leo's premise and cross can add to these commitments.
            return set(local) | ({CROSS, EVENT} if "Leo28" in books else set())

        for earlier, later, expected in (
            (1, 3, (True, True)),   # suffering after adding Leo
            (2, 4, (False, True)),  # crucifixion after the same addition
            (3, 7, (True, False)),  # suffering after the objection
        ):
            old, new = closure(rows[earlier]), closure(rows[later])
            self.assertLess(old, new)
            question = rows[earlier][2]
            self.assertEqual(question, rows[later][2])
            signs = (question, "!" + question)
            reflected = tuple(p not in new or p in old for p in signs)
            self.assertEqual(reflected, expected)
            self.assertEqual(all(reflected), rows[earlier][3] == rows[later][3])

        # Without the concession the same book changes both answers.
        reduced = run(trial[1:6], quiet=True).samples
        self.assertEqual([(p, v) for _, _, p, v, *_ in reduced], [
            (EVENT, "open"), (CROSS, "open"), (EVENT, "supported"), (CROSS, "supported")])
