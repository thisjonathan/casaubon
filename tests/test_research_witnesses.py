"""Recompute the minima in docs/research/witnesses.md from the document closures."""
import unittest
from itertools import combinations, product

from casaubon import dialogue
from casaubon.language import parse_phrase


def witnesses():
    closures = {doc: dialogue.close([doc]) for doc in dialogue.DOCS}
    for text in dialogue.PHRASES:
        for (left, a), (right, b) in combinations(parse_phrase(text).readings.items(), 2):
            verdicts = {
                doc: (dialogue.status(known, str(a)), dialogue.status(known, str(b)))
                for doc, known in closures.items()
            }
            yield (text, left, right), verdicts


def minima(rows, required, bound):
    for size in range(bound + 1):
        winners = {
            group for group in map(frozenset, combinations(dialogue.DOCS, size))
            if all(len(group & row) >= required for row in rows)
        }
        if winners:
            return winners
    return set()


class WitnessTests(unittest.TestCase):
    def test_single_document_distinctions_and_deletions(self):
        rows = {
            key: {doc for doc, (a, b) in values.items() if a != b}
            for key, values in witnesses()
        }
        self.assertEqual((len(dialogue.DOCS), len(dialogue.PHRASES), len(rows)), (22, 7, 11))
        persons = {"362", "382", "Tert25"}
        suffering = {"431", "Nestorius", "Cyril12", "Leo28", "451", "Gregory101"}
        self.assertEqual(rows["one hypostasis", "essence", "person"], persons | {"553"})
        self.assertEqual(rows["one will", "natural", "personal"], {"681", "2014"})
        self.assertEqual(rows["god suffered", "flesh", "divinity"], suffering | {"553"})
        self.assertEqual(minima(rows.values(), 1, 2),
                         {frozenset(("553", other)) for other in ("681", "2014")})
        robust = minima(rows.values(), 2, 5)
        self.assertEqual(robust, {
            frozenset(("553", "681", "2014", p, s)) for p, s in product(persons, suffering)
        })
        for group in robust:
            for lost in group:
                self.assertTrue(all(row & (group - {lost}) for row in rows.values()))

    def test_demanding_opposite_verdicts_loses_exactly_one_pair_of_meanings(self):
        inseparable = set()
        for key, row in witnesses():
            if not any(set(pair) == {"supported", "opposed"} for pair in row.values()):
                inseparable.add(key)
                self.assertFalse(any("supported" in pair for pair in row.values()))
        self.assertEqual(inseparable, {
            (text, "fusion", "number") for text in ("one nature", "one incarnate nature")
        })
