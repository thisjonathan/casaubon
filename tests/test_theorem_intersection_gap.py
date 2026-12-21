"""Compare shared derivability with shared premises in the two passion rules."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon.dialogue import close, run, status
from casaubon.registry import DOCS


ROOT = Path(__file__).resolve().parents[1]
IDENTITY = "sameperson(child,word)"
CHILD = "suffered(child,human)"
CROSS = "crucified(word,human)"
EVENT = "suffered(word,human)"
PAIR = frozenset((IDENTITY, CHILD))
TRIAL = [
    "use none", f"A + {IDENTITY}", f"A + {CHILD}",
    f"B + {IDENTITY}", f"B + {CROSS}", f"A ? {EVENT}", f"B ? {EVENT}",
]


class IntersectionGapTests(unittest.TestCase):
    def test_exactness_below_each_ambient_context(self):
        self.assertLessEqual(PAIR, DOCS["431"].claims.keys())
        self.assertEqual(DOCS["Leo28"].claims.keys(), {CROSS})
        grants = (IDENTITY, CHILD, CROSS)
        closures = {frozenset(group): set(close(local=dict.fromkeys(group, "trial")))
                    for n in range(4) for group in combinations(grants, n)}
        gaps = set()
        for a, b in product(closures, repeat=2):
            common = closures[a & b]
            shared = closures[a] & closures[b]
            self.assertLessEqual(common, shared)
            # Independently evaluate both complete routes on the common inputs.
            self.assertEqual(EVENT in common, PAIR <= a & b or CROSS in a & b)
            if common != shared:
                self.assertEqual(shared - common, {EVENT})
                gaps.add((a, b))
        rivals = [{CROSS}, {IDENTITY, CROSS}, {CHILD, CROSS}]
        self.assertEqual(gaps, {pair for r in rivals for pair in
                                ((PAIR, frozenset(r)), (frozenset(r), PAIR))})
        for ambient in closures:
            suppliers = [g for g in closures if g <= ambient and EVENT in closures[g]]
            if suppliers:
                exact = all((a, b) not in gaps for a, b in product(suppliers, repeat=2))
                least = any(all(m <= g for g in suppliers) for m in suppliers)
                self.assertEqual(exact, least)
                self.assertEqual(exact, ambient != set(grants))

    def test_shared_identity_and_deletions(self):
        for lines, shared, answer_b, common in (
            (TRIAL, {IDENTITY}, "supported", "open"),
            (TRIAL[:3] + TRIAL[4:], set(), "supported", "open"),
            (TRIAL[:4] + TRIAL[5:], {IDENTITY}, "open", "open"),
            (TRIAL[:5] + [f"B + {CHILD}"] + TRIAL[5:], PAIR, "supported", "supported"),
        ):
            session = run(lines, quiet=True)
            a, b = (session.voices[name].claims.keys() for name in "AB")
            self.assertEqual(a & b, shared)
            self.assertEqual(status(close(local=dict.fromkeys(shared, "trial")), EVENT), common)
            self.assertEqual([r[3] for r in session.samples[-2:]], ["supported", answer_b])

    def test_intersection_theorem_in_guide(self):
        path = ROOT / "agda/EvidenceLattice.agda"
        self.assertTrue(path.is_file(), path)
        module = path.read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        self.assertIn("import EvidenceLattice", (ROOT / "agda/All.agda").read_text().splitlines())
        self.assertIn("(../../agda/EvidenceLattice.agda)", guide)
        for name in ("intersection-sound", "common-support", "exact-implies-least", "least-implies-exact",
                     "passion-gap"):
            self.assertRegex(module, rf"(?m)^ *{name} :")
            self.assertIn(f"`{name}`", guide)
        self.assertIn("\n".join(TRIAL), guide)
