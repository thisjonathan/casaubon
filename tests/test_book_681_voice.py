"""Which answers depend on a direct grant in the selected fragment?"""
import inspect
import unittest

from casaubon import compare, dialogue
from casaubon.registry import DOCS


class CouncilMatrixTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(compare, "matrix", None)))
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)

    def test_concord_and_one_natural_will(self):
        docs = ["681", "681", "2014"]
        one = "count(naturalwills,one)"
        queries = ["concord", one, "!" + one, "concord"]
        concord = {"claim": "concord", "statuses": ["supported", "supported", "open"],
                   "pooled": "supported"}
        opposed = {"claim": one, "statuses": ["opposed"] * 3, "pooled": "opposed"}
        denial = {"claim": "!" + one, "statuses": ["supported"] * 3, "pooled": "supported"}

        def unanswered(claim):
            return {"claim": claim, "statuses": ["open"] * 3, "pooled": "open"}

        full = {"documents": docs, "rows": [concord, opposed, denial, concord]}
        self.assertEqual(compare.matrix(docs, queries), full)
        self.assertEqual(compare.matrix(docs, queries, projection="closure"), full)
        self.assertEqual(compare.matrix(docs, queries, projection="direct"), {
            "documents": docs, "rows": [concord, unanswered(one), unanswered("!" + one), concord]
        })
        self.assertEqual(compare.matrix(docs, queries, projection="additional"), {
            "documents": docs, "rows": [unanswered("concord"), opposed, denial, unanswered("concord")]
        })

    def test_rederived_title_is_direct_in_1994_and_in_the_pool(self):
        title = "theotokos(mary)"
        # Withhold just the title in a private copy to expose the other proof.
        grants = dict(DOCS["1994"].claims)
        self.assertIn(title, grants)
        del grants[title]
        proof = dialogue.close(local=grants)[title]
        self.assertEqual([p.claim for p in proof.premises], ["born(word,mary,human)", "god(word)"])

        # 431 infers the title. The pool excludes it from closure minus grants
        # because 1994 grants it, even though the rule still applies.
        docs = ["431", "1994"]
        for options, statuses, pooled in [
            ({}, ["supported", "supported"], "supported"),
            ({"projection": "direct"}, ["open", "supported"], "supported"),
            ({"projection": "additional"}, ["supported", "open"], "open"),
        ]:
            with self.subTest(options=options):
                self.assertEqual(compare.matrix(docs, [title], **options)["rows"], [
                    {"claim": title, "statuses": statuses, "pooled": pooled}
                ])
