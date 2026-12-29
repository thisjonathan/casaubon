"""Can one reading meet the same demands under either early chronology?"""
from itertools import product
import unittest

from casaubon import reception as r


ORDERS = (("op8", "op7", "pyrrhus", "op9"), ("op7", "op8", "pyrrhus", "op9"))
IRON = "iron-identifies-power"
COOPERATION = "union-conveys-command-power"
POWER = "power-as-referent"
BODILY = {"essential-is-human"}


class OrderedProfileTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(r, "ordered_profile_bridges", None)))

    def compare(self, orders, required, **options):
        return r.ordered_profile_bridges(orders, required, trial=r.COOPERATION_TRIAL,
                                         given=BODILY, **options)

    def test_first_efficacy_needs_both_separate_minima(self):
        first = [(0, "divine-both")]
        separate = [self.compare([order], first) for order in ORDERS]
        self.assertEqual(separate, [{frozenset({IRON})}, {frozenset({COOPERATION})}])
        self.assertTrue(separate[0].isdisjoint(separate[1]))
        both = frozenset({IRON, COOPERATION})
        self.assertEqual(self.compare(map(iter, ORDERS), iter(first)), {both})

        larger = both | {"lesson-as-referent"}
        rows = [both, BODILY | {IRON}, BODILY | larger]
        self.assertEqual(self.compare(ORDERS, first, admissible=iter(rows)), {larger})
        self.assertEqual(self.compare(ORDERS, first, admissible=[]), set())
        self.assertEqual(r.ordered_profile_bridges(ORDERS, first, trial=r.COOPERATION_TRIAL,
                                                   given=BODILY | both), {frozenset()})

    def test_divine_reference_first_supported_at_second_position(self):
        required = [(1, "divine-referent")]
        forbidden = [(0, "divine-referent"), (0, "!divine-referent"), (1, "!divine-referent")]
        for order, warrant in zip(ORDERS, (COOPERATION, IRON)):
            self.assertEqual(self.compare([order], required, forbidden=forbidden),
                             {frozenset({warrant, "power-as-referent"})})
        self.assertEqual(self.compare(ORDERS, required, forbidden=iter(forbidden)), set())

    def test_change_of_gloss_survives_the_swap(self):
        required, forbidden = [], []
        for position in range(4):
            gloss, rival = "union-referent", "divine-referent"
            if position >= 2:
                gloss, rival = rival, gloss
            required.extend((position, sign) for sign in ("divine-both", "human-activity", gloss))
            forbidden.append((position, rival))
        minimum = frozenset({IRON, COOPERATION, "lesson-as-referent"})
        self.assertEqual(self.compare(ORDERS, required, forbidden=forbidden), {minimum})
        overlap = BODILY | minimum | {"power-as-referent"}
        self.assertEqual(self.compare(ORDERS, required, forbidden=forbidden,
                                      admissible=[overlap]), set())

    def test_both_early_reference_questions_are_needed(self):
        joint, divine = "union-referent", "divine-referent"
        early, late = ORDERS[0][:2], ORDERS[0][2:]
        common = {(w, q) for w in ORDERS[0] for q in ("divine-both", "human-activity")}
        options = dict(trial=r.COOPERATION_TRIAL, given=BODILY)
        self.assertEqual(r.profile_bridges(common, **options), {frozenset({IRON, COOPERATION})})

        # Minimizing continuity first would discard the reader who grants both glosses.
        optional = ("lesson-as-referent", POWER, "broad-exclusion")
        rows = [BODILY | {IRON, COOPERATION} | {p for p, use in zip(optional, bits) if use}
                for bits in product((False, True), repeat=len(optional))]

        def observations(first, required, forbidden):
            pairs = set()
            for row in rows:
                if r.profile_bridges(common | required, forbidden=forbidden,
                                     admissible=[row], **options):
                    answers = r.read(first, trial=r.COOPERATION_TRIAL, bridges=row)
                    pairs.add((answers[joint], answers[divine]))
            return pairs

        early_joint = {(w, joint) for w in early}
        early_divine = {(w, divine) for w in early}
        later_divine = {(w, divine) for w in late}
        for first in early:
            with self.subTest(first=first):
                change = observations(first, early_joint | later_divine,
                                      early_divine | {(w, joint) for w in late})
                continuity = observations(first, early_divine | later_divine,
                                          {(w, "!" + divine) for w in ORDERS[0]})
                suspension = observations(first, later_divine, early_joint | early_divine)
                self.assertEqual(change, {("supported", "open"), ("supported", "opposed")})
                self.assertEqual(continuity, {("open", "supported"), ("supported", "supported")})
                self.assertEqual(suspension, {("open", "open"), ("open", "opposed")})
                self.assertTrue(change.isdisjoint(continuity | suspension))

    def test_complete_orders_and_zero_based_positions(self):
        order = ORDERS[0]
        for orders in ([], [order, order[:-1]], [order + ("op8",)],
                       [order[:-1] + ("op7",)], [order[:-1] + ("unknown",)]):
            with self.subTest(orders=orders), self.assertRaises(ValueError):
                self.compare(orders, [])
        for position in (-1, 4, True, 1.0, "0"):
            bad = [(position, "divine-both")]
            with self.subTest(position=position):
                with self.assertRaises(ValueError):
                    self.compare(ORDERS, bad)
                with self.assertRaises(ValueError):
                    self.compare(ORDERS, [], forbidden=bad)
        self.assertEqual(r.ordered_profile_bridges([order[::-1]], [(0, "divine-referent")]),
                         {frozenset()})
