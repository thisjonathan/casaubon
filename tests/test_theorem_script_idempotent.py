"""Which private conclusions and citations survive a repeated premise or a new book?"""
from pathlib import Path
import unittest

from casaubon.dialogue import Session, close


ROOT = Path(__file__).resolve().parents[1]
BIRTH = "born(child,mary,human)"
TITLE = "theotokos(mary)"
START = [f"A + {BIRTH}", "B + god(word)", "B + sameperson(child,word)"]


def observe(extra):
    session = Session()
    for move in START + extra:
        session.turn(move)
    answers, closures = [], []
    for name in ("A", "B", "A&B"):
        session.turn(f"{name} ? {TITLE}")
        answers.append(session.samples[-1][3])
        closures.append(close(*session.context(name.split("&"))))
    return answers, closures


class ScriptIdempotenceTests(unittest.TestCase):
    def test_letters_and_attribution(self):
        suffering = "suffered(word,human)"
        cross = "crucified(word,human)"
        session = Session()
        for books in ("Leo28", "Leo28 Cyril12", "Cyril12"):
            session.turn(f"B uses {books}")
            session.turn(f"B ? {suffering}")
            context = session.context(["B"])
            self.assertEqual(context, (tuple(books.split()), {}))
            known = close(*context)
            self.assertEqual(set(known), {cross, suffering})
            self.assertEqual(session.samples[-1][3], "supported")
            proof = known[suffering]
            if books == "Leo28":
                self.assertTrue(proof.origin.startswith("cross · "))
                self.assertEqual(proof.premises, (known[cross],))
                self.assertTrue(known[cross].origin.startswith("Leo28 · "))
            else:
                self.assertEqual(proof.origin, "Cyril12 · Twelve Anathemas, 12")
                self.assertEqual(proof.premises, ())

        trial = Session()
        trial.turn(f"B + {suffering}")
        trial.turn(f"B ? {cross}")
        self.assertEqual(trial.samples[-1][3], "open")
        trial.turn("B uses Cyril12")
        trial.turn(f"B ? {cross}")
        self.assertEqual(trial.samples[-1][3], "supported")

    def test_permanent_book_theorem(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        _, marker, body = module.read_text(encoding="utf-8").partition("module FactPath where")
        self.assertTrue(marker, "missing FactPath")
        article = guide.read_text(encoding="utf-8")
        for name in ("Ready", "necessary", "back", "fromPrior", "toPrior", "forwardStatus",
                     "backwardStatus", "noCyril", "afterLeo", "letterStatus", "noReturn"):
            self.assertIn(f"\n  {name} :", body.partition("\nmodule ")[0])
            self.assertIn(f"[FactPath.{name}](../../agda/Conversation.agda)", article)
        self.assertIn("B uses Leo28\nB ? suffered(word,human)\n"
                      "B uses Leo28 Cyril12\nB ? suffered(word,human)", article)

    def test_supplier_and_repeated_leaf(self):
        before, original = observe([])
        same, repeated = observe([f"A + {BIRTH}"])
        other, transferred = observe([f"B + {BIRTH}"])
        self.assertEqual(before, ["open", "open", "supported"])
        self.assertEqual(same, before)
        self.assertEqual(other, ["open", "supported", "supported"])
        self.assertEqual([set(c) for c in original], [set(c) for c in repeated])
        self.assertEqual(transferred[0], original[0])
        self.assertEqual(transferred[2], original[2])
        self.assertEqual(set(transferred[1]) - set(original[1]),
                         {BIRTH, "born(word,mary,human)", TITLE})
        for pool, origin in [(original[2], "A, turn 1"), (repeated[2], "A, turn 4")]:
            self.assertEqual(pool[TITLE].premises[0].premises[1].origin, origin)

    def test_article_and_proof(self):
        module = ROOT / "agda/Conversation.agda"
        guide = ROOT / "docs/laws/Conversation.md"
        for path in (module, guide):
            self.assertTrue(path.is_file(), path)
        _, marker, body = module.read_text(encoding="utf-8").partition("module GrantContraction where")
        self.assertTrue(marker, "missing GrantContraction")
        article = guide.read_text(encoding="utf-8")
        for name in ("speakerForward", "speakerBackward", "poolForward", "poolBackward"):
            self.assertIn(f"    {name} :", body.partition("\nmodule ")[0])
            self.assertIn(f"[GrantContraction.For.{name}](../../agda/Conversation.agda)", article)
