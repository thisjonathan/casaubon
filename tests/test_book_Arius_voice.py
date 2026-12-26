"""What can the registered phrase readings tell us about Arius?"""
import unittest

from casaubon import compare, dialogue
from casaubon.language import parse_phrase


class AriusVoiceTests(unittest.TestCase):
    def setUp(self):
        self.questions = [str(q) for phrase in dialogue.PHRASES
                          for q in parse_phrase(phrase).readings.values()]
        self.keys = list(dialogue.DOCS)

    def test_prior_absence_breaks_the_all_open_tie(self):
        result = compare.distinguish("Arius", self.questions)
        self.assertEqual(result["ties"], [
            "325", "381", "1994", "787", "1439", "John1526", "Quicumque", "Augustine5",
        ])
        self.assertEqual(result["nearest"], ["Nestorius", "Cyril12", "Leo28", "Vincent14"])
        self.assertEqual(result["distance"], 1)
        self.assertTrue(result["truncated"])
        self.assertEqual(result["minimum_sets"], [])
        rows = compare.matrix(["Arius", "325"], self.questions)["rows"]
        self.assertEqual([row["statuses"] for row in rows], [["open", "open"]] * 16)

        # arius-before asserts the proposition that nicaea-before condemns.
        claim = "priorabsence(word)"
        signs = ["!" + claim, claim]
        self.assertEqual(compare.matrix(["Arius", "325"], signs, projection="direct")["rows"], [
            {"claim": signs[0], "statuses": ["opposed", "supported"], "pooled": "both"},
            {"claim": claim, "statuses": ["supported", "opposed"], "pooled": "both"},
        ])
        extended = compare.distinguish("Arius", self.questions + signs)
        self.assertFalse(extended["truncated"])
        self.assertEqual(extended["ties"], [])
        self.assertEqual(extended["nearest"], result["ties"])
        self.assertEqual(extended["distance"], 1)
        self.assertEqual(extended["minimum_sets"], [[claim]])

    def test_first_cover_and_complete_family_have_different_budgets(self):
        # Tert25 and 681 require one choice each. Vincent14, Cyril12 and
        # Nestorius force fusion and the two respects of suffering.
        expected = []
        for essence in ("count(essences,one)", "count(essences,three)"):
            for other in ("count(naturalwills,one)", "count(naturalwills,two)", "count(natures,one)"):
                group = {essence, other, "fusion", "suffered(word,human)", "suffered(word,divine)"}
                expected.append([q for q in dict.fromkeys(self.questions) if q in group])

        def selected(checks, first=False):
            return compare.distinguish_documents("Arius", self.keys, self.questions,
                                                 max_size=5, max_checks=checks, first_only=first)

        full = selected(2380)
        self.assertFalse(full["truncated"])
        self.assertEqual(full["checked"], 2380)
        self.assertEqual(full["minimum_sets"], expected)
        first = selected(1517, first=True)
        self.assertFalse(first["truncated"])
        self.assertEqual(first["minimum_sets"], expected[:1])
        partial = compare.distinguish("Arius", self.questions, max_size=5, max_checks=1517)
        self.assertTrue(partial["truncated"])
        self.assertEqual(partial["minimum_sets"], expected[:1])
        for short in (selected(1516, first=True), selected(1517), selected(2379)):
            self.assertTrue(short["truncated"])
            self.assertEqual(short["ties"], full["ties"])
            self.assertIsNone(short["minimum"])
            self.assertEqual(short["minimum_sets"], [])

        # The state budget counts distinct unions of separated rivals.
        for states, witness in ((85, None), (86, expected[0])):
            result = compare.minimum_witness("Arius", self.keys, self.questions, max_states=states)
            self.assertEqual(result["ties"], full["ties"])
            self.assertEqual(result["truncated"], witness is None)
            self.assertEqual(result["witness"], witness)
