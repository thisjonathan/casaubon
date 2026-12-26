"""Compare the published message minima with complete pooled verdict rows."""

from itertools import combinations
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import status
from casaubon.registry import ROOT
from casaubon.standpoints import Reader, grounds


C, I = "born(child,mary,human)", "sameperson(child,word)"
D, W = "god(word)", "born(word,mary,human)"
T = "theotokos(mary)"
N = "!" + T


def rows(states, closures):
    return {a: tuple(status(closures[a | b], T) for b in states) for a in states}


class WeakeningTests(unittest.TestCase):
    def test_direct_birth_survives_a_veto_from_either_voice(self):
        self.assertEqual(grounds({C, I, D, W}, RULES, T), {
            Reader({C, I, D}, {"birth", "title"}),
            Reader({W, D}, {"title"}),
        })
        shorter = Reader({C, I}, RULES)
        fuller = Reader({C, I, W}, RULES)
        self.assertEqual(shorter.closure(), fuller.closure())
        for before, expected in ((shorter, "open"), (fuller, "supported")):
            partner = Reader({D}, RULES)
            grants = before.grants | partner.grants
            self.assertEqual(status(Reader(grants, RULES).closure(), T), "supported")
            self.assertEqual(status(before.common(partner).closure(), T), "open")
            for speaker in (0, 1):
                pair = [before, partner]
                old = pair[speaker]
                pair[speaker] = Reader(old.grants, old.accepts - {"birth"})
                a, b = pair
                pooled = Reader(a.grants | b.grants, a.accepts & b.accepts).closure()
                self.assertEqual(status(pooled, T), expected)
                self.assertEqual(status(pooled, W), expected)
                permissive = Reader(grants, a.accepts | b.accepts)
                self.assertEqual(status(permissive.closure(), T), "supported")

    def test_document_mappings_and_an_extra_direct_grant(self):
        cyril = set(DOCS["431"].claims)
        declaration = set(DOCS["1994"].claims)
        self.assertTrue({C, I, D} <= cyril)
        self.assertFalse({W, T} & cyril)
        self.assertTrue({W, T} <= declaration)
        self.assertEqual(Reader(cyril, RULES).closure(), Reader(cyril | {W}, RULES).closure())
        for grants, expected in (
            (cyril, ("supported", "open", "open")),
            (cyril | {W}, ("supported", "supported", "open")),
            (declaration, ("supported", "supported", "supported")),
        ):
            contexts = [Reader(grants, RULES.keys() - veto).closure()
                        for veto in (set(), {"birth"}, {"title"})]
            self.assertEqual(tuple(status(ctx, T) for ctx in contexts), expected)
            if C in grants:
                for ctx in contexts:
                    self.assertEqual(status(ctx, "originates(mary,divine)"), "opposed")

    def test_messages_before_and_after_withdrawal(self):
        table = [
            "| Inputs | Rule withheld | Changed pairs | Later alone | Both stages |",
            "| --- | --- | ---: | ---: | ---: |",
        ]
        for keys, factor in (("CIDW", 1), ("CIDWN", 2)):
            vocabulary = (C, I, D, W, N)[:len(keys)]
            states = [frozenset(s) for k in range(len(vocabulary) + 1)
                      for s in combinations(vocabulary, k)]
            original = rows(states, {s: Reader(s, RULES).closure() for s in states})
            self.assertEqual(len(set(original.values())), 8 * factor)
            reports = {}
            for rule, remaining, joint, changes in (
                ("birth", 4, 10, 27), ("title", 1, 8, 171)
            ):
                weak = {s: Reader(s, RULES.keys() - {rule}).closure() for s in states}
                later = rows(states, weak)
                reports[rule] = {a: (original[a], later[a]) for a in states}
                alone = len(set(later.values()))
                both = len(set(reports[rule].values()))
                changed = sum(x != y for a in states for x, y in zip(original[a], later[a]))
                self.assertEqual((alone, both, changed),
                                 (remaining * factor, joint * factor, changes * factor ** 2))
                table.append(f"| {keys} | `{rule}` | {changed} | {alone} | {both} |")
                for a, b in combinations(states, 2):
                    if original[a] == original[b]:
                        self.assertEqual(later[a] != later[b],
                                         rule == "birth" and (W in a) != (W in b))

                # A maximal failure is unsafe if one more grant keeps its old row.
                for sign in (T, N):
                    failures = [a for a in states if sign not in weak[a]]
                    maximal = [a for a in failures if not any(a < b for b in failures)]
                    unsafe = {a for a in maximal if any(
                        original[a] == original[a | {g}] for g in set(vocabulary) - a)}
                    expected = {frozenset(vocabulary) - {W}} if (
                        rule == "birth" and sign == T) else set()
                    self.assertEqual(unsafe, expected)

            # Equal costs for asking about C and allowing a birth veto hide different pairs.
            child = {a: (original[a], C in a) for a in states}
            veto = reports["birth"]
            self.assertEqual(len(set(child.values())), 10 * factor)
            for x, y, same_child in (({W}, {C, W}, False), ({C, I}, {C, I, W}, True)):
                a, b = frozenset(x), frozenset(y)
                self.assertEqual(child[a] == child[b], same_child)
                self.assertEqual(veto[a] == veto[b], not same_child)

        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        self.assertIn("\n".join(table), paper.read_text(encoding="utf-8"))
