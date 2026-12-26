"""Reconstruct retained answers from grants, without the atlas quotient."""
from collections import defaultdict
from functools import reduce
from itertools import combinations
from operator import and_, or_
from pathlib import Path
import unittest

from casaubon import dialogue, visualize
from casaubon.corpus import DOCS

H = "born(child,mary,human)"
I = "sameperson(child,word)"
D = "god(word)"
V = (*visualize.QUESTIONS, H, I, D, "suffered(child,human)",
     "crucified(word,human)", "jointorigin(spirit,father,word)")
BITS = {q: 1 << i for i, q in enumerate(V)}
MASKS = range(1 << len(V))


def encode(grants):
    return sum(BITS[q] for q in grants if q in BITS)


def generate(seeds):
    states = set(seeds)
    pending = list(states)
    while pending:
        a = pending.pop()
        new = {c for b in states for c in (a & b, a | b)} - states
        states.update(new)
        pending.extend(sorted(new))
    return sorted(states)


def partition(states, key):
    groups = defaultdict(list)
    for a in states:
        groups[key(a)].append(a)
    return set(map(tuple, groups.values()))


def flags(a, supports):
    return sum(1 << i for i, m in enumerate(supports) if a & m == m)


def components(states, supports):
    # An irreducible exceeds the union of all its strict predecessors.
    irreducibles = [a for a in states if a != reduce(
        or_, (b for b in states if b != a and b & a == b), 0)]
    thresholds = {reduce(and_, (a for a in states if a & m == m)) for m in supports}
    needed = set()
    for t in thresholds:
        below = [j for j in irreducibles if j & t == j]
        needed.update(j for j in below if not any(j != k and j & k == j for k in below))
    return sorted(needed), thresholds


