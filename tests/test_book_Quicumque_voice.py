"""What can the creed change when the pool already proves all its grants?"""
import inspect
import unittest

from casaubon import compare, dialogue


class QuicumqueVoiceTests(unittest.TestCase):
    def test_equal_closures_leave_different_procession_claims_additional(self):
        self.assertTrue(callable(getattr(compare, "matrix", None)))
        self.assertIn("projection", inspect.signature(compare.matrix).parameters)
        base = ["382", "Augustine5"]
        questions = ["proceeds(spirit,father)", "proceeds(spirit,word)",
                     "created(spirit)", "soleorigin(spirit,father)"]
        baseline = set(dialogue.close(base))

        # 382 already denies creation. Augustine's joint origin enables both
        # attributions and the denial of sole origin in every pool.
        for extra, direct, additional in (
            ([], ["open", "open"], ["supported", "supported"]),
            (["John1526"], ["supported", "open"], ["open", "supported"]),
            (["Quicumque"], ["supported", "supported"], ["open", "open"]),
        ):
            with self.subTest(extra=extra):
                docs = base + extra
                self.assertEqual(set(dialogue.close(docs)), baseline)
                full = compare.matrix(docs, questions)
                self.assertEqual(full, compare.matrix(docs, questions, projection="closure"))
                self.assertEqual([row["pooled"] for row in full["rows"]],
                                 ["supported", "supported", "opposed", "opposed"])
                for view, expected in (
                    ("direct", direct + ["opposed", "open"]),
                    ("additional", additional + ["open", "opposed"]),
                    ("enabled", ["supported", "supported", "open", "opposed"]),
                ):
                    rows = compare.matrix(docs, questions, projection=view)["rows"]
                    self.assertEqual([row["pooled"] for row in rows], expected, view)
