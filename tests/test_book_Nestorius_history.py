"""Signed questions about the reply and the grants linked to its excerpts."""
import inspect
import unittest
from dataclasses import replace

from casaubon import catalog, coverage, registry


class NestoriusHistoryTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(hasattr(coverage, "compare_closures"))
        self.assertIn("question", inspect.signature(coverage.compare_closures).parameters)

    def test_reply_and_passion_excerpt(self):
        passages = catalog.load()
        docs = {"Nestorius": registry.DOCS["Nestorius"]}
        baseline = coverage.compare_closures(docs, passages)["Nestorius"]
        self.assertNotIn("question", baseline)
        self.assertEqual(baseline["linked_grants"], ["!suffered(word,divine)"])
        for claim, full, linked in (
            ("christotokos(mary)", "supported", "open"),
            ("!christotokos(mary)", "opposed", "open"),
            ("!suffered(word,divine)", "supported", "supported"),
        ):
            with self.subTest(claim=claim):
                row = coverage.compare_closures(docs, passages, question=claim)["Nestorius"]
                answer = dict(claim=claim, full=full, linked=linked)
                self.assertEqual(row, dict(baseline, question=answer))

    def test_title_requires_both_links_to_the_same_document(self):
        god, birth, title = "god(word)", "born(word,mary,human)", "theotokos(mary)"
        docs = {
            "A": registry.Document("First", "", {god: "§1", birth: "§2"}, "trial"),
            "B": registry.Document("Second", "", {birth: "§1"}, "trial"),
        }
        first = replace(catalog.load()[0], id="divinity", document="A", grants=(god,))
        second = replace(first, id="birth", grants=(birth,))
        for links, expected in (
            ([first], "open"),
            ([second], "open"),
            ([first, second], "supported"),
            ([first, replace(second, document="B")], "open"),
        ):
            with self.subTest(links=[(p.document, p.id) for p in links]):
                rows = coverage.compare_closures(docs, links, question=title)
                self.assertEqual(rows["A"]["question"],
                                 dict(claim=title, full="supported", linked=expected))
                self.assertEqual(rows["B"]["question"],
                                 dict(claim=title, full="open", linked="open"))

    def test_question_requires_a_typed_literal_even_without_documents(self):
        with self.assertRaises(ValueError):
            coverage.compare_closures({}, [], question="christotokos(divine)")
