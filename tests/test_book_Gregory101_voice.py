import unittest

from casaubon import compare


class GregoryMatrixTests(unittest.TestCase):
    def test_suffering_by_grant_alone_by_both_routes_and_by_inference_alone(self):
        docs = ["Gregory101", "Cyril12", "Leo28"]
        claim = "suffered(word,human)"
        default = compare.matrix(docs, [claim])
        # Only Cyril both grants suffering and supplies crucifixion for cross.
        # In the pool, a direct grant removes suffering from additional signs
        # while leaving the rule enabled.
        for view, statuses, pooled in [
            ("closure", ["supported", "supported", "supported"], "supported"),
            ("direct", ["supported", "supported", "open"], "supported"),
            ("additional", ["open", "open", "supported"], "open"),
            ("enabled", ["open", "supported", "supported"], "supported"),
        ]:
            with self.subTest(projection=view):
                result = compare.matrix(docs, [claim], projection=view)
                self.assertEqual(result["rows"], [
                    {"claim": claim, "statuses": statuses, "pooled": pooled},
                ])
                if view == "closure":
                    self.assertEqual(default, result)
