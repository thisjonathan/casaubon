"""Compare the two procession clauses under separate, named assignments."""
from itertools import product
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


FATHER, SON = "proceeds(spirit,father)", "proceeds(spirit,word)"
SOLE, JOINT = "soleorigin(spirit,father)", "jointorigin(spirit,father,word)"
ONE, TWO = "count(principles,one)", "count(principles,two)"


def consequences(grants):
    known = set(grants)
    while True:
        heads = {rule.conclusion for rule in RULES.values()
                 if known.issuperset(rule.premises)}
        if heads <= known:
            return known
        known.update(heads)


class OriginPolicies(unittest.TestCase):
    def test_joint_and_count(self):
        records = {p.id: p for p in catalog.load()}
        creed = records["constantinople-spirit"]
        decree = records["florence-principle"]
        self.assertEqual((creed.document, decree.document), ("381", "1439"))
        self.assertIn("ἐκ τοῦ πατρὸς", creed.excerpt)
        self.assertIn("ex utroque aeternaliter tamquam ab uno principio", decree.excerpt)
        self.assertEqual(set(creed.grants), {FATHER, "coworship(spirit)"})
        self.assertEqual(set(decree.grants), {JOINT, ONE})

        greek = set(DOCS["381"].claims)
        latin = set(DOCS["1439"].claims)
        self.assertTrue(set(creed.grants) <= greek)
        self.assertEqual(latin, set(decree.grants))
        choices = {
            "Named": greek,
            "Exhaustive": greek | {SOLE},
            "Participants": (latin - {JOINT}) | {FATHER, SON},
            "Joint": latin,
        }
        known = {name: consequences(grants) for name, grants in choices.items()}
        questions = (FATHER, SON, SOLE, JOINT, ONE, TWO)
        columns = {q: assess(q, choices).verdicts for q in questions}
        verdicts = {(False, False): "OPEN", (True, False): "SUPPORTED",
                    (False, True): "OPPOSED", (True, True): "BOTH"}
        rows = []
        for name, signs in known.items():
            cells = [name]
            for q in questions:
                expected = verdicts[q in signs, "!" + q in signs]
                self.assertEqual(columns[q][name], expected.lower(), (name, q))
                cells.append(expected)
            rows.append("| " + " | ".join(cells) + " |")

        pairs = set(product(("Named", "Exhaustive"), ("Participants", "Joint")))
        linked = {("Named", "Participants"), ("Exhaustive", "Joint")}
        for left, right in pairs:
            self.assertEqual(known[left] & known[right], {FATHER})

        def ties(name, prefixes):
            return all((p + JOINT in known[name]) == (p + ONE in known[name])
                       for p in prefixes)

        def agreements(prefixes):
            return {pair for pair in pairs if all(ties(n, prefixes) for n in pair)}

        full = agreements(("", "!"))
        self.assertEqual(full, {("Named", "Joint")})
        self.assertFalse(full & linked)
        self.assertEqual({n for n in choices if ties(n, ("", "!"))}, {"Named", "Joint"})
        self.assertEqual(agreements(("",)) & linked, {("Exhaustive", "Joint")})
        self.assertEqual(agreements(("!",)) & linked, {("Named", "Participants")})

        guide = (ROOT / "docs/studies/09-florence.md").read_text(encoding="utf-8")
        header = "| Mapping | Father | Son | Sole | Joint | One | Two |"
        self.assertIn(header, guide.splitlines())
        table = guide.split(header, 1)[1].split("\n\n", 1)[0]
        self.assertEqual(table.strip().splitlines()[1:], rows)
        self.assertIn("../research/observations.md#when-do-local-ties-combine", guide)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_origin", guide)

    def test_denial_is_weaker_than_exhaustion(self):
        greek = set(DOCS["381"].claims)
        trial = {"Denial": greek | {"!" + SON}, "Exhaustive": greek | {SOLE}}
        self.assertEqual(assess(SON, trial).attainable, {"opposed"})
        self.assertEqual(dict(assess(JOINT, trial).verdicts),
                         {"Denial": "open", "Exhaustive": "opposed"})
        self.assertTrue(assess(ONE, trial).underdetermined)

    def test_discharge_with_and_without_individual_questions(self):
        lines = (ROOT / "sources/09-florence/dialogue.txt").read_text(encoding="utf-8").splitlines()
        for moves, count in ((lines, 10), (lines[1:3] + lines[9:15], 4)):
            session = dialogue.run(moves, quiet=True)
            self.assertEqual(len(session.samples), count)
            self.assertEqual([row[:4] for row in session.samples[-4:]], [
                (("381", "1439"), (), JOINT, "supported"),
                (("381",), (), SOLE, "open"),
                (("381", "1439"), (SOLE,), JOINT, "both"),
                (("381", "1439"), (), JOINT, "supported"),
            ])
            self.assertEqual(session.stack, [])
