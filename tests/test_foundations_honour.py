"""Which name can carry honour in the image study?"""
import unittest
from xml.etree import ElementTree

from casaubon import catalog, dialogue
from casaubon.corpus import RULES, SORTS
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT
from tests.test_observations import derive


V = "permitted(veneration,icon)"
L = "permitted(latria,icon)"
R = "represents(icon,word)"
C = "represents(icon,child)"
I = "sameperson(child,word)"
W = "honourreaches(icon,word)"
H = "honourreaches(icon,child)"


class HonourTests(unittest.TestCase):
    def setUp(self):
        guide = ROOT / "docs/studies/08-images.md"
        self.assertTrue(guide.is_file())
        self.study = guide.read_text(encoding="utf-8")

    def test_separate_assignments(self):
        self.assertFalse(any(p.document == "787" for p in catalog.load()))
        xml = ROOT / "sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml"
        self.assertTrue(xml.is_file())
        portrait = ElementTree.parse(xml).find(
            ".//{*}div[@subtype='chapter'][@n='14']/{*}div[@n='1']/{*}p")
        self.assertIsNotNone(portrait)
        clause = "οὗ καὶ ἔστιν ἡ μορφή"
        self.assertIn(clause, portrait.text)
        self.assertEqual(DOCS["431"].claims[I], "Cyril II, union and birth")
        registered = set(DOCS["787"].claims)
        self.assertEqual(registered, {R, V, "!" + L, "depictable(word,human)"})
        unnamed = registered - {R}
        trials = {
            "Registered": registered,
            "Unnamed": unnamed,
            "Child": unnamed | {C},
            "Identified": unnamed | {C, I},
            "Permission withheld": registered - {V},
        }
        questions = (V, L, R, W, H)
        answers = [assess(q, trials) for q in questions]
        self.assertEqual(answers[0].supporters, set(trials) - {"Permission withheld"})
        self.assertEqual(answers[1].opponents, set(trials))
        self.assertEqual(answers[2].supporters, {"Registered", "Permission withheld"})
        self.assertEqual(answers[3].supporters, {"Registered"})
        self.assertFalse(answers[3].opponents)
        self.assertTrue(answers[4].underdetermined)
        for name, grants in trials.items():
            known = derive(grants)
            expected = []
            for q in questions:
                signs = (q in known, "!" + q in known)
                expected.append({(True, False): "supported", (False, True): "opposed",
                                 (False, False): "open", (True, True): "both"}[signs])
            self.assertEqual([a.verdicts[name] for a in answers], expected)
            self.assertIn("| " + " | ".join([name, *expected]) + " |", self.study)
        self.assertIn(clause, self.study)
        self.assertIn("../research/observations.md", self.study)

    def test_distinguishing_trial(self):
        # No whole document can supply the new representation premises.
        self.assertEqual(len(DOCS), 22)
        all_known = derive(set().union(*(d.claims for d in DOCS.values())))
        self.assertEqual({g for g in all_known if g.startswith("represents(")}, {R})
        self.assertEqual({g for g in all_known if g.startswith("honourreaches(")}, {W})
        self.assertEqual(len(SORTS["Person"]), 5)
        self.assertEqual((RULES["honour"].conclusion, set(RULES["honour"].premises)),
                         (W, {R, V}))

        # Local alternatives only. Each closes its own inputs in simultaneous rounds.
        general = [(f"honourreaches(icon,{p})", {V, f"represents(icon,{p})"})
                   for p in SORTS["Person"]]
        registered = [(r.conclusion, set(r.premises)) for r in RULES.values()]

        def observations(grants):
            results = []
            for extra in ([], [(R, {C, I})], general):
                known = set(grants)
                while True:
                    new = {q for q, body in registered + extra if body <= known} - known
                    if not new:
                        break
                    known.update(new)
                self.assertTrue(known.isdisjoint({"!" + W, "!" + H}))
                results.append(known & {W, H})
            return results

        grants = [V, C, I]
        rows = observations(grants)
        self.assertEqual(rows, [set(), {W}, {H}])
        self.assertEqual(observations([*grants, "depictable(word,human)", "!" + L]), rows)
        labels = ("Registered alone", "With Identity", "With Any sitter")
        for label, row in zip(labels, rows):
            answers = ["supported" if q in row else "open" for q in (W, H)]
            self.assertIn("| " + " | ".join([label, *answers]) + " |", self.study)
        for omitted in grants:
            rows = observations(set(grants) - {omitted})
            self.assertEqual(rows, [set(), set(), {H} if omitted == I else set()])
        moves = [f"A + {g}" for g in grants] + [f"A ? {q}" for q in (W, H)]
        session = dialogue.run(moves, quiet=True)
        self.assertEqual([row[:4] for row in session.samples[-2:]],
                         [((), tuple(grants), q, "open") for q in (W, H)])
        self.assertIn("\n".join(moves), self.study)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_honour", self.study)
