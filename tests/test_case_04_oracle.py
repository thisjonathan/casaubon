"""Case 04 distinguishes the argument displayed from the witness certified."""
import unittest

from casaubon import certify, dialogue


class EphesusOracleTests(unittest.TestCase):
    def test_1994_title_displays_two_routes_but_certifies_the_direct_grant(self):
        title = "theotokos(mary)"
        source = "1994 · Union and Marian titles"
        verdict = f"SUPPORTED  {title}"
        for move, expected in (
            ("R ? theotokos(mary)", [verdict, f"  {title}  ←  {source}"]),
            ("R by title", [
                "APPLIES  title",
                f"  {title}  ←  title · The title names the person Mary bore. The birth is human.",
                f"    born(word,mary,human)  ←  {source}",
                f"    god(word)  ←  {source}",
                verdict,
            ]),
        ):
            with self.subTest(move=move):
                session = dialogue.Session()
                session.turn("R uses 1994")
                self.assertEqual(session.turn(move), expected)
                self.assertEqual(session.samples, [
                    (("1994",), (), title, "supported", "session line 2, R"),
                ])
                _, (answer,) = certify.session_trace(session.samples)
                self.assertEqual(answer.verdict, "supported")
                self.assertNotEqual(answer.left, answer.right)
                self.assertEqual(answer.lemmas, (
                    certify.LemmaTrace(answer.left, title, "from-1994-5", "read-1994"),
                    certify.LemmaTrace(answer.right, "!" + title, None, excluded=("given",)),
                ))

    def test_nestorius_two_subjects_eliminates_both_exclusion_rules(self):
        session = dialogue.Session()
        session.turn("N uses Nestorius")
        self.assertEqual(session.turn("N ? count(subjects,two)"), ["OPEN  count(subjects,two)"])
        self.assertEqual(session.samples, [
            (("Nestorius",), (), "count(subjects,two)", "open", "session line 2, N"),
        ])
        _, (answer,) = certify.session_trace(session.samples)
        self.assertEqual(answer.verdict, "open")
        # Follow the local references without depending on lemma numbers.
        names = {step.literal: step.name for step in answer.lemmas}
        self.assertEqual(len(set(names.values())), 4)
        one = names["count(subjects,one)"]
        three = names["count(subjects,three)"]
        self.assertCountEqual(answer.lemmas, (
            certify.LemmaTrace(answer.left, "count(subjects,two)", None, excluded=("given",)),
            certify.LemmaTrace(one, "count(subjects,one)", None, excluded=(
                "given", "from-431-9", "from-1994-3", "from-451-7",
                "from-553-6", "from-681-1", "from-2014-5",
            )),
            certify.LemmaTrace(three, "count(subjects,three)", None, excluded=("given",)),
            certify.LemmaTrace(answer.right, "!count(subjects,two)", None, excluded=("given",),
                               blocked=(("rule-subjectsOneExcludesTwo", one),
                                        ("rule-subjectsThreeExcludesTwo", three))),
        ))


if __name__ == "__main__":
    unittest.main()
