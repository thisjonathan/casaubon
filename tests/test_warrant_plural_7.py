"""Does the lesson for rulers predict work for the adviser?"""
import unittest

from casaubon import plurals


class ExemplaryConsultationTests(unittest.TestCase):
    def setUp(self):
        self.assess = getattr(plurals, "assess_production", None)
        self.assertTrue(callable(self.assess), "assess_production")
        self.scenes = plurals.readings()
        self.assertIn("Genesis Rabbah 8.8", self.scenes)

    def test_lesson_and_execution(self):
        scene = self.scenes["Genesis Rabbah 8.8"]
        pair = ("God", "inferior")
        task = (*pair, "a part")
        work = task[1:]
        facts = scene.relations
        self.assertEqual(facts["consults"], {pair})
        self.assertFalse(facts["addresses"] | facts["delegates"] | facts["makes"])

        # The lesson survives withholding the identification of the addressee.
        self.assertEqual(self.assess(scene, task, bridge=True), (True, False, None))
        facts["addresses"].add(pair)
        self.assertEqual(self.assess(scene, task), (True, False, "silent"))
        self.assertEqual(self.assess(scene, task, bridge=True), (True, True, "silent"))
        self.assertFalse(facts["delegates"] | facts["makes"])
        facts["makes"].add(work)
        self.assertEqual(self.assess(scene, task), (True, False, "attributed"))
        facts["excludes_making"].add(work)
        self.assertEqual(self.assess(scene, task), (True, False, "conflict"))
        facts["makes"].clear()
        self.assertEqual(self.assess(scene, task, bridge=True), (True, True, "excluded"))
        facts["addresses"].clear()
        self.assertEqual(self.assess(scene, task), (True, False, None))

        angels = self.scenes["Genesis Rabbah 8.4–5"]
        angels.relations["addresses"].add(("God", "angels"))
        self.assertEqual(self.assess(angels, ("God", "angels", "a part"), bridge=True),
                         (False, False, "silent"))

    def test_active_forecast_requires_the_same_maker_and_component(self):
        scene = self.scenes["Genesis Rabbah 8.8"]
        task = ("God", "inferior", "a part")
        scene.relations["addresses"].add(task[:2])
        work = scene.relations["makes"]
        for other in (("God", "a part"), ("inferior", "another part")):
            with self.subTest(other=other):
                work.add(other)
                self.assertEqual(self.assess(scene, task, bridge=True), (True, True, "silent"))
                work.remove(other)
        work.add(task[1:])
        self.assertEqual(self.assess(scene, task, bridge=True), (True, True, "attributed"))

    def test_flight_wrong_maker(self):
        scene = self.scenes["Flight 68–72"]
        task = ("God", "powers", "mortal part")
        facts = scene.relations
        self.assertIn(task, facts["delegates"])
        self.assertEqual(self.assess(scene, task, bridge=True), (False, False, "attributed"))
        facts["delegates"].clear()
        self.assertEqual(self.assess(scene, task), (False, False, "attributed"))
        facts["delegates"].add(task)
        facts["makes"].remove(task[1:])
        facts["makes"].add(("God", "mortal part"))
        self.assertEqual(self.assess(scene, task), (False, False, "silent"))
        # Even the right maker on the wrong part supplies neither sign.
        facts["makes"].add(("powers", "rational part"))
        facts["excludes_making"].add(("powers", "rational part"))
        self.assertEqual(self.assess(scene, task), (False, False, "silent"))
        self.assertIn(task, facts["delegates"])
