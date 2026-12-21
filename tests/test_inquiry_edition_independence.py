"""Check direct citation profiles against explicit losses in the raw catalog."""
from itertools import combinations
import json
import unittest

from casaubon import catalog
from casaubon.registry import DOCS, ROOT, SOURCES


PAPER = ROOT / "docs/research/edition-independence.md"
LATIN = "nicaea-latin"
SON = {"!created(word)", "sameessence(word,father)"}
MODES = ("Document totals", "Passages lost by document",
         "Passages without nicaea-latin", "All passages")


def distances(rows, grants, mode):
    """Count differing loss units. None represents an empty citation profile."""
    records = [p for p in rows if mode != MODES[2] or p.id != LATIN]
    profiles = {
        g: {p.document if mode == MODES[0] else p.id for p in records if g in p.grants}
        for g in grants
    }
    profiles[None] = set()
    owners = {p.id: p.document for p in records}
    result = {}
    for a, b in combinations(profiles, 2):
        different = profiles[a] ^ profiles[b]
        if mode == MODES[1]:
            different = {owners[key] for key in different}
        result[a, b] = len(different)
    return result


def replay(raw, grants, mode, budget):
    """Delete whole units, then construct each remaining index from scratch."""
    units = {}
    for row in raw:
        if not row["grants"] or (mode == MODES[2] and row["id"] == LATIN):
            continue
        key = row["id"] if mode in MODES[2:] else row["document"]
        units.setdefault(key, []).append(set(row["grants"]))
    robust = set(combinations([*grants, None], 2))
    for size in range(budget + 1):
        for lost in combinations(units, size):
            entries = []
            for key, passages in units.items():
                if key not in lost:
                    entries.extend([set.union(*passages)] if mode == MODES[0] else passages)
            words = {g: tuple(g in entry for entry in entries) for g in [*grants, None]}
            robust = {(a, b) for a, b in robust if words[a] != words[b]}
    return robust


class EditionIndependenceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")
        self.rows = [p for p in catalog.load() if p.grants]
        self.grants = sorted({g for p in self.rows for g in p.grants})

    def test_exhaustive_table(self):
        raw = json.loads((SOURCES / "catalog.json").read_text(encoding="utf-8"))
        links = [(p.document, g) for p in self.rows for g in p.grants]
        self.assertEqual((len(raw), len(self.rows), len({p.document for p in self.rows}),
                          len(links), len(set(links)), len(self.grants)), (24, 19, 15, 34, 32, 23))
        for key, grant in links:
            self.assertIn(grant, DOCS[key].claims)
        table = []
        for mode in MODES:
            counts = []
            distance = distances(self.rows, self.grants, mode)
            self.assertEqual(len(distance), 23 + 253)
            for budget in (1, 2):
                actual = {pair for pair, d in distance.items() if d > budget}
                self.assertEqual(actual, replay(raw, self.grants, mode, budget))
                singles = sum(b is None for a, b in actual)
                counts.extend((singles, len(actual) - singles))
            table.append(counts)
        self.assertEqual(table, [[8, 233, 1, 131], [8, 235, 1, 131],
                                 [8, 238, 1, 133], [10, 238, 1, 159]])
        block = "\n".join("| " + name + " | " + " | ".join(map(str, row)) + " |"
                          for name, row in zip(MODES, table, strict=True))
        self.assertIn(block, self.paper)

    def test_translation_and_controls(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        investigations = index.partition("## Investigations")[2]
        rows = [line for line in investigations.splitlines()
                if line.startswith("| [") and "](edition-independence.md)" in line]
        self.assertEqual(len(rows), 1)
        self.assertIn("](../../tests/test_inquiry_edition_independence.py)", rows[0])
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_edition_independence", self.paper)
        by_id = {p.id: p for p in self.rows}
        for key, phrase in (("nicaea-son", "οὐ ποιηθέντα"), (LATIN, "non factum")):
            self.assertIn(phrase, by_id[key].excerpt)
            self.assertIn(phrase, self.paper)
            self.assertEqual((by_id[key].document, set(by_id[key].grants)), ("325", SON))
        self.assertEqual(by_id["nicaea-before"].grants, ("!priorabsence(word)",))
        doc, grouped, reduced, full = [distances(self.rows, self.grants, m) for m in MODES]
        without = [p for p in self.rows if p.id != LATIN]
        for mode, baseline in zip(MODES[:2], (doc, grouped), strict=True):
            self.assertEqual(distances(without, self.grants, mode), baseline)
        for pair in full:
            self.assertLessEqual(doc[pair], grouped[pair])
            self.assertLessEqual(grouped[pair], reduced[pair])
            self.assertEqual(full[pair] - reduced[pair], len(SON.intersection(pair)) == 1)
        self.assertEqual({p for p in full if reduced[p] <= 1 < full[p]},
                         {(g, None) for g in SON})
        gains = {p for p in full if reduced[p] <= 2 < full[p]}
        self.assertEqual(len(gains), 26)
        for g in SON:
            self.assertEqual(sum(g in p for p in gains), 13)
            pair = tuple(sorted((g, "!priorabsence(word)")))
            self.assertEqual([d[pair] for d in (doc, grouped, reduced, full)], [0, 1, 2, 3])
        self.assertEqual({p for p in full if doc[p] <= 1 < grouped[p]}, {
            ("!suffered(word,divine)", "requires(intellect)"),
            ("requires(intellect)", "suffered(word,human)"),
        })
        # Two co-cited grants remain inseparable even after duplication.
        self.assertEqual(full[tuple(sorted(SON))], 0)
        # Different passages in the same letter require no translation.
        arius = ("beforeages(word)", "priorabsence(word)")
        self.assertEqual([d[arius] for d in (doc, grouped, reduced, full)], [0, 1, 2, 2])
