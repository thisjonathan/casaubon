"""Which positive attributions survive two lists about a composite?"""
import importlib.util
import unittest

from casaubon.explore import Model, enumerate_homomorphisms


def rejoin(projections):
    actors, components = projections
    return {frozenset(dict(actor=a, occasion=o, component=p, whole=w).items())
            for a, o, w in actors for p, other_o, other_w in components
            if (o, w) == (other_o, other_w)}


def sorted_model(rows):
    facts = {tuple(zip(row._fields, row)) for row in rows}
    sorts = {v: v[0] for fact in facts for v in fact}
    actors = [v for v in sorts if sorts[v] == "actor"]
    apart = {(a, b) for a in actors for b in actors if a != b}
    return Model(tuple(sorts), {"C": facts, "apart": apart},
                 arities={"C": 4, "apart": 2}), sorts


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
        self.module = module

    def test_which_component_is_shared(self):
        additions = getattr(self.module, "contribution_additions", None)
        self.assertTrue(callable(additions), "contribution_additions")
        rows = self.cases["Proclus via Domaradzki"]
        vehicle = self.row("Demiurge", "reported formation", "first vehicle", "living being")
        second = vehicle._replace(actor="young gods")
        soul = second._replace(component="rational soul")
        perishable = vehicle._replace(component="perishable constituents")
        moved = (rows - {vehicle}) | {second}
        self.assertEqual(additions(rows), {second, soul, perishable})
        self.assertEqual(additions(moved), {vehicle, soul, perishable})
        self.assertNotIn(vehicle, moved)
        self.assertEqual(additions(rows | {second}), {soul, perishable})
        self.assertEqual(additions(rows | {soul}), {second, perishable})

        # Equal counts of witnesses can conceal which part has two contributors.
        for trial, shared in ((rows, set()), (moved, set()),
                              (rows | {second}, {"first vehicle"}),
                              (rows | {soul}, {"rational soul"})):
            self.assertEqual(self.project(trial), self.project(rows))
            target, kinds = sorted_model(trial)
            for same in (False, True):
                pattern, sorts = sorted_model({
                    self.row("x", "o", "p", "w"),
                    self.row("z", "o", "p" if same else "q", "w")})
                result = enumerate_homomorphisms(pattern, target, sorts=(sorts, kinds), limit=36)
                self.assertFalse(result.truncated)
                self.assertEqual(len(result.maps), len(pairs(trial, same)))
                if same:
                    self.assertEqual({m["component", "p"][1] for m in result.maps}, shared)
            self.assertEqual(len(pairs(trial)), 8 if shared else 4)

    def test_flight_additions(self):
        additions = getattr(self.module, "contribution_additions", None)
        self.assertTrue(callable(additions), "contribution_additions")
        god, powers = sorted(self.cases["Flight 68–72"])
        self.assertEqual(additions({god, powers}),
                         {god._replace(actor="powers"), powers._replace(actor="God")})
        self.assertEqual(additions({god, powers._replace(occasion="elsewhere")}), set())
        self.assertEqual(additions({god, powers._replace(whole="another human")}), set())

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
