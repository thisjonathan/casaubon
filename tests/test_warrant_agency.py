"""The inference concerns the very work assigned to the proposed helper."""
import importlib
import unittest
from importlib.util import find_spec


class AgencyTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(find_spec("casaubon.plurals"))
        self.model = importlib.import_module("casaubon.plurals")
        for name in ("readings", "assess_need"):
            self.assertTrue(callable(getattr(self.model, name, None)), name)
        self.cases = self.model.readings()

    def test_assignment_with_and_without_sufficiency(self):
        philo = self.cases["Confusion 175"]
        task = ("Father", "powers", "entrusted work")
        check = self.model.assess_need
        self.assertEqual(philo.relations["delegates"], {task})
        self.assertEqual(philo.relations["denies_need"], {task})
        self.assertEqual(check(philo), {task: "counterexample"})

        # Withdraw just the denial. Neither silence nor a denial about
        # someone else's task refutes the proposed implication.
        philo.relations["denies_need"].clear()
        self.assertEqual(check(philo), {task: "unsettled"})
        philo.relations["denies_need"].add(("powers", "Father", task[2]))
        self.assertEqual(check(philo), {task: "unsettled"})
        philo.relations["needs"].add(task)
        self.assertEqual(check(philo), {task: "confirmed"})
        philo.relations["denies_need"].add(task)
        self.assertEqual(check(philo), {task: "conflict"})

    def test_divided_work_and_same_operation(self):
        flight = self.cases["Flight 68–72"]
        self.assertEqual(flight.relations["addresses"], {("God", "powers")})
        self.assertEqual(self.model.assess_need(flight),
                         {("God", "powers", "mortal part"): "unsettled"})
        self.assertEqual(flight.relations["makes"],
                         {("powers", "mortal part"), ("God", "rational part")})
        self.assertFalse(flight.relations["joint"])
        # Same parties, wrong product.
        flight.relations["denies_need"].add(("God", "powers", "rational part"))
        self.assertEqual(self.model.assess_need(flight),
                         {("God", "powers", "mortal part"): "unsettled"})
        quoted = self.cases["marcellus 2.2.37"]
        self.assertEqual(quoted.relations["addresses"], {("Father", "Word")})
        self.assertEqual(quoted.relations["joint"], {("Father", "Word", "human")})
        self.assertEqual(self.model.assess_need(quoted), {})

    def test_consultation_and_objection(self):
        counsel = self.cases["Genesis Rabbah 8.4–5"]
        self.assertEqual(counsel.relations["consults"], {("God", "angels")})
        self.assertEqual(self.model.assess_need(counsel), {})
        cyril = self.cases["Against Julian I.32–33"]
        self.assertEqual(cyril.relations["addresses"], {("Trinity", "Trinity")})
        self.assertEqual(cyril.relations["rejects_help"],
                         {("maker", "other gods", "human")})
        self.assertEqual(cyril.relations["denies_need"],
                         {("maker", "other gods", "human")})
        self.assertEqual(self.model.assess_need(cyril), {})
