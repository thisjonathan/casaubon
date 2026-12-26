"""Check the explicit exclusions for Chalcedon line 10 without trace metadata."""
import unittest

from casaubon import certify, dialogue
from casaubon.registry import SOURCES


class Case05OracleTests(unittest.TestCase):
    def assert_inventory(self, source):
        lines = [line.strip() for line in source.splitlines()]

        def absence(sign, number):
            signature = f" : Derive Grants ({sign} (p-count t-naturalwills t-{number})) → ⊥"
            names = [line.removesuffix(signature) for line in lines if line.endswith(signature)]
            self.assertEqual(len(names), 1, signature)
            return names[0]

        one = absence("affirm", "one")
        two = absence("affirm", "two")
        three = absence("affirm", "three")
        denial = absence("deny", "one")
        self.assertIn("answer-1 : Status Grants (affirm (p-count t-naturalwills t-one)) unsettled",
                      lines)
        self.assertIn(f"answer-1 = {one} , {denial}", lines)

        def check_cases(name, *alternatives):
            cases = [line for line in lines if line.startswith(f"{name} (")]
            self.assertCountEqual(cases, [f"{name} (given ())",
                                          *(f"{name} {case}" for case in alternatives)])

        check_cases(one)
        check_cases(two, "(from-681-7 ())", "(from-2014-6 ())")
        check_cases(three)
        check_cases(denial, f"(rule-naturalwillsTwoExcludesOne h) = {two} h",
                    f"(rule-naturalwillsThreeExcludesOne h) = {three} h")

    def test_one_natural_will_under_451(self):
        path = SOURCES / "05-chalcedon" / "dialogue.txt"
        lines = path.read_text(encoding="utf-8").splitlines()
        moves = [lines[1], lines[9]]
        self.assertEqual(moves, ["use 451", "A ? count(naturalwills,one)"])
        samples = dialogue.run(moves, quiet=True).samples
        self.assertEqual(len(samples), 1)
        self.assertEqual(samples[0][:4], (("451",), (), "count(naturalwills,one)", "open"))
        trial = certify.sessions(samples, "Trial")
        self.assert_inventory(trial)

        # Agda can infer this impossible case even when the emitter omits it.
        reduced = "\n".join(line for line in trial.split("\n")
                            if not line.endswith(" (from-2014-6 ())"))
        with self.assertRaisesRegex(AssertionError, "from-2014-6"):
            self.assert_inventory(reduced)
