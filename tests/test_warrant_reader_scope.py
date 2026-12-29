"""Does one reading of rational soul preserve the named witnesses?"""
from itertools import product
import re
import unittest

from casaubon import agreement, catalog, dialogue, observations, theory
from casaubon.registry import DOCS, ROOT


MIND = "mind(word)"
BIRTH = "born(child,mary,human)"
PASSION = "suffered(word,human)"
SOURCES = ("431", "451")
TRIANGLE = (*SOURCES, "553")


def readings():
    return {key: {"0": set(DOCS[key].claims) - {MIND},
                  "1": set(DOCS[key].claims) | {MIND}} for key in SOURCES}


class ReaderScopeTests(unittest.TestCase):
    def test_preserve_each_source(self):
        self.assertTrue(hasattr(observations, "preserving_rows"))
        before = {k: dict(doc.claims) for k, doc in DOCS.items()}
        self.assertNotIn(MIND, before["431"])
        self.assertEqual(before["451"][MIND], "Definition, final confession")
        choices = readings()
        rows = observations.preserving_rows(MIND, choices)
        self.assertEqual(rows, {"431": ({"431": "0"},), "451": ({"451": "1"},)})
        self.assertEqual(theory.compatible(rows.values()), {frozenset(zip(SOURCES, "01"))})
        rows["uniform"] = [dict.fromkeys(SOURCES, bit) for bit in "01"]
        self.assertFalse(theory.compatible(rows.values()))
        self.assertEqual(theory.obstruction(rows), ("431", "451", "uniform"))
        for drop, bits in zip(rows, ("11", "00", "01")):
            remaining = [v for k, v in rows.items() if k != drop]
            self.assertEqual(theory.compatible(remaining), {frozenset(zip(SOURCES, bits))})

        # One policy can operate on unequal excerpts. Both policies have
        # the same effect where the clause is outside the selected scope.
        choices["431"]["1"] = choices["431"]["0"]
        scoped = observations.preserving_rows(MIND, choices)
        self.assertEqual(theory.compatible([*scoped.values(), rows["uniform"]]),
                         {frozenset(zip(SOURCES, "11"))})
        self.assertEqual(before, {k: doc.claims for k, doc in DOCS.items()})

    def test_exact_signs_and_derived_answers(self):
        self.assertTrue(hasattr(observations, "preserving_rows"))
        choices = readings()
        choices["431"]["denial"] = {"!" + MIND}
        choices["451"]["clash"] = {MIND, "!" + MIND}
        self.assertEqual(observations.preserving_rows(MIND, choices),
                         {"431": ({"431": "0"},), "451": ({"451": "1"},)})
        self.assertNotIn(PASSION, DOCS["431"].claims)
        self.assertEqual(observations.preserving_rows(PASSION, {"431": choices["431"]}),
                         {"431": ({"431": "0"}, {"431": "1"})})

        # The same source label can cover excerpts of different extent.
        short = next(p for p in catalog.load() if p.id == "chalcedon-natures")
        self.assertEqual(short.document, "451")
        excerpt = {"451": {short.id: short.grants}}
        self.assertEqual(observations.preserving_rows(MIND, excerpt), {"451": ()})
        self.assertEqual(observations.preserving_rows("fusion", excerpt),
                         {"451": ({"451": short.id},)})
        self.assertEqual(theory.closure(short.grants) & {MIND, "!" + MIND, "!fusion"},
                         {"!fusion"})

    def test_named_cycle_over_the_collection(self):
        # Independent fixed point and direct inspection of the three sides.
        choices = readings()
        baseline = {k: theory.closure(d.claims) for k, d in DOCS.items()}
        self.assertEqual(len(baseline), 22)
        self.assertEqual({k for k, signs in baseline.items() if BIRTH in signs}, set(SOURCES))
        self.assertEqual([baseline[k] & {MIND, BIRTH, PASSION} for k in TRIANGLE],
                         [{BIRTH, PASSION}, {BIRTH, MIND}, {MIND, PASSION}])
        for bits in product("01", repeat=2):
            known = baseline.copy()
            for key, bit in zip(SOURCES, bits):
                known[key] = theory.closure(choices[key][bit])
                self.assertEqual(known[key] ^ baseline[key],
                                 set() if (key == "451") == (bit == "1") else {MIND})
            groups = [{k for k, signs in known.items() if q in signs}
                      for q in (BIRTH, MIND, PASSION)]
            expected = {"00": "absent", "01": "nonzero", "10": "absent", "11": "boundary"}
            self.assertEqual(agreement.triangle_class(groups, TRIANGLE), expected["".join(bits)])

    def test_published_dialogues(self):
        guide = ROOT / "docs/research/observations.md"
        self.assertTrue(guide.is_file())
        section = guide.read_text(encoding="utf-8").partition(
            "### Does a rational soul warrant a human mind?")[2].partition("\n## ")[0]
        blocks = re.findall(r"```dialogue\n(.*?)\n```", section, re.S)
        self.assertEqual(len(blocks), 2)
        original, reduced = [block.splitlines() for block in blocks]
        self.assertEqual(reduced, original[:2] + original[-2:])
        baseline = [(("431",), (), MIND, "open"), (("451",), (), MIND, "supported")]
        trial = (("431",), (MIND,), MIND, "supported")
        # A commitment also records the verdict immediately before the grant.
        full = [baseline[0], baseline[0], trial, baseline[1]]
        for moves, answers in ((original, full), (reduced, baseline)):
            session = dialogue.run(moves, quiet=True)
            self.assertEqual(session.stack, [])
            self.assertEqual([sample[:4] for sample in session.samples], answers)
