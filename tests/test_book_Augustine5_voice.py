"""What does the Quicumque add to Augustine and Florence on procession?"""
import inspect
import unittest

from casaubon import compare


class AugustineMatrixTests(unittest.TestCase):
    def test_creed_grants_the_sons_participation_but_leaves_the_count_open(self):
        self.assertTrue(callable(getattr(compare, "matrix", None)))
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)
        docs = ["Augustine5", "1439", "Quicumque"]
        son = "proceeds(spirit,word)"
        two = "count(principles,two)"
        questions = [son, two]

        # Joint origin supplies the Son via jointson. The separate count
        # of one principle supplies the denial of two.
        pair = compare.matrix(docs[:2], questions, projection="additional")
        self.assertEqual([row["pooled"] for row in pair["rows"]], ["supported", "opposed"])

        # The creed makes only the first conclusion direct in the pool.
        # Its rule remains enabled even when the conclusion ceases to be additional.
        for view, participation, pooled_son, count, pooled_two in (
            ("closure", ["supported"] * 3, "supported", ["opposed", "opposed", "open"], "opposed"),
            ("direct", ["open", "open", "supported"], "supported", ["open"] * 3, "open"),
            ("additional", ["supported", "supported", "open"], "open",
             ["opposed", "opposed", "open"], "opposed"),
            ("enabled", ["supported", "supported", "open"], "supported",
             ["opposed", "opposed", "open"], "opposed"),
        ):
            with self.subTest(projection=view):
                expected = {"documents": docs, "rows": [
                    {"claim": son, "statuses": participation, "pooled": pooled_son},
                    {"claim": two, "statuses": count, "pooled": pooled_two},
                ]}
                self.assertEqual(compare.matrix(docs, questions, projection=view), expected)
                if view == "closure":
                    self.assertEqual(compare.matrix(docs, questions), expected)
