"""Which assignment falls under Cyril's objection in Against Julian I.33?"""
import unittest

from casaubon import plurals
from casaubon.explore import Model


class ExternalHelperTests(unittest.TestCase):
    def setUp(self):
        self.compare = getattr(plurals, "compare_external_help", None)
        self.assertTrue(callable(self.compare), "compare_external_help")
        scenes = plurals.readings()
        self.source = scenes["Confusion 175"]
        self.target = scenes["Against Julian I.32–33"]
        self.row = ("Father", "powers", "entrusted work")
        self.mapping = dict(zip(self.row, ("maker", "other gods", "human")))

    def trial(self, *, narrow=False, images=frozenset(), recruit=True, need=True):
        return self.compare(self.source, self.target, self.row, self.mapping,
                            images=images, require_image=narrow,
                            as_recruitment=recruit, infer_need=need)

    def test_scope_and_ability(self):
        image = {self.row[1:]}
        neither = (False, False, False, False)
        help_only = (True, False, True, False)
        both = (True, True, True, True)
        self.assertEqual(self.trial(recruit=False, images=image), neither)
        self.assertEqual(self.trial(), both)  # GTHN
        self.assertEqual(self.trial(narrow=True), neither)
        self.assertEqual(self.trial(need=False), help_only)
        self.assertEqual(self.trial(narrow=True, images=image), both)
        self.assertEqual(self.trial(narrow=True, images=image, need=False), help_only)
        self.assertEqual(plurals.assess_need(self.source), {self.row: "counterexample"})
        self.assertEqual(plurals.assess_need(self.target), {})

        # Removing a target sign affects only that comparison.
        self.target.relations["rejects_help"].clear()
        self.assertEqual(self.trial(), (True, True, False, True))
        self.target.relations["denies_need"].clear()
        self.assertEqual(self.trial(), (True, True, False, False))

    def test_same_recipient_and_task_before_translation(self):
        self.row = ("Father", "X", "entrusted work")
        self.source = Model((*self.row, "Y", "another task"), {"delegates": {self.row}})
        self.mapping = {"Father": "maker", "X": "other gods", "Y": "other gods",
                        "entrusted work": "human", "another task": "human"}
        for wrong in (("Y", "entrusted work"), ("X", "another task")):
            self.assertEqual(self.trial(narrow=True, images={wrong}),
                             (False, False, False, False))
        image = {self.row[1:]}
        self.assertEqual(self.trial(narrow=True, images=image), (True, True, True, True))
        self.source.relations["delegates"].clear()
        self.assertIsNone(self.trial(narrow=True, images=image))

    def test_incomplete_translation(self):
        for position in self.row:
            with self.subTest(position=position):
                value = self.mapping.pop(position)
                self.assertIsNone(self.trial())
                self.mapping[position] = value
