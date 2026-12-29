"""Replay the comparisons in the research guide with the same witness names."""
from dataclasses import replace
from itertools import combinations
import unittest

from casaubon import agreement, dialogue, observations, plurals, reception, standpoints, theory
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, M, P, close, measure, skeleton


K = "crucified(word,human)"
BIRTH = "born(child,mary,human)"
OLD = ("553", "Cyril12", "Gregory101")
NEW = ("431", "451", "553")


def faces(facets):
    return frozenset(f for group in facets for n in (1, 2, 3)
                     for f in combinations(sorted(group), n))


class StudyGuide(unittest.TestCase):
    def test_citation_and_audience(self):
        replies = plurals.verse_choices()
        creation, babel = (replies["Sanhedrin 38b", chapter] for chapter in (1, 11))
        self.assertEqual((creation.cited, babel.cited), (27, 5))
        self.assertIn(8, babel.singulars)
        for reply, later in ((creation, True), (babel, False), (replace(babel, cited=8), True)):
            score = plurals.assess_verse(reply)
            self.assertEqual((score.nearby, score.later), (True, later))
        replies = plurals.creation_replies()["Genesis Rabbah 8.9"]
        pooled = replies["visitors"] | replies["students"]
        for allow in (False, True):
            rules = plurals.adequacy_rules(allow_later_generation=allow)
            for turn in replies.values():
                self.assertNotIn("both_tasks", theory.closure(turn, rules))
            self.assertEqual("both_tasks" in theory.closure(pooled, rules), allow)

    def test_contributors(self):
        records = plurals.contributions()
        # Map roles within a formation, leaving the first vehicle unmatched.
        actors = {"God": "Demiurge", "powers": "young gods"}
        parts = {"rational part": "rational soul", "mortal part": "perishable constituents"}
        flight = records["Flight 68–72"]
        self.assertEqual({(r.occasion, r.whole) for r in flight}, {("formation", "composite human")})
        image = {plurals.Contribution(actors[r.actor], "reported formation",
                                      parts[r.component], "living being") for r in flight}
        report = records["Proclus via Domaradzki"]
        self.assertLess(image, report)
        self.assertEqual(report - image, {
            plurals.Contribution("Demiurge", "reported formation", "first vehicle", "living being")})
        self.assertEqual(plurals.assess_need(plurals.readings()["Confusion 175"]),
                         {("Father", "powers", "entrusted work"): "counterexample"})

    def test_reception(self):
        # Hold the clauses of Op. 8 fixed and vary only the step to reference.
        for bridges, expected in (((), "open"), (("power-as-referent",), "supported")):
            row = reception.read("op8", bridges=bridges)
            self.assertEqual(row["divine-both"], "supported")
            self.assertEqual(row["divine-referent"], expected)
        with self.assertRaises(ValueError):
            reception.read("op7", trial=True,
                           bridges=("essential-is-human", "essential-is-divine"))

    def test_common_rule(self):
        self.assertEqual(GRANTS["Cyril12"], {K, P})
        for record, expected in (({K, P}, "supported"), ({K}, "open")):
            a = standpoints.Reader(record, RULES)
            b = standpoints.Reader(record, RULES.keys() - {"cross"})
            self.assertEqual(standpoints.compare(a, b, P), {
                "editor": "supported", "left": "supported", "right": expected,
                "shared": expected})

    def test_named_cycles(self):
        layers = getattr(observations, "agreement_layers", None)
        self.assertTrue(callable(layers), "observations.agreement_layers is required")
        self.assertEqual(len(GRANTS), 22)
        questions = (P, M, BIRTH)
        short = {"Cyril12": frozenset({K})}
        direct = {"553": GRANTS["553"] | {P}}
        cautious = {"Gregory101": GRANTS["Gregory101"] - {P}}
        baseline = layers(questions)
        self.assertEqual(agreement.inclusion(baseline.grounds, baseline.conclusions)["rank"], 0)
        new_edges = set(combinations(NEW, 2))
        self.assertEqual(new_edges - faces(baseline.grounds), {("431", "553")})
        self.assertLessEqual(new_edges, faces(baseline.conclusions))
        rows = []
        for label, edits, count, old, end in (
            ("Registered", {}, 1, "nonzero", "boundary"),
            ("Short XII", short, 0, "absent", "boundary"),
            ("Add Anathema 3 at 553", direct, 0, "boundary", "boundary"),
            ("Both edits", short | direct, 0, "absent", "boundary"),
            ("Capacity only", cautious, 0, "absent", "absent"),
        ):
            with self.subTest(label=label):
                records = GRANTS | edits
                changed = {key for key in records if close(records[key]) != close(GRANTS[key])}
                self.assertEqual(changed, set(edits) & {"Gregory101"})
                result = layers(iter(questions), replacements=edits)
                for full, facets, number, first, second in (
                    (False, result.grounds, count, old, "absent"),
                    (True, result.conclusions, 1, end, "nonzero"),
                ):
                    # Independent control closes intersections instead of indexing supports.
                    by_sign = skeleton(records, full)
                    control = frozenset.union(*(by_sign[q] for q in questions))
                    self.assertEqual(faces(facets), control)
                    self.assertEqual(measure(control), (number, first))
                    self.assertEqual(agreement.betti1(facets), number)
                    self.assertEqual(agreement.triangle_class(facets, OLD), first)
                    self.assertEqual(agreement.triangle_class(facets, NEW), second)
                rows.append(f"| {label} | {count} | {old} | 1 | {end} |")

        # A second reason for an existing edge is invisible in the union.
        cut = layers(questions, replacements=short)
        self.assertEqual(cut, layers(questions, replacements=short | direct))
        self.assertEqual(cut.grounds, layers(questions, replacements=cautious).grounds)
        self.assertEqual(faces(cut.grounds) ^ faces(baseline.grounds), {OLD[1:]})
        self.assertEqual(faces(layers(questions, replacements=direct).grounds)
                         ^ faces(baseline.grounds), {OLD})
        before, after = (layers([P], replacements=e) for e in (short, short | direct))
        pair = ("553", "Gregory101")
        self.assertEqual(faces(after.grounds) - faces(before.grounds), {pair})
        self.assertIn(pair, faces(layers([M]).grounds))
        self.assertNotIn(P, close(GRANTS["553"] & GRANTS["Gregory101"]))
        self.assertIn(P, close(direct["553"] & GRANTS["Gregory101"]))
        self.assertEqual(observations.assess(P, {"registered": GRANTS["Gregory101"],
                                                "capacity": cautious["Gregory101"]}).verdicts,
                         {"registered": "supported", "capacity": "open"})
        self.assertEqual(GRANTS, {k: frozenset(d.claims) for k, d in DOCS.items()})
        article = ROOT / "docs/research/README.md"
        self.assertTrue(article.is_file())
        self.assertIn("\n".join(rows), article.read_text(encoding="utf-8"))

    def test_signed_replacement(self):
        layers = getattr(observations, "agreement_layers", None)
        self.assertTrue(callable(layers), "observations.agreement_layers is required")
        sign = "!" + P
        self.assertEqual(layers([sign]).grounds, ())
        trial = layers([sign], replacements={"553": iter([sign]), "Cyril12": set()})
        self.assertEqual(trial.grounds, (("553",),))
        self.assertEqual(trial.conclusions, trial.grounds)
        with self.assertRaises(ValueError):
            layers([P], replacements={"unknown": {P}})

    def test_one_will(self):
        original = ROOT / "sources/07-wills/dialogue.txt"
        self.assertTrue(original.is_file())
        lines = original.read_text(encoding="utf-8").splitlines()
        reduced = ["use 681", "A ? one will", "A read will natural", "A ? one will",
                   "B read will personal", "B ? one will", "B uses 2014", "B ? one will"]
        self.assertEqual([lines[n - 1] for n in (2, 3, 4, 5, 10, 11, 13, 14)], reduced)
        for script in (lines, reduced):
            replies = [m.reply[0].split()[0] for m in dialogue.iter_history(script)
                       if m.text.endswith("? one will")]
            self.assertEqual(replies, ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
            answers = [r.answer for r in dialogue.trace_judgments(script)
                       if r.move.text.endswith("? one will")]
            self.assertEqual([a.verdict.upper() for a in answers], replies[1:])
            self.assertEqual([set(a.documents) for a in answers], [{"681"}, {"681"}, {"681", "2014"}])
            self.assertFalse(any(a.assumptions for a in answers))
