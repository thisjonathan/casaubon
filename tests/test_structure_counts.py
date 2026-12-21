"""Check the proposed class correspondence in the wills study."""
import unittest
from dataclasses import replace

from casaubon.counting import Count, CountFrame
from casaubon.dialogue import close, status
from casaubon.registry import ROOT
from casaubon.terms import Term


def onto_function(source, target, links):
    """Check the projected graph directly by its size and projections."""
    left = {x: block for block in source.classes for x in block}
    right = {y: block for block in target.classes for y in block}
    graph = {(left[x], right[y]) for x, y in links}
    return ({a for a, b in graph} == source.classes
            and {b for a, b in graph} == target.classes
            and len(graph) == source.number)


class WillsCounts(unittest.TestCase):
    def setUp(self):
        self.d, self.h, self.w = map(Term, ("divine", "human", "word"))
        frame = CountFrame(Term("naturalwills"), self.w, "natural faculty",
                           {self.d, self.h})
        self.natural = Count(frame, [{self.d}, {self.h}])
        self.merged = Count(frame, [frame.bearers])
        personal = CountFrame(Term("personalwills"), self.w, "acting subject", {self.w})
        self.personal = Count(personal, [{self.w}])

    def test_refinement_requires_the_same_frame(self):
        fine, coarse = self.natural, self.merged
        self.assertEqual((fine.number, coarse.number, self.personal.number), (2, 1, 1))
        self.assertTrue(fine.certifies([self.d, self.h]))
        self.assertFalse(fine.certifies([self.d]))
        self.assertTrue(coarse.certifies([self.h]))
        self.assertTrue(self.personal.certifies([self.w]))
        self.assertFalse(self.personal.certifies([self.h]))
        self.assertTrue(fine.refines(coarse))
        self.assertFalse(coarse.refines(fine))
        for field in ("respect", "bearers", "axis", "subject"):
            value = Term("child") if field == "subject" else getattr(self.personal.frame, field)
            frame = replace(fine.frame, **{field: value})
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, "different frames"):
                fine.refines(Count(frame, [frame.bearers]))
        with self.assertRaises(ValueError):
            fine.refines(self.personal)

    def check_projection(self, source, target, links, expected):
        # Independently partition the links by each endpoint. An empty
        # group witnesses a class lost under projection.
        by_source = [{pair for pair in links if pair[0] in block}
                     for block in source.classes]
        by_target = [{pair for pair in links if pair[1] in block}
                     for block in target.classes]
        covers = all(by_source) and all(by_target)
        refines = all(any(a <= b for b in by_target) for a in by_source)
        self.assertEqual(covers and refines, expected)
        self.assertEqual(onto_function(source, target, links), expected)

    def test_links_and_their_projections(self):
        d, h, w = self.d, self.h, self.w
        links = {(d, w), (h, w)}
        self.check_projection(self.natural, self.personal, links, True)
        self.check_projection(self.personal, self.natural, {(w, d), (w, h)}, False)
        self.check_projection(self.natural, self.personal, {(d, w)}, False)
        # Missing a bearer is harmless if its class is still represented.
        self.check_projection(self.merged, self.personal, {(d, w)}, True)
        diagonal = {(d, d), (h, h)}
        self.check_projection(self.natural, self.merged, diagonal, True)
        self.check_projection(self.merged, self.natural, diagonal, False)
        # Equal counts cannot detect either a missing target or a split output.
        self.check_projection(self.natural, self.natural, {(d, d), (h, d)}, False)
        self.check_projection(self.natural, self.natural, diagonal | {(d, h)}, False)
        for key, expected in (("681", "open"), ("2014", "supported")):
            known = close((key,))
            self.assertEqual(status(known, "count(personalwills,one)"), expected)
            self.assertEqual(status(known, "count(naturalwills,one)"), "opposed")

    def test_study_states_both_hypotheses_and_the_counterexample(self):
        study = ROOT / "docs/studies/07-wills.md"
        self.assertTrue(study.is_file())
        section = study.read_text(encoding="utf-8").partition(
            "## Can refinement connect the two counts?")[2].split("\n## ")[0]
        prose = " ".join(section.split())
        self.assertIn("**Every class on each side occurs in a link.**", prose)
        self.assertIn("**Links from the same source class end in the same target class.**", prose)
        self.assertIn("The reverse links give one input two distinct outputs", prose)
        self.assertIn("common domain for refinement is now the **set of links**", prose)
        self.assertIn("Relative.Refinement.injective", prose)
        self.assertIn("FacultyMap.factor", prose)
