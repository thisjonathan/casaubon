"""Can the plant distinguish two readings of Creation §§72–73?"""
import unittest

from casaubon import plurals


class CreationTests(unittest.TestCase):
    def test_delegation(self):
        creation = getattr(plurals, "creation_supports", None)
        self.assertTrue(callable(creation), "creation_supports")

        def compare(kind, grants):
            answers = []
            for exclude in (False, True):
                basis = creation(kind, exclude=exclude)
                ((yes, no),) = basis.report(grants, ("role",))
                answers.append((frozenset() in yes, frozenset() in no))
            return tuple(answers)

        supported, opposed, open_ = (True, False), (False, True), (False, False)
        human = {"choice", "mortality"}
        self.assertEqual(compare("human", human), (supported, supported))
        self.assertEqual(compare("human", human | {"animal_alone"}), (supported, supported))
        for kind in ("irrational animal", "plant"):
            with self.subTest(kind=kind):
                record = {"!choice", "mortality"}
                self.assertEqual(compare(kind, record), (open_, opposed))
                self.assertEqual(compare(kind, {"!choice"}), (open_, opposed))
                self.assertEqual(compare(kind, {"mortality"}), (open_, open_))
                self.assertEqual(compare(kind, set()), (open_, open_))

                record.add("animal_alone")
                animal = kind == "irrational animal"
                self.assertEqual(compare(kind, record), (opposed if animal else open_, opposed))
                self.assertEqual(compare(kind, {"animal_alone"}),
                                 (opposed, opposed) if animal else (open_, open_))
                record.remove("animal_alone")
                self.assertEqual(compare(kind, record), (open_, opposed))
