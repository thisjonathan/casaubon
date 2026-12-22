"""How much of Cyril's voice can a fixed vocabulary distinguish?"""
import unittest

from casaubon import compare, dialogue
from casaubon.language import GroundAtoms, parse_phrase


class Book431VoiceTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(compare, "distinguish"))
        self.distinguish = compare.distinguish

    def test_registered_readings(self):
        questions = [str(claim) for phrase in dialogue.PHRASES
                     for claim in parse_phrase(phrase).readings.values()]
        result = self.distinguish("431", questions, max_size=2)
        self.assertEqual(len(result["questions"]), 13)
        self.assertEqual(result["ties"], ["Gregory101"])
        self.assertEqual(result["nearest"], ["Nestorius", "Cyril12", "Leo28"])
        self.assertEqual(result["distance"], 1)
        self.assertEqual(result["minimum_sets"],
                         [["suffered(word,human)", "suffered(word,divine)"]])
        self.assertEqual(result["checked"], 92)
        self.assertFalse(result["truncated"])

        short = self.distinguish("431", questions, max_size=1)
        self.assertTrue(short["truncated"])
        self.assertEqual(short["minimum_sets"], [])
        self.assertEqual(short["ties"], result["ties"])
        self.assertEqual(short["nearest"], result["nearest"])

    def test_all_typed_questions(self):
        questions = []
        for head in dialogue.PREDS:
            atoms = GroundAtoms(head, limit=436)
            self.assertFalse(atoms.truncated)
            questions.extend(map(str, atoms))
        self.assertEqual(len(questions), 436)
        singletons = [{"originates(mary,divine)"}, {"suffered(child,human)"}]
        pairs = [{birth, other}
                 for birth in ("born(word,mary,human)", "theotokos(mary)")
                 for other in ("suffered(word,human)", "united",
                               "count(natures,one)", "count(natures,three)")]
        for projection, nearest, distance, expected, checked in (
            ("closure", "1994", 8, singletons, 65),
            ("direct", "Nestorius", 7, singletons, 46),
            ("additional", "1994", 3, pairs, 301),
        ):
            with self.subTest(projection=projection):
                result = self.distinguish("431", questions, projection=projection,
                                          max_size=2, max_checks=checked)
                self.assertEqual(result["ties"], [])
                self.assertEqual(result["nearest"], [nearest])
                self.assertEqual(result["distance"], distance)
                self.assertCountEqual(list(map(set, result["minimum_sets"])), expected)
                self.assertEqual(result["checked"], checked)
                self.assertFalse(result["truncated"])

        short = self.distinguish("431", questions, projection="additional", max_size=1)
        self.assertEqual(short["max_size"], 1)
        self.assertEqual(short["checked"], 25)
        self.assertTrue(short["truncated"])
        self.assertEqual(short["minimum_sets"], [])
        self.assertEqual(short["nearest"], ["1994"])
        self.assertEqual(short["distance"], 3)

    def test_signed_questions_and_budget(self):
        origin = "originates(mary,divine)"
        child = "suffered(child,human)"
        questions = ["!originates(mary, divine)", origin, child, "!" + child]
        result = self.distinguish("431", questions, max_checks=2)
        self.assertEqual(result["questions"], [origin, child])
        self.assertEqual(result["distance"], 2)
        self.assertEqual(result["minimum_sets"], [[origin]])
        self.assertEqual(result["max_checks"], result["checked"])
        self.assertTrue(result["truncated"])
        self.assertEqual(self.distinguish("431", questions)["minimum_sets"],
                         [[origin], [child]])

    def test_no_separable_rival_and_invalid_inputs(self):
        result = self.distinguish("431", ["god(mary)"], max_size=0)
        self.assertEqual(result["ties"], [key for key in dialogue.DOCS if key != "431"])
        self.assertIsNone(result["distance"])
        self.assertEqual(result["nearest"], [])
        self.assertEqual(result["minimum_sets"], [[]])
        self.assertFalse(result["truncated"])
        for questions in ([], "union", ["one will"], ["god(icon)"]):
            with self.assertRaises(ValueError):
                self.distinguish("431", questions)
        with self.assertRaises(ValueError):
            self.distinguish("unknown", ["union"])
        for options in ({"max_size": -1}, {"max_checks": 0}, {"max_size": True},
                        {"projection": "pooled"}):
            with self.assertRaises(ValueError):
                self.distinguish("431", ["union"], **options)
