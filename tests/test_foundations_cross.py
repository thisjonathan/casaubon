"""Check the evidence and the fixed comparison target in study 06."""
from itertools import combinations
import unittest

from casaubon import catalog, dialogue
from casaubon.observations import assess, distinctions
from casaubon.registry import DOCS, ROOT
from tests.test_observations import derive, observed


GUIDE = ROOT / "docs/studies/06-one-nature.md"
CROSS = "crucified(word,human)"
GOD = "god(word)"
HUMAN = "suffered(word,human)"
DIVINE = "suffered(word,divine)"
PAIR = ("god suffered", "flesh", "divinity")


class CrossWitnessTests(unittest.TestCase):
    def test_separate_control_and_reduced_exchange(self):
        records = catalog.load()
        self.assertFalse(any(p.document == "553" for p in records))
        cyril = next(p for p in records if p.id == "cyril-cross")
        self.assertEqual((cyril.document, cyril.language), ("Cyril12", "grc"))
        self.assertEqual(set(cyril.grants), set(DOCS["Cyril12"].claims))
        self.assertEqual(set(cyril.grants), {HUMAN, CROSS})
        trials = {"Cyril": cyril.grants, "first": [HUMAN], "second": [CROSS], "neither": []}
        self.assertEqual(assess(HUMAN, trials).supporters, {"Cyril", "first", "second"})
        self.assertEqual(assess(CROSS, trials).supporters, {"Cyril", "second"})
        for claim in (GOD, DIVINE):
            self.assertTrue(assess(claim, trials).underdetermined)

        lines = (ROOT / "sources/06-one-nature/dialogue.txt").read_text(encoding="utf-8").splitlines()
        reduced = [lines[1], lines[12]]
        full = dialogue.run(lines, quiet=True)
        short = dialogue.run(reduced, quiet=True)
        self.assertEqual([s[:4] for s in short.samples], [full.samples[6][:4]])
        self.assertEqual(short.samples[0][:4], (("553",), (), HUMAN, "supported"))
        self.assertFalse(short.voices["A"].lexicon)
        study = GUIDE.read_text(encoding="utf-8")
        for detail in (cyril.id, cyril.url, cyril.locator, cyril.excerpt, "\n".join(reduced)):
            self.assertIn(detail, study)

    def test_anathema_ten_replacements(self):
        claims = DOCS["553"].claims
        passage = {g for g, label in claims.items() if label == "Anathema 10"}
        self.assertEqual(passage, {CROSS, GOD})
        rest = set(claims) - passage
        self.assertEqual(len(rest), 13)
        trials = {
            "Registered": set(claims),
            "Withheld": rest,
            "Narrow": rest | {HUMAN},
            "Child": rest | {"suffered(child,human)"},
            "Both respects": rest | {HUMAN, DIVINE},
        }
        queries = (CROSS, GOD, HUMAN, DIVINE)
        answers = [assess(q, trials).verdicts for q in queries]
        self.assertEqual(answers[2], {
            "Registered": "supported", "Withheld": "open", "Narrow": "supported",
            "Child": "supported", "Both respects": "supported",
        })
        unnamed = derive(trials["Child"] - {"sameperson(child,word)"})
        self.assertTrue(unnamed.isdisjoint({HUMAN, "!" + HUMAN}))
        self.assertNotIn(CROSS, derive(trials["Narrow"]))
        self.assertNotIn(GOD, derive(trials["Narrow"]))
        baseline = {k: frozenset(observed(derive(doc.claims), ("", "!")))
                    for k, doc in DOCS.items()}
        target = set().union(*baseline.values())
        self.assertEqual((len(baseline), len(target)), (22, 11))
        table = []
        for name, grants in trials.items():
            known = derive(grants)
            self.assertIn("theotokos(mary)", known)
            expected = tuple("supported" if q in known else "open" for q in queries)
            self.assertEqual(tuple(a[name] for a in answers), expected, name)
            row = frozenset(observed(known, ("", "!")))
            tied = name in ("Withheld", "Both respects")
            self.assertEqual(row, baseline["553"] - ({PAIR} if tied else set()))
            rows = baseline | {"553": row}
            self.assertEqual(distinctions(replacements={"553": grants}), rows)
            for size in range(4):
                winners = {frozenset(group) for group in combinations(rows, size)
                           if set().union(*(rows[k] for k in group)) == target}
                if winners:
                    break
            if tied:
                self.assertEqual((size, len(winners)), (3, 33))
                self.assertIn(frozenset(("362", "451", "681")), winners)
            else:
                self.assertEqual(winners, {frozenset(("553", k)) for k in ("681", "2014")})
            table.append(f"| {name} | " + " | ".join(v.upper() for v in expected)
                         + f" | {size} | {len(winners)} |")
        self.assertIn("\n".join(table), GUIDE.read_text(encoding="utf-8"))
