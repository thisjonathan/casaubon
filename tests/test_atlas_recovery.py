"""Independent finite bounds for the atlas intersection experiment."""
from collections import Counter, defaultdict
from functools import cache
from itertools import product
import unittest

from casaubon import agreement, dialogue, visualize
from casaubon.corpus import DOCS

GRANTS = {k: frozenset(d.claims) for k, d in DOCS.items()}


def partition(indices, row):
    groups = defaultdict(list)
    for i in indices:
        groups[row[i]].append(i)
    return [tuple(g) for g in groups.values()]


class Recovery(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = visualize.build_data()
        cls.model = cls.data["quotient"]
        cls.variables = cls.model["variables"]
        cls.profiles = cls.model["profiles"]
        cls.bits = {q: 1 << i for i, q in enumerate(cls.variables)}
        cls.answers = []
        for mask in range(1 << len(cls.bits)):
            raw = {q: "test" for q, bit in cls.bits.items() if bit & mask}
            known = dialogue.close([], raw)
            cls.answers.append(frozenset(q for q in visualize.QUESTIONS if q in known))

    def code(self, raw):
        return sum(self.bits[q] for q in raw if q in self.bits)

    def test_membership_and_explanation(self):
        left, right = [x["panels"] for x in self.data["proof"]["variants"]]
        self.assertTrue(all(not p["departures"] for p in left.values()))
        self.assertFalse(right["451"]["departures"])
        for name in ("full", "1994"):
            self.assertEqual(right[name]["departures"], [
                dict(premise=visualize.BIRTH, required=[visualize.TITLE], witnesses=["1994", "553"])
            ])
        variables = set(self.variables)
        projected = {k: g & variables for k, g in GRANTS.items()}
        generated = set(visualize.lattice(projected.values()))
        for mask in range(1 << len(self.bits)):
            s = frozenset(q for q, v in self.bits.items() if mask & v)
            self.assertEqual(not agreement.lattice_violations(projected, s), s in generated)
        self.assertTrue(agreement.lattice_violations({"w": {"p"}}, set()))
        self.assertTrue(agreement.lattice_violations(projected, {"unattested"}))

    def test_nine_coordinates(self):
        coordinates = ("born(word,mary,human)", "born(child,mary,human)", "theotokos(mary)",
                       "suffered(child,human)", "crucified(word,human)", "suffered(word,human)",
                       "jointorigin(spirit,father,word)", "proceeds(spirit,father)",
                       "proceeds(spirit,word)")
        expected = {s for s in product((False, True), repeat=9)
                    if s[0] <= s[2] and s[3] <= s[1] and s[8] <= s[7]}
        for profile in self.profiles:
            row, = {tuple(q in raw for q in coordinates) for raw in profile["inputs"]}
            expected.remove(row)
        self.assertFalse(expected)

    def test_schedules(self):
        expected = {"original": ([18, 45, 144, 216], [96, 24, 2, 1]),
                    "exchange": ([18, 75, 144, 216], [96, 12, 2, 1]),
                    "six": ([18, 75, 162, 216], [96, 12, 2, 1])}
        masks = [len(self.answers) - 1] + [
            self.code(frozenset.union(*(GRANTS[k] for k in keys))) for keys in self.model["pools"]
        ]
        self.assertEqual(self.model["schedules"].keys(), expected.keys())
        for row in self.profiles:
            for raw in row["inputs"]:
                answers = row["answers"] + row["additional"]
                for mask, answer in zip(masks, answers, strict=True):
                    self.assertEqual(set(answer), self.answers[self.code(raw) & mask])
        for key, indices in self.model["schedules"].items():
            counts, largest = [], []
            for end in range(1, len(indices) + 1):
                records = Counter(tuple(tuple((row["answers"] + row["additional"])[i])
                                        for i in indices[:end]) for row in self.profiles)
                counts.append(len(records))
                largest.append(max(records.values()))
            self.assertEqual((counts, largest), expected[key])

    def test_even_adaptive_masks_do_no_better(self):
        # Allow every subset of the eleven premises. Compare all representatives
        # of each profile before identifying tests with the same response table.
        codes = {answer: i for i, answer in enumerate(set(self.answers))}
        lookup = [codes[a] for a in self.answers]
        masks = range(len(lookup))
        profiles = []
        for row in self.profiles:
            table, = {tuple(lookup[bits & m] for m in masks) for bits in map(self.code, row["inputs"])}
            profiles.append(table)
        tests = set(zip(*profiles))
        initial = partition(range(len(profiles)), [p[-1] for p in profiles])

        @cache
        def best(group, remaining):
            if len(group) == 1:
                return 1
            if remaining == 1:
                return max(len({row[i] for i in group}) for row in tests)
            return max(sum(best(g, remaining - 1) for g in partition(group, row)) for row in tests)

        self.assertEqual([sum(best(g, n) for g in initial) for n in (1, 2)], [75, 162])
