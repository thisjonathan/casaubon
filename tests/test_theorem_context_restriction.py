"""Compare the observations preserved by a context map with its sections."""

from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import DOCS, close, status


def search(worlds, records, possible, tags, target):
    """Mirror Finite.search, returning a lookup table or a witnessed collision."""
    table = {}
    for record in records:
        for world in worlds:
            label = tags[world]
            matches = (x for x in worlds if (x, record) in possible and tags[x] == label)
            first = next(matches, None)
            if first is None:
                continue
            for other in matches:
                if target[first] != target[other]:
                    return None, (record, label, first, other)
            table[record, label] = target[first]
    return table, None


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
        recovered = dict.fromkeys(disclosures, 0)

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
                    tags = tuple(label[a] for a in editor)
                    table, collision = search(range(4), bits, events, tags, target)
                    self.assertEqual(table is not None, found, (events, target, label))
                    if found:
                        recovered[label] += 1
                        self.assertIsNone(collision)
                        self.assertEqual(set(table), {(r, tags[x]) for x, r in events})
                        for x, r in events:
                            self.assertEqual(table[r, tags[x]], target[x])
                    else:
                        self.assertIsNotNone(collision)
                        r, tag, x, y = collision
                        self.assertIn((x, r), events)
                        self.assertIn((y, r), events)
                        self.assertEqual((tags[x], tags[y]), (tag, tag))
                        self.assertNotEqual(target[x], target[y])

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
        self.assertEqual(recovered, successes)

    def test_missing_repeated_and_conflicting_keys(self):
        worlds = (0, 0, 1)
        records = (0, 1, 0)
        tags = ("A", "A")
        events = [(0, 0), (1, 0), (0, 0)]
        self.assertEqual(search(worlds, records, [], tags, (0, 1)), ({}, None))
        table, collision = search(worlds, records, events, tags, (0, 0))
        self.assertIsNone(collision)
        self.assertEqual(table, {(0, "A"): 0})
        self.assertIsNone(table.get((1, "A")))
        self.assertIsNone(table.get((0, "B")))
        self.assertEqual(search(worlds, records, events, tags, (0, 1)),
                         (None, (0, "A", 0, 1)))

    def test_disclosed_erasure_and_copy(self):
        keys = ("Vincent14", "681", "2014")
        choices = {"Vincent14": "!fusion", "681": "count(natures,two)"}
        queries = ("fusion", "count(natures,one)")

        def row(choice, query):
            def answer(key):
                grants = dict(DOCS[key].claims)
                if key == choice:
                    del grants[choices[key]]
                return status(close(local=grants), query)
            return tuple(map(answer, keys))

        o, p = "open", "opposed"
        self.assertEqual([row(None, q) for q in queries], [(p, o, p), (o, p, o)])
        tags, targets = zip(*product(choices, queries), strict=True)
        rows = [row(a, q) for a, q in zip(tags, targets, strict=True)]
        self.assertEqual(rows, [(o, o, p), (o, p, o), (p, o, p), (o, o, o)])
        worlds = range(4)
        erased = {(x, rows[x][:2]) for x in worlds}
        records = tuple(product((o, p), repeat=2))
        self.assertEqual(search(worlds, records, erased, (0,) * 4, targets),
                         (None, ((o, o), 0, 0, 3)))
        table, collision = search(worlds, records, erased, tags, targets)
        self.assertIsNone(collision)
        self.assertEqual(len(table), 4)
        for x, record in erased:
            self.assertEqual(table[record, tags[x]], targets[x])

        # A single unknown substitution can make both readings oppose
        # at the council and Cairo under the very same Vincent withdrawal.
        copies = tuple(product((o, p), repeat=3))
        possible = {(x, r) for x in worlds for r in copies
                    if sum(a != b for a, b in zip(r, rows[x], strict=True)) <= 1}
        common = (o, p, p)
        self.assertEqual({x for x, r in possible if r == common and tags[x] == "Vincent14"},
                         {0, 1})
        ordered = (common,) + tuple(r for r in copies if r != common)
        self.assertEqual(search(worlds, ordered, possible, tags, targets),
                         (None, (common, "Vincent14", 0, 1)))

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
        self.assertIn("Lookup = (r : Received) (l : Label) → Answer r l", reception)
        self.assertIn("exclusive : Lookup → Collision → ⊥", reception)
        self.assertIn("search : Result Lookup Collision", reception)
        for name in ("correct", "exclusive", "Finite.classify", "Finite.lookupCriterion",
                     "Finite.search"):
            self.assertIn(f"[Reception.Disclosure.{name}](Manifestation.agda)", guide)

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
