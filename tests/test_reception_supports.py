"""Signed common permissions, outside the registered dialogue calculus."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import reception as r, theory


E = "essential-is-divine"
P = "power-as-referent"
B = "broad-exclusion"
REFERENCE = "divine-referent"
EFFICACY = "divine-both"
EMPTY = frozenset()
CHOICES = tuple(frozenset(xs) for n in range(len(r.BRIDGES) + 1)
                for xs in combinations(r.BRIDGES, n))


def requirements(rows):
    """Each row gives the positive and negative permission routes of one act."""
    positive = {EMPTY}
    forbidden = set()
    for yes, no in rows:
        positive = theory.minimal(a | b for a in positive for b in yes)
        forbidden.update(no)
    return positive, theory.minimal(forbidden)


def survivors(positive, forbidden, required=EMPTY, allowed=None):
    return theory.minimal(p | required for p in positive
                          if (allowed is None or p | required <= allowed)
                          if not any(n <= (p | required) for n in forbidden))


def dossier(question, withdrawn=()):
    def routes(act, sign):
        omit = {"restriction"} if act in withdrawn else set()
        return [g.bridges for g in r.grounds(act, sign, omit=omit)]

    return requirements((routes(act, question), routes(act, "!" + question))
                        for act in r.acts())


class ReceptionSupports(unittest.TestCase):
    def test_every_assignment_against_separate_closures(self):
        for q in r.QUESTIONS:
            positive, forbidden = dossier(q)
            self.assertEqual(positive, r.common_bridges(q))
            unopposed = set()
            for choice in CHOICES:
                answers = [r.read(act, bridges=choice)[q] for act in r.acts()]
                self.assertEqual(any(p <= choice for p in positive),
                                 all(a in ("supported", "both") for a in answers))
                self.assertEqual(any(n <= choice for n in forbidden),
                                 any(a in ("opposed", "both") for a in answers))
                if all(a == "supported" for a in answers):
                    unopposed.add(choice)
            for lower, upper in product(CHOICES, repeat=2):
                if lower <= upper:
                    valid = {s for s in unopposed if lower <= s <= upper}
                    minima = {s for s in valid if not any(t < s for t in valid)}
                    self.assertEqual(survivors(positive, forbidden, lower, upper),
                                     minima, (q, lower, upper))

    def test_either_early_objection_suffices(self):
        ep = frozenset({E, P})
        self.assertEqual(dossier(EFFICACY), ({frozenset({E})}, set()))
        self.assertEqual(survivors(*dossier(REFERENCE)), {ep})
        for removed in (set(), {"op8"}, {"op7"}, {"op8", "op7"}):
            positive, forbidden = dossier(REFERENCE, removed)
            remaining = {"op8", "op7"} - removed
            self.assertEqual(positive, {ep})
            self.assertEqual(forbidden, {frozenset({B})} if remaining else set())
            self.assertEqual(survivors(positive, forbidden, {B}),
                             set() if remaining else {ep | {B}})
            for choice in CHOICES:
                if not ep | {B} <= choice:
                    continue
                for act in r.acts():
                    row = r.read(act, bridges=choice,
                                 omit={"restriction"} if act in removed else set())
                    self.assertEqual(row[REFERENCE], "both" if act in remaining else "supported")
                    self.assertEqual(row[EFFICACY], "supported")
                    # Keep all clauses but permit the broad reading selectively.
                    local = choice - {B} if act in removed else choice
                    self.assertEqual(row, r.read(act, bridges=local))

    def test_pool_borrows_the_later_gloss(self):
        keys = {c["key"] for row in r.acts().values() for c in row["clauses"]}
        pool = theory.closure(keys, r.RULES)
        self.assertIn(REFERENCE, pool)
        self.assertNotIn("!" + REFERENCE, pool)
        self.assertEqual([r.read(a)[REFERENCE] for a in r.acts()],
                         ["open", "open", "supported", "supported"])
        self.assertNotIn(EMPTY, survivors(*dossier(REFERENCE)))

    def test_joint_proof_forces_a_local_clash(self):
        # A needs x and objects exactly when x and y coincide. B needs y.
        x, y = frozenset("x"), frozenset("y")
        rows = [([x, x | y], [x | y]), ([y], [])]
        self.assertEqual(requirements(rows), ({x | y}, {x | y}))
        self.assertFalse(survivors(*requirements(rows)))
        z = frozenset("z")
        # Evaluate the two local observations by hand, including an alternative
        # route z in the second act which avoids the joint objection.
        for alternative in (False, True):
            second = ([y, z], []) if alternative else rows[1]
            positive, forbidden = requirements([rows[0], second])
            self.assertEqual(survivors(positive, forbidden), {x | z} if alternative else set())
            for a, b, c in product((False, True), repeat=3):
                choice = frozenset(k for k, on in zip("xyz", (a, b, c)) if on)
                first_clean = a and not (a and b)
                second_clean = b or (alternative and c)
                self.assertEqual(any(p <= choice for p in positive)
                                 and not any(n <= choice for n in forbidden),
                                 first_clean and second_clean)
        self.assertFalse(survivors(*requirements([([EMPTY], [EMPTY])])))

    def test_published_policy_counts(self):
        paper = Path(__file__).resolve().parents[1] / "docs/research/theory.md"
        lines = paper.read_text(encoding="utf-8").splitlines()
        for label, q, mandatory in [
                ("Same divine power", EFFICACY, set()),
                ("Divine reference", REFERENCE, set()),
                ("Divine reference with broad exclusion required", REFERENCE, {B})]:
            policies = [s for s in CHOICES if mandatory <= s]
            proofs = [s for s in policies if all(r.read(a, bridges=s)[q]
                                                 in ("supported", "both") for a in r.acts())]
            clean = [s for s in proofs if all(r.read(a, bridges=s)[q] == "supported"
                                               for a in r.acts())]
            row = f"| {label} | {len(policies)} | {len(proofs)} | {len(clean)} |"
            self.assertTrue(row in lines, row)
