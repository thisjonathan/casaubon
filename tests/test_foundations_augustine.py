"""Check the V.14.15 study against complete, separately closed assignments."""
from itertools import combinations
import unittest

from casaubon import catalog
from casaubon.corpus import RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


ONE, TWO, THREE = (f"count(principles,{n})" for n in ("one", "two", "three"))
FATHER, SON = "proceeds(spirit,father)", "proceeds(spirit,word)"
JOINT, SOLE = "jointorigin(spirit,father,word)", "soleorigin(spirit,father)"
GRANTS = {"N": ONE, "F": FATHER, "S": SON, "D": "!" + SOLE, "J": JOINT}
QUESTIONS = (ONE, TWO, THREE, FATHER, SON, SOLE, JOINT, "created(spirit)")


def consequences(grants):
    """Compute both signs by simultaneous rounds without dialogue.close."""
    known = set(grants)
    while True:
        heads = {r.conclusion for r in RULES.values() if known.issuperset(r.premises)}
        if heads <= known:
            return known
        known.update(heads)


class AugustineReadings(unittest.TestCase):
    def test_study_assignments_and_verdicts(self):
        guide = (ROOT / "docs/studies/13-procession.md").read_text(encoding="utf-8")
        record, = (p for p in catalog.load() if p.id == "augustine-principle")
        self.assertEqual(record.document, "Augustine5")
        self.assertEqual(record.excerpt, "sic relative ad Spiritum Sanctum unum principium")
        self.assertIn(record.excerpt, guide)
        self.assertEqual(set(record.grants), {ONE, JOINT})
        self.assertEqual(DOCS[record.document].claims.keys(), {ONE, JOINT})

        assignments = {"Count": "N", "Participants": "N F S",
                       "Exclusion": "N F S D", "Context": "N J"}
        family = {name: tuple(GRANTS[k] for k in keys.split())
                  for name, keys in assignments.items()}
        results = {q: assess(q, family) for q in QUESTIONS}
        self.assertEqual(results[SON].supporters, {"Participants", "Exclusion", "Context"})
        self.assertEqual(results[SOLE].opponents, {"Exclusion", "Context"})
        self.assertEqual(results[JOINT].supporters, {"Context"})
        self.assertTrue(results["created(spirit)"].underdetermined)
        shared = set.intersection(*(consequences(g) for g in family.values()))
        self.assertEqual(shared, {ONE, "!" + TWO, "!" + THREE})

        header = "| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |"
        self.assertIn(header, guide)
        table = guide.split(header, 1)[1].split("\n\n", 1)[0]
        expected = []
        for name, grants in family.items():
            known = consequences(grants)
            cells = [name, assignments[name]]
            for q, result in results.items():
                verdict = "supported" if q in known else "open"
                if "!" + q in known:
                    verdict = "both" if q in known else "opposed"
                self.assertEqual(result.verdicts[name], verdict, (name, q))
                cells.append(verdict.upper())
            expected.append("| " + " | ".join(cells) + " |")
        self.assertEqual(table.strip().splitlines()[1:], expected)

    def test_minimal_grounds_and_loss_of_count(self):
        subsets = [frozenset(keys) for n in range(len(GRANTS) + 1)
                   for keys in combinations(GRANTS, n)]
        closures = {s: consequences(GRANTS[k] for k in s) for s in subsets}
        self.assertEqual(len(closures), 32)
        for claim, bases in ((ONE, "N"), ("!" + TWO, "N"), ("!" + THREE, "N"),
                             (FATHER, "FJ"), (SON, "SJ"), ("!" + SOLE, "DJ"), (JOINT, "J")):
            supports = [s for s in subsets if claim in closures[s]]
            minimal = {s for s in supports if not any(t < s for t in supports)}
            self.assertEqual(minimal, {frozenset([k]) for k in bases}, claim)

        # Keep even the strongest participant premise while withholding the numeral.
        control = {"Joint alone": (JOINT,)}
        for q in (ONE, TWO, THREE):
            self.assertTrue(assess(q, control).underdetermined)
        self.assertTrue(assess(SON, control).robust)
        self.assertTrue(assess("!" + SOLE, control).robust)
