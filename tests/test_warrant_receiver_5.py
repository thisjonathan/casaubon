"""What does the reply endorse at PG 91, 344A–D?"""
from itertools import product
import unittest

from casaubon import reception as r


class TrialSelectionTests(unittest.TestCase):
    def test_unknown_trial_rejected_before_evaluation(self):
        for work, trial in (("pyrrhus", "pyrrhus-conditiona"), ("op9", "medum"),
                            ("op9", "")):
            with self.subTest(trial=trial, call="read"), self.assertRaises(ValueError):
                r.read(work, trial=trial)
            with self.subTest(trial=trial, call="grounds"), self.assertRaises(ValueError):
                r.grounds(work, "divine-referent", trial=trial)
            with self.subTest(trial=trial, call="profile"), self.assertRaises(ValueError):
                r.profile_bridges((), trial=trial)

    def test_reference_without_permissions(self):
        for work, trial in (("pyrrhus", "pyrrhus-conditional"), ("op9", "medium")):
            with self.subTest(work=work):
                self.assertEqual(r.read(work, trial=trial)["divine-referent"], "open")
                self.assertEqual(r.read(work, trial=False)["divine-referent"], "supported")


class PyrrhusTests(unittest.TestCase):
    efficacy = "endorse-efficacy"
    gloss = "endorse-pyrrhus-gloss"
    power = "power-as-referent"

    def setUp(self):
        self.assertTrue(hasattr(r, "PYRRHUS_TRIAL"))
        self.trial = r.PYRRHUS_TRIAL

    def test_conditional_reply_at_empty_permissions(self):
        self.assertTrue(hasattr(r, "PYRRHUS_CONDITIONAL_TRIAL"))
        trial = r.PYRRHUS_CONDITIONAL_TRIAL
        reply = r.read("pyrrhus", trial=trial)
        self.assertEqual(reply["divine-both"], "supported")
        self.assertEqual(reply["divine-referent"], "open")
        self.assertEqual(reply, r.read("pyrrhus", trial=self.trial, bridges={self.efficacy}))
        for work in ("op7", "op8", "op9"):
            self.assertEqual(r.read(work, trial=trial), r.read(work))

        # Retain only the independent divine clauses, with no permissions.
        later = r.read("op9", trial=trial, omit={"human"})
        reduced = r.read("pyrrhus", trial=trial, omit={"human", "flesh"})
        self.assertEqual(later["divine-referent"], "supported")
        self.assertEqual(later["divine-both"], "supported")
        self.assertEqual(reduced, {**later, "divine-referent": "open"})
        self.assertEqual(r.grounds("pyrrhus", "divine-both", trial=trial),
                         {r.Grounds(frozenset({"divine"}), frozenset())})
        self.assertEqual(r.grounds("pyrrhus", "divine-referent", trial=trial), {
            r.Grounds(frozenset({"divine"}), frozenset({route}))
            for route in (self.gloss, self.power)})
        for route in (self.gloss, self.power):
            self.assertEqual(r.read("pyrrhus", trial=trial, bridges={route}), r.read("pyrrhus"))
        omitted = r.read("pyrrhus", trial=trial, bridges={self.gloss, self.power},
                         omit={"divine", "human"})
        self.assertEqual(omitted, {**dict.fromkeys(r.QUESTIONS, "open"),
                                   "life-by-touch": "supported"})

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
