"""Known losses and unknown substitutions in records of separate answers."""

from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.language import parse_phrase


def separates(rows, keys):
    profiles = {tuple(row[k] for k in keys) for row in rows}
    return len(profiles) == len(rows)


def survives(rows, keys):
    return all(separates(rows, [k for k in keys if k != lost]) for lost in keys)


def twice(rows, keys):
    return all(len({k for k in keys if a[k] != b[k]}) >= 2
               for a, b in combinations(rows, 2))


def three_witnesses(rows, keys):
    return all(len({k for k in keys if a[k] != b[k]}) >= 3
               for a, b in combinations(rows, 2))


def compatible(row, record, keys):
    return len({k for k in keys if row[k] != record[k]}) <= 1


class ResilientObservationsTests(unittest.TestCase):
    def test_binary_tables(self):
        for width in range(4):
            keys = range(width)
            profiles = tuple(product((0, 1), repeat=width))
            for size in range(4):
                for rows in product(profiles, repeat=size):
                    after = survives(rows, keys)
                    self.assertEqual(separates(rows, keys) and after, twice(rows, keys), rows)
                    if width:
                        self.assertEqual(after, twice(rows, keys), rows)

    def test_empty_and_repeated_observers(self):
        rows = ((0,), (1,))
        self.assertTrue(survives(rows, ()))
        self.assertFalse(twice(rows, ()))
        self.assertTrue(separates(rows, (0, 0)))
        self.assertFalse(survives(rows, (0, 0)))
        self.assertFalse(twice(rows, (0, 0)))

    def test_one_substitution_binary_tables(self):
        # Generate copies by flipping a single bit or keeping the row intact.
        # Distinct reading labels must never produce the same copy.
        checked = [0] * 4
        for width in range(6):
            keys = range(width)
            profiles = tuple(product((0, 1), repeat=width))
            for size in range(4):
                for rows in product(profiles, repeat=size):
                    if not three_witnesses(rows, keys):
                        continue
                    checked[size] += 1
                    seen = set()
                    for row in rows:
                        copies = {row}
                        for k in keys:
                            copies.add(row[:k] + (1 - row[k],) + row[k + 1:])
                        self.assertTrue(seen.isdisjoint(copies), rows)
                        seen.update(copies)
        self.assertEqual(checked, [6, 63, 600, 2880])

    def test_shared_copy_binary_pairs(self):
        # Different reading labels may have identical profiles.
        counts = [0] * 6
        for width in range(6):
            profiles = tuple(product((0, 1), repeat=width))
            for left, right in product(profiles, repeat=2):
                differences = [k for k in range(width) if left[k] != right[k]]
                counts[len(differences)] += 1
                for keys in (tuple(range(width)), tuple(range(width)) * 2):
                    shared = {copy for copy in profiles
                              if compatible(left, copy, keys) and compatible(right, copy, keys)}
                    self.assertEqual(bool(shared), len(differences) <= 2, (left, right, keys))
                    if len(differences) <= 2:
                        # Keep the left answer at the first named key only.
                        copy = tuple(left[k] if k in differences[:1] else right[k]
                                     for k in range(width))
                        self.assertIn(copy, shared)
        self.assertEqual(counts, [63, 258, 444, 392, 176, 32])

    def test_repeated_key_is_one_possible_error(self):
        rows = ((0, 0), (1, 1))
        keys = (0, 1, 1)
        self.assertFalse(three_witnesses(rows, keys))
        self.assertTrue(all(compatible(row, (0, 1), keys) for row in rows))

    def test_one_will(self):
        known = [dialogue.close([doc]) for doc in ("681", "2014")]
        readings = parse_phrase("one will").readings
        rows = tuple(tuple(dialogue.status(context, str(readings[sense]))
                           for context in known) for sense in ("natural", "personal"))
        self.assertEqual(rows, (("opposed", "opposed"), ("open", "supported")))
        self.assertTrue(twice(rows, (0, 1)))
        self.assertTrue(survives(rows, (0, 1)))
        self.assertFalse(survives(rows, (1,)))
        self.assertEqual([i for i in range(2)
                          if {row[i] for row in rows} == {"supported", "opposed"}], [1])
        records = set(product(("open", "opposed", "supported", "both"), repeat=2))
        self.assertEqual(len(records), 16)
        collisions = {record for record in records
                      if all(compatible(row, record, (0, 1)) for row in rows)}
        self.assertEqual(collisions, {("open", "opposed"), ("opposed", "supported")})

    def test_joint_will_error_units(self):
        docs = ("681", "2014")
        phrases = ("one will", "two wills")
        keys = tuple(product(docs, phrases))
        contexts = {d: dialogue.close([d]) for d in docs}
        self.assertEqual([dialogue.PHRASES[q][0] for q in phrases], ["will", "will"])
        rows = [{(d, q): dialogue.status(contexts[d], dialogue.elaborate(q, {"will": s}))
                 for d, q in keys} for s in ("natural", "personal")]
        blocks = [{d: tuple(row[d, q] for q in phrases) for d in docs} for row in rows]
        faculties = ("opposed", "supported")
        subject = ("supported", "opposed")
        undecided = ("open", "open")
        self.assertEqual(blocks, [{"681": faculties, "2014": faculties},
                                  {"681": undecided, "2014": subject}])
        self.assertEqual(sum(rows[0][k] != rows[1][k] for k in keys), 4)
        self.assertEqual(sum(blocks[0][d] != blocks[1][d] for d in docs), 2)
        self.assertTrue(three_witnesses(rows, keys))
        self.assertFalse(three_witnesses(blocks, docs))

        # Score the very same copies twice, allowing at most one wrong key.
        answers, pairs = set(), set()
        for values in product(("open", "opposed", "supported", "both"), repeat=4):
            copy = dict(zip(keys, values, strict=True))
            grouped = {d: tuple(copy[d, q] for q in phrases) for d in docs}
            if all(compatible(row, copy, keys) for row in rows):
                answers.add(values)
            if all(compatible(row, grouped, docs) for row in blocks):
                pairs.add(tuple(grouped[d] for d in docs))
        self.assertEqual(answers, set())
        self.assertEqual(pairs, {(faculties, subject), (undecided, faculties)})

    def test_article_and_proof(self):
        root = Path(__file__).resolve().parents[1]
        agda = root / "agda"
        article = root / "docs/research/witnesses.md"
        for path in (article, agda / "All.agda", agda / "README.md", agda / "Separation.agda"):
            self.assertTrue(path.is_file(), path)
        self.assertIn("import Separation", (agda / "All.agda").read_text().splitlines())
        guide = (agda / "README.md").read_text(encoding="utf-8")
        source = (agda / "Separation.agda").read_text(encoding="utf-8")
        self.assertIn("module ResilientObservations", source)
        self.assertIn("  module Deletion", source)
        self.assertIn("    classification :", source)
        self.assertIn("  certified :", source)
        self.assertIn("OneWill.certified", guide)
        self.assertIn("  uniqueReading :", source)
        self.assertIn("  sharedCopy : ∀ {x y} → Cover x y → Shared x y", source.splitlines())
        self.assertIn("Records.sharedCopy", source)
        self.assertIn("ResilientObservations.sharedCopy", guide)
        self.assertIn("  collision : Explanation natural cairo × Explanation personal council", source)
        self.assertIn("ResilientObservations.uniqueReading", guide)
        self.assertIn("OneWill.collision", guide)
        self.assertIn("(../docs/research/error-correction.md)", guide)
        self.assertIn("module JointWill where", source)
        self.assertIn("  certifiedAnswer :", source)
        self.assertIn("  uniqueAnswerReading = Answers.uniqueReading", source)
        self.assertIn("  blockCollision :", source)
        self.assertIn("JointWill.uniqueAnswerReading", guide)
        self.assertIn("JointWill.blockCollision", guide)
        section = guide.split("[ResilientObservations.Deletion.classification](Separation.agda)")
        self.assertEqual(len(section), 2)
        self.assertIn("(../docs/research/witnesses.md)", section[1].split("\n##", 1)[0])
        self.assertIn("each comparison needs at least two witnesses",
                      article.read_text(encoding="utf-8"))
