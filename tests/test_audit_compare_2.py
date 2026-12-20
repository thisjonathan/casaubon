from copy import deepcopy
import unittest

from casaubon import compare
from casaubon.dialogue import Speaker


class PooledProofTests(unittest.TestCase):
    def test_distributed_title(self):
        self.assertTrue(hasattr(compare, "pooled_proof"))
        explain = compare.pooled_proof
        child = "born(child,mary,human)"
        identity = "sameperson(child,word)"
        god = "god(word)"
        birth = "born(word,mary,human)"
        title = "theotokos(mary)"
        a = Speaker(claims={child: "trial", god: "trial"})
        b = Speaker(claims={identity: "trial", god: "trial"})
        original = deepcopy((a, b))
        baseline = compare.compare(a, b, title)
        self.assertEqual(baseline["common"], [god])
        self.assertEqual(baseline["new"], [birth, title])
        self.assertEqual(baseline["query"], dict(claim=title, left="open", right="open",
                                                 pooled="supported"))
        for left, right, child_side, identity_side in (
            (a, b, "left", "right"), (b, a, "right", "left"),
        ):
            with self.subTest(child_side=child_side):
                proof = explain(left, right, title)
                self.assertEqual(proof["status"], "supported")
                steps = proof["steps"]
                self.assertEqual([s["claim"] for s in steps], [title, birth, identity, child, god])
                self.assertEqual([s["origin"].split(" · ")[0] for s in steps[:2]],
                                 ["title", "birth"])
                self.assertEqual(steps[:2], [{"claim": p, **baseline["pooled"][p]}
                                             for p in (title, birth)])
                self.assertEqual(steps[2:], [
                    dict(claim=identity, origin="trial", premises=[], suppliers=[identity_side]),
                    dict(claim=child, origin="trial", premises=[], suppliers=[child_side]),
                    dict(claim=god, origin="trial", premises=[], suppliers=["left", "right"]),
                ])
        self.assertIsNone(explain(a, Speaker(claims={god: "trial"}), title))
        self.assertIsNone(explain(a, b, god))
        self.assertIsNone(explain(a, b, "!" + title))
        self.assertEqual((a, b), original)
        self.assertEqual(compare.compare(a, b, title), baseline)
        self.assertEqual(compare.proof_diff(a, b, title)["rows"], [])

    def test_new_denial_in_conflict(self):
        self.assertTrue(hasattr(compare, "pooled_proof"))
        left = Speaker(claims={"requires(intellect)": "trial", "healed(intellect)": "trial"})
        right = Speaker(claims={"!mind(word)": "trial"})
        proof = compare.pooled_proof(left, right, "!healed(intellect)")
        self.assertEqual(proof["status"], "both")
        self.assertEqual([(s["claim"], s.get("suppliers")) for s in proof["steps"]],
                         [("!healed(intellect)", None), ("requires(intellect)", ["left"]),
                          ("!mind(word)", ["right"])])
        self.assertIsNone(compare.pooled_proof(left, right, "healed(intellect)"))
