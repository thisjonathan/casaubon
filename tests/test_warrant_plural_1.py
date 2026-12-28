"""Which positive attributions survive two lists about a composite?"""
import importlib.util
import unittest

from casaubon.theory import compatible


def rejoin(projections):
    actors, components = projections
    return compatible([
        (dict(actor=a, occasion=o, whole=w) for a, o, w in actors),
        (dict(component=p, occasion=o, whole=w) for p, o, w in components),
    ])


def pairs(rows, same_component=False):
    return {(left, right) for left in rows for right in rows
            if left.actor != right.actor and left.occasion == right.occasion
            and left.whole == right.whole
            and (not same_component or left.component == right.component)}


class ContributionTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.plurals"))
        module = importlib.import_module("casaubon.plurals")
        for name in ("Contribution", "contributions", "contribution_projections"):
            self.assertTrue(callable(getattr(module, name, None)), name)
        self.row = module.Contribution
        self.project = module.contribution_projections
        self.cases = module.contributions()

    def test_first_vehicle(self):
        rows = self.cases["Proclus via Domaradzki"]
        o, w = "reported formation", "living being"
        vehicle = self.row("Demiurge", o, "first vehicle", w)
        second = vehicle._replace(actor="young gods")
        self.assertEqual(rows, {vehicle, self.row("Demiurge", o, "rational soul", w),
                                self.row("young gods", o, "perishable constituents", w)})
        baseline = self.project(rows)
        self.assertEqual(baseline, (
            {("Demiurge", o, w), ("young gods", o, w)},
            {(p, o, w) for p in ("rational soul", "first vehicle", "perishable constituents")},
        ))
        self.assertEqual(len(rejoin(baseline)), 6)
        moved = (rows - {vehicle}) | {second}
        shared = rows | {second}
        self.assertNotIn(vehicle, moved)
        self.assertIn(second, moved)
        self.assertIn(vehicle, shared)
        for trial in (rows, moved, shared):
            self.assertEqual(self.project(trial), baseline)
        for trial in (rows, moved):
            self.assertEqual(len(pairs(trial)), 4)
            self.assertFalse(pairs(trial, same_component=True))
        self.assertEqual(len(pairs(shared)), 8)
        self.assertEqual(pairs(shared, same_component=True),
                         {(vehicle, second), (second, vehicle)})

    def test_flight_and_separate_contexts(self):
        rows = self.cases["Flight 68–72"]
        o, w = "formation", "composite human"
        god = self.row("God", o, "rational part", w)
        powers = self.row("powers", o, "mortal part", w)
        self.assertEqual(rows, {god, powers})
        self.assertEqual(len(rejoin(self.project(rows))), 4)
        self.assertEqual(len(pairs(rows)), 2)
        self.assertFalse(pairs(rows, same_component=True))
        for other in (powers._replace(occasion="another formation"),
                      powers._replace(whole="another human")):
            separate = {god, other}
            self.assertEqual(rejoin(self.project(separate)),
                             {frozenset(row._asdict().items()) for row in separate})
            self.assertFalse(pairs(separate))
