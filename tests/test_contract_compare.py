import unittest

from casaubon.compare import compare
from casaubon.dialogue import Speaker


class CompareContractTests(unittest.TestCase):
    def test_pooled_conflicts_include_a_clash_already_on_either_side(self):
        claim = "priorabsence(word)"
        reader = Speaker(books=("325", "Arius"))
        for left, right, statuses in (
            (reader, "381", ("both", "open")),
            ("381", reader, ("open", "both")),
        ):
            with self.subTest(left=left, right=right):
                result = compare(left, right, claim)
                query = result["query"]
                self.assertEqual((query["left"], query["right"]), statuses)
                self.assertEqual(query["pooled"], "both")
                self.assertEqual(result["conflicts"], [[claim, "!" + claim]])
