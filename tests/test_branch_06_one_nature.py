"""Hypothetical case 06 denials retain their scoped origins across nested pops."""
import unittest

from casaubon.dialogue import Session, close


class OneNatureBranchTests(unittest.TestCase):
    def test_nested_recommitment_restores_reading_and_denial_origin(self):
        session = Session()

        def check_scope(reading, turn):
            self.assertEqual(session.voices["A"].lexicon, {"nature": reading})
            known = close(*session.context(("A",)))
            self.assertEqual(known["!united"].origin, f"A, turn {turn}")

        session.turn("use 553")
        session.turn("A read nature union")
        session.turn("A - united")
        session.turn("push")
        session.turn("A read nature fusion")
        session.turn("A + !united")
        session.turn("push")
        session.turn("A read nature number")
        session.turn("A + !united")
        check_scope("number", 9)

        session.turn("pop")
        check_scope("fusion", 6)
        self.assertEqual(session.turn("A ? one nature"), [
            "OPPOSED  fusion",
            "  !fusion  ←  553 · Anathemas 7–8",
        ])
        inner = session.turn("A ? united")

        session.turn("pop")
        check_scope("union", 3)
        outer = session.turn("A ? one nature")
        for reply, turn in ((inner, 6), (outer, 3)):
            self.assertEqual(reply[0], "BOTH  united")
            self.assertEqual([line for line in reply if line.startswith("  !united  ←")],
                             [f"  !united  ←  A, turn {turn}"])

        # Turn 3 judges the denial before commitment, then reports the new clash.
        local = ("!united",)
        self.assertEqual(session.samples, [
            (("553",), (), "!united", "opposed", "session line 3, A"),
            (("553",), local, "united", "both", "session line 3, A"),
            (("553",), local, "!united", "both", "session line 6, A"),
            (("553",), local, "!united", "both", "session line 9, A"),
            (("553",), local, "fusion", "opposed", "session line 11, A"),
            (("553",), local, "united", "both", "session line 12, A"),
            (("553",), local, "united", "both", "session line 14, A"),
        ])
        self.assertEqual(session.stack, [])


if __name__ == "__main__":
    unittest.main()
