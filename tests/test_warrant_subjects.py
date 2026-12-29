"""Check identity and coverage against the proposed operation labels."""
import unittest
from itertools import product

from casaubon.counting import Count, CountFrame
from casaubon.dialogue import close, status
from casaubon.plurals import readings
from casaubon.terms import Term


class ParticipantCounts(unittest.TestCase):
    def setUp(self):
        self.father, self.word = map(Term, ("father", "word"))
        self.frame = CountFrame(Term("operations"), self.father,
                                "fashioning the human in Genesis 1:26",
                                {self.father, self.word})

    def assigned(self, rows):
        build = getattr(Count, "from_assignments", None)
        self.assertTrue(callable(build), "Count.from_assignments")
        return build(self.frame, iter(rows))

    def test_joint_work_and_coordinated_contributions(self):
        scene = readings()["marcellus 2.2.37"].relations
        self.assertEqual(scene["addresses"], {("Father", "Word")})
        self.assertEqual(scene["joint"], {("Father", "Word", "human")})
        f, w = self.father, self.word
        participants = Count(self.frame, [{f}, {w}])
        for labels, expected in ((("fashion", "fashion"), 1),
                                 (("contribution A", "contribution B"), 2)):
            rows = list(zip((f, w), labels))
            operations = self.assigned(rows)
            self.assertEqual((participants.number, operations.number), (2, expected))
            self.assertTrue(participants.refines(operations))
            self.assertEqual(operations.refines(participants), expected == 2)
            # Compare each pair and each certificate directly with the input.
            assignment = dict(rows)
            for x, y in product((f, w), repeat=2):
                self.assertEqual(any({x, y} <= block for block in operations.classes),
                                 assignment[x] == assignment[y])
            for reps in ((), (f,), (w,), (f, w), (w, w), (f, Term("spirit"))):
                values = {assignment[x] for x in reps if x in assignment}
                valid = len(reps) == len(values) and values == set(labels)
                self.assertEqual(operations.certifies(reps), valid, reps)
        self.assertFalse(participants.certifies([w]))
        self.assertTrue(participants.certifies([f, w]))

    def test_equal_totals_can_hide_a_split_assignment(self):
        f, w = self.father, self.word
        shared = [(f, "fashion"), (w, "fashion")]
        self.assertEqual(self.assigned(shared + shared), self.assigned(shared))
        split = shared + [(w, "prepare")]
        self.assertEqual(len({x for x, _ in split}), len({v for _, v in split}))
        # Both labels would yield the very same block in a set of classes.
        twice = split + [(f, "prepare")]
        extensions = [{x for x, op in twice if op == label}
                      for label in ("prepare", "fashion")]
        self.assertEqual(extensions, [{f, w}, {f, w}])
        self.assertEqual(Count(self.frame, extensions).number, 1)
        for rows in (shared[:1], shared + [(Term("spirit"), "fashion")],
                     split, list(reversed(split)), twice, [(f, ""), (w, "")]):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.assigned(rows)

    def test_the_council_counts_on_separate_axes(self):
        known = close(("681",))
        self.assertEqual(status(known, "count(subjects,one)"), "supported")
        self.assertEqual(status(known, "count(operations,two)"), "supported")
        self.assertEqual(status(known, "count(operations,one)"), "opposed")
        self.assertEqual(status(known, "count(personalwills,one)"), "open")
