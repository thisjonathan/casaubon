"""Compare the two orders of intersection by forward and backward search."""
from collections import Counter
from functools import cache
from itertools import combinations, product
from pathlib import Path
import unittest

from casaubon import dialogue, theory
from casaubon.compare import proof_diff
from casaubon.corpus import DOCS, RULES


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
LEAVES = frozenset.union(*GRANTS.values())
FATHER = "proceeds(spirit,father)"
SON = "proceeds(spirit,word)"
JOINT = "jointorigin(spirit,father,word)"
COUNT = "count(principles,one)"
EVENT = "suffered(word,human)"
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
TWO = "count(principles,two)"
THREE = "count(principles,three)"
SOLE = "soleorigin(spirit,father)"


@cache
def routes(sign):
    """All (last step, direct leaf set) alternatives in the acyclic rules."""
    ways = set()
    if sign in LEAVES:
        ways.add(("given", frozenset([sign])))
    for name, rule in RULES.items():
        if rule.conclusion == sign:
            for parts in product(*(routes(p) for p in rule.premises)):
                ways.add((name, frozenset.union(*(leaves for _, leaves in parts))))
    return ways


def local(grants):
    return dialogue.close([], dict.fromkeys(grants, "trial"))


def pairs(left, right):
    return {frozenset(pair) for pair in product(left, right)}


