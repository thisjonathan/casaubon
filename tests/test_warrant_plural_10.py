"""Whose image would an invitation or a contribution license?"""
import unittest


class ImageWitnessTests(unittest.TestCase):
    def trial(self, addresses, helps):
        from casaubon import plurals

        self.assertTrue(hasattr(plurals, "image_witnesses"))
        return plurals.image_witnesses(addresses, helps, occasion="formation", product="Adam")

    def test_single_group_profiles(self):
        x = ("X", "formation", "Adam")
        trials = [self.trial(a, h) for a, h in
                  ((set(), set()), ({x}, set()), (set(), {x}), ({x}, {x}))]
        for policy, profile in (("no_bridge", "0000"), ("address", "0101"),
                                ("help", "0011"), ("either", "0111"), ("both", "0001")):
            with self.subTest(policy=policy):
                self.assertEqual([getattr(t, policy) for t in trials],
                                 [{"X"} if bit == "1" else set() for bit in profile])

    def test_split_witnesses(self):
        x = ("X", "formation", "Adam")
        y = ("Y", "formation", "Adam")
        for extra in (set(), {("X", "formation", "Eve")}, {("X", "later", "Adam")}):
            with self.subTest(extra=extra):
                split = self.trial({x}, {y} | extra)
                self.assertEqual(split.address, {"X"})
                self.assertEqual(split.help, {"Y"})
                self.assertEqual(split.either, {"X", "Y"})
                self.assertEqual(split.both, set())
                self.assertEqual(self.trial({y} | extra, {x}).both, set())
                self.assertEqual(self.trial({x} | extra, {y} | extra).both, set())

        self.assertEqual(self.trial({x}, {x, y}).both, {"X"})
        self.assertEqual(self.trial({x, y}, {x, y}).both, {"X", "Y"})
