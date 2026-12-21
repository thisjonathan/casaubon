"""Minimum attributed withdrawals, checked against all backward proof routes."""
from functools import cache
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
JOHN = "John1526"
F = "proceeds(spirit,father)"
S = "proceeds(spirit,word)"
E = "soleorigin(spirit,father)"
J = "jointorigin(spirit,father,word)"
B = "begotten(word,father)"
P = "priorabsence(word)"


def closure(grants):
    return set(dialogue.close(local={sign: key for key, sign in grants}))


def proof_routes(grants):
    """Enumerate trees by last rule, retaining owners even for equal signs."""
    @cache
    def routes(sign):
        ways = {frozenset([g]) for g in grants if g[1] == sign}
        for rule in RULES.values():
            if rule.conclusion == sign:
                for children in product(*(routes(p) for p in rule.premises)):
                    ways.add(frozenset().union(*children))
        return ways

    signs = {s for _, s in grants} | {r.conclusion for r in RULES.values()}
    return {s: routes(s) for s in signs if routes(s)}


class SignRepairTests(unittest.TestCase):
    def setUp(self):
        article = RESEARCH / "sign-repair.md"
        self.assertTrue(article.is_file(), article)
        self.paper = article.read_text(encoding="utf-8")

    def scan(self, john):
        books = {k: set(d.claims) for k, d in DOCS.items()}
        books[JOHN] = john
        self.assertEqual(len(books), 22)
        rows, pools = {}, {}
        trials = 0
        for a, b in combinations(sorted(books), 2):
            left = {(a, s) for s in books[a]}
            right = {(b, s) for s in books[b]}
            pool = left | right
            pools[a, b] = closure(pool)
            proofs = proof_routes(pool)
            self.assertEqual(set(proofs), pools[a, b])
            conflicts = {p: {x | y for x in proofs[p] for y in proofs["!" + p]}
                         for p in proofs if "!" + p in proofs}
            self.assertEqual(set(conflicts), dialogue.clashes(pools[a, b]))
            if not conflicts:
                continue

            # The empty withdrawal fails. Finish the entire singleton layer.
            shared = closure(left) & closure(right)
            repairs = {}
            for grant in pool:
                trials += 1
                survivors = closure(pool - {grant})
                self.assertTrue(shared <= survivors)
                if not dialogue.clashes(survivors):
                    repairs[grant] = closure(left - {grant}) & closure(right - {grant})
            self.assertTrue(repairs, (a, b))

            # A singleton must meet every opposing pair of proof trees.
            hits = frozenset.intersection(*(edge for edges in conflicts.values()
                                            for edge in edges))
            self.assertEqual(set(repairs), hits)
            for gone in [None, *hits]:
                common = {s for s, ways in proofs.items()
                          if all(any(w <= side and gone not in w for w in ways)
                                 for side in (left, right))}
                self.assertEqual(shared if gone is None else repairs[gone], common)
            rows[a, b] = set(conflicts), shared, repairs
        self.assertEqual(len(pools), 231)
        return rows, pools, trials

    def test_all_pairs_and_redundant_grant(self):
        original = {("325", "Arius"): ({P}, {B}, {
            ("325", "!" + P): {B}, ("Arius", P): {B}})}
        self.assertEqual(set(DOCS[JOHN].claims), {F})
        baseline, _, count = self.scan({F})
        self.assertEqual((baseline, count), (original, 8))
        trial, pools, count = self.scan({E})
        expected = original | {
            (JOHN, "Quicumque"): ({S}, {F}, {(JOHN, E): set(), ("Quicumque", S): {F}}),
            **{tuple(sorted((JOHN, k))): ({S, E, J}, {F}, {(JOHN, E): set(), (k, J): set()})
               for k in ("1439", "Augustine5")}}
        self.assertEqual((trial, count), (expected, 18))
        self.assertEqual(closure({(JOHN, E)}), closure({(JOHN, E), (JOHN, F)}))
        control, other, count = self.scan({E, F})
        self.assertEqual(other, pools)
        self.assertEqual(count, 21)
        for pair, (_, _, repairs) in expected.items():
            if JOHN in pair:
                pool = {(key, sign) for key in pair
                        for sign in ({E} if key == JOHN else DOCS[key].claims)}
                for grant in pool:
                    self.assertEqual(closure(pool - {grant}),
                                     closure((pool - {grant}) | {(JOHN, F)}))
                repairs[JOHN, E] = {F}
        self.assertEqual(control, expected)

    def minimum_repairs(self, pool):
        """Finish each layer, keeping equal signs distinct until after deletion."""
        counts = []
        for size in range(len(pool) + 1):
            repairs = set()
            counts.append(0)
            for gone in combinations(sorted(pool), size):
                counts[-1] += 1
                remaining = pool.difference(gone)
                known = closure(remaining)
                self.assertEqual(known, set(proof_routes(remaining)))
                if not dialogue.clashes(known):
                    repairs.add(frozenset(gone))
            if repairs:
                return counts, repairs
        self.fail("Even the empty pool clashes")

    def test_restoring_a_redundant_grant(self):
        e, j, d = ("X", E), ("Y", J), ("Z", "!" + F)
        f, second = ("X", F), ("W", "!" + F)
        self.assertEqual(set(DOCS["Augustine5"].claims), {J, "count(principles,one)"})
        self.assertEqual(closure({e}) & closure({j}), {F})
        both_origins = frozenset({e, j})
        with_denial = {frozenset({e, d}), frozenset({j, d})}
        for pool in ({e, j, d}, {e, j, d, second}):
            augmented = pool | {f}
            self.assertEqual(closure(pool), closure(augmented))
            self.assertEqual(dialogue.clashes(closure(pool)), {E, J, F, S})
            before, old = self.minimum_repairs(pool)
            after, new = self.minimum_repairs(augmented)
            if second not in pool:
                self.assertEqual((before, old), ([1, 3, 3], {both_origins} | with_denial))
                self.assertEqual((after, new), ([1, 4, 6], with_denial))
                self.assertEqual({r for r in new if F in closure({e, f} - r) & closure({j} - r)},
                                 {frozenset({e, d})})
            else:
                self.assertEqual((before, old), ([1, 4, 6], {both_origins}))
                self.assertEqual((after, new), ([1, 5, 10, 10], {
                    frozenset({e, j, f}), frozenset({e, d, second}),
                    frozenset({j, d, second})}))

            # Predict the surviving old repairs from their closed signs alone.
            surviving = set()
            for gone in old:
                signs = closure(pool - gone)
                restored = dialogue.close(local=dict.fromkeys(signs | {F}, "pool"))
                self.assertEqual(set(restored), closure(augmented - gone))
                self.assertEqual(dialogue.clashes(restored),
                                 {F} if gone == both_origins else set())
                if not dialogue.clashes(restored):
                    surviving.add(gone)
            self.assertEqual(surviving, {r for r in new if len(r) == 2})

        prose = " ".join(self.paper.split())
        self.assertIn("k or k + 1", prose)
        self.assertIn("only {E, D} and {J, D}", prose)
        self.assertIn("!proceeds(spirit,father)", prose)

    def test_restored_birth_requires_reclosure_for_the_title(self):
        identity = ("X", "sameperson(child,word)")
        child_birth = ("X", "born(child,mary,human)")
        divinity = ("X", "god(word)")
        title = "theotokos(mary)"
        denial = ("Z", "!" + title)  # Constructed objection.
        word_birth = "born(word,mary,human)"
        pool = {identity, child_birth, divinity, denial}
        augmented = pool | {("X", word_birth)}

        self.assertIn(word_birth, closure(pool))
        self.assertEqual(closure(pool), closure(augmented))
        self.assertEqual(dialogue.clashes(closure(pool)), {title})
        self.assertEqual(self.minimum_repairs(pool),
                         ([1, 4], {frozenset({grant}) for grant in pool}))
        self.assertEqual(self.minimum_repairs(augmented),
                         ([1, 5], {frozenset({divinity}), frozenset({denial})}))

        for grant in (identity, child_birth):
            with self.subTest(withdrawn=grant):
                survivors = closure(pool - {grant})
                self.assertNotIn(word_birth, survivors)
                restored = survivors | {word_birth}
                self.assertEqual(dialogue.clashes(restored), set())
                reclosed = dialogue.close(local=dict.fromkeys(restored, "pool"))
                self.assertEqual(dialogue.clashes(reclosed), {title})
                self.assertEqual(set(reclosed), closure(augmented - {grant}))

    def test_table_and_index(self):
        rows = [line for line in self.paper.splitlines() if line.startswith("| ")]
        self.assertEqual(rows[2:], [
            "| 325 / Arius | P | B | 325 −P → B | Arius P → B | 2 |",
            "| John1526 / Quicumque | S | F | John1526 E → ∅ | Quicumque S → F | 1 |",
            "| John1526 / Augustine5 | S, E, J | F | John1526 E → ∅ | Augustine5 J → ∅ | 0 |",
            "| John1526 / 1439 | S, E, J | F | John1526 E → ∅ | 1439 J → ∅ | 0 |",
        ])
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_sign_repair", self.paper)
        self.assertIn("**2, 2, 1, 1**", self.paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        row, = [line for line in index.split("## Investigations")[1].splitlines()
                if "](sign-repair.md)" in line]
        self.assertIn("both, one or neither", row)
        self.assertIn("three minimum repairs to two", row)
        self.assertIn("../../tests/test_inquiry_sign_repair.py", row)

    def test_dialogues(self):
        blocks = [part.split("```")[0].splitlines()
                  for part in self.paper.split("```text\n")[1:]]
        self.assertEqual(len(blocks), 2)
        full, reduced = blocks
        self.assertEqual(reduced, [f"X + {E}", f"Y + {J}", f"X ? {F}", f"Y ? {F}",
                                   f"X&Y ? {S}"])
        self.assertEqual(full, reduced[:1] + ["Y + count(principles,one)"] + reduced[1:])
        for lines in blocks:
            rows = dialogue.trace_judgments(lines)
            self.assertEqual([(r.answer.query, r.answer.verdict) for r in rows[-3:]],
                             [(F, "supported"), (F, "supported"), (S, "both")])
            self.assertTrue(all(r.answer.verdict == "open" for r in rows[:-3]))
            # Both individual questions still declare their speakers for the pool.
            for grant, answers in [(f"X + {E}", ["open", "supported", "supported"]),
                                   (f"Y + {J}", ["supported", "open", "opposed"])]:
                repaired = dialogue.trace_judgments(line for line in lines if line != grant)
                self.assertEqual([r.answer.verdict for r in repaired[-3:]], answers)
