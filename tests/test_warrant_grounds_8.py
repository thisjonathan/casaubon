"""Compare an inference at 553 with recording its conclusion directly."""
from collections import defaultdict
from itertools import combinations
import unittest

from casaubon import agreement
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, M, P, T, close, skeleton


CHILD = "born(child,mary,human)"
WORD = "born(word,mary,human)"
DENIAL = "!born(word,mary,divine)"
IMPASSIBILITY = "!suffered(word,divine)"
TITLE = "christotokos(mary)"
COUNCILS = ("431", "451", "553")
RIM = ("431", "Nestorius", "1994", "553")


def transfer(raw):
    # Observe one head externally. Registering the converse would cycle with birth.
    facts = close(raw)
    if {"sameperson(child,word)", WORD} <= facts:
        return close(facts | {CHILD})
    return facts


def transfer_grounds(grants):
    faces = defaultdict(set)
    for size in (1, 2, 3):
        for face in combinations(sorted(grants), size):
            shared = frozenset.intersection(*(grants[k] for k in face))
            for sign in transfer(shared):
                faces[sign].add(face)
    return dict(faces)


def union(layer, *questions):
    return frozenset().union(*(layer[q] for q in questions))


def readings(grants):
    observed = {k: transfer(g) for k, g in grants.items()}
    direct = grants | {"553": grants["553"] | {CHILD}}
    yield "Transfer", transfer_grounds(grants), skeleton(observed, True)
    yield "Direct grant", skeleton(direct), skeleton(direct, True)


