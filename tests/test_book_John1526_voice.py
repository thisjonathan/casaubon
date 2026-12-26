"""Which procession questions distinguish John from the creed and Augustine?"""
import unittest

from casaubon import compare


class John1526VoiceTests(unittest.TestCase):
    def test_minimum_questions_depend_on_the_grounds_for_procession(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        father, son = "proceeds(spirit,father)", "proceeds(spirit,word)"
        rivals = ["Quicumque", "Augustine5"]
        father_only = ["supported", "open"]
        both_sources = ["supported", "supported"]
        neither = ["open", "open"]

        # The creed grants both relations. Augustine derives both from joint
        # origin, so each direct question separates John from just one rival.
        for view, john, creed, augustine, ties, minima, checks in (
            ("closure", father_only, both_sources, both_sources, [], [[son]], 2),
            ("direct", father_only, both_sources, neither, [], [[father, son]], 4),
            ("additional", neither, neither, both_sources, ["Quicumque"], [[father], [son]], 3),
        ):
            with self.subTest(projection=view):
                result = compare.distinguish_documents(
                    "John1526", rivals, [father, son], projection=view,
                    max_size=2, max_checks=checks, include_verdicts=True,
                )
                self.assertEqual(result["verdicts"], {
                    "John1526": john, "Quicumque": creed, "Augustine5": augustine,
                })
                self.assertEqual(result["ties"], ties)
                self.assertEqual(result["checked"], checks)
                self.assertFalse(result["truncated"])
                self.assertEqual(result["minimum"], len(minima[0]))
                self.assertEqual(result["minimum_sets"], minima)

    def test_inferred_tie_survives_an_incomplete_list_of_minima(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        result = compare.distinguish_documents(
            "John1526", ["Quicumque", "Augustine5"],
            ["proceeds(spirit,father)", "proceeds(spirit,word)"],
            projection="additional", max_size=1, max_checks=2,
        )
        # The first singleton covers Augustine, but the second is still unchecked.
        self.assertEqual(result["checked"], 2)
        self.assertTrue(result["truncated"])
        self.assertEqual(result["ties"], ["Quicumque"])
        self.assertIsNone(result["minimum"])
        self.assertEqual(result["minimum_sets"], [])
