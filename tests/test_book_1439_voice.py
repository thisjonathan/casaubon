"""How close is the Quicumque to Florence on procession and its count?"""
import unittest

from casaubon import compare


class FlorenceVoiceTests(unittest.TestCase):
    def test_agreement_on_the_father_hides_opposite_routes(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        rivals = ["John1526", "Quicumque", "Augustine5"]
        father = "proceeds(spirit,father)"

        # John and the Quicumque grant what Florence and Augustine infer
        # by jointfather. Only closure leaves no rival to separate.
        for projection, inferred, granted, ties, minima in (
            ("closure", "supported", "supported", rivals, [[]]),
            ("direct", "open", "supported", ["Augustine5"], [[father]]),
            ("additional", "supported", "open", ["Augustine5"], [[father]]),
        ):
            with self.subTest(projection=projection):
                result = compare.distinguish_documents(
                    "1439", rivals, [father], projection=projection,
                    max_size=1, max_checks=2, include_verdicts=True,
                )
                self.assertEqual(result["verdicts"], {
                    "1439": [inferred], "Augustine5": [inferred],
                    "John1526": [granted], "Quicumque": [granted],
                })
                self.assertEqual(result["ties"], ties)
                self.assertFalse(result["truncated"])
                self.assertEqual(result["minimum"], len(minima[0]))
                self.assertEqual(result["minimum_sets"], minima)

    def test_nearest_rival_changes_while_augustine_stays_tied(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        rivals = ["John1526", "Quicumque", "Augustine5"]
        son = "proceeds(spirit,word)"
        one, two = "count(principles,one)", "count(principles,two)"

        # Florence derives the Son's participation and the denial of two
        # principles. The Quicumque grants participation and leaves both
        # counts open. Augustine shares Florence's grants at another locator.
        for projection, answers, nearest, distance, minima, checks in (
            ("closure", ["supported", "supported", "opposed"],
             ["Quicumque"], 2, [[one], [two]], 4),
            ("direct", ["open", "supported", "open"],
             ["John1526"], 1, [[one]], 3),
            ("additional", ["supported", "open", "opposed"],
             ["John1526", "Quicumque"], 2, [[son], [two]], 3),
        ):
            with self.subTest(projection=projection):
                result = compare.distinguish_documents(
                    "1439", rivals, [son, one, two], projection=projection,
                    max_size=1, max_checks=checks, include_verdicts=True,
                )
                self.assertEqual(result["verdicts"]["1439"], answers)
                self.assertEqual(result["verdicts"]["Augustine5"], answers)
                self.assertEqual(result["ties"], ["Augustine5"])
                self.assertEqual(result["nearest"], nearest)
                self.assertEqual(result["distance"], distance)
                self.assertEqual(result["checked"], checks)
                self.assertFalse(result["truncated"])
                self.assertEqual(result["minimum"], 1)
                self.assertEqual(result["minimum_sets"], minima)
