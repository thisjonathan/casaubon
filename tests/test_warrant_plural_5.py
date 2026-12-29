"""Who bears the two roles in Genesis Rabbah 8.3?"""
import unittest

from casaubon import plurals
from casaubon.explore import Model, enumerate_homomorphisms


class HeartTests(unittest.TestCase):
    def test_consultation_witnesses(self):
        trials = getattr(plurals, "heart_trials", None)
        assess = getattr(plurals, "assess_consultation", None)
        self.assertTrue(callable(trials), "heart_trials")
        self.assertTrue(callable(assess), "assess_consultation")
        readings = plurals.readings()
        angels = readings["Genesis Rabbah 8.4–5"]
        cyril = readings["Against Julian I.32–33"]
        self.assertEqual(angels.relations["consults"], {("God", "angels")})
        self.assertEqual(cyril.relations["addresses"], {("Trinity", "Trinity")})
        self.assertFalse(cyril.relations["consults"])
        self.assertEqual(assess(cyril, "Trinity"), (False, False))

        scenes = trials()
        self.assertEqual(set(scenes), {"separate", "shared"})
        self.assertFalse(any("8.3" in key for key in readings))
        separate, shared = scenes["separate"], scenes["shared"]
        for scene, adviser in ((separate, "heart"), (shared, "God")):
            self.assertEqual(set(scene.vertices), {"God", adviser})
            self.assertEqual(scene.arities, angels.arities)
            self.assertEqual({k: v for k, v in scene.relations.items() if v},
                             {"consults": {("God", adviser)}})
            self.assertEqual(plurals.assess_need(scene), {})

        empty = trials()["shared"]
        empty.relations["consults"].clear()
        mixed = trials()["separate"]
        mixed.relations["consults"].add(("God", "God"))
        self.assertEqual(trials(), scenes)

        # Fix only the principal. The two variables may have the same image.
        edge = Model(("p", "a"), {"consults": {("p", "a")}}, {"principal": "p"})
        for label, scene, expected in (
            ("angels", angels, {"angels"}), ("separate", separate, {"heart"}),
            ("shared", shared, {"God"}), ("empty", empty, set()),
            ("mixed", mixed, {"God", "heart"}),
        ):
            with self.subTest(label=label):
                target = Model(scene.vertices, {"consults": scene.relations["consults"]},
                               {"principal": "God"}, {"consults": 2})
                result = enumerate_homomorphisms(edge, target, limit=4)
                self.assertFalse(result.truncated)
                advisers = {m["a"] for m in result.maps}
                self.assertEqual(advisers, expected)
                self.assertEqual(assess(scene, "God"),
                                 ("God" in advisers, bool(advisers - {"God"})))
        self.assertEqual(assess(mixed, "heart"), (False, False))
