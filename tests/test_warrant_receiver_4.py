"""Does a change of gloss require a change of life-giving power?"""
import unittest

from casaubon import reception as r


class ChronologyTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(r, "profile_bridges", None)))
        self.given = {"essential-is-human"}
        self.minimum = frozenset({"iron-identifies-power", "union-conveys-command-power",
                                  "lesson-as-referent"})
        self.required = set()
        self.rivals = set()
        for work in ("op8", "op7", "pyrrhus", "op9"):
            gloss, rival = "union-referent", "divine-referent"
            if work in ("pyrrhus", "op9"):
                gloss, rival = rival, gloss
            self.required.update((work, sign) for sign in ("divine-both", "human-activity", gloss))
            self.rivals.add((work, rival))

    def compare(self, required, forbidden=(), **options):
        return r.profile_bridges(required, forbidden=forbidden, trial=r.COOPERATION_TRIAL,
                                 given=self.given, **options)

    def test_change_without_positive_rivals(self):
        self.assertEqual(self.compare(self.required, self.rivals), {self.minimum})
        denials = {(work, "!" + rival) for work, rival in self.rivals}
        self.assertEqual(self.compare(self.required | denials), set())
        self.assertEqual(self.compare(self.required | denials, self.rivals), set())
        self.assertEqual(self.compare({("op8", "!divine-referent")}),
                         {frozenset({"broad-exclusion"})})

    def test_support_alone_allows_overlap(self):
        overlap = self.given | self.minimum | {"power-as-referent"}
        self.assertEqual(self.compare(self.required, admissible=[overlap]),
                         {frozenset(overlap - self.given)})
        self.assertEqual(self.compare(self.required, self.rivals, admissible=[overlap]), set())
        contested = overlap | {"broad-exclusion"}
        self.assertEqual(self.compare(self.required, self.rivals, admissible=[contested]), set())
        for work in ("op8", "op7"):
            self.assertEqual(r.read(work, trial=r.COOPERATION_TRIAL,
                                    bridges=contested)["divine-referent"], "both")
            result = r.read(work, trial=r.COOPERATION_TRIAL, bridges=overlap)
            for question in ("union-referent", "divine-referent"):
                self.assertEqual(result[question], "supported")

    def test_chronology_requires_independent_op9_gloss(self):
        self.assertTrue(hasattr(r, "COOPERATION_MEDIUM_TRIAL"))
        trial = r.COOPERATION_MEDIUM_TRIAL
        options = dict(trial=trial, given=self.given)
        gloss = "retain-op9-gloss"
        medium = "medium-identifies-power"
        power = "power-as-referent"
        self.assertEqual(r.profile_bridges(self.required, forbidden=self.rivals, **options),
                         {self.minimum | {gloss}})

        clause = frozenset({"divine"})
        self.assertEqual(r.grounds("pyrrhus", "divine-referent", trial=trial),
                         {r.Grounds(clause, frozenset())})
        self.assertEqual(r.grounds("op9", "divine-referent", trial=trial),
                         {r.Grounds(clause, frozenset({gloss})),
                          r.Grounds(clause, frozenset({medium, power}))})

        early = self.given | self.minimum
        for choices, efficacy in ((early, "open"), (early | {medium}, "supported")):
            with self.subTest(choices=choices):
                result = r.read("op9", trial=trial, bridges=choices)
                self.assertEqual(result["life-by-touch"], "supported")
                self.assertEqual(result["divine-both"], efficacy)
                self.assertEqual(result["divine-referent"], "open")
                self.assertEqual(r.profile_bridges(self.required, forbidden=self.rivals,
                                                   admissible=[choices], **options), set())

        overlap = early | {medium, power}
        self.assertEqual(r.profile_bridges(self.required, admissible=[overlap], **options),
                         {frozenset(overlap - self.given)})
        for work in ("op8", "op7"):
            result = r.read(work, trial=trial, bridges=overlap)
            self.assertEqual(result["divine-referent"], "supported")
            self.assertEqual(result["union-referent"], "supported")
        self.assertEqual(r.profile_bridges(self.required, forbidden=self.rivals,
                                           admissible=[overlap], **options), set())

    def test_chronology_requires_both_later_glosses(self):
        self.assertTrue(hasattr(r, "CHRONOLOGY_TRIAL"))
        trial = r.CHRONOLOGY_TRIAL
        options = dict(trial=trial, given=self.given)
        glosses = {"op9": "retain-op9-gloss", "pyrrhus": "endorse-pyrrhus-gloss"}
        both = set(glosses.values())
        self.assertEqual(r.profile_bridges(self.required, forbidden=self.rivals, **options),
                         {self.minimum | both})

        power = "power-as-referent"
        medium = "medium-identifies-power"
        fixed = self.given | self.minimum | {medium}
        for work, gloss in glosses.items():
            alternative = {power, medium} if work == "op9" else {power}
            self.assertEqual(r.grounds(work, "divine-referent", trial=trial),
                             {r.Grounds(frozenset({"divine"}), frozenset(route))
                              for route in ({gloss}, alternative)})

        for retained in (set(), {glosses["op9"]}, {glosses["pyrrhus"]}, both):
            for infer in (False, True):
                with self.subTest(retained=retained, infer=infer):
                    choices = fixed | retained | ({power} if infer else set())
                    for work in ("op8", "op7", "pyrrhus", "op9"):
                        row = r.read(work, trial=trial, bridges=choices)
                        self.assertEqual(row["divine-both"], "supported")
                        self.assertEqual(row["human-activity"], "supported")
                        divine = infer or glosses.get(work) in retained
                        self.assertEqual(row["divine-referent"], "supported" if divine else "open")
                        self.assertEqual(row["union-referent"],
                                         "open" if work in glosses else "supported")
                    addition = {frozenset(choices - self.given)}
                    self.assertEqual(r.profile_bridges(self.required, admissible=[choices],
                                                       **options),
                                     addition if infer or retained == both else set())
                    self.assertEqual(r.profile_bridges(self.required, forbidden=self.rivals,
                                                       admissible=[choices], **options),
                                     addition if not infer and retained == both else set())

    def test_complete_assignments_before_minimization(self):
        larger = self.minimum | {"broad-exclusion"}
        rows = [self.minimum, self.given, self.given | larger]
        self.assertEqual(self.compare(self.required, self.rivals, admissible=iter(rows)), {larger})
        self.assertEqual(self.compare(self.required, self.rivals | {("op7", "!divine-referent")},
                                      admissible=rows), set())
        self.assertEqual(self.compare([], admissible=[]), set())
        self.assertEqual(self.compare([], admissible=[self.given]), {frozenset()})

    def test_validate_even_when_a_requirement_is_impossible(self):
        impossible = [("op9", "!union-referent")]
        with self.assertRaises(ValueError):
            self.compare(impossible, [("op7", "unknown")])
        with self.assertRaises(ValueError):
            self.compare(impossible, admissible=[self.given | {"essential-is-divine"}])
        with self.assertRaises(ValueError):
            self.compare([("unknown", "human-activity")])
