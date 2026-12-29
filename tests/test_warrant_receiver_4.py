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
