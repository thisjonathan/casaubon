import inspect
import unittest

from casaubon.compare import compare
from casaubon.dialogue import Speaker
from casaubon.registry import DOCS


class DirectOriginsTests(unittest.TestCase):
    def origins(self, left, right, query):
        self.assertIn("direct_origins", inspect.signature(compare).parameters)
        baseline = compare(left, right, query)
        self.assertNotIn("direct_origins", baseline)
        result = compare(left, right, query, direct_origins=True)
        origins = result.pop("direct_origins")
        self.assertEqual(result, baseline)
        return origins

    def test_shared_denial(self):
        claim = "!created(word)"
        nicaea = dict(document="325", locator="Profession §1", url=DOCS["325"].url)
        creed = dict(document="381", locator="Exposition of the 150, Son", url=DOCS["381"].url)
        for books, expected in (
            (("325", "381"), [nicaea, creed]),
            (("381", "325"), [creed, nicaea]),
            (("325", "325"), [nicaea]),
            (("325", "Arius"), [nicaea]),
        ):
            with self.subTest(books=books):
                view = self.origins(Speaker(books=books), Speaker(), claim)
                self.assertEqual(view["left"][claim], expected)
                self.assertEqual(view["pooled"][claim], expected)
                self.assertEqual(view["right"], {})

        view = self.origins("325", Speaker(books=("381", "325")), claim)
        self.assertEqual(view["left"][claim], [nicaea])
        self.assertEqual(view["right"][claim], [creed, nicaea])
        self.assertEqual(view["pooled"][claim], [nicaea, creed])

    def test_only_documents_even_with_new_inference_and_conflict(self):
        title = "theotokos(mary)"
        left = Speaker(books=("325",), claims={"born(child,mary,human)": "A", "!" + title: "A"})
        right = Speaker(books=("Arius",), claims={"sameperson(child,word)": "B"})
        baseline = compare(left, right, title)
        self.assertIn(title, baseline["new"])
        self.assertIn([title, "!" + title], baseline["conflicts"])
        self.assertIn("begotten(word,father)", baseline["common"])
        view = self.origins(left, right, title)
        for side, books in (("left", ("325",)), ("right", ("Arius",)), ("pooled", ("325", "Arius"))):
            self.assertEqual(set(view[side]), {p for book in books for p in DOCS[book].claims})
