"""Compare single grant withdrawals with all proper subsets."""
from itertools import combinations
from pathlib import Path
import unittest

from casaubon.dialogue import close, status


ROOT = Path(__file__).resolve().parents[1]
EVENT = "suffered(word,human)"
IDENTITY = "sameperson(child,word)"
CHILD = "suffered(child,human)"
CROSS = "crucified(word,human)"


def consequences(grants):
    return close(local=dict.fromkeys(grants, "trial"))


class IndispensableTests(unittest.TestCase):
    def test_grants_and_occurrences(self):
        stock = (IDENTITY, CHILD, CROSS)
        supports = {frozenset(xs) for n in range(4) for xs in combinations(stock, n)
                    if EVENT in consequences(xs)}
        self.assertEqual(len(supports), 5)
        minima = {xs for xs in supports if not any(ys < xs for ys in supports)}
        self.assertEqual(minima, {frozenset((IDENTITY, CHILD)), frozenset((CROSS,))})
        for xs in supports:
            self.assertEqual(all(xs - {g} not in supports for g in xs), xs in minima)

        repeated = (IDENTITY, IDENTITY, CHILD)
        self.assertIn(EVENT, consequences(repeated))
        self.assertIn(EVENT, consequences(repeated[1:]))
        for grant in set(repeated):
            remaining = consequences(g for g in repeated if g != grant)
            self.assertEqual(status(remaining, EVENT), "open")

    def test_nonmonotone_observation(self):
        # The two evidence bits agree at both ends, but not after either deletion.
        pair = (EVENT, "!" + EVENT)
        rows = [consequences(xs) for xs in (pair, pair[:1], pair[1:], ())]
        self.assertEqual([status(row, EVENT) for row in rows],
                         ["both", "supported", "opposed", "open"])
        self.assertEqual([(EVENT in row) == ("!" + EVENT in row) for row in rows],
                         [True, False, False, True])

    def test_deletion_criterion_in_guide(self):
        path = ROOT / "agda/Sensitivity.agda"
        self.assertTrue(path.is_file(), path)
        source = path.read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        self.assertIn("import Sensitivity", (ROOT / "agda/All.agda").read_text().splitlines())
        self.assertIn("(../../agda/Sensitivity.agda)", guide)
        for name in ("singleDeletions", "noProperSupport", "minimumFromTests", "repeatedIdentity"):
            self.assertRegex(source, rf"(?m)^ *{name} :")
            self.assertIn(f"`{name}`", guide)
