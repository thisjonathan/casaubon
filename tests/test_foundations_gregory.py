"""Separate the scope of the maxim from the truth of its application."""
from itertools import combinations
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import RULES, SORTS
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT
from casaubon.terms import SortError


R, A, H = "requires(intellect)", "mind(word)", "healed(intellect)"
M, N = "!" + A, "!" + H


class GregoryReadings(unittest.TestCase):
    def test_whole_humanity_is_outside_the_faculty_sort(self):
        self.assertEqual(SORTS["Faculty"], ("intellect",))
        for question in ("requires(human)", "healed(human)"):
            with self.assertRaises(SortError) as error:
                assess(question, {"Whole": (A,)})
            self.assertEqual((error.exception.expected, error.exception.actual),
                             ("Faculty", "Nature"))

    def test_application_in_the_study(self):
        guide = ROOT / "docs/studies/12-gregory.md"
        self.assertTrue(guide.is_file())
        study = guide.read_text(encoding="utf-8")
        record, = (p for p in catalog.load() if p.id == "gregory-healing")
        self.assertEqual(record.document, "Gregory101")
        self.assertEqual(record.excerpt, "Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον")
        self.assertIn(record.excerpt, study)
        self.assertEqual(record.grants, (R,))
        letter = DOCS[record.document].claims
        passage = {p for p, location in letter.items() if location == letter[R]}
        self.assertEqual(passage, {A, R})
        readings = {"Clause": set(), "Application": set(record.grants),
                    "Whole": passage - {R}, "Passage": passage}
        hope = {name: grants | {H} for name, grants in readings.items()}
        self.assertEqual(dict(assess(A, hope).verdicts),
                         {"Clause": "open", "Application": "open",
                          "Whole": "supported", "Passage": "supported"})

        rows = {name: [name, label] for name, label in
                zip(readings, ("∅", "R", "A", "A R"), strict=True)}
        verdict = {(False, False): "open", (True, False): "supported",
                   (False, True): "opposed", (True, True): "both"}
        for extra, questions in ((set(), (A, H)), ({M}, (A, H)), ({M, H}, (H,))):
            family = {name: grants | extra for name, grants in readings.items()}
            for q in questions:
                actual = assess(q, family)
                for name, grants in family.items():
                    # Independent simultaneous rounds, retaining both signs.
                    known = grants.copy()
                    while True:
                        heads = {r.conclusion for r in RULES.values()
                                 if known.issuperset(r.premises)}
                        if heads <= known:
                            break
                        known.update(heads)
                    expected = verdict[q in known, "!" + q in known]
                    self.assertEqual(actual.verdicts[name], expected, (name, extra, q))
                    rows[name].append(expected.upper())

        header = ("| Reading | Grants | Mind | Healing | Mind after objection | "
                  "Healing after objection | Healing with objection and hope |")
        _, found, tail = study.partition(header)
        self.assertTrue(found, header)
        table = tail.strip().split("\n\n", 1)[0]
        self.assertEqual(table.splitlines()[1:],
                         ["| " + " | ".join(row) + " |" for row in rows.values()])

    def test_when_the_application_is_visible(self):
        # These are the only relevant heads, even with unrelated grants.
        self.assertEqual([(key, rule.premises, rule.conclusion)
                          for key, rule in RULES.items() if rule.conclusion in {R, A, H, M, N}],
                         [("healing", (R, M), N)])
        separated = set()
        for size in range(5):
            for grants in combinations((A, H, M, N), size):
                pair = {"without": grants, "with": (*grants, R)}
                for q in (A, H):
                    verdicts = assess(q, pair).attainable
                    if len(verdicts) > 1:
                        separated.add((q, grants))
        self.assertEqual(separated, {(H, (M,)), (H, (A, M)), (H, (H, M)), (H, (A, H, M))})
        # A direct denial masks the application even with the objection present.
        masked = {"Whole": (A, M, H, N), "Passage": (A, R, M, H, N)}
        self.assertEqual(assess(H, masked).attainable, {"both"})

    def test_reduction_without_readers_hope(self):
        guide = ROOT / "docs/studies/12-gregory.md"
        self.assertTrue(guide.is_file())
        original = (ROOT / "sources/12-gregory/dialogue.txt").read_text(encoding="utf-8")
        moves = [original.splitlines()[i - 1] for i in (3, 8, 10)]
        blocks = guide.read_text(encoding="utf-8").split("~~~dialogue\n")[1:]
        self.assertIn(moves, [b.partition("~~~")[0].splitlines() for b in blocks])
        for trial, grants, verdict in ((moves, (R, M), "opposed"),
                                       (moves[1:], (M,), "open"),
                                       (moves[::2], (R,), "open")):
            session = dialogue.run(trial, quiet=True)
            self.assertEqual(session.samples[-1][:4], ((), grants, H, verdict))
