"""Case 04 keeps the title verdict while a local grant changes its proof."""
import unittest

from casaubon.dialogue import Session


class EphesusBranchTests(unittest.TestCase):
    def test_pop_restores_birth_derivation_for_title(self):
        session = Session()
        session.turn("C uses 431")
        first = session.turn("C by title")
        session.turn("push")
        session.turn("C + born(word,mary,human)")
        inner = session.turn("C by title")
        session.turn("pop")
        self.assertEqual(session.context(("C",)), (("431",), {}))
        final = session.turn("C by title")

        birth = "born(word,mary,human)"
        title = "theotokos(mary)"
        source = "431 · Cyril II, union and birth"
        self.assertEqual(first, final)
        self.assertEqual(first[-1], f"SUPPORTED  {title}")
        self.assertIn(f"{birth}  ←  birth ·", "\n".join(first))
        self.assertIn(f"      sameperson(child,word)  ←  {source}", first)
        self.assertIn(f"      born(child,mary,human)  ←  {source}", first)
        self.assertIn(f"    god(word)  ←  {source}", first)

        self.assertEqual(inner[-1], f"SUPPORTED  {title}")
        self.assertIn(f"    {birth}  ←  C, turn 4", inner)
        self.assertIn(f"    god(word)  ←  {source}", inner)

        # The commitment is judged before the local grant enters the context.
        self.assertEqual(session.samples, [
            (("431",), (), title, "supported", "session line 2, C"),
            (("431",), (), birth, "supported", "session line 4, C"),
            (("431",), (birth,), title, "supported", "session line 5, C"),
            (("431",), (), title, "supported", "session line 7, C"),
        ])


if __name__ == "__main__":
    unittest.main()
