"""Compare pooled blocks with forward intersections on the original names."""
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import agreement, dialogue, theory
from casaubon.corpus import DOCS, RULES


GRANTS = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
STOCK = frozenset.union(*GRANTS.values())
SUPPORTS = theory.supports(STOCK).requirements
FATHER = "proceeds(spirit,father)"
JOINT = "jointorigin(spirit,father,word)"
TITLE = "theotokos(mary)"
IDENTITY = "sameperson(child,word)"
CHILD = "born(child,mary,human)"
GOD = "god(word)"


def subsets(names):
    for size in range(1, len(names) + 1):
        yield from map(frozenset, combinations(names, size))


def proves(grants, sign):
    return sign in dialogue.close([], dict.fromkeys(grants, "trial"))


def successes(records, sign):
    # Any member that fails alone also prevents a common proof.
    names = [d for d, grants in records.items() if proves(grants, sign)]
    return {group for group in subsets(names)
            if proves(frozenset.intersection(*(records[d] for d in group)), sign)}


def suppliers(records, support):
    return frozenset(d for d, grants in records.items() if support <= grants)


class DocumentPartitionTests(unittest.TestCase):
    def test_premise_condition(self):
        self.assertEqual((len(GRANTS), len(STOCK), len(RULES)), (22, 46, 61))
        self.assertEqual((len(SUPPORTS), sum(map(len, SUPPORTS.values()))), (65, 72))
        for sign, family in SUPPORTS.items():
            for support in family:
                with self.subTest(sign=sign, support=support):
                    self.assertTrue(proves(support, sign))
                    for p in support:
                        self.assertFalse(proves(support - {p}, sign))
                    self.assertIn(suppliers(GRANTS, support),
                                  {suppliers(GRANTS, {p}) for p in support})

    def compare(self, records, sign, pair, *, quotient_count, unrepresented=frozenset()):
        block = frozenset(pair)
        blocks = [block] + [frozenset([d]) for d in records if d not in block]
        pooled = {b: frozenset.union(*(records[d] for d in b)) for b in blocks}
        expanded = {d: grants for b, grants in pooled.items() for d in b}
        self.assertEqual(frozenset.union(*records.values()), frozenset.union(*pooled.values()))
        before = successes(records, sign)
        after = successes(expanded, sign)
        quotient = successes(pooled, sign)
        block_of = {d: b for b in blocks for d in b}

        def project(group):
            return frozenset(block_of[d] for d in group)

        represented = {project(g) for g in before}
        self.assertEqual(len(quotient), quotient_count)
        self.assertLessEqual(represented, quotient)
        self.assertEqual(quotient - represented, unrepresented)
        self.assertEqual(after, {g for blocks_used in quotient
                                 for g in subsets(frozenset.union(*blocks_used))
                                 if project(g) == blocks_used})
        old = agreement.maximal(suppliers(records, s) for s in SUPPORTS[sign])
        new = agreement.maximal(suppliers(pooled, s) for s in SUPPORTS[sign])
        lifted = [frozenset.union(*group) for group in new]
        self.assertEqual(before, {g for f in old for g in subsets(f)})
        self.assertEqual(after, {g for f in lifted for g in subsets(f)})
        self.assertLessEqual(before, after)
        self.assertEqual(before == after, all(any(f.issubset(o) for o in old) for f in lifted))
        same_memberships = all(block.isdisjoint(f) or block.issubset(f) for f in old)
        self.assertEqual(before == after, same_memberships and quotient == represented)
        if records is GRANTS:
            self.assertEqual(before == after, same_memberships)
        return before, after

    def test_procession(self):
        john, augustine, creed = "John1526", "Augustine5", "Quicumque"
        self.assertEqual(GRANTS[creed], {FATHER, "proceeds(spirit,word)", "!created(spirit)"})
        collective = {**GRANTS, creed: frozenset({JOINT, "!created(spirit)"})}
        for records, gains, retains in [(GRANTS, augustine, john), (collective, john, augustine)]:
            with self.subTest(gains=gains):
                before, after = self.compare(records, FATHER, (john, augustine), quotient_count=9)
                self.assertEqual((len(before), len(after)), (10, 19))
                self.assertIn(frozenset([gains, creed]), after - before)
                self.assertIn(frozenset([retains, creed]), before)
                self.assertIn(frozenset([retains, creed]), after)
                self.assertEqual({g for g in after - before if len(g) == 2}, {
                    frozenset(pair) for pair in [(gains, creed), (john, augustine),
                                                 (john, "1439"), (augustine, "381")]})

    def test_title(self):
        route = {"born(word,mary,human)", GOD}
        self.assertTrue(route <= GRANTS["1994"])
        self.assertFalse(route <= GRANTS["681"])
        before, after = self.compare(GRANTS, TITLE, ("1994", "681"), quotient_count=10)
        self.assertEqual(len(before), 18)
        self.assertEqual(before, after)

    def test_distributed_title(self):
        records = {"a": frozenset({TITLE, IDENTITY}),
                   "b": frozenset({TITLE, CHILD, GOD}),
                   "c": frozenset({IDENTITY, CHILD, GOD})}
        route = frozenset({IDENTITY, CHILD, GOD})
        self.assertIn(route, SUPPORTS[TITLE])
        self.assertNotIn(suppliers(records, route), {suppliers(records, {p}) for p in route})
        both = frozenset({frozenset({"a", "b"}), frozenset({"c"})})
        before, after = self.compare(records, TITLE, ("a", "b"), quotient_count=3,
                                     unrepresented={both})
        self.assertEqual((len(before), len(after)), (4, 7))
        self.assertEqual(set(agreement.maximal(before)), {("a", "b"), ("c",)})
        self.assertEqual(after - before, {frozenset(g) for g in ("ac", "bc", "abc")})

    def test_cyril_letter_and_anathema(self):
        for sign, counts, quotient_count in [("suffered(word,human)", (10, 19), 9),
                                             (TITLE, (18, 22), 18), ("mind(word)", (31, 31), 31)]:
            before, after = self.compare(GRANTS, sign, ("431", "Cyril12"),
                                         quotient_count=quotient_count)
            self.assertEqual((len(before), len(after)), counts)
            if sign == "suffered(word,human)":
                self.assertIn(frozenset({"431", "Gregory101"}), after - before)
            elif sign == TITLE:
                self.assertIn(frozenset({"Cyril12", "451"}), after - before)

    def test_partition_argument_in_paper(self):
        paper = Path(__file__).resolve().parents[1] / "docs/research/common-ground.md"
        self.assertTrue(paper.is_file())
        section = paper.read_text(encoding="utf-8").partition(
            "## Which comparisons survive a change of witness?")[2].split("**Reproduction.**")[0]
        prose = " ".join(section.split())
        for phrase in ("original names", "expanded maximal group", "coarsest partition",
                       "contained in an old maximal group", "same suppliers as the entire support",
                       "10 to 19", "Augustine5", "John1526", "Quicumque",
                       "nine successful groups", "one representative from each block",
                       "no choice of representatives",
                       "agreement-topology.md#what-counts-as-one-witness"):
            self.assertIn(phrase, prose)
