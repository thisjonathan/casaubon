"""What does the manifestation clause in Opusculum 8 warrant?"""
import unittest

from casaubon import reception as r


class Op8ReferenceTests(unittest.TestCase):
    def test_manifestation_and_independent_reference(self):
        self.assertTrue(hasattr(r, "op8_reference"))
        for scope, divine in ((set(), "open"), ({"broad-exclusion"}, "opposed")):
            for omitted, lesson, grant, shows, joint in (
                (set(), False, False, "supported", "open"),
                (set(), True, False, "supported", "supported"),
                ({"union"}, True, False, "open", "open"),
                ({"union"}, False, True, "open", "supported"),
            ):
                bridges = scope | ({"lesson-as-referent"} if lesson else set())
                with self.subTest(bridges=bridges, omit=omitted, grant=grant):
                    result = r.op8_reference(bridges=bridges, omit=omitted, grant_joint=grant)
                    self.assertEqual(result, {
                        "shows-union": shows, "union-referent": joint,
                        "union-itself": "open", "divine-referent": divine,
                    })
        missing = r.op8_reference(bridges={"broad-exclusion"}, omit={"restriction"})
        self.assertEqual(missing["divine-referent"], "open")

    def test_private_inputs_do_not_extend_the_existing_readings(self):
        for trial in (False, True, r.COOPERATION_TRIAL):
            self.assertNotIn("union-itself", r.read("op8", trial=trial))
            self.assertEqual(r.grounds("op8", "union-referent", trial=trial), {
                r.Grounds(frozenset({"union"}), frozenset({"lesson-as-referent"})),
            })
            with self.assertRaises(ValueError):
                r.read("op8", bridges={"union-referent"}, trial=trial)
            with self.assertRaises(ValueError):
                r.grounds("op8", "union-itself", trial=trial)
