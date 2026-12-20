"""Finite observations of the two-bit manifestation demo."""

from collections import Counter
from itertools import product
from pathlib import Path
import unittest


BITS = (0, 1)
ORIGINS = tuple(product(BITS, repeat=2))


def responses(origin, contexts):
    x, _ = origin
    return tuple(x * c for c in contexts)


class FiniteAdequacyTests(unittest.TestCase):
    def test_observations(self):
        pairs = tuple(product(ORIGINS, repeat=2))
        same = {(x, y) for x, y in pairs if responses(x, BITS) == responses(y, BITS)}
        self.assertEqual(same, {(x, y) for x, y in pairs if x[0] == y[0]})
        for size in range(4):
            for contexts in product(BITS, repeat=size):
                with self.subTest(contexts=contexts):
                    agreeing = {(x, y) for x, y in pairs
                                if responses(x, contexts) == responses(y, contexts)}
                    self.assertEqual(agreeing, same if 1 in contexts else set(pairs))

    def test_missed_difference(self):
        x, y = (0, 0), (1, 0)
        for contexts in ((), (0,)):
            self.assertEqual(responses(x, contexts), responses(y, contexts))
        self.assertNotEqual(responses(x, (1,)), responses(y, (1,)))
        self.assertEqual(responses(y, BITS), responses((1, 1), BITS))

    def test_minimal_presentations(self):
        laws = tuple(responses(o, BITS) for o in ORIGINS)
        rows = tuple(product(BITS, repeat=len(BITS)))
        for size, total in ((1, 4), (2, 256), (3, 5184)):
            with self.subTest(states=size):
                exact = []
                checked = 0
                for encode in product(range(size), repeat=len(ORIGINS)):
                    for decode in product(rows, repeat=size):
                        checked += 1
                        if tuple(decode[s] for s in encode) == laws:
                            exact.append((encode, decode))
                self.assertEqual(checked, total)
                if size == 1:
                    self.assertEqual(exact, [])
                elif size == 2:
                    canonical = ((0, 0, 1, 1), ((0, 0), (0, 1)))
                    encode, decode = canonical
                    swapped = (tuple(1 - s for s in encode), decode[::-1])
                    self.assertCountEqual(exact, [canonical, swapped])
                else:
                    self.assertEqual(len(exact), 36)
                    counts = Counter()
                    for encode, decode in exact:
                        section = tuple(encode[ORIGINS.index((b, 0))] for b in BITS)
                        project = tuple(row[1] for row in decode)
                        self.assertEqual(tuple(project[s] for s in section), BITS)
                        fixes = all(section[project[s]] == s for s in encode)
                        respects = all(encode[i] == encode[j]
                                       for i, j in product(range(len(ORIGINS)), repeat=2)
                                       if laws[i] == laws[j])
                        self.assertEqual(fixes, respects, (encode, decode))
                        counts[len(set(encode)), fixes] += 1
                    self.assertEqual(counts, {(2, True): 24, (3, False): 12})

    def test_guide_links_checked_results(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("All.agda", "Manifestation.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        self.assertIn("import Manifestation",
                      (agda / "All.agda").read_text(encoding="utf-8").splitlines())
        source = (agda / "Manifestation.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        namespace = "module FiniteAdequacy where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        for name in ("classification", "singleton", "loFails", "emptyFails"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"[FiniteAdequacy.{name}](Manifestation.agda)", guide)

        namespace = "module Minimal where"
        self.assertIn(namespace, source.splitlines())
        body = source.partition(namespace)[2]
        self.assertIn("\n  twoStates : Presentation", body)
        self.assertIn("[Minimal.twoStates](Manifestation.agda)", guide)
        for name in ("recover", "onto", "unique", "noSingleton"):
            self.assertIn(f"\n    {name} :", body)
            self.assertIn(f"[Minimal.From.{name}](Manifestation.agda)", guide)
        for name in ("section", "inverseCriterion"):
            self.assertIn(f"\n    {name} :", body)
            self.assertIn(f"[Minimal.From.{name}](Manifestation.agda)", guide)
        self.assertIn("\n  bothBits : Presentation", body)
        self.assertIn("\n  hiddenFails : From.ReachableInverse bothBits → ⊥", body)
        self.assertIn("[Minimal.hiddenFails](Manifestation.agda)", guide)
