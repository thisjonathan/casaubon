"""Single losses and distinct document witnesses for one phrase."""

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
        section = guide.split("[ResilientObservations.Deletion.classification](Separation.agda)")
        self.assertEqual(len(section), 2)
        self.assertIn("(../docs/research/witnesses.md)", section[1].split("\n##", 1)[0])
        self.assertIn("each comparison needs at least two witnesses",
                      article.read_text(encoding="utf-8"))
