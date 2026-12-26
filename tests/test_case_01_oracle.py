"""Check the witnesses behind the Nicaea verdicts in their original scopes."""
import unittest

from casaubon import certify, dialogue
from casaubon.registry import SOURCES


class NicaeaOracleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = SOURCES / "01-nicaea" / "dialogue.txt"
        rows = dialogue.replay(path, quiet=True).samples
        _, cls.answers = certify.session_trace(rows)

    def begetting_attribution(self, answer):
        # Lemma names are local to the grants of this answer.
        query = "begotten(word,father)"
        self.assertEqual((answer.query, answer.verdict, answer.assumptions),
                         (query, "supported", ()))
        self.assertEqual((answer.left, answer.right), ("proof-1", "absent-2"))
        proof, absence = answer.lemmas
        self.assertEqual((proof.name, proof.literal, proof.premises), (answer.left, query, ()))
        self.assertEqual(absence, certify.LemmaTrace(answer.right, "!" + query, None,
                                                    excluded=("given",)))
        return answer.documents, proof.constructor, proof.grant

    def test_same_local_roots_have_distinct_sources(self):
        reader, defender = self.answers[:2]
        self.assertEqual(reader.note, "01-nicaea/dialogue.txt line 5, Reader")
        self.assertEqual(defender.note, "01-nicaea/dialogue.txt line 6, Defender")
        self.assertNotEqual(reader.scope, defender.scope)
        self.assertEqual(self.begetting_attribution(reader),
                         (("Arius",), "from-Arius-3", "read-Arius"))
        self.assertEqual(self.begetting_attribution(defender),
                         (("325",), "from-325-1", "read-325"))

    def test_381_preserves_verdict_but_fails_nicene_attribution(self):
        def trial(book):
            rows = dialogue.run([f"Defender uses {book}", "Defender ? begotten(word,father)"],
                                quiet=True).samples
            _, (answer,) = certify.session_trace(rows)
            return self.begetting_attribution(answer)

        original = self.begetting_attribution(self.answers[1])
        self.assertEqual(trial("325"), original)
        substitute = trial("381")
        self.assertEqual(substitute, (("381",), "from-381-1", "read-381"))
        self.assertNotEqual(substitute, original)

    def test_pooled_two_wills_eliminates_every_last_step(self):
        answer = self.answers[7]
        self.assertEqual(answer.note, "01-nicaea/dialogue.txt line 13, Reader & Defender")
        self.assertEqual((answer.documents, answer.assumptions), (("325", "Arius"), ()))
        query = "count(naturalwills,two)"
        self.assertEqual((answer.query, answer.verdict), (query, "open"))
        self.assertEqual((answer.left, answer.right), ("absent-3", "absent-6"))
        self.assertEqual(answer.lemmas, (
            certify.LemmaTrace(answer.left, query, None,
                               excluded=("given", "from-681-7", "from-2014-6")),
            certify.LemmaTrace("absent-4", "count(naturalwills,one)", None,
                               excluded=("given",)),
            certify.LemmaTrace("absent-5", "count(naturalwills,three)", None,
                               excluded=("given",)),
            certify.LemmaTrace(answer.right, "!" + query, None, excluded=("given",),
                               blocked=(("rule-naturalwillsOneExcludesTwo", "absent-4"),
                                        ("rule-naturalwillsThreeExcludesTwo", "absent-5"))),
        ))
