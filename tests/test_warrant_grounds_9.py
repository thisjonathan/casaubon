"""One additional record, two named perimeters on birth, mind and suffering."""
import unittest

from casaubon import agreement
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, M, P, close, skeleton


VERDICTS = ("431", "451", "553")
GROUNDS = ("Gregory101", "Cyril12", "553")
B = "born(child,mary,human)"
SIGNS = dict(B=B, M=M, P=P, K="crucified(word,human)",
             I="sameperson(child,word)", S="suffered(child,human)")


def record(letters):
    return frozenset(SIGNS[key] for key in letters)


def faces(letters, *, verdicts):
    grants = GRANTS | {"Trial": record(letters)} if letters else GRANTS
    layer = skeleton(grants, verdicts=verdicts)
    return layer[B] | layer[M] | layer[P]


def classes(letters):
    return (agreement.triangle_class(faces(letters, verdicts=True), VERDICTS),
            agreement.triangle_class(faces(letters, verdicts=False), GROUNDS))


class FourthWitness(unittest.TestCase):
    def test_minimal_additions(self):
        self.assertEqual(len(GRANTS), 22)
        self.assertNotIn("Trial", GRANTS)
        survives = ("nonzero", "nonzero")
        self.assertEqual(classes(""), survives)
        for grants in ("BMP", "BMK", "BMIS", "MPK"):
            with self.subTest(grants=grants):
                expected = ("nonzero", "boundary") if grants == "MPK" else ("boundary", "nonzero")
                self.assertEqual(classes(grants), expected)
                for key in grants:
                    self.assertEqual(classes(grants.replace(key, "")), survives, key)

    def test_equal_closures_distinct_grounds(self):
        self.assertEqual(close(record("BMK")), close(record("BMPK")))
        self.assertEqual(classes("BMK"), ("boundary", "nonzero"))
        self.assertEqual(classes("BMPK"), ("boundary", "boundary"))

    def test_all_three_spokes_do_not_suffice(self):
        verdicts = faces("BM", verdicts=True)
        self.assertLessEqual({(key, "Trial") for key in VERDICTS}, agreement.edges(verdicts))
        self.assertEqual(agreement.triangle_class(verdicts, VERDICTS), "nonzero")

    def test_published_perimeters(self):
        paper = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(paper.is_file())
        tables = [block for block in paper.read_text(encoding="utf-8").split("\n\n")
                  if block.startswith("|") and all(rim in block.splitlines()[0]
                                                   for rim in ("431–451–553", "Gregory–XII–553"))]
        self.assertEqual(len(tables), 1, "Expected one comparison of the named perimeters")
        rows = [tuple(cell.strip() for cell in line.strip("|").split("|"))
                for line in tables[0].splitlines()[2:]]
        labels = {"nonzero": "Survives", "boundary": "Fills"}
        expected = []
        for grants in ("", "BM", "BMP", "BMK", "BMIS", "MPK", "BMPK"):
            verdict, grounds = classes(grants)
            expected.append((grants or "None", labels[verdict], labels[grounds]))
        self.assertCountEqual(rows, expected)
