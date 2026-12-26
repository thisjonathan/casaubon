import inspect
import unittest

from casaubon import compare
from casaubon.registry import DOCS


class LeoDiscriminationTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(compare, "distinguish_documents", None)))
        self.search = compare.distinguish_documents
        self.keys = list(DOCS)
        self.questions = ["crucified(word,human)", "suffered(word,human)",
                          "suffered(word,divine)", "theotokos(mary)", "count(subjects,two)"]

    def test_minimum_questions_by_projection(self):
        cross, suffering, _, title, count = self.questions
        cyril = ["Cyril12"]
        for view, ties, checked, sets in [
            ("closure", cyril, 16, [[cross, title], [cross, count], [suffering, title]]),
            ("direct", [], 15, [[cross, suffering, title]]),
            ("additional", [], 7, [[suffering, count]]),
            ("enabled", cyril, 7, [[suffering, title], [suffering, count]]),
        ]:
            with self.subTest(view=view):
                result = self.search("Leo28", self.keys, self.questions, projection=view,
                                     max_checks=checked)
                self.assertEqual(result["ties"], ties)
                self.assertEqual(result["minimum_sets"], sets)
                self.assertEqual(result["minimum"], len(sets[0]))
                self.assertEqual(result["checked"], checked)
                self.assertFalse(result["truncated"])

    def test_title_resolves_the_council_tie(self):
        cross, _, _, title, _ = self.questions
        single = self.search("Leo28", self.keys, [cross])
        self.assertEqual(single["ties"], ["Cyril12", "553"])
        pair = self.search("Leo28", self.keys, [cross, title])
        self.assertEqual(pair["ties"], ["Cyril12"])
        self.assertEqual(pair["minimum_sets"], [[cross, title]])
        selected = self.search("Leo28", ["553", "Leo28", "553", "Cyril12"],
                               ["!" + cross, cross], max_size=0)
        self.assertEqual(selected["ties"], ["553", "Cyril12"])
        self.assertEqual(selected["minimum_sets"], [[]])
        self.assertEqual(selected["minimum"], 0)
        self.assertFalse(selected["truncated"])
        self.assertEqual(self.search("Leo28", ["553"], self.questions)["minimum_sets"],
                         [[title], [self.questions[-1]]])

    def test_search_limits_leave_ties_exact(self):
        # Check nine finds the first pair but leaves other pairs untested.
        for options, checked in ((dict(max_checks=6), 6), (dict(max_size=1), 6),
                                 (dict(max_checks=9), 9)):
            with self.subTest(options=options):
                result = self.search("Leo28", self.keys, self.questions, **options)
                self.assertEqual(result["ties"], ["Cyril12"])
                self.assertTrue(result["truncated"])
                self.assertEqual(result["checked"], checked)
                self.assertIsNone(result["minimum"])
                self.assertEqual(result["minimum_sets"], [])
        for keys in ([], "553", ["unknown"]):
            with self.subTest(keys=keys), self.assertRaises(ValueError):
                self.search("Leo28", keys, self.questions)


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
