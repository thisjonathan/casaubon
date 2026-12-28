"""Can the same further permission distinguish two readings of Cyril?"""
from inspect import signature
from itertools import combinations
import unittest

from casaubon import reception


DIVINE = "essential-is-divine"
HUMAN = "essential-is-human"
POWER = "power-as-referent"
IRON = "iron-identifies-power"
BROAD = "broad-exclusion"
REFERENCE = "divine-referent"
WORKS = ("op8", "op7", "pyrrhus", "op9")


class ReceiverTests(unittest.TestCase):
    def test_reference_without_agreement_everywhere(self):
        self.assertTrue(hasattr(reception, "distinguishing_bridges"))
        distinguish = reception.distinguishing_bridges
        self.assertEqual(tuple(reception.acts()), WORKS)
        self.assertEqual(reception.read("op8")["divine-both"], "supported")
        self.assertEqual(distinguish(REFERENCE, {DIVINE}, ()), {frozenset({POWER})})
        for bearer in (DIVINE, HUMAN):
            before = [reception.read(a, trial=True, bridges={bearer}) for a in WORKS]
            for q in ("human-activity", "life-by-touch"):
                self.assertEqual([r[q] for r in before], ["supported"] * 4)
            self.assertEqual(before[1]["flesh-essential"],
                             "supported" if bearer == HUMAN else "open")
            self.assertEqual([r[REFERENCE] for r in before],
                             ["open", "open", "supported", "supported"])
            self.assertEqual([r["divine-both"] for r in before],
                             ["open", "supported" if bearer == DIVINE else "open",
                              "supported", "supported"])
            after = [reception.read(a, trial=True, bridges={bearer, POWER}) for a in WORKS]
            self.assertEqual([r[REFERENCE] for r in after],
                             ["open", "supported" if bearer == DIVINE else "open",
                              "supported", "supported"])
            for act, old, new in zip(WORKS, before, after):
                self.assertEqual({q for q in old if old[q] != new[q]},
                                 {REFERENCE} if act == "op7" and bearer == DIVINE else set())
        self.assertEqual(distinguish(REFERENCE, {DIVINE}, {HUMAN}, trial=True),
                         {frozenset({POWER})})
        self.assertEqual(distinguish("union-referent", {DIVINE}, {HUMAN}, trial=True), set())
        self.assertEqual(distinguish(REFERENCE, set(), {HUMAN}, trial=True), set())
        self.assertEqual(distinguish("flesh-essential", set(), {HUMAN}, trial=True),
                         {frozenset()})

    def test_admissible_common_additions(self):
        self.assertTrue(hasattr(reception, "distinguishing_bridges"))
        distinguish = reception.distinguishing_bridges
        self.assertIn("admissible", signature(distinguish).parameters)
        divine, suspended = {DIVINE}, set()
        agree = frozenset({POWER, DIVINE})
        clash = frozenset({POWER, BROAD})
        self.assertEqual(distinguish(REFERENCE, divine, suspended, trial=True),
                         {frozenset({POWER})})

        def compare(left, right, family):
            return distinguish(REFERENCE, left, right, trial=True, admissible=map(iter, family))

        self.assertEqual(compare(divine, suspended, [agree]), set())
        self.assertEqual(compare(divine, suspended, [clash]), {clash})
        self.assertEqual([reception.read("op7", trial=True, bridges=start | clash)[REFERENCE]
                          for start in (divine, suspended)], ["both", "opposed"])
        self.assertEqual(compare({BROAD}, suspended, []), set())
        self.assertEqual(compare({BROAD}, suspended, [set()]), {frozenset()})
        with self.assertRaises(ValueError):
            compare({BROAD}, suspended, [set(), {"unknown"}])

        # Each verdict records both signs. Compare the four local closures
        # before minimizing, even when some additions agree on every sign.
        def observe(choices):
            return tuple(reception.read(work, trial=True, bridges=choices)[REFERENCE]
                         for work in WORKS)

        families = ([agree], [clash], [{POWER, HUMAN}], [set(), clash],
                    [agree, clash, {POWER, IRON}, clash | {IRON}],
                    [clash, {POWER}], [set(), {IRON}])
        for family in families:
            for left, right in ((divine, suspended), (suspended, divine),
                                ({BROAD}, suspended), ({IRON}, divine)):
                differences = [s for s in family
                               if all(not {DIVINE, HUMAN} <= start | s for start in (left, right))
                               and observe(left | s) != observe(right | s)]
                expected = {frozenset(s) for s in differences if not any(t < s for t in differences)}
                self.assertEqual(compare(left, right, family), expected, (left, right, family))

    def test_against_direct_conditions(self):
        self.assertTrue(hasattr(reception, "distinguishing_bridges"))
        # Independent of closure and support calculation. Observe both signs
        # in each work separately, even when both readings face an objection.
        def signs(s):
            return ((IRON in s and POWER in s, BROAD in s),
                    (DIVINE in s and POWER in s, BROAD in s),
                    (True, False), (True, False))

        keys = (DIVINE, HUMAN, POWER, IRON, BROAD, "lesson-as-referent")
        additions = [set(xs) for n in range(len(keys) + 1) for xs in combinations(keys, n)]
        for left, right in (({DIVINE}, {HUMAN}), (set(), {HUMAN}), ({IRON}, {DIVINE}),
                            ({BROAD}, set()), ({DIVINE, BROAD}, {HUMAN, BROAD}),
                            ({POWER}, set()), ({IRON}, {IRON})):
            valid = [s for s in additions if all(not {DIVINE, HUMAN} <= start | s
                                                 for start in (left, right))]
            different = [s for s in valid if signs(left | s) != signs(right | s)]
            expected = {frozenset(s) for s in different if not any(t < s for t in different)}
            for a, b in ((left, right), (right, left)):
                self.assertEqual(reception.distinguishing_bridges(REFERENCE, a, b, trial=True),
                                 expected, (a, b))
        with self.assertRaises(ValueError):
            reception.distinguishing_bridges(REFERENCE, {DIVINE, HUMAN}, (), trial=True)
        with self.assertRaises(ValueError):
            reception.distinguishing_bridges(REFERENCE, (), {IRON})
