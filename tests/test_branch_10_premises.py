"""Case 10 pools split premises while a temporary document changes proof origins."""
import unittest

from casaubon.dialogue import Session


class PremisesBranchTests(unittest.TestCase):
    def test_document_precedence_and_discharge_in_pool(self):
        pool = ("A", "B")
        title = "A&B ? theotokos(mary)"
        origin = "originates(mary,divine)"
        ask_origin = f"A&B ? {origin}"
        source = "431 · Cyril II, union and birth"
        initial = {"born(child,mary,human)": "A, turn 1", "god(word)": "B, turn 2"}
        split = {**initial, "sameperson(child,word)": "B, turn 4"}
        local_leaves = [
            "      sameperson(child,word)  ←  B, turn 4",
            "      born(child,mary,human)  ←  A, turn 1",
            "    god(word)  ←  B, turn 2",
        ]
        document_leaves = [
            f"      sameperson(child,word)  ←  {source}",
            f"      born(child,mary,human)  ←  {source}",
            f"    god(word)  ←  {source}",
        ]

        for selection, books, leaves, denial in (
            ("use none", (), local_leaves, "A, turn 10"),
            ("use 431", ("431",), document_leaves, source),
        ):
            with self.subTest(selection=selection):
                session = Session()
                session.turn("A + born(child,mary,human)")
                session.turn("B + god(word)")
                session.turn("push")
                session.turn("B + sameperson(child,word)")
                before = session.turn(title)
                self.assertEqual(before[0], "SUPPORTED  theotokos(mary)")
                self.assertEqual(before[3:], local_leaves)
                self.assertEqual(session.turn(ask_origin), [f"OPEN  {origin}"])
                self.assertEqual(session.context(pool), ((), split))

                session.turn("push")
                session.turn(selection)
                session.turn(f"A + !{origin}")
                session.turn(f"A + !{origin}")
                session.turn(f"A + {origin}")
                self.assertEqual(session.context(pool), (books, {
                    **split, f"!{origin}": "A, turn 10", origin: "A, turn 11",
                }))
                # The verdict and both inference steps stay fixed above the leaves.
                self.assertEqual(session.turn(title), before[:3] + leaves)
                self.assertEqual(session.turn(ask_origin), [
                    f"BOTH  {origin}",
                    f"  {origin}  ←  A, turn 11",
                    f"  !{origin}  ←  {denial}",
                ])

                session.turn("pop")
                self.assertEqual(session.context(pool), ((), split))
                self.assertEqual(session.turn(title), before)
                self.assertEqual(session.turn(ask_origin), [f"OPEN  {origin}"])
                session.turn("pop")
                self.assertEqual(session.context(pool), ((), initial))


if __name__ == "__main__":
    unittest.main()
