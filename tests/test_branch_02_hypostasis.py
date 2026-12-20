"""Case 02 hypothetical branches restore readings and signed local origins."""
from pathlib import Path
import unittest

from casaubon.dialogue import Session


DIALOGUE = Path(__file__).resolve().parents[1] / "sources/02-hypostasis/dialogue.txt"


class HypostasisBranchTests(unittest.TestCase):
    def test_nested_duplicate_and_denial_restore_origins(self):
        self.assertTrue(DIALOGUE.is_file(), DIALOGUE)
        # Include the opening comment so origins retain their physical line numbers.
        prefix = DIALOGUE.read_text(encoding="utf-8").splitlines()[:7]
        claim = "count(essences,one)"
        question = f"Lucian ? {claim}"

        def check_local(session, reading, positive_turn, negative_turn=None):
            reply = session.turn(question)
            self.assertEqual(session.voices["Lucian"].lexicon, {"hypostasis": reading})
            local = {claim: f"Lucian, turn {positive_turn}"}
            verdict = "SUPPORTED"
            if negative_turn is not None:
                local[f"!{claim}"] = f"Lucian, turn {negative_turn}"
                verdict = "BOTH"
            self.assertEqual(session.context(("Lucian",)), ((), local))
            self.assertEqual(reply, [
                f"{verdict}  {claim}",
                *(f"  {literal}  ←  {origin}" for literal, origin in local.items()),
            ])

        for sign in ("+", "-"):
            with self.subTest(inner_sign=sign):
                session = Session()
                for line in prefix:
                    session.turn(line)
                self.assertEqual(session.books, ("362",))
                self.assertEqual(session.voices["Eusebius"].lexicon, {"hypostasis": "person"})
                self.assertEqual(session.voices["Eusebius"].claims,
                                 {"count(hypostases,three)": "Eusebius, turn 7"})
                session.turn("use none")
                check_local(session, "essence", 5)

                # Keep the typed count fixed while the phrase changes meaning.
                session.turn("push")
                session.turn("Lucian read hypostasis person")
                session.turn(f"Lucian + {claim}")
                check_local(session, "person", 12)
                session.turn("push")
                session.turn("Lucian read hypostasis essence")
                session.turn(f"Lucian {sign} {claim}")
                if sign == "+":
                    check_local(session, "essence", 16)
                else:
                    check_local(session, "essence", 12, negative_turn=16)

                session.turn("pop")
                check_local(session, "person", 12)
                session.turn("pop")
                check_local(session, "essence", 5)
                self.assertFalse(session.stack)

                session.turn("use 362")
                self.assertEqual(session.turn(question), [
                    f"SUPPORTED  {claim}",
                    f"  {claim}  ←  362 · Tomus ad Antiochenos §§5–6, senses agreed",
                ])
                self.assertEqual(session.context(("Lucian",)),
                                 (("362",), {claim: "Lucian, turn 5"}))


if __name__ == "__main__":
    unittest.main()
