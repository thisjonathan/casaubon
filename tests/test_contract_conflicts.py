"""Fixed hypothetical grants participate in the protected pool."""
import unittest

from casaubon import conflicts


class ConflictContractTests(unittest.TestCase):
    def test_protected_document_clashes_with_fixed_trial(self):
        self.assertTrue(hasattr(conflicts, "repairs"))
        report = conflicts.repairs(
            docs=["325", "Arius"],
            protected=["325"],
            assumptions=[("Trial", "created(word)")],
            max_checks=1,
        )

        # Dropping Arius removes prior absence, but 325 still denies creation.
        self.assertEqual(report["baseline"], ["created(word)", "priorabsence(word)"])
        self.assertEqual(report["unavoidable"], ["created(word)"])
        self.assertEqual(report["repairs"], [])
        self.assertEqual(report["checked"], 0)
        self.assertFalse(report["truncated"])
