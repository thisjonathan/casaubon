import unittest
from unittest.mock import patch

from casaubon import provenance
from casaubon.corpus import Rule


class ProvenanceContractTests(unittest.TestCase):
    def test_shared_subproof_requires_the_same_premise_witnesses(self):
        title = "theotokos(mary)"
        birth = "born(word,mary,human)"
        child = "born(child,mary,human)"
        # A hypothetical second title rule moves the birth proof to another slot.
        trial = Rule(("god(word)", birth), title, "Hypothetical reversed premises")
        with patch.dict(provenance.RULES, trial=trial):
            report = provenance.explore(
                title, ("431",), {"sameperson(child,word)": "trial"}, limit=4
            )

        # Each rule can use 431 or the local identity grant, in that order.
        # Trees 0 and 3 differ on identity but share the child's birth grant.
        rows = provenance.compare_proofs(report, title, 0, 3)["rows"]

        def relations(claim):
            return [row["relation"] for row in rows if row["claim"] == claim]

        self.assertEqual(relations(birth), ["left only", "right only"])
        self.assertEqual(relations(child), ["shared elsewhere", "shared elsewhere"])
