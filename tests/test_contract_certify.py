"""Check the signed obligations exposed by certificate traces."""
import unittest

from casaubon import certify


class CertifyContractTests(unittest.TestCase):
    def test_open_trace_distinguishes_absence_of_each_sign(self):
        self.assertTrue(hasattr(certify, "session_trace"))
        # Case 07, line 11. B counts personal wills with only 681 in scope.
        query = "count(personalwills,one)"
        row = (("681",), (), query, "open", "B asks about one personal will")
        _, (answer,) = certify.session_trace([row])
        steps = {step.name: step for step in answer.lemmas}
        left, right = steps[answer.left], steps[answer.right]

        self.assertIsNone(left.constructor)
        self.assertIsNone(right.constructor)
        self.assertEqual(left.literal, query)
        self.assertEqual(right.literal, "!" + query)
