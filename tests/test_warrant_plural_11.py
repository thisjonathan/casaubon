"""What survives when Julian stops granting the Babel story?"""
import unittest

from casaubon import plurals


class JulianTests(unittest.TestCase):
    def test_speech_concession(self):
        trial = getattr(plurals, "julian_supports", None)
        respond = getattr(plurals, "julian_responses", None)
        self.assertTrue(callable(trial), "julian_supports")
        self.assertTrue(callable(respond), "julian_responses")
        basis = trial()
        self.assertEqual(basis.vocabulary, set("LATCD"))
        for sign, routes in (("R", ["LA"]), ("C", ["LAT", "C"]),
                             ("D", ["LAT", "C", "D"])):
            self.assertEqual(basis.requirements[sign], set(map(frozenset, routes)))
        for sign in ("M", "!M"):
            self.assertNotIn(sign, basis.requirements)

        for inputs, surviving in (("AT", ""), ("ATD", "D"), ("ATC", "CD"),
                                  ("A", ""), ("T", ""), ("LAT", "RCD")):
            with self.subTest(permanent=inputs):
                permanent = frozenset(inputs)
                active = permanent | {"L"}
                closure = {q for q, routes in basis.requirements.items()
                           if any(route <= active for route in routes)}
                expected = {"A": "LAR", "T": "LT"}.get(inputs, "LATRCD")
                self.assertEqual(closure, set(expected))
                self.assertEqual(respond(permanent),
                                 (closure & set("RCDM"), set(surviving)))

        self.assertEqual(plurals.babel_supports().requirements["moral_gap"],
                         {frozenset({"hinders_building"})})
