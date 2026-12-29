"""How much work does a prediction of subordinate makers specify?"""
import unittest

from casaubon import plurals, theory


class PartWholeTests(unittest.TestCase):
    def setUp(self):
        self.forecasts = getattr(plurals, "maker_forecasts", None)
        self.assertTrue(callable(self.forecasts), "maker_forecasts")

    def test_reasons_and_products(self):
        # Independent truth table in human, irrational animal, plant order.
        for reason, triggers in (("choice", (True, False, False)),
                                 ("mortality", (True, True, True))):
            for count in (False, True):
                for assignment, expected in (
                    (None, {"role"}),
                    ("part", {"role", "part", "whole"} if count else {"role", "part"}),
                    ("whole", {"role", "whole"}),
                ):
                    rows = self.forecasts(reason, assignment, count_parts=count)
                    self.assertEqual(rows, {
                        subject: expected if triggered else set()
                        for subject, triggered in zip(
                            ("human", "irrational animal", "plant"), triggers, strict=True)
                    })

    def test_minimal_animal_observation(self):
        animal = "irrational animal"
        questions = [set(), {"part"}, {"whole"}, {"part", "whole"}]
        reports = [q | extra for q in questions for extra in (set(), {"role"})]
        differences = []
        for count in (False, True):
            for assignment in (None, "part", "whole"):
                left, right = (self.forecasts(reason, assignment, count_parts=count)
                               for reason in ("choice", "mortality"))
                self.assertEqual(left["human"], right["human"])
                differences.append(left[animal] ^ right[animal])
                if assignment is not None:
                    self.assertIn(assignment, differences[-1])
                self.assertFalse(left[animal])
        # One question must work even when neither product has been assigned.
        self.assertEqual(theory.minimal(q for q in reports if all(q & d for d in differences)),
                         {frozenset({"role"})})

        # A trial reservation of the whole in Creation §72 tests only that product.
        parts, inclusive, direct = (
            self.forecasts("mortality", product, count_parts=count)[animal]
            for product, count in (("part", False), ("part", True), ("whole", False)))
        for left, right, witness in ((parts, inclusive, "whole"),
                                     (inclusive, direct, "part")):
            self.assertEqual(theory.minimal(q for q in questions if q & left != q & right),
                             {frozenset({witness})})
        self.assertEqual(["whole" in row for row in (parts, inclusive, direct)],
                         [False, True, True])
        # With no assignment even the two product questions recover no role.
        unassigned = self.forecasts("mortality")[animal]
        silent = self.forecasts("choice")[animal]
        self.assertEqual(unassigned & questions[-1], silent & questions[-1])
        profiles = (silent, unassigned, parts, inclusive, direct)
        self.assertEqual([q for q in reports if len({row & q for row in profiles}) == 5],
                         [{"role", "part", "whole"}])

    def test_component_control(self):
        # Independent local assignments, without importing a human part into an animal.
        for source, actor, component, whole in (
            ("Flight 68–72", "powers", "mortal part", "composite human"),
            ("Proclus via Domaradzki", "young gods", "perishable constituents",
             "living being"),
        ):
            rows = plurals.contributions()[source]
            products = {r.component for r in rows if r.actor == actor and r.whole == whole}
            self.assertEqual(products, {component})
            self.assertNotIn(whole, products)
            self.assertFalse(any(r.whole == "irrational animal" for r in rows))

    def test_unassigned_and_bad_inputs(self):
        self.assertEqual(self.forecasts("mortality")["irrational animal"], {"role"})
        for args in (("unknown", None), ("choice", "body")):
            with self.assertRaises(ValueError):
                self.forecasts(*args)
