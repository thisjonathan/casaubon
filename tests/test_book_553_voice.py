import inspect
import unittest

from casaubon import compare
from casaubon.provenance import build_graph


class ConstantinopleMatrixTests(unittest.TestCase):
    def setUp(self):
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)

    def projected(self, docs, claims, view):
        try:
            return compare.matrix(docs, claims, projection=view)
        except ValueError as error:
            self.fail(f"matrix rejected projection={view!r}: {error}")

    def test_title_by_sign_and_evidence(self):
        docs = ["553", "451", "Cyril12", "553"]
        title = "theotokos(mary)"
        claims = [title, "!" + title, title]
        for view, positive, negative, pooled, opposite in [
            ("closure", ["supported", "supported", "open", "supported"],
             ["opposed", "opposed", "open", "opposed"], "supported", "opposed"),
            ("direct", ["supported", "open", "open", "supported"],
             ["opposed", "open", "open", "opposed"], "supported", "opposed"),
            ("additional", ["open", "supported", "open", "open"],
             ["open", "opposed", "open", "open"], "open", "open"),
            ("enabled", ["supported", "supported", "open", "supported"],
             ["opposed", "opposed", "open", "opposed"], "supported", "opposed"),
        ]:
            with self.subTest(view=view):
                row = {"claim": title, "statuses": positive, "pooled": pooled}
                expected = {"documents": docs, "rows": [
                    row, {"claim": "!" + title, "statuses": negative, "pooled": opposite}, row,
                ]}
                self.assertEqual(self.projected(docs, claims, view), expected)
                if view == "closure":
                    self.assertEqual(compare.matrix(docs, claims), expected)

    def test_cross_keeps_an_alternative_proof_without_reclosing_grants(self):
        docs = ["Cyril12", "553"]
        suffering = "suffered(word,human)"
        cross = "crucified(word,human)"
        steps = build_graph(["Cyril12"])[suffering]
        self.assertTrue(any(step.get("document") == "Cyril12" for step in steps))
        self.assertTrue(any(step.get("rule") == "cross" and step["premises"] == [cross]
                            for step in steps))
        # Reclosing direct grants would turn 553's OPEN on suffering into support.
        for view, statuses, pooled, crucified in [
            ("direct", ["supported", "open"], "supported", "supported"),
            ("additional", ["open", "supported"], "open", "open"),
            ("enabled", ["supported", "supported"], "supported", "open"),
        ]:
            with self.subTest(view=view):
                result = self.projected(docs, [suffering, cross], view)
                self.assertEqual(result["rows"], [
                    {"claim": suffering, "statuses": statuses, "pooled": pooled},
                    {"claim": cross, "statuses": [crucified] * 2, "pooled": crucified},
                ])
