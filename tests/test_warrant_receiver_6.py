"""Can one reading meet the same demands under either early chronology?"""
import unittest

from casaubon import reception as r


ORDERS = (("op8", "op7", "pyrrhus", "op9"), ("op7", "op8", "pyrrhus", "op9"))
IRON = "iron-identifies-power"
COOPERATION = "union-conveys-command-power"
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
