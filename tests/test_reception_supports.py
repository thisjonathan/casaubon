"""Signed common permissions, outside the registered dialogue calculus."""
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import agreement, reception as r, theory
from casaubon.corpus import DOCS, RULES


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


GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
JOHN, AUGUSTINE, CREED = "John1526", "Augustine5", "Quicumque"
FATHER = "proceeds(spirit,father)"
JOINT = "jointorigin(spirit,father,word)"
TITLE = "theotokos(mary)"


def representative_rows(blocks, pooled, records, sign, rules):
    """One family per maximal success. The old proof may use any support."""
    stock = frozenset.union(*records.values())
    supports = theory.supports(stock, rules).requirements.get(sign, ())
    suppliers = [{b for b in blocks if s <= pooled[b]} for s in supports]
    for group in agreement.maximal(suppliers):
        rows = []
        for support in supports:
            options = [[d for d in blocks[b] if support <= records[d]] for b in group]
            rows.extend(dict(zip(group, names)) for names in product(*options))
        yield rows


def forward_groups(records, sign, rules):
    # Failure alone rules out every group containing that record.
    active = [d for d, grants in records.items() if sign in theory.closure(grants, rules)]
    return {group for size in range(1, len(active) + 1)
            for group in combinations(active, size)
            if sign in theory.closure(frozenset.intersection(*(records[d] for d in group)), rules)}


class UniformRepresentatives(unittest.TestCase):
    def compare(self, pair, readings, sign, rules=RULES):
        blocks = {"merged": pair}
        blocks.update({d: (d,) for d in readings[0] if d not in pair})
        # Complete unconstrained variables even when a block never succeeds.
        families = [[{b: d} for d in names] for b, names in blocks.items()]
        selections = [dict(zip(blocks, names)) for names in product(*blocks.values())]
        counts = []
        for records in readings:
            pooled = {b: frozenset.union(*(records[d] for d in names))
                      for b, names in blocks.items()}
            families.extend(representative_rows(blocks, pooled, records, sign, rules))
            successes = forward_groups(pooled, sign, rules)
            counts.append(len(successes))
            selections = [row for row in selections
                          if forward_groups({b: records[d] for b, d in row.items()},
                                            sign, rules) == successes]
        self.assertEqual(theory.compatible(families),
                         {frozenset(row.items()) for row in selections})
        return counts, {row["merged"] for row in selections}

    def test_creed_across_readings(self):
        direct = {d: GRANTS[d] for d in (JOHN, AUGUSTINE, CREED)}
        collective = {**direct, CREED: frozenset({JOINT, "!created(spirit)"})}
        pair = (JOHN, AUGUSTINE)
        self.assertEqual(self.compare(pair, [direct], FATHER), ([3], {JOHN}))
        self.assertEqual(self.compare(pair, [collective], FATHER), ([3], {AUGUSTINE}))
        self.assertEqual(self.compare(pair, [direct, collective], FATHER), ([3, 3], set()))
        for reading, name in [(direct, JOHN), (collective, AUGUSTINE)]:
            original = forward_groups(reading, FATHER, RULES)
            self.assertEqual({g for g in original if len(g) > 1}, {(name, CREED)})
            full = {**GRANTS, **reading}
            self.assertEqual(self.compare(pair, [full], FATHER), ([9], set()))
        # Either withdrawal removes the comparison with the collective creed.
        without = {k: v for k, v in RULES.items() if k != "jointfather"}
        self.assertEqual(self.compare(pair, [direct, collective], FATHER, without),
                         ([3, 1], {JOHN}))
        narrow = [{**row, AUGUSTINE: frozenset({"count(principles,one)"})}
                  for row in (direct, collective)]
        self.assertEqual(self.compare(pair, narrow, FATHER), ([3, 2], {JOHN}))
        # A hypothetical witness with both premises can change proofs.
        both = [{"trial": frozenset({FATHER, JOINT}), AUGUSTINE: row[AUGUSTINE],
                 CREED: row[CREED]} for row in (direct, collective)]
        self.assertEqual(self.compare(("trial", AUGUSTINE), both, FATHER), ([3, 3], {"trial"}))

    def test_marian_mergers(self):
        self.assertEqual(self.compare(("1994", "681"), [GRANTS], TITLE),
                         ([10], {"1994", "681"}))
        identity, child, god = "sameperson(child,word)", "born(child,mary,human)", "god(word)"
        trial = {"a": frozenset({TITLE, identity}), "b": frozenset({TITLE, child, god}),
                 "c": frozenset({identity, child, god})}
        self.assertEqual(self.compare(("a", "b"), [trial], TITLE), ([3], set()))

    def test_published_representatives(self):
        paper = Path(__file__).resolve().parents[1] / "docs/research/theory.md"
        lines = paper.read_text(encoding="utf-8").splitlines()
        for label, creed in [("Distributive", GRANTS[CREED]),
                             ("Collective", frozenset({JOINT, "!created(spirit)"}))]:
            records = {JOHN: GRANTS[JOHN], AUGUSTINE: GRANTS[AUGUSTINE], CREED: creed}
            counts, choices = self.compare((JOHN, AUGUSTINE), [records], FATHER)
            row = f"| {label} | {counts[0]} | {', '.join(sorted(choices))} |"
            self.assertTrue(row in lines, row)
