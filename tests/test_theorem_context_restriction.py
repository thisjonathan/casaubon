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

    def test_disclosure_and_realized_decoders(self):
        # Four worlds, three assignments, two records. The first two worlds
        # can disagree even after the entire assignment is disclosed.
        editor = (0, 0, 1, 2)
        hidden = (0, 0, 0)
        partial = (0, 1, 1)
        full = (0, 1, 2)
        disclosures = (hidden, partial, (0, 0, 1), (0, 1, 0), full)
        bits = (0, 1)
        positions = tuple(product(range(4), bits))
        successes = dict.fromkeys(disclosures, 0)

        for flags in product(bits, repeat=len(positions)):
            events = [pos for pos, present in zip(positions, flags, strict=True) if present]
            # Enumerate every function on realized keys, then pull its values
            # back to the events. This search never inspects the conflict graph.
            outputs = {}
            for label in disclosures:
                keys = [(r, label[editor[x]]) for x, r in events]
                domain = sorted(set(keys))
                indices = [domain.index(key) for key in keys]
                outputs[label] = {tuple(values[i] for i in indices)
                                  for values in product(bits, repeat=len(domain))}

            for target in product(bits, repeat=4):
                expected = tuple(target[x] for x, _ in events)
                edges = {(editor[x], editor[y]) for x, r in events for y, s in events
                         if r == s and target[x] != target[y]}
                for label in disclosures:
                    found = expected in outputs[label]
                    self.assertEqual(found, all(label[a] != label[b] for a, b in edges),
                                     (events, target, label))
                    successes[label] += found

                if target == (0, 1, 1, 1):
                    if events == [(0, 0), (0, 1), (2, 0), (3, 1)]:
                        self.assertNotIn(expected, outputs[hidden])
                        self.assertIn(expected, outputs[partial])
                        self.assertIn(expected, outputs[full])
                    if events == [(0, 0), (1, 0)]:
                        self.assertIn((0, 0), edges)
                        for label in disclosures:
                            self.assertNotIn(expected, outputs[label])

        self.assertEqual(tuple(successes.values()), (1454, 2500, 2224, 2224, 3200))

    def test_reception_proof_and_guide(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Manifestation.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Manifestation.agda").read_text(encoding="utf-8")
        guide = (agda / "README.md").read_text(encoding="utf-8")
        self.assertIn("module Reception ", source)
        reception = source.partition("module Reception ")[2].partition("\nmodule ")[0]
        for declaration in ("data Overlap ", "data Conflict ", "module Disclosure ",
                            "record Decoder ", "decode :", "respects :", "exact :"):
            self.assertIn(declaration, reception)
        for name in ("criterion", "graphCriterion", "loop", "coloringCriterion"):
            self.assertIn(f"\n    {name} :", reception)
            self.assertIn(f"[Reception.Disclosure.{name}](Manifestation.agda)", guide)
        self.assertIn("\n  decoderCriterion :", source)
        self.assertIn("[ContextRestriction.decoderCriterion](Manifestation.agda)", guide)
        self.assertIn("../docs/research/README.md#what-if-the-copy-omits-the-editors-decision", guide)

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
