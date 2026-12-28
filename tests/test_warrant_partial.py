"""Compare the checked one-triple examples with the local readings."""
import re
import unittest
from pathlib import Path

from casaubon import plurals
from casaubon.explore import Model, enumerate_homomorphisms


class PartialTranslationTests(unittest.TestCase):
    def test_delegation_does_not_reflect_need(self):
        path = Path(__file__).resolve().parents[1] / "agda" / "Patterns.agda"
        self.assertTrue(path.is_file())
        _, marker, example = path.read_text(encoding="utf-8").partition(
            "module Delegation where")
        self.assertTrue(marker, "missing checked delegation example")
        for law in ("delegated", "outside", "same-delegation", "no-reflection",
                    "no-denial-reflection"):
            self.assertIn(f"  {law} :", example)

        # Compare both signs at the distinguished tuple, including absence.
        keys = {"delegates": "delegates", "needs": "needs", "denies": "denies_need"}

        def check(name, scene, row):
            entries = re.findall(rf"^  {name} (\w+) = ([⊤⊥])$", example, re.M)
            self.assertEqual(len(entries), len(keys))
            self.assertEqual(set(dict(entries)), set(keys))
            for key, truth in entries:
                self.assertEqual(scene.relations[keys[key]], {row} if truth == "⊤" else set())

        cases = plurals.readings()
        flight = cases["Flight 68–72"]
        work = ("God", "powers", "mortal part")
        check("flight", flight, work)
        self.assertEqual(plurals.assess_need(flight), {work: "unsettled"})
        other = cases["Confusion 175"]
        entrusted = ("Father", "powers", "entrusted work")
        check("confusion", other, entrusted)
        self.assertEqual(plurals.assess_need(other), {entrusted: "counterexample"})

        trial = plurals.readings()["Flight 68–72"]
        trial.relations["needs"].add(work)
        check("trial", trial, work)
        self.assertEqual(plurals.assess_need(trial), {work: "confirmed"})

        # One ternary row forces all images even allowing collisions.
        self.assertEqual(set(flight.vertices) - set(work), {"rational part"})
        roles = ("principal", "recipient", "task")

        def maps(source, target, expected=True):
            result = enumerate_homomorphisms(source, target, limit=27)
            self.assertEqual((result.steps, result.truncated), (27, False))
            if not expected:
                self.assertEqual(result.maps, ())
                return
            self.assertEqual(result.maps, (dict(zip(source.vertices, target.vertices)),))
            return result.maps[0]

        def reduct(row, scene=None):
            facts = {"delegates": {row}}
            if scene is not None:
                for key in ("needs", "denies_need"):
                    facts[key] = scene.relations[key]
            return Model(row, facts, arities={key: 3 for key in facts})

        first = maps(reduct(work), reduct(roles))
        self.assertNotIn("rational part", first)
        for target, row, extra in ((trial, work, "needs"), (other, entrusted, "denies_need")):
            second = maps(reduct(roles), reduct(row))
            composite = {x: second[y] for x, y in first.items()}
            self.assertEqual(composite, maps(reduct(work), reduct(row)))
            image = tuple(composite[x] for x in work)
            self.assertIn(image, target.relations[extra])
            self.assertNotIn(work, flight.relations[extra])
            # On the three mapped values reflection is preservation by
            # the inverse. Even preserving every sign forward is insufficient.
            inverse = maps(reduct(row), reduct(work))
            self.assertEqual(tuple(inverse[y] for y in image), work)
            self.assertEqual(maps(reduct(work, flight), reduct(row, target)), composite)
            maps(reduct(row, target), reduct(work, flight), expected=False)
