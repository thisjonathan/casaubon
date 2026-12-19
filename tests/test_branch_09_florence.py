"""Track hypothetical Florence proof origins through nested suppositions."""
import unittest

from casaubon.dialogue import Session, Speaker


JOINT = "jointorigin(spirit,father,word)"
SOLE = "soleorigin(spirit,father)"
DENIAL = "!" + JOINT
POSITIVE = f"  {JOINT}  ←  1439 · Laetentur caeli, procession"


def direct(origin):
    return [f"BOTH  {JOINT}", POSITIVE, f"  {DENIAL}  ←  {origin}"]


def derived(origin):
    return [
        f"BOTH  {JOINT}", POSITIVE,
        f"  {DENIAL}  ←  solejoint · This exclusive reading excludes joint origin.",
        f"    {SOLE}  ←  {origin}",
    ]


class FlorenceBranchTests(unittest.TestCase):
    def test_complementary_grounds_across_nested_discharge(self):
        greek, union = "GreekText, turn 4", "UnionText, turn 5"
        # Reply pairs are GreekText-first, then UnionText-first in the same scope.
        cases = [
            ("SS", "GreekText", DENIAL,
             (derived(greek), derived(union)),
             (direct("GreekText, turn 9"), direct("GreekText, turn 9"))),
            ("DS", "UnionText", DENIAL,
             (direct(greek), direct(greek)),
             (direct(greek), direct("UnionText, turn 9"))),
            ("DS", "GreekText", SOLE,
             (direct(greek), direct(greek)),
             (direct(greek), direct(greek))),
        ]
        for pair, speaker, added, outer, inner in cases:
            with self.subTest(pair=pair, speaker=speaker, added=added):
                self.check_branch(pair, speaker, added, outer, inner)

    def check_branch(self, pair, speaker, added, outer, inner):
        session = Session()

        def ask_both_orders():
            return (session.turn(f"GreekText&UnionText ? {JOINT}"),
                    session.turn(f"UnionText&GreekText ? {JOINT}"))

        session.turn("GreekText uses 381")
        session.turn("UnionText uses 1439")
        base = ((), {"GreekText": Speaker(("381",)), "UnionText": Speaker(("1439",))})
        session.turn("push")
        first = SOLE if pair == "SS" else DENIAL
        session.turn(f"GreekText + {SOLE}" if first == SOLE else f"GreekText - {JOINT}")
        session.turn(f"UnionText + {SOLE}")
        saved = ((), {
            "GreekText": Speaker(("381",), claims={first: "GreekText, turn 4"}),
            "UnionText": Speaker(("1439",), claims={SOLE: "UnionText, turn 5"}),
        })
        self.assertEqual(ask_both_orders(), outer)
        # Two commitments, three new UnionText clashes and two pooled questions.
        earlier = tuple(session.samples)
        self.assertEqual(len(earlier), 7)

        session.turn("push")
        session.turn(f"{speaker} - {JOINT}" if added == DENIAL else f"{speaker} + {SOLE}")
        self.assertEqual(ask_both_orders(), inner)
        self.assertEqual(session.voices[speaker].claims, {
            **saved[1][speaker].claims, added: f"{speaker}, turn 9",
        })
        self.assertEqual(session.stack, [base, saved])
        nested = tuple(session.samples)
        self.assertEqual(nested[:-3], earlier)
        self.assertEqual(nested[-3][2], added)

        session.turn("pop")
        self.assertEqual((session.books, session.voices), saved)
        self.assertEqual(session.stack, [base])
        self.assertEqual(tuple(session.samples), nested)
        self.assertEqual(ask_both_orders(), outer)
        restored = tuple(session.samples)
        self.assertEqual(restored[:-2], nested)

        session.turn("pop")
        self.assertEqual((session.books, session.voices), base)
        self.assertEqual(session.stack, [])
        self.assertEqual(tuple(session.samples), restored)
        supported = [f"SUPPORTED  {JOINT}", POSITIVE]
        self.assertEqual(ask_both_orders(), (supported, supported))
        self.assertEqual(tuple(session.samples[:-2]), restored)


if __name__ == "__main__":
    unittest.main()
