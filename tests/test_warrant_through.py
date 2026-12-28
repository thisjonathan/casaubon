"""Track a specified cycle, even when another class survives."""
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import agreement
from tests.test_agreement_topology import GRANTS, close, skeleton


class Persistence(unittest.TestCase):
    def test_checked_criterion(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda/Agreement.agda"
        article = root / "docs/research/agreement-topology.md"
        for path in (module, article):
            self.assertTrue(path.is_file(), path)
        proof = module.read_text(encoding="utf-8").partition("module Persistence where")[2]
        self.assertTrue(proof, "missing boundary-preserving factorization theorem")
        section = article.read_text(encoding="utf-8").partition(
            "### What survives every exact presentation?")[2].split("\n## ", 1)[0]
        for name in ("through", "criterion"):
            self.assertRegex(proof, rf"(?m)^  {name} :")
            self.assertIn(f"`Persistence.{name}`", section)

    def test_same_verdict_triangle_can_lack_a_source_cycle(self):
        essence, uncreated, father = ("sameessence(word,father)", "!created(spirit)",
                                      "proceeds(spirit,father)")
        questions = {essence, uncreated, father}
        loop = ("381", "382", "Quicumque")
        self.assertEqual(len(GRANTS), 22)
        # Remove each sign from the full stock separately to find forced grants.
        full = {k: close(g) for k, g in GRANTS.items()}
        least = {k: frozenset(p for p in g if p not in close(g - {p}))
                 for k, g in full.items()}
        self.assertEqual({k: close(g) for k, g in least.items()}, full)

        def faces(records):
            layer = skeleton(records)
            return frozenset.union(*(layer[q] for q in questions))

        start, middle, end = map(faces, (least, GRANTS, full))
        self.assertLessEqual(start, middle)
        self.assertLessEqual(middle, end)
        self.assertTrue(set(combinations(loop, 2)) <= start)
        # Independent parity witness. No sum of triangle boundaries can
        # contain the 382–Quicumque edge even in the largest complex.
        self.assertFalse(any(len(t) == 3 and set(loop[1:]) <= set(t) for t in end))
        for stage in (start, middle, end):
            self.assertEqual(agreement.triangle_class(stage, loop), "nonzero")

        collective = GRANTS.copy()
        collective["Quicumque"] = frozenset({uncreated, "jointorigin(spirit,father,word)"})
        revised = close(collective["Quicumque"])
        self.assertEqual(revised, full["Quicumque"] | {
            "jointorigin(spirit,father,word)", "!soleorigin(spirit,father)"})
        self.assertEqual(faces(dict(full, Quicumque=revised)), end)
        self.assertEqual(set(combinations(loop, 2)) - faces(collective),
                         {("381", "Quicumque")})

    def test_positive_rank_need_not_save_this_cycle(self):
        old = ("ab", "ac", "bc", "de", "df", "ef")
        middle = old + ("cd",)
        end = middle + ("abc",)
        self.assertEqual(agreement.inclusion(old, end)["rank"], 1)
        # The only possible nonempty filling has precisely the first rim.
        self.assertEqual(agreement.boundaries(end), [set(combinations("abc", 2))])
        for rim, final in (("abc", "boundary"), ("def", "nonzero")):
            self.assertEqual([agreement.triangle_class(s, rim) for s in (old, middle, end)],
                             ["nonzero", "nonzero", final])
