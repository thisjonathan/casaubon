from copy import deepcopy
import unittest
from unittest.mock import patch

from casaubon import provenance


class SignedTreeTests(unittest.TestCase):
    def test_positive_tree_cannot_witness_denial(self):
        self.assertTrue(hasattr(provenance, "verify_tree"))
        docs = ("325", "Arius")
        positive = "priorabsence(word)"
        denial = "!" + positive
        report = provenance.explore(denial, docs, limit=1)
        counts = {denial: 1, positive: 1}
        self.assertEqual(provenance.proof_counts(report), counts)
        for sign in counts:
            tree, = report["signs"][sign]["proofs"]
            provenance.verify_tree(tree, sign, report["graph"], docs)

        report["signs"][denial]["proofs"][0] = deepcopy(
            report["signs"][positive]["proofs"][0])
        self.assertEqual(provenance.proof_counts(report), counts)
        with self.assertRaises(ValueError):
            provenance.verify_tree(report["signs"][denial]["proofs"][0],
                                   denial, report["graph"], docs)

    def test_derived_signs_require_their_own_rules_and_origins(self):
        self.assertTrue(hasattr(provenance, "verify_tree"))
        docs = ("1439",)
        local = {"soleorigin(spirit,father)": "A, turn 2"}
        query = "proceeds(spirit,word)"
        report = provenance.explore(query, docs, local, limit=1)
        for sign, other, fields in (
            (query, "solenotson", ("document", "locator", "url")),
            ("!" + query, "jointson", ("local",)),
        ):
            tree, = report["signs"][sign]["proofs"]
            graph = report["graph"]
            provenance.verify_tree(tree, sign, graph, docs, local)
            missing_docs, missing_local = ((), local) if sign == query else (docs, {})
            with self.assertRaises(ValueError):
                provenance.verify_tree(tree, sign, graph, missing_docs, missing_local)
            with self.assertRaises(ValueError):
                provenance.verify_tree(dict(tree, premises=[]), sign, graph, docs, local)
            for choice in (False, True, -1, 1, 0.0, "0"):
                with self.subTest(sign=sign, choice=choice), self.assertRaises(ValueError):
                    provenance.verify_tree(dict(tree, choice=choice), sign, graph, docs, local)
            child, = tree["premises"]
            bad_tree = dict(tree, premises=[dict(child, choice=False)])
            with self.assertRaises(ValueError):
                provenance.verify_tree(bad_tree, sign, graph, docs, local)
            leaf = child["claim"]
            for key, value in (("rule", other), ("reason", "invented"), ("premises", [])):
                bad = deepcopy(graph)
                bad[sign][0][key] = value
                with self.subTest(sign=sign, key=key), self.assertRaises(ValueError):
                    provenance.verify_tree(tree, sign, bad, docs, local)
            for field in fields:
                bad = deepcopy(graph)
                bad[leaf][0][field] = "forged"
                with self.subTest(sign=sign, field=field), self.assertRaises(ValueError):
                    provenance.verify_tree(tree, sign, bad, docs, local)

    def test_ordered_premises_even_when_graph_and_tree_agree(self):
        self.assertTrue(hasattr(provenance, "verify_tree"))
        docs = ("431",)
        sign = "theotokos(mary)"
        report = provenance.explore(sign, docs)
        tree, = report["signs"][sign]["proofs"]
        graph = report["graph"]
        provenance.verify_tree(tree, sign, graph, docs)
        tree["premises"].reverse()
        with self.assertRaises(ValueError):
            provenance.verify_tree(tree, sign, graph, docs)
        graph[sign][0]["premises"].reverse()
        with self.assertRaises(ValueError):
            provenance.verify_tree(tree, sign, graph, docs)

    def test_truncated_nonzero_choice_without_expansion(self):
        self.assertTrue(hasattr(provenance, "verify_tree"))
        docs = ("325", "Arius")
        sign = "priorabsence(word)"
        local = {sign: "A, turn 2"}
        report = provenance.explore("!" + sign, docs, local, limit=1)
        self.assertTrue(report["signs"][sign]["truncated"])
        full = provenance.explore(sign, docs, local, limit=2)
        second = full["signs"][sign]["proofs"][1]
        self.assertEqual(second["choice"], 1)
        before = deepcopy((report, second, local))
        with patch.object(provenance, "explore", side_effect=AssertionError), \
                patch.object(provenance, "_trees", side_effect=AssertionError):
            graph = report["graph"]
            provenance.verify_tree(report["signs"][sign]["proofs"][0], sign, graph, docs, local)
            provenance.verify_tree(second, sign, graph, docs, local)
            swapped = deepcopy(graph)
            swapped[sign].reverse()
            with self.assertRaises(ValueError):
                provenance.verify_tree(second, sign, swapped, docs, local)
        self.assertEqual((report, second, local), before)
