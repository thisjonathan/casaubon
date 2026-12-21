"""Check Chalcedon's direct proof roots against the passage order."""
import json
import unittest

from casaubon import certify
from casaubon.registry import SOURCES


class Book451CertificateTests(unittest.TestCase):
    def roots(self, documents, query, verdict):
        row = (documents, (), query, verdict, "Chalcedon")
        _, answers = certify.session_trace([row])
        self.assertEqual(len(answers), 1)
        answer = answers[0]
        self.assertEqual(answer.documents, documents)
        self.assertEqual(answer.assumptions, ())
        self.assertEqual(answer.query, query)
        self.assertEqual(answer.verdict, verdict)
        lemmas = {step.name: step for step in answer.lemmas}
        left, right = lemmas[answer.left], lemmas[answer.right]
        self.assertEqual(left.literal, query)
        self.assertEqual(right.literal, query[1:] if query.startswith("!") else "!" + query)
        return left, right

    def test_passage_grants_with_and_without_book(self):
        path = SOURCES / "05-chalcedon" / "case.json"
        passages = json.loads(path.read_text(encoding="utf-8"))["documents"]["451"]["passages"]
        grants = [literal for passage in passages.values() for literal in passage]
        self.assertEqual(len(grants), 14)
        self.assertEqual(len(set(grants)), 14)
        self.assertEqual(sum(not q.startswith("!") for q in grants), 9)
        self.assertEqual(sum(q.startswith("!") for q in grants), 5)

        for index, query in enumerate(grants, 1):
            with self.subTest(query=query, book=True):
                proof, opposite = self.roots(("451",), query, "supported")
                self.assertEqual(proof.constructor, f"from-451-{index}")
                self.assertEqual(proof.grant, "read-451")
                self.assertEqual(proof.premises, ())
                self.assertIsNone(opposite.constructor)
            with self.subTest(query=query, book=False):
                for root in self.roots((), query, "open"):
                    self.assertIsNone(root.constructor)
                    self.assertIsNone(root.grant)
                    self.assertIn("given", root.excluded)

    def test_denial_of_division_requires_its_book_in_this_context(self):
        denial, absence = self.roots(("451",), "!divided", "supported")
        self.assertEqual(denial.constructor, "from-451-13")
        self.assertEqual(denial.grant, "read-451")
        self.assertEqual(absence.literal, "divided")
        self.assertIsNone(absence.constructor)

        missing, opposite = self.roots((), "!divided", "open")
        self.assertIn("from-451-13", missing.excluded)
        self.assertIsNone(missing.constructor)
        self.assertIsNone(opposite.constructor)