class ConverseBirth(unittest.TestCase):
    def test_common_grants_before_transfer(self):
        rules = RULES.copy()
        self.assertEqual((len(GRANTS), len(rules)), (22, 61))
        baseline = {k: close(g) for k, g in GRANTS.items()}
        observed = {k: transfer(g) for k, g in GRANTS.items()}
        direct = GRANTS | {"553": GRANTS["553"] | {CHILD}}
        self.assertNotIn(CHILD, baseline["553"])
        self.assertEqual(observed, baseline | {"553": baseline["553"] | {CHILD}})
        self.assertEqual(observed, {k: close(g) for k, g in direct.items()})

        before, after = transfer_grounds(GRANTS), skeleton(direct)
        self.assertEqual(len(before), 65)
        gained = {("431", "553"), ("451", "553"), COUNCILS}
        self.assertEqual(before.keys(), after.keys())
        for q in before:
            self.assertLessEqual(before[q], after[q], q)
            self.assertEqual(after[q] - before[q], gained if q in (CHILD, WORD, T) else set(), q)
        self.assertEqual(RULES, rules)
        self.assertEqual(GRANTS, {k: frozenset(d.claims) for k, d in DOCS.items()})

    def test_circuits(self):
        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        paper = path.read_text(encoding="utf-8")
        heading = "### Whose birth does the council affirm?"
        self.assertIn(heading, paper)
        section = paper.split(heading, 1)[1].split("\n### ", 1)[0]
        rows = [line for line in section.splitlines()
                if line.startswith(("| Transfer |", "| Direct grant |"))]
        for label, grounds, verdicts in readings(GRANTS):
            with self.subTest(reading=label):
                status, rank = ("absent", 0) if label == "Transfer" else ("boundary", 1)
                g, v = (union(layer, CHILD, M, P) for layer in (grounds, verdicts))
                self.assertEqual((agreement.betti1(g), agreement.betti1(v)), (1, 0))
                self.assertEqual(agreement.triangle_class(g, COUNCILS), status)
                self.assertEqual(agreement.cycle_filling(v, COUNCILS),
                                 dict(status="boundary", filling=[COUNCILS]))

                g, v = (union(layer, WORD, DENIAL, TITLE) for layer in (grounds, verdicts))
                self.assertEqual(agreement.cycle_filling(g, RIM)["status"],
                                 "nonzero" if rank else "absent")
                self.assertEqual(agreement.cycle_filling(v, RIM)["status"], "nonzero")
                self.assertTrue(agreement.verify_cocycle(v, RIM, [("Nestorius", "1994")]))
                self.assertEqual(agreement.edges(verdicts[TITLE]), {("1994", "Nestorius")})
                self.assertEqual(("431", "553") in agreement.edges(g), bool(rank))
                self.assertEqual((agreement.betti1(g), agreement.inclusion(g, v)["rank"],
                                  agreement.betti1(v)), (rank, rank, 1))
                for pair in combinations((WORD, DENIAL, TITLE), 2):
                    self.assertEqual(agreement.betti1(union(grounds, *pair)), 0, pair)
                self.assertIn(f"| {label} | `{status}` | `boundary` | {rank} | {rank} | 1 |", rows)

    def test_withdraw_nestorius_birth_denial(self):
        withdrawn = GRANTS | {"Nestorius": GRANTS["Nestorius"] - {DENIAL}}
        for label, grounds, verdicts in readings(withdrawn):
            with self.subTest(reading=label):
                for layer in (grounds, verdicts):
                    faces = union(layer, WORD, DENIAL, TITLE)
                    self.assertNotIn(("431", "Nestorius"), agreement.edges(faces))
                    self.assertEqual(agreement.cycle_filling(faces, RIM)["status"], "absent")
                    self.assertEqual(agreement.betti1(faces), 0)

                # The reply still shares the denial of divine suffering with Cyril.
                rank = int(label == "Direct grant")
                g, v = (union(layer, WORD, IMPASSIBILITY, TITLE)
                        for layer in (grounds, verdicts))
                self.assertEqual((agreement.betti1(g), agreement.inclusion(g, v)["rank"],
                                  agreement.betti1(v)), (rank, rank, 1))
                self.assertEqual(agreement.cycle_filling(g, RIM)["status"],
                                 "nonzero" if rank else "absent")
                self.assertTrue(agreement.verify_cocycle(v, RIM, [("Nestorius", "1994")]))

    def test_both_marian_titles(self):
        withdrawn = GRANTS | {"Nestorius": GRANTS["Nestorius"] - {DENIAL}}
        via_gregory = ("431", "Nestorius", "1994", "Gregory101")
        # Over F₂ the two routes cancel along their shared path through Nestorius.
        difference = ("431", "Gregory101", "1994", "553")
        for label, grounds, verdicts in readings(withdrawn):
            with self.subTest(reading=label):
                g, v = (union(layer, WORD, IMPASSIBILITY, TITLE, T)
                        for layer in (grounds, verdicts))
                direct = label == "Direct grant"
                self.assertEqual((agreement.betti1(g), agreement.inclusion(g, v)["rank"],
                                  agreement.betti1(v)), (2 if direct else 1, 1, 1))
                self.assertTrue(agreement.verify_cocycle(g, via_gregory, [("Nestorius", "1994")]))
                self.assertTrue(agreement.verify_cocycle(v, via_gregory, [("Nestorius", "1994")]))
                for walk in (RIM, difference):
                    self.assertEqual(agreement.cycle_filling(g, walk)["status"],
                                     "nonzero" if direct else "absent")
                if direct:
                    self.assertTrue(agreement.verify_cocycle(
                        g, difference, [("431", "553"), ("451", "553")]))
                self.assertTrue(set(combinations(sorted(difference), 3)) <= verdicts[T])
                self.assertEqual(agreement.cycle_filling(v, difference)["status"], "boundary")

        narrower = withdrawn | {"Gregory101": withdrawn["Gregory101"] - {T}}
        for label, grounds, verdicts in readings(narrower):
            with self.subTest(reading=label, gregory_title=False):
                g, v = (union(layer, WORD, IMPASSIBILITY, TITLE, T)
                        for layer in (grounds, verdicts))
                self.assertEqual(agreement.cycle_filling(v, via_gregory)["status"], "absent")
                self.assertEqual(agreement.inclusion(g, v)["rank"], int(label == "Direct grant"))

        path = ROOT / "docs/research/agreement-topology.md"
        self.assertTrue(path.is_file())
        self.assertIn("### What changes if we compare both Marian titles?",
                      path.read_text(encoding="utf-8").splitlines())
