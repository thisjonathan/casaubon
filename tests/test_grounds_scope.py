"""Athanasius, Against the Arians II §§12–13 (Bright, 1884).

Short excerpts, whitespace normalized, Open Greek and Latin, First1KGreek.
CC BY-SA 4.0 https://creativecommons.org/licenses/by-sa/4.0/
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml
On the Incarnation §18.1 (Robertson, 1893), same collection and licence.
https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml
"""
import unittest

from casaubon import dialogue, patristics
from casaubon.corpus import RULES
from casaubon.registry import DOCS, ROOT
from casaubon.standpoints import Reader, compare, ground_gaps


K = "crucified(word,human)"
P = "suffered(word,human)"
MOVES = [f"Q + {K}", f"A ~ {K}", f"A ? {P}", f"A&Q ? {P}",
         f"A + {K}", f"A ? {P}"]


class AttributionScopeTests(unittest.TestCase):
    def test_published_comparison_and_dialogue(self):
        paper = ROOT / "docs/research/attribution.md"
        self.assertTrue(paper.is_file())
        article = paper.read_text(encoding="utf-8")
        rows = [line for line in article.splitlines() if line.startswith("| II ")]
        self.assertEqual(rows, [
            "| II §12 alone | None | K via `cross` |",
            "| II §12 with *On the Incarnation* §18.1 | P | P and K via `cross` |",
            "| II §§12–13 | K via `cross` | K via `cross` |",
        ])
        self.assertIn("\n".join(["```dialogue", *MOVES, "```"]), article)

    def test_speaker_and_later_warrant(self):
        for key in ("arians-2", "incarnation"):
            self.assertNotIn(key, DOCS)
        sections = patristics.read_edition("arians-2")[2]
        notes = patristics.marginal_notes("arians-2", "12")
        self.assertIn("Acts ii. 36.", [note["text"] for note in notes])
        self.assertRegex(sections["12"], r"ὁ Πέτρος εἰρηκὼς.*?τοῦτον τὸν Ἰησοῦν, ὃν ὑμεῖς ἐσταυρώσατε"
                         r".*?Τί γάρ ἐστι τὸ σταυρούμενον ἢ τὸ σῶμα;")
        self.assertIn("σταυρῷ πάντας λυτρωσάμενος", sections["13"])
        body = patristics.read_edition("incarnation")[2]["18.1"]
        self.assertIn("καὶ πάσχον, οὐχ ἑτέρου τινός, ἀλλὰ τοῦ Κυρίου ἦν", body)

    def test_quotation_and_uptake(self):
        before = ((), (), K, "open")
        silence = ((), (), P, "open")
        supported = ((), (K,), P, "supported")
        session = dialogue.Session()
        output = [session.turn(line) for line in MOVES]
        self.assertEqual([s[:4] for s in session.samples],
                         [before, silence, supported, before, supported])
        self.assertEqual(output[1], [f"REPORTED  {K}  (no commitment)"])
        self.assertIn("Q, turn 1", output[3][-1])
        self.assertIn("A, turn 5", output[5][-1])
        reduced = dialogue.run([MOVES[i] for i in (2, 4, 5)], quiet=True)
        self.assertEqual([s[:4] for s in reduced.samples], [silence, before, supported])

    def test_common_arguments_by_scope(self):
        empty = Reader(set(), set())
        direct = Reader({P}, set())
        inferred = Reader({K}, {"cross"})
        cyril = Reader(DOCS["Cyril12"].claims, RULES)
        gregory = Reader(DOCS["Gregory101"].claims, RULES)
        self.assertEqual(cyril.grants, {P, K})
        self.assertEqual(gregory.grants & {P, K}, {P})
        for base, report, uptake in (
            (set(), set(), {inferred}),
            ({P}, {direct}, {direct, inferred}),
            ({K}, {inferred}, {inferred}),
        ):
            for adopt, routes in ((False, report), (True, uptake)):
                grants = base | {K} if adopt else base
                for partner in (cyril, gregory):
                    for rules in (RULES.keys(), RULES.keys() - {"cross"}):
                        cross = "cross" in rules
                        with self.subTest(base=base, adopt=adopt, partner=partner, cross=cross):
                            a = Reader(grants, rules)
                            expected = routes if partner == cyril and cross else routes & {direct}
                            gaps = ground_gaps(a, partner, P)
                            self.assertEqual({g for g, missing in gaps.items()
                                              if missing == (empty, empty)}, expected)
                            result = compare(a, partner, P)
                            proves = P in grants or (K in grants and cross)
                            self.assertEqual(result["left"], "supported" if proves else "open")
                            self.assertEqual(result["shared"], "supported" if expected else "open")
                            common = grants & partner.grants
                            self.assertEqual(result["editor"], "supported" if common else "open")
                            self.assertEqual(result["right"], "supported")
                            pool = Reader(grants | partner.grants, rules).closure()
                            self.assertEqual(dialogue.status(pool, P), "supported")
