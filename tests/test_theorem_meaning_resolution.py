"""When can the two counts behind 'one will' share an answer?"""
from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import DOCS, close, elaborate, status


ROOT = Path(__file__).resolve().parents[1]


class MeaningResolutionTests(unittest.TestCase):
    def test_document_boundary_and_local_objection(self):
        questions = tuple(elaborate("one will", {"will": sense})
                          for sense in ("natural", "personal"))
        self.assertEqual(questions, ("count(naturalwills,one)", "count(personalwills,one)"))
        # Vary both witnesses with and without every other book present.
        others = tuple(key for key in DOCS if key not in ("681", "2014"))
        for background, council, cairo in product(((), others), (False, True), (False, True)):
            books = background + ("681",) * council + ("2014",) * cairo
            known = close(books)
            natural, personal = (status(known, p) for p in questions)
            self.assertEqual(natural == personal, not (council or cairo))
            self.assertEqual(natural, "opposed" if council or cairo else "open")
            self.assertEqual(personal, "supported" if cairo else "open")

        # One speaker, unchanged books. A local count supplies the missing denial.
        amended = close(("681",), {"count(personalwills,two)": "A"})
        self.assertEqual(tuple(status(amended, p) for p in questions), ("opposed", "opposed"))

    def test_certificate_and_article(self):
        module = ROOT / "agda/Interpretations.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        entry = ROOT / "agda/All.agda"
        for path in (module, guide, entry):
            self.assertTrue(path.is_file())
        _, marker, body = module.read_text(encoding="utf-8").partition(
            "module MeaningResolution where")
        self.assertTrue(marker, "missing typed reading comparison")
        article = guide.read_text(encoding="utf-8")
        for name in ("councilSplit", "invariant", "documentBoundary"):
            self.assertIn(f"\n  {name} :", body)
            self.assertIn(f"`MeaningResolution.{name}`", article)
        self.assertIn("open Interpretations.MeaningResolution", entry.read_text(encoding="utf-8"))
