"""Compare the observations preserved by a context map with its sections."""

from itertools import product
from pathlib import Path
import unittest


class ContextRestrictionTests(unittest.TestCase):
    def test_maps_and_observations(self):
        bits = (0, 1)
        origins = tuple(product(bits, repeat=2))
        pairs = tuple(product(range(len(origins)), repeat=2))
        demo = tuple((0, first) for first, _ in origins)
        probes = tuple(product(bits, repeat=len(origins)))

        # Vary the law too. A column redundant in the demo can be decisive.
        for rows in product(origins, repeat=len(origins)):
            full = {(x, y) for x, y in pairs if rows[x] == rows[y]}
            invariant = [p for p in probes if all(p[x] == p[y] for x, y in full)]
            for size in range(3):
                for pick in product(bits, repeat=size):
                    tied = {(x, y) for x, y in pairs
                            if all(rows[x][c] == rows[y][c] for c in pick)}
                    split = any((pick[i], pick[j]) == bits
                                for i, j in product(range(size), repeat=2))
                    lossless = tied == full
                    self.assertLessEqual(full, tied)
                    self.assertEqual(lossless, all(p[x] == p[y] for p in invariant
                                                   for x, y in tied))
                    if split:
                        self.assertTrue(lossless)
                    if rows == demo:
                        self.assertEqual(lossless, 1 in pick)
                        if pick == (1,):
                            self.assertFalse(split)
                        if pick == (0,):
                            self.assertIn((0, 2), tied - full)
                    if rows == origins and pick == (1,):
                        self.assertFalse(lossless)

    def test_article_links_proofs(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Manifestation.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Manifestation.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        for namespace, names in (
            ("ContextRestriction", ("coarsen", "criterion", "splitSuffices")),
            ("DemoRestriction", ("classification", "hiLossless", "hiNotSplit", "loLoses")),
        ):
            header = f"module {namespace} "
            self.assertIn(header, source)
            body = source.partition(header)[2].partition("\nmodule ")[0]
            for name in names:
                self.assertIn(f"\n  {name} :", body)
                self.assertIn(f"[{namespace}.{name}](Manifestation.agda)", guide)