class CommonGroundTests(unittest.TestCase):
    def setUp(self):
        paper = RESEARCH / "common-ground.md"
        self.assertTrue(paper.is_file(), paper)
        self.paper = paper.read_text(encoding="utf-8")

    def test_all_pairs(self):
        self.assertEqual((len(DOCS), len(RULES), len(LEAVES)), (22, 61, 46))
        # No other sign can enter a closure. Keep alternatives even at direct grants.
        domain = LEAVES | {r.conclusion for r in RULES.values()}
        proofs = {k: {p: {way for way in routes(p) if way[1] <= grants}
                      for p in domain} for k, grants in GRANTS.items()}
        single = {k: dialogue.close([k]) for k in DOCS}
        for k in DOCS:
            self.assertEqual(single[k].keys(), {p for p in domain if proofs[k][p]}, k)

        births = pairs(["431", "451"], ["1994", "553"])
        expected = {
            FATHER: pairs(["381", "John1526", "Quicumque"], ["1439", "Augustine5"]),
            SON: pairs(["Quicumque"], ["1439", "Augustine5"]),
            BIRTH: births,
            TITLE: births | pairs(["431", "451"], ["681", "Gregory101"]),
            EVENT: (pairs(["431"], ["Cyril12", "Gregory101", "Leo28", "553"])
                    | pairs(["Gregory101"], ["Leo28", "553"])),
        }
        gaps = {}
        same_rule = set()
        different_rules = set()
        differences = set()
        sizes, outcomes, counts = Counter(), Counter(), Counter()
        for a, b in combinations(DOCS, 2):
            pair = frozenset([a, b])
            common = GRANTS[a] & GRANTS[b]
            shared = single[a].keys() & single[b].keys()
            kept = local(common).keys()
            self.assertLessEqual(kept, shared)
            self.assertEqual(kept, {p for p in domain if proofs[a][p] & proofs[b][p]}, pair)
            outcomes[bool(shared), kept != shared] += 1
            differences.update((pair, row["claim"]) for row in proof_diff(a, b)["rows"])
            for p in shared:
                direct = sum(p in GRANTS[k] for k in pair)
                counts[direct, p in kept, p.startswith("!")] += 1
                left, right = proofs[a][p], proofs[b][p]
                if p in kept:
                    continue
                gaps.setdefault(p, set()).add(pair)
                left_rules = {r for r, _ in left} - {"given"}
                right_rules = {r for r, _ in right} - {"given"}
                if left_rules & right_rules:
                    same_rule.add((pair, p))
                if any(x != y for x, y in product(left_rules, right_rules)):
                    different_rules.add((pair, p))
                sizes[min(len(x) + len(y) for (_, x), (_, y) in product(left, right))] += 1

        self.assertEqual(outcomes, {(False, False): 152, (True, False): 61, (True, True): 18})
        self.assertEqual(gaps, expected)
        self.assertEqual(sizes, {2: 10, 3: 8, 4: 8})
        self.assertEqual(same_rule, {(pair, TITLE) for pair in births})
        self.assertEqual(different_rules,
                         {(pair, EVENT) for pair in pairs(["431"], ["Leo28", "553", "Cyril12"])})
        lost = {(pair, p) for p, group in gaps.items() for pair in group}
        self.assertEqual(differences - lost,
                         {(pair, EVENT) for pair in pairs(["Cyril12"], ["Leo28", "553"])})
        self.assertEqual(lost - differences,
                         {(pair, EVENT) for pair in pairs(["431"], ["Leo28", "553"])})
        costs = {pair: sum(len(GRANTS[k]) for k in pair) for pair, _ in lost}
        self.assertEqual(min(costs.values()), 3)
        self.assertEqual({pair for pair, cost in costs.items() if cost == 3},
                         pairs(["John1526"], ["1439", "Augustine5"]))
        rows = []
        for n in (2, 1, 0):
            values = [counts[n, kept, denial] for kept in (True, False) for denial in (False, True)]
            rows.append(f"| {n} | " + " | ".join(map(str, values)) + " |")
        self.assertEqual(rows, ["| 2 | 123 | 24 | 0 | 0 |", "| 1 | 2 | 0 | 24 | 0 |",
                                "| 0 | 8 | 61 | 2 | 0 |"])
        self.assertEqual([line for line in self.paper.splitlines() if line.startswith("|")], [
            "| Direct sides | Kept + | Kept ! | Lost + | Lost ! |",
            "| ---: | ---: | ---: | ---: | ---: |", *rows])
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("| [When does agreement survive intersecting grants first?](common-ground.md) "
                      "| 18 of 231 pairs lose agreement on at least one sign. Four losses share "
                      "a final rule. | [Exhaustive check](../../tests/test_inquiry_common_ground.py) |", index)

    def test_minimal_supports(self):
        supports = theory.supports(LEAVES).requirements
        self.assertEqual(len(LEAVES), 46)
        self.assertEqual(len(supports), 65)
        self.assertEqual(supports.keys(), local(LEAVES).keys())
        for sign, family in supports.items():
            leaves = {s for _, s in routes(sign)}
            self.assertEqual(family, {s for s in leaves if not any(t < s for t in leaves)}, sign)
        denials = {p for p in supports if p.startswith("!")}
        self.assertEqual(len(denials), 30)
        for p in denials:
            self.assertEqual([len(s) for s in supports[p]], [1], p)
        self.assertEqual({p for p, family in supports.items() if len(family) > 1},
                         {FATHER, SON, BIRTH, TITLE, EVENT})

    def test_finite_reduction_to_recovery_in_article(self):
        section = self.paper.partition("## Why do all the denials survive?")[2].split("\n## ")[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        for theorem, terms in [
            ("least-implies-exact", ("Ω is finite", "unique minimal support", "least support",
                                     "every sufficient set")),
            ("exact-implies-least", ("starts with a minimal support", "intersection", "minimality")),
        ]:
            with self.subTest(theorem=theorem):
                link = f"[`EvidenceLattice.{theorem}`](../../agda/EvidenceLattice.agda"
                matches = [p.lower() for p in paragraphs if link in p]
                self.assertTrue(matches, link)
                for term in terms:
                    self.assertIn(term.lower(), matches[0])

    def test_single_withdrawals(self):
        @cache
        def consequences(grants):
            return frozenset(local(grants))

        def matches(mapping):
            shared, kept = set(), set()
            for a, b in combinations(mapping, 2):
                g, h = mapping[a], mapping[b]
                shared.update((a, b, p) for p in consequences(g) & consequences(h))
                kept.update((a, b, p) for p in consequences(g & h))
            return shared, kept

        def denials(rows):
            return {row for row in rows if row[2].startswith("!")}

        shared, kept = matches(GRANTS)
        baseline = denials(shared)
        self.assertEqual((len(shared), len(kept), len(baseline)), (244, 218, 85))
        self.assertEqual(denials(kept), baseline)
        supports = theory.supports(LEAVES).requirements
        erased = Counter()
        totals = Counter()
        for key, grants in GRANTS.items():
            for grant in grants:
                shared, kept = matches({**GRANTS, key: grants - {grant}})
                remaining = denials(shared)
                # Predict the affected pairs from the support, before comparing closures.
                predicted = {(a, b, p) for a, b, p in baseline
                             if key in (a, b) and frozenset({grant}) in supports[p]}
                self.assertEqual(remaining, baseline - predicted, (key, grant))
                self.assertEqual(denials(kept), remaining, (key, grant))
                erased.update(baseline - remaining)
                totals.update(trials=1, shared=len(shared), kept=len(kept), denials=len(remaining))
        self.assertEqual(totals, dict(trials=114, shared=27300, kept=24400, denials=9520))
        self.assertEqual(erased, {row: 2 for row in baseline})

    def test_augustine_and_florence(self):
        self.assertEqual(GRANTS["Augustine5"], {COUNT, JOINT})
        self.assertEqual(GRANTS["1439"], {COUNT, JOINT})
        for augustine, sole_answers in [(GRANTS["Augustine5"], ["opposed"] * 3),
                                        ({COUNT}, ["open", "opposed", "open"])]:
            florence = GRANTS["1439"]
            contexts = [local(g) for g in (augustine, florence, augustine & florence)]
            self.assertEqual([dialogue.status(c, TWO) for c in contexts], ["opposed"] * 3)
            self.assertEqual([dialogue.status(c, SOLE) for c in contexts], sole_answers)

    def test_which_denials_depend_on_the_count(self):
        florence = GRANTS["1439"]
        for augustine, expected in [
            (GRANTS["Augustine5"], {TWO, THREE, SOLE}),
            ({COUNT}, {TWO, THREE}),
            ({JOINT}, {SOLE}),
            (set(), set()),
        ]:
            individual = local(augustine)
            shared = individual.keys() & local(florence).keys()
            kept = local(augustine & florence)
            for signs in (shared, kept):
                self.assertEqual({p[1:] for p in signs if p.startswith("!")}, expected, augustine)
            for question in (TWO, THREE, SOLE):
                answer = "opposed" if question in expected else "open"
                self.assertEqual(dialogue.status(individual, question), answer)
                self.assertEqual(dialogue.status(kept, question), answer)

    def test_withdrawal_predictions_in_article_and_index(self):
        article = " ".join(self.paper.split())
        index = " ".join((RESEARCH / "README.md").read_text(encoding="utf-8").split())
        with self.subTest(document="article"):
            self.assertIn("VerdictMeet.shared-opposite", article)
            self.assertIn("withdraw the supporting grant from either witness", article)
        with self.subTest(document="index"):
            self.assertIn("(common-ground.md#why-do-all-the-denials-survive)", index)
            self.assertIn("the count alone excludes both two and three principles", index)

    def test_competing_counts(self):
        self.assertNotIn(TWO, LEAVES)
        self.assertIn("!" + THREE, local({COUNT}).keys() & local({TWO}).keys())
        self.assertNotIn("!" + THREE, local({COUNT} & {TWO}))
        moves = ["A + " + COUNT, "B + " + TWO]
        questions = [k + " ? " + THREE for k in ("A", "B", "C")]
        for size in range(3):
            for subset in combinations(moves, size):
                samples = dialogue.run(["use none", *subset, *questions], quiet=True).samples
                self.assertEqual([s[3] for s in samples[-3:]],
                                 ["opposed" if m in subset else "open" for m in moves] + ["open"])

    def test_withdrawal_explanation(self):
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        for name, document in [("article", self.paper), ("index", index)]:
            with self.subTest(name=name):
                prose = " ".join(document.split())
                self.assertIn("unique minimal support", prose)
                self.assertIn("before comparison", prose)
                self.assertIn("9,520 denial matches", prose)
                self.assertIn("neither order loses", prose)

    def test_minimum_and_count_only_control(self):
        self.assertEqual(GRANTS["John1526"], {FATHER})
        self.assertEqual(GRANTS["Augustine5"], {COUNT, JOINT})
        self.assertEqual(dialogue.close(["John1526"]).keys() & dialogue.close(["Augustine5"]).keys(),
                         {FATHER})
        self.assertFalse(local(GRANTS["John1526"] & GRANTS["Augustine5"]))
        self.assertEqual(dialogue.status(local([COUNT]), FATHER), "open")
        blocks = [s.split("\n```", 1)[0].splitlines() for s in self.paper.split("```text\n")[1:]]
        inputs = ["J + " + FATHER, "A + " + COUNT, "A + " + JOINT]
        questions = [k + " ? " + FATHER for k in ("J", "A", "C")]
        self.assertEqual(blocks, [["use none", *grants, *questions]
                                  for grants in (inputs, inputs[::2])])
        for size in range(4):
            for subset in combinations(inputs, size):
                samples = dialogue.run(["use none", *subset, *questions], quiet=True).samples
                self.assertEqual([s[3] for s in samples[-3:]],
                                 ["supported" if move in subset else "open" for move in inputs[::2]]
                                 + ["open"])

    def test_first_origins_can_mislead(self):
        left = dialogue.close(["Cyril12"])[EVENT]
        right = dialogue.close(["Leo28"])[EVENT]
        self.assertFalse(left.premises)
        self.assertEqual(right.origin.split()[0], "cross")
        shared = GRANTS["Cyril12"] & GRANTS["Leo28"]
        self.assertEqual(shared, {"crucified(word,human)"})
        self.assertEqual(local(shared)[EVENT].origin.split()[0], "cross")
        self.assertEqual(dialogue.status(local([]), EVENT), "open")

    def test_shared_proofs_for_selections(self):
        # Compute from proof leaves independently of the fixed-point basis.
        self.assertEqual((len(LEAVES), len(RULES)), (46, 61))
        supports = {}
        for sign in LEAVES | {r.conclusion for r in RULES.values()}:
            leaves = {s for _, s in routes(sign)}
            if leaves:
                supports[sign] = {s for s in leaves if not any(t < s for t in leaves)}
        self.assertEqual(len(supports), 65)
        self.assertEqual(Counter(map(len, supports.values())), {1: 60, 2: 3, 3: 2})
        self.assertEqual(supports, theory.supports(LEAVES).requirements)

        individual = {d: dialogue.close([d]) for d in DOCS}
        pairwise = {(a, b): local(GRANTS[a] & GRANTS[b]) for a, b in combinations(DOCS, 2)}
        counts = Counter()
        for sign, family in supports.items():
            suppliers = [d for d in DOCS if sign in individual[d]]
            self.assertTrue(suppliers, sign)
            edges = {pair for pair in combinations(suppliers, 2) if sign in pairwise[pair]}
            # Largest groups first, so every nonmaximal clique has a known superset.
            maximal = []
            for size in range(len(suppliers), 0, -1):
                for group in combinations(suppliers, size):
                    if not all(pair in edges for pair in combinations(group, 2)):
                        continue
                    if any(c.issuperset(group) for c in maximal):
                        continue
                    maximal.append(set(group))
                    shared = frozenset.intersection(*(GRANTS[d] for d in group))
                    self.assertIn(sign, local(shared), (sign, group))
                    self.assertTrue(any(s <= shared for s in family), (sign, group))
            counts[len(maximal)] += 1
            if sign in (TITLE, EVENT):
                self.assertEqual(len(maximal), 2 if sign == TITLE else 3)
        self.assertEqual(counts, {1: 60, 2: 4, 3: 1})

    def test_three_pooled_readers(self):
        c, g, l = (GRANTS[d] for d in ("431", "Gregory101", "Leo28"))
        cg, cl, gl = c | g, c | l, g | l
        for shared, origin, leaves in [
            (cg & cl, "passion", {"sameperson(child,word)", "suffered(child,human)"}),
            (cg & gl, "trial", {EVENT}),
            (cl & gl, "cross", {"crucified(word,human)"}),
        ]:
            known = local(shared)
            self.assertEqual(dialogue.status(known, EVENT), "supported")
            self.assertEqual(known[EVENT].origin.split()[0], origin)
            self.assertEqual({(step, s) for step, s in routes(EVENT) if s <= shared},
                             {("given" if origin == "trial" else origin, frozenset(leaves))})
        self.assertEqual(cg & cl & gl, {"!suffered(word,divine)"})
        self.assertEqual(dialogue.status(local(cg & cl & gl), EVENT), "open")
        # Withhold only Gregory's event attribution, keeping the denial.
        self.assertEqual(dialogue.status(local((cg & gl) - {EVENT}), EVENT), "open")
        # Give Leo a direct attribution as well as crucifixion.
        self.assertEqual(dialogue.status(local(cg & (cl | {EVENT}) & (gl | {EVENT})), EVENT),
                         "supported")

    def test_selection_argument_in_article_and_index(self):
        anchor = "when-do-pairwise-proofs-suffice"
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn(f"(common-ground.md#{anchor})", index)
        section = self.paper.partition("## When do pairwise proofs suffice?")[2]
        prose = " ".join(section.split())
        for term in ("minimal support", "maximal clique", "Gregory101", "Leo28",
                     "!suffered(word,divine)", "three is sharp"):
            self.assertIn(term, prose)
