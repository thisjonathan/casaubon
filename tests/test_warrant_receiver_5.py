"""What does the reply endorse at PG 91, 344A–D?"""
from itertools import product
import unittest

from casaubon import reception as r


class PyrrhusTests(unittest.TestCase):
    efficacy = "endorse-efficacy"
    gloss = "endorse-pyrrhus-gloss"
    power = "power-as-referent"

    def setUp(self):
        self.assertTrue(hasattr(r, "PYRRHUS_TRIAL"))
        self.trial = r.PYRRHUS_TRIAL

    def test_reply_and_quotation(self):
        for choices, efficacy, reference in (
            (set(), "open", "open"),
            ({self.power}, "open", "open"),
            ({self.efficacy}, "supported", "open"),
            ({self.efficacy, self.power}, "supported", "supported"),
            ({self.gloss}, "supported", "supported"),
        ):
            with self.subTest(choices=choices):
                observed = r.read("pyrrhus", trial=self.trial, bridges=choices)
                expected = {**r.read("pyrrhus"), "divine-both": efficacy,
                            "divine-referent": reference}
                self.assertEqual(observed, expected)
        self.assertEqual(r.read("pyrrhus", trial=self.trial, bridges={self.gloss}),
                         r.read("pyrrhus"))
        quotation = r.read("pyrrhus", trial=self.trial, omit={"human", "flesh"})
        self.assertEqual(quotation, dict.fromkeys(r.QUESTIONS, "open"))

    def test_clause_and_permissions_are_local(self):
        for old in (False, True, r.COOPERATION_TRIAL, r.MEDIUM_TRIAL):
            for permission in (self.efficacy, self.gloss):
                with self.assertRaises(ValueError):
                    r.read("pyrrhus", trial=old, bridges={permission})
        all_routes = {self.efficacy, self.gloss, self.power}
        omitted = r.read("pyrrhus", trial=self.trial, bridges=all_routes, omit={"divine"})
        self.assertEqual(omitted["life-by-touch"], "supported")
        self.assertEqual(omitted["divine-both"], "open")
        self.assertEqual(omitted["divine-referent"], "open")
        for claim, routes in (
            ("divine-both", [(self.efficacy,), (self.gloss,)]),
            ("divine-referent", [(self.efficacy, self.power), (self.gloss,)]),
        ):
            self.assertEqual(r.grounds("pyrrhus", claim, trial=self.trial), {
                r.Grounds(frozenset({"divine"}), frozenset(route)) for route in routes})
            self.assertEqual(r.grounds("op9", claim, trial=self.trial),
                             {r.Grounds(frozenset({"divine"}), frozenset())})
        for work in ("op7", "op8", "op9"):
            for choices in (set(), {self.efficacy}, {self.gloss}):
                self.assertEqual(r.read(work, trial=self.trial, bridges=choices), r.read(work))

    def test_minimal_shared_reference(self):
        def positives(work, choices, omit=()):
            answers = r.read(work, trial=self.trial, bridges=choices, omit=omit)
            return {q for q, answer in answers.items() if answer in ("supported", "both")}

        for reply, later in product((False, True), repeat=2):
            omit = {"human", "flesh"} if reply else {"human", "flesh", "divine"}
            partner = positives("op9", set(), {"human"} if later else {"human", "divine"})
            shared = partner & positives("pyrrhus", {self.efficacy}, omit)
            full = partner & positives("pyrrhus", {self.gloss}, omit)
            self.assertEqual(shared, {"divine-both", "life-by-touch"} if reply and later else set())
            self.assertEqual(full - shared, {"divine-referent"} if reply and later else set())
            self.assertFalse(shared - full)

        for flags in product((False, True), repeat=len(r.BRIDGES)):
            given = {key for key, enabled in zip(r.BRIDGES, flags) if enabled}
            conditional = positives("pyrrhus", given | {self.efficacy})
            direct = positives("pyrrhus", given | {self.gloss})
            for work in ("op7", "op8", "op9"):
                partner = positives(work, given)
                differs = work == "op9" and self.power not in given
                self.assertEqual((direct & partner) - conditional,
                                 {"divine-referent"} if differs else set())
                self.assertFalse((conditional & partner) - direct)
