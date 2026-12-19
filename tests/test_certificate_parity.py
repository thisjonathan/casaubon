"""Compare forward verdicts with backward proof generation, without running Agda."""
from itertools import combinations
import unittest

from casaubon import certify, dialogue
from casaubon.corpus import DOCS, RULES


class CertificateParityTests(unittest.TestCase):
    def test_document_contexts(self):
        literals = {p for doc in DOCS.values() for p in doc.claims}
        for rule in RULES.values():
            literals.update(rule.premises)
            literals.add(rule.conclusion)
        atoms = sorted({p.removeprefix("!") for p in literals})
        queries = [q for atom in atoms for q in (atom, "!" + atom)]

        verdicts = set()
        for size in range(3):
            for docs in combinations(sorted(DOCS), size):
                with self.subTest(docs=docs, assumptions=()):
                    known = dialogue.close(docs)
                    samples = []
                    for query in queries:
                        verdict = dialogue.status(known, query)
                        verdicts.add(verdict)
                        samples.append((docs, (), query, verdict, "parity"))

                    # sessions shares one backward scope across this batch and
                    # reports the signed query on a verdict mismatch.
                    emitted = certify.sessions(samples)
                    self.assertEqual(emitted.count(" : Status Grants "), len(queries))

        self.assertEqual(verdicts, {"supported", "opposed", "open", "both"})

    def test_rejects_corrupted_verdict(self):
        docs = ("681",)
        query = "count(naturalwills,one)"
        self.assertEqual(dialogue.status(dialogue.close(docs), query), "opposed")
        with self.assertRaisesRegex(ValueError, "expected 'supported', derived 'opposed'"):
            certify.sessions([(docs, (), query, "supported", "corrupted verdict")])
