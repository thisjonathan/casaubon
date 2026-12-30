"""Can the plant distinguish two readings of Creation §§72–73?"""
import inspect
import unittest

from casaubon import plurals


class CreationTests(unittest.TestCase):
    def test_forward_requirement_and_withdrawals(self):
        creation = getattr(plurals, "creation_supports", None)
        self.assertTrue(callable(creation), "creation_supports")
        self.assertIn("forward_requirement", inspect.signature(creation).parameters)

        def answer(basis, grants, query="role"):
            ((yes, no),) = basis.report(grants, (query,))
            return frozenset() in yes, frozenset() in no

        open_, opposed, supported = (False, False), (False, True), (True, False)
        human = creation("human", forward_requirement=True)
        self.assertEqual(answer(human, {"role"}, "choice"), supported)
        self.assertEqual(answer(human, {"choice", "mortality"}), open_)
        for kind, strong in (("irrational animal", opposed), ("plant", open_)):
            with self.subTest(kind=kind):
                forward = creation(kind, forward_requirement=True)
                exclusion = creation(kind, exclude=True)
                baseline = {"mortality", "!choice"}
                self.assertEqual(answer(forward, baseline), open_)
                self.assertEqual(answer(exclusion, baseline), opposed)
                combined = creation(kind, forward_requirement=True, exclude=True)
                self.assertEqual(answer(combined, baseline), opposed)
                self.assertEqual(answer(combined, {"role"}, "choice"), supported)
                self.assertEqual(answer(forward, baseline | {"animal_alone"}), strong)
                self.assertEqual(answer(exclusion, baseline | {"animal_alone"}), opposed)
                for basis in (forward, exclusion):
                    self.assertEqual(answer(basis, {"mortality", "animal_alone"}), strong)
                    self.assertEqual(answer(basis, {"mortality"}), open_)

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
