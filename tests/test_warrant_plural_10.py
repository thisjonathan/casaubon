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

    def test_image_supports_and_withdrawals(self):
        from casaubon import plurals

        trial = getattr(plurals, "image_supports", None)
        self.assertTrue(callable(trial), "image_supports")
        basis = trial()
        self.assertEqual(basis.requirements["H"], {
            frozenset({"A", "a"}), frozenset({"E", "e"}), frozenset({"A", "E", "j"}),
        })
        self.assertNotIn("!H", basis.vocabulary)
        self.assertNotIn("!H", basis.requirements)

        reports = (set(), {"A"}, {"E"}, {"A", "E"})
        profiles = {}
        for policy, expected in (("", "0000"), ("a", "0101"), ("e", "0011"),
                                 ("ae", "0111"), ("j", "0001")):
            answers = []
            for report in reports:
                given = {"F", "S"} | set(policy) | report
                (positive, negative), = basis.report(given, ("H",))
                self.assertFalse(negative)
                answers.append("1" if frozenset() in positive else "0")
            profiles[policy] = "".join(answers)
            self.assertEqual(profiles[policy], expected, policy)

        # Without either singleton trial a sufficient condition can
        # look like a joint requirement.
        for index, policy in ((1, "a"), (2, "e")):
            reduced = {key: bits[:index] + bits[index + 1:]
                       for key, bits in profiles.items()}
            self.assertEqual(reduced[policy], reduced["j"])
            self.assertEqual(len(set(reduced.values())), 3)

    def test_self_address_requires_a_loop(self):
        from casaubon import plurals
        from casaubon.explore import Model, enumerate_homomorphisms

        scene = plurals.readings()["Against Julian I.32–33"]
        edges = scene.relations["addresses"]
        self.assertEqual(edges, {("Trinity", "Trinity")})
        source = Model(("Trinity",), {"addresses": edges})
        voices = ("F", "S", "P")
        cycle = {("F", "S"), ("S", "P"), ("P", "F")}
        outward = {(voice, "X") for voice in voices}
        for vertices, rows in ((voices, cycle), (voices + ("X",), outward)):
            for extra, expected in ((set(), ()), ({("F", "F")}, ({"Trinity": "F"},))):
                with self.subTest(rows=rows, extra=extra):
                    target = Model(vertices, {"addresses": rows | extra})
                    result = enumerate_homomorphisms(source, target, limit=len(vertices))
                    self.assertFalse(result.truncated)
                    self.assertEqual(result.steps, len(vertices))
                    self.assertEqual(result.maps, expected)
