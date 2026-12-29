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

    def test_reader_partition_or_obstruction(self):
        self.assertTrue(hasattr(reception, "reader_partition"))
        self.assertTrue(hasattr(reception, "AgreementObstruction"))
        starts = {"A": set(), "B": {HUMAN}, "C": {POWER}}
        empty, divine, iron = frozenset(), frozenset({DIVINE}), frozenset({IRON})

        def compare(offers):
            readers = {name: iter(start) for name, start in starts.items()}
            return reception.reader_partition(REFERENCE, readers, trial=True,
                                              admissible=map(iter, offers))

        # Absent entries are unavailable. OPEN is an observed answer.
        rows = {name: {} for name in starts}
        for name, start in starts.items():
            for offer in (empty, divine, iron):
                if not {HUMAN, DIVINE} <= start | offer:
                    rows[name][offer] = {
                        work: reception.read(work, bridges=start | offer, trial=True)[REFERENCE]
                        for work in WORKS
                    }
        self.assertNotIn(divine, rows["B"])
        self.assertEqual(rows["A"][divine]["op7"], "open")
        self.assertEqual(rows["C"][divine]["op7"], "supported")

        def differences(offers):
            return {(a, b): {(s, w) for s in offers if s in rows[a] and s in rows[b]
                             for w in WORKS if rows[a][s][w] != rows[b][s][w]}
                    for a, b in combinations(starts, 2)}

        offers = [empty, divine]
        self.assertEqual(differences(offers), {("A", "B"): set(), ("B", "C"): set(),
                                               ("A", "C"): {(divine, "op7")}})
        witness = compare(offers)
        self.assertIsInstance(witness, reception.AgreementObstruction)
        self.assertEqual(witness.readers, ("A", "B", "C"))
        self.assertEqual(witness.offer, divine)
        self.assertEqual(witness.works, {"op7"})

        offers.append(iron)
        blocks = compare(offers)
        self.assertEqual(blocks, {frozenset({"A", "B"}), frozenset({"C"})})
        observed = differences(offers)
        self.assertEqual(observed["B", "C"], {(iron, "op8")})
        for pair, changes in observed.items():
            self.assertEqual(any(set(pair) <= block for block in blocks), not changes)
        self.assertEqual(compare([]), {frozenset(starts)})
        with self.assertRaises(ValueError):
            compare([empty, {"unknown"}])

    def test_partition_under_offer_withdrawal(self):
        self.assertTrue(hasattr(reception, "withdrawal_failure"))
        self.assertTrue(hasattr(reception, "WithdrawalFailure"))
        starts = {"A": set(), "B": {HUMAN}, "C": {POWER}}
        empty, divine, iron = frozenset(), frozenset({DIVINE}), frozenset({IRON})
        broad = frozenset({BROAD})

        def check(baseline, optional):
            readers = {name: iter(start) for name, start in starts.items()}
            failure = reception.withdrawal_failure(
                REFERENCE, readers, baseline=map(iter, baseline),
                optional=map(iter, optional), trial=True)
            failures = {}
            for size in range(len(optional) + 1):
                for retained in combinations(optional, size):
                    family = frozenset(baseline + retained)
                    result = reception.reader_partition(REFERENCE, starts, trial=True,
                                                       admissible=family)
                    if isinstance(result, reception.AgreementObstruction):
                        failures[family] = result
            if failures:
                self.assertIsInstance(failure, reception.WithdrawalFailure)
                self.assertIn(failure.offers, failures)
                self.assertEqual(failure.obstruction, failures[failure.offers])
                self.assertEqual(len(failure.offers), min(map(len, failures)))
            else:
                self.assertIsNone(failure)
            return failure

        full = reception.reader_partition(REFERENCE, starts, trial=True,
                                          admissible=(empty, divine, iron))
        self.assertEqual(full, {frozenset({"A", "B"}), frozenset({"C"})})
        failure = check((empty,), (iron, divine))
        self.assertEqual(failure.offers, {empty, divine})
        self.assertEqual(failure.obstruction, reception.AgreementObstruction(
            ("A", "B", "C"), divine, frozenset({"op7"})))
        self.assertEqual(check((empty, divine), (iron, broad)), failure)
        self.assertIsNone(check((empty, iron), (divine, broad)))
        with self.assertRaises(ValueError):
            reception.withdrawal_failure(REFERENCE, starts, trial=True,
                                         baseline=(empty, divine), optional=[{"unknown"}])

    def test_minimum_withdrawal(self):
        self.assertTrue(hasattr(reception, "minimum_withdrawal"))
        self.assertTrue(hasattr(reception, "MinimumWithdrawal"))
        starts = {"A": set(), "B": {HUMAN}, "C": {POWER}}
        empty, divine = frozenset(), frozenset({DIVINE})
        iron, broad = frozenset({IRON}), frozenset({BROAD})
        combined = iron | broad
        optional = (divine, iron, broad, combined)

        def minimum(fixed, extras):
            return reception.minimum_withdrawal(
                REFERENCE, {name: iter(s) for name, s in starts.items()}, trial=True,
                baseline=map(iter, fixed), optional=map(iter, extras))

        failures = {}
        for size in range(len(optional) + 1):
            for retained in combinations(optional, size):
                result = reception.reader_partition(
                    REFERENCE, starts, trial=True, admissible=(empty, *retained))
                if isinstance(result, reception.AgreementObstruction):
                    failures[frozenset(optional).difference(retained)] = result
        self.assertEqual(set(failures), {frozenset({iron, combined}),
                                        frozenset({iron, combined, broad})})
        best = minimum((empty,), optional)
        self.assertIsInstance(best, reception.MinimumWithdrawal)
        self.assertEqual(best.removed, {iron, combined})
        self.assertEqual(len(best.removed), min(map(len, failures)))
        self.assertEqual(best.obstruction, failures[best.removed])
        self.assertEqual(best.obstruction, reception.AgreementObstruction(
            ("A", "B", "C"), divine, frozenset({"op7"})))
        self.assertEqual(minimum((empty,), optional + (iron, empty)), best)
        self.assertEqual(minimum((empty, divine), (broad,)).removed, set())
        self.assertIsNone(minimum((empty, combined), optional))
        small = reception.withdrawal_failure(
            REFERENCE, starts, trial=True, baseline=(empty,), optional=optional)
        self.assertEqual(small.offers, {empty, divine})
        with self.assertRaises(ValueError):
            minimum((empty, divine), ({"unknown"},))

    def test_distinction_after_losing_one_work(self):
        self.assertTrue(hasattr(reception, "distinguishing_bridges"))
        distinguish = reception.distinguishing_bridges
        self.assertIn("min_works", signature(distinguish).parameters)
        args = (REFERENCE, {POWER}, ())
        iron, divine = frozenset({IRON}), frozenset({DIVINE})
        pair = iron | divine
        self.assertEqual(distinguish(*args, trial=True), {iron, divine})
        self.assertEqual(distinguish(*args, trial=True, min_works=2), {pair})
        self.assertEqual(distinguish(*args, trial=True, min_works=3), set())
        self.assertEqual(distinguish(*args, trial=True, min_works=10**30), set())
        # BOTH versus OPEN changes two signs in each of just two works.
        conflict = pair | {BROAD, POWER}
        self.assertEqual(distinguish(REFERENCE, conflict, (), trial=True, min_works=2),
                         {frozenset()})
        self.assertEqual(distinguish(REFERENCE, conflict, (), trial=True, min_works=3), set())
        for invalid in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                distinguish(*args, trial=True, min_works=invalid)

        trial = reception.COOPERATION_TRIAL
        cooperation = frozenset({"union-conveys-command-power"})
        other = iron | cooperation
        self.assertEqual(distinguish(*args, trial=trial, min_works=2), {pair, other})

        def witnesses(offer):
            return {work for work in WORKS
                    if reception.read(work, bridges=offer | {POWER}, trial=trial)[REFERENCE]
                    != reception.read(work, bridges=offer, trial=trial)[REFERENCE]}

        for solution in (pair, other):
            self.assertEqual(witnesses(solution), {"op7", "op8"})
            self.assertEqual(witnesses(solution | {POWER}), set())
        # Two routes in 7 still leave no witness if 7 is lost.
        both_routes = divine | cooperation
        self.assertEqual(witnesses(both_routes), {"op7"})
        for family in ([iron, divine, both_routes], [pair | {POWER}, other | {POWER}],
                       [pair | {BROAD}, other | {POWER}], [pair, other, pair | other]):
            surviving = [s for s in family
                         if all(witnesses(s) - {lost} for lost in WORKS)]
            expected = {s for s in surviving if not any(t < s for t in surviving)}
            self.assertEqual(distinguish(*args, trial=trial, min_works=2,
                                         admissible=map(iter, family)), expected, family)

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
