import inspect
import unittest

from casaubon import compare


class LeoMatrixTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)

    def test_suffering_in_each_fragment_and_the_pool(self):
        docs = ["Leo28", "Cyril12", "553"]
        claim = "suffered(word,human)"
        full = {"documents": docs, "rows": [
            {"claim": claim, "statuses": ["supported"] * 3, "pooled": "supported"}
        ]}
        self.assertEqual(compare.matrix(docs, [claim]), full)
        self.assertEqual(compare.matrix(docs, [claim], projection="closure"), full)
        for view, statuses, pooled in [
            ("direct", ["open", "supported", "open"], "supported"),
            ("additional", ["supported", "open", "supported"], "open"),
        ]:
            with self.subTest(view=view):
                result = compare.matrix(docs, [claim], projection=view)
                self.assertEqual(result["rows"], [
                    {"claim": claim, "statuses": statuses, "pooled": pooled}
                ])
        # Without Cyril's direct grant the pool still infers suffering.
        pair = compare.matrix(["Leo28", "553"], [claim], projection="additional")
        self.assertEqual(pair["rows"][0]["pooled"], "supported")

    def test_signed_queries_and_repeated_selectors(self):
        docs = ["553", "Cyril12", "553"]
        claims = ["!suffered(word, human)", "count(subjects,two)",
                  "!count(subjects,two)", "!suffered(word,human)"]
        negative = {"claim": claims[3], "statuses": ["opposed", "open", "opposed"],
                    "pooled": "open"}
        result = compare.matrix(docs, claims, projection="additional")
        self.assertEqual(result, {"documents": docs, "rows": [
            negative,
            {"claim": claims[1], "statuses": ["opposed", "open", "opposed"], "pooled": "opposed"},
            {"claim": claims[2], "statuses": ["supported", "open", "supported"], "pooled": "supported"},
            negative,
        ]})
        direct = compare.matrix(docs, claims, projection="direct")["rows"]
        self.assertEqual(direct[0]["statuses"], ["open", "opposed", "open"])
        self.assertEqual(direct[1]["statuses"], ["open"] * 3)

    def test_invalid_projection_and_selectors(self):
        with self.assertRaises(ValueError):
            compare.matrix(["Leo28"], ["suffered(word,human)"], projection="unknown")
        for docs, claims in [([], ["union"]), (["missing"], ["union"]),
                             (["Leo28"], []), (["Leo28"], ["god(icon)"])]:
            with self.subTest(docs=docs, claims=claims), self.assertRaises(ValueError):
                compare.matrix(docs, claims, projection="direct")