class RetainedProfile(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.documents = {k: encode(doc.claims) for k, doc in DOCS.items()}
        cls.states = generate(cls.documents.values())
        cls.closed = [frozenset(dialogue.close(local={q: "trial" for q in V if BITS[q] & a}))
                      for a in MASKS]
        cls.answers = [encode(c.intersection(visualize.QUESTIONS)) for c in cls.closed]
        # Monotonicity makes single deletions sufficient for minimality.
        cls.supports = sorted({a for q in visualize.QUESTIONS for a in MASKS
                               if q in cls.closed[a] and all(
                                   q not in cls.closed[a ^ bit]
                                   for bit in BITS.values() if a & bit)})
        cls.profile = [flags(a, cls.supports) for a in MASKS]

    def test_documented_bounds(self):
        paper = Path(__file__).resolve().parents[1] / "docs/research/theory.md"
        self.assertTrue(paper.is_file())
        prose = " ".join(paper.read_text(encoding="utf-8").split())
        for phrase in ("Conditional response bound", "Maximal join-irreducible components",
                       "| Five answers | 96 | 7 | 9 |", "| Full signed closure | 18 | 5 | 5 |"):
            self.assertIn(phrase, prose, f"Missing from theory.md: {phrase}")

    def check_domain(self, states, counts):
        rows = partition(states, lambda a: bytes(self.answers[a & x] for x in MASKS))
        self.assertEqual(rows, partition(states, self.profile.__getitem__))
        pooled = partition(states, lambda a: tuple(self.profile[a | x] for x in states))
        needed, thresholds = components(states, self.supports)
        self.assertEqual(pooled, partition(states, lambda a: flags(a, needed)))
        self.assertEqual(set(needed) <= thresholds, rows == pooled)
        self.assertEqual((len(states), len(rows), len(pooled)), counts)
        return set(needed) - thresholds

    def test_documentary_lattice(self):
        self.assertEqual((len(self.documents), len(BITS), len(self.supports)), (22, 11, 11))
        self.assertEqual(reduce(or_, self.supports), max(MASKS))
        self.assertEqual(self.check_domain(self.states, (336, 216, 216)), set())

    def test_retained_families(self):
        doc = self.documents
        schedule = [max(MASKS), doc["431"] | doc["Quicumque"],
                    doc["553"] | doc["Augustine5"], doc["Gregory101"]]
        measurements = []
        for end in range(1, len(schedule) + 1):
            masks = schedule[:end]
            rows = {a: tuple(self.answers[a & x] for x in masks) for a in self.states}
            for row in set(rows.values()):
                recovered = [0] * end
                for q in visualize.QUESTIONS:
                    wins = {x for x, answer in zip(masks, row) if answer & BITS[q]}
                    minima = {x for x in wins if not any(y != x and y & x == y for y in wins)}
                    for i, x in enumerate(masks):
                        if any(m & x == m for m in minima):
                            recovered[i] |= BITS[q]
                self.assertEqual(tuple(recovered), row)

            def width(baseline):
                groups = partition(self.states, baseline.__getitem__)
                return max(len({rows[a] for a in group}) for group in groups)

            measurements.append((len(set(rows.values())), width(self.answers), width(self.closed)))
        self.assertEqual(measurements, [(18, 1, 1), (45, 9, 3), (144, 56, 9), (216, 96, 18)])
        self.assertEqual([((a - 1).bit_length(), (c - 1).bit_length())
                          for _, a, c in measurements], [(0, 0), (4, 2), (6, 4), (7, 5)])
        self.assertEqual(partition(self.states, rows.__getitem__),
                         partition(self.states, self.profile.__getitem__))
        paper = Path(__file__).resolve().parents[1] / "docs/research/theory.md"
        table = [line for line in paper.read_text(encoding="utf-8").splitlines()
                 if line.startswith("| ")]
        for count, answers, closure in measurements:
            self.assertTrue(any(line.endswith(f"| {count} | {answers} | {closure} |")
                                for line in table), f"Missing schedule row for {count} responses")

    def test_successive_restrictions(self):
        p, k = BITS[visualize.PASSION], BITS["crucified(word,human)"]
        common = encode(["suffered(child,human)", I, D, H])
        left, right = common | p, common | k
        first, second = p | k, left
        self.assertTrue({left, right} <= set(self.states))
        for a in (left, right):
            self.assertEqual((self.answers[a], self.answers[a & first], self.answers[a & second]),
                             (7, 1, 7))
        self.assertEqual(first & second, p)
        self.assertEqual([self.answers[a & first & second] for a in (left, right)], [p, 0])

    def test_conditional_cost(self):
        for m in (BITS[visualize.BIRTH], encode([I, H])):
            self.assertTrue(all(a & BITS[D] for a in self.states if a & m == m))
        for baseline, expected in ((self.answers, (18, 96, 7, 9)),
                                   (self.closed, (116, 18, 5, 5))):
            groups = partition(self.states, baseline.__getitem__)
            rows = [{self.profile[a] for a in group} for group in groups]
            largest = max(map(len, rows))
            # A fixed selection must hit every within-group difference.
            differences = {a ^ b for group in rows for a, b in combinations(group, 2)}
            # Each minimal difference forces a separate choice if they are disjoint.
            minimal = [d for d in differences if not any(e != d and e & d == e
                                                         for e in differences)]
            self.assertTrue(all(not (d & e) for d, e in combinations(minimal, 2)))
            pairs = [{m for i, m in enumerate(self.supports) if d & (1 << i)}
                     for d in minimal if d.bit_count() > 1]
            birth_pairs = [{BITS[visualize.BIRTH], encode([visualize.BIRTH, D])}]
            if baseline is self.answers:
                birth_pairs.append({encode([I, H]), encode([I, H, D])})
            self.assertCountEqual(pairs, birth_pairs)
            self.assertEqual(len(minimal), expected[-1])
            selections = ((k, sum(1 << i for i in indices))
                          for k in range(len(self.supports) + 1)
                          for indices in combinations(range(len(self.supports)), k))
            width = next(k for k, mask in selections if all(d & mask for d in differences))
            self.assertEqual((len(groups), largest, (largest - 1).bit_length(), width), expected)

    def test_dividing_the_argument(self):
        pair, birth = encode([I, D]), BITS[H]
        self.assertIn(0, self.states)
        self.assertIn(pair, self.states)
        self.assertNotIn(birth, self.states)
        self.assertEqual(self.profile[0], self.profile[pair])
        for q in (visualize.BIRTH, visualize.TITLE):
            self.assertEqual(dialogue.status(self.closed[birth], q), "open")
            self.assertEqual(dialogue.status(self.closed[pair | birth], q), "supported")
        expanded = generate([*self.documents.values(), birth])
        self.assertEqual(self.check_domain(expanded, (456, 216, 360)), {birth, pair})

    def test_case_ten_supposition(self):
        root = Path(__file__).resolve().parents[1]
        lines = (root / "sources/10-premises/dialogue.txt").read_text(encoding="utf-8")
        questions = [t.sample for t in dialogue.trace_judgments(lines.splitlines())
                     if "?" in t.move.text]
        self.assertEqual([s[3] for s in questions], [
            "open", "open", "open", "open", "supported", "both", "open", "open"])
        for sample, grants in zip(questions[2:5], ({I, D}, {H}, {I, D, H}), strict=True):
            docs, local, question, _, _ = sample
            self.assertEqual((docs, set(local), question), ((), grants, visualize.TITLE))

    def test_direct_attribution(self):
        letter = self.documents["431"]
        self.assertEqual(letter, encode([I, H, D, "suffered(child,human)"]))
        explicit = letter | BITS[visualize.BIRTH]
        self.assertEqual(self.closed[letter], self.closed[explicit])
        for a in (letter, explicit):
            self.assertEqual(self.answers[a & self.documents["451"]],
                             encode([visualize.BIRTH, visualize.TITLE]))
        witness = self.documents["1994"]
        self.assertEqual([self.answers[a & witness] for a in (letter, explicit)],
                         [0, encode([visualize.BIRTH, visualize.TITLE])])
        self.assertEqual(self.check_domain(generate([*self.documents.values(), explicit]),
                                           (432, 288, 288)), set())
