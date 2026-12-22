"""Which questions distinguish the selected reply from other fragments?"""
import unittest

from casaubon import compare


class NestoriusVoiceTests(unittest.TestCase):
    keys = ["Nestorius", "John1526", "431", "1994"]
    denial = "!suffered(word,divine)"
    title = "christotokos(mary)"

    def setUp(self):
        self.assertTrue(hasattr(compare, "minimum_witness"))
        self.search = compare.minimum_witness

    def test_each_question_leaves_a_different_tie(self):
        for projection in ("closure", "direct"):
            with self.subTest(projection=projection):
                def ask(*questions):
                    return self.search("Nestorius", self.keys, questions,
                                       projection=projection, max_states=4)

                self.assertEqual(ask(self.denial)["ties"], ["431"])
                self.assertEqual(ask(self.title)["ties"], ["1994"])
                pair = ask(self.denial, self.title)
                self.assertEqual(pair["ties"], [])
                self.assertEqual(pair["witness"], ["suffered(word,divine)", self.title])
                self.assertFalse(pair["truncated"])
                self.assertEqual(pair, ask("suffered(word,divine)", "!" + self.title))
                self.assertEqual(pair, ask(self.denial, self.title,
                                           "suffered(word,divine)", "!" + self.title))

    def test_additional_excludes_even_grants_with_another_proof(self):
        questions = [self.denial, self.title]
        tied = self.search("Nestorius", self.keys, questions,
                           projection="additional", max_states=1)
        self.assertEqual(tied["ties"], self.keys[1:])
        self.assertEqual(tied["witness"], [])
        self.assertFalse(tied["truncated"])
        # 431 derives Theotokos. 1994 grants it and also enables the rule.
        more = self.search("Nestorius", self.keys, questions + ["theotokos(mary)"],
                           projection="additional")
        self.assertEqual(more["ties"], ["John1526", "1994"])
        self.assertEqual(more["witness"], ["theotokos(mary)"])

    def test_bound_and_selected_rivals(self):
        questions = [self.denial, self.title]
        short = self.search("Nestorius", self.keys, questions, max_states=3)
        self.assertTrue(short["truncated"])
        self.assertIsNone(short["witness"])
        self.assertEqual(short["ties"], [])
        one = self.search("Nestorius", ["John1526", "John1526"], questions, max_states=2)
        self.assertEqual(one["witness"], ["suffered(word,divine)"])
        self.assertFalse(one["truncated"])
        for options in ({"max_states": 0}, {"max_states": True}, {"projection": "pooled"}):
            with self.assertRaises(ValueError):
                self.search("Nestorius", self.keys, questions, **options)
        for keys, queries in [(["unknown"], questions), ("431", questions),
                              (self.keys, ["God suffered"]), (self.keys, ["god(icon)"])]:
            with self.assertRaises(ValueError):
                self.search("Nestorius", keys, queries)
