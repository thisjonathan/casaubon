"""Compare hypothetical denials at the input and at the display."""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
GRANTS = {key: set(doc.claims) for key, doc in DOCS.items()}
HEADS = defaultdict(list)
SIGNS = set.union(*GRANTS.values())
for rule in RULES.values():
    HEADS[rule.conclusion].append(rule.premises)
    SIGNS.update(rule.premises)
    SIGNS.add(rule.conclusion)
QUESTIONS = {p.removeprefix("!") for p in SIGNS}
MAXIM, MIND, HEALED = "requires(intellect)", "mind(word)", "healed(intellect)"


def subsets(items):
    ordered = sorted(items)
    for size in range(len(ordered) + 1):
        for group in combinations(ordered, size):
            yield set(group)


def backward(grants):
    """Test both signs separately, following every possible last rule."""
    @cache
    def proves(p):
        return p in grants or any(all(proves(x) for x in body)
                                  for body in HEADS.get(p, ()))

    return {p for q in QUESTIONS for p in (q, "!" + q) if proves(p)}


def defaults(record, selected):
    return {"!" + q for q in selected if dialogue.status(record, q) == "open"}


def forward(grants):
    return set(dialogue.close(local=dict.fromkeys(grants, "trial")))


class NegationPolicyTests(unittest.TestCase):
    def setUp(self):
        paper = RESEARCH / "negation-policy.md"
        self.assertTrue(paper.is_file(), paper)
        self.paper = paper.read_text(encoding="utf-8")

    def test_complete_table(self):
        self.assertEqual((len(GRANTS), len(RULES), len(QUESTIONS)), (22, 61, 65))
        totals = Counter()
        conflicts = defaultdict(set)
        cascades = {}
        for key, grants in GRANTS.items():
            base = set(dialogue.close([key]))
            self.assertEqual(base, backward(grants))
            added = defaults(grants, QUESTIONS)
            early = set(dialogue.close([key], dict.fromkeys(added, "trial")))
            late = base | defaults(base, QUESTIONS)
            # For the complete selection, construct both records again
            # by unsigned set difference, independently of status().
            missing = QUESTIONS - {p.removeprefix("!") for p in grants}
            blanks = QUESTIONS - {p.removeprefix("!") for p in base}
            self.assertEqual(early, backward(grants | {"!" + p for p in missing}))
            self.assertEqual(late, base | {"!" + p for p in blanks})
            for q in QUESTIONS:
                row = tuple(dialogue.status(s, q).upper() for s in (base, late, early))
                totals[row] += 1
                if row == ("SUPPORTED", "SUPPORTED", "BOTH"):
                    conflicts[q].add(key)
            extra = early - base - added
            if extra:
                cascades[key] = extra
        self.assertEqual(cascades, {k: {"united"} for k in ("Vincent14", "431", "1994", "681")})
        self.assertEqual(conflicts, {
            "born(word,mary,human)": {"431", "451"},
            "theotokos(mary)": {"431", "451"},
            "suffered(word,human)": {"431", "553", "Leo28"},
            "united": {"451", "553", "2014"},
            "honourreaches(icon,word)": {"787"},
            "proceeds(spirit,father)": {"1439", "Augustine5"},
            "proceeds(spirit,word)": {"1439", "Augustine5"},
        })
        self.assertEqual(totals, {
            ("OPEN", "OPPOSED", "OPPOSED"): 1249,
            ("OPEN", "OPPOSED", "BOTH"): 4,
            ("SUPPORTED", "SUPPORTED", "BOTH"): 15,
            ("SUPPORTED", "SUPPORTED", "SUPPORTED"): 86,
            ("OPPOSED", "OPPOSED", "OPPOSED"): 76,
        })
        rows = {"| " + " | ".join((*row, str(n))) + " |" for row, n in totals.items()}
        self.assertCountEqual([line for line in self.paper.splitlines()
                               if line.startswith(("| OPEN ", "| SUPPORTED ", "| OPPOSED ", "| BOTH "))],
                              rows)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        entry, = [line for line in index.split("## Investigations\n")[1].splitlines()
                  if "](negation-policy.md)" in line]
        self.assertIn("15", entry)
        self.assertIn("../../tests/test_inquiry_negation_policy.py", entry)

    def test_all_relevant_selections(self):
        consumers = {p for r in RULES.values() for p in r.premises}
        self.assertEqual({p for p in consumers if p.startswith("!")},
                         {"!fusion", "!divided", "!" + MIND})
        self.assertTrue(consumers.isdisjoint({"united", "!" + HEALED}))
        self.assertTrue(HEADS.keys().isdisjoint({"union", "fusion", "divided", MIND,
                                                "!fusion", "!divided", MAXIM, "!" + MIND}))
        trials = [*GRANTS.values(), GRANTS["Vincent14"] - {"!fusion"},
                  *subsets({MAXIM, HEALED})]
        checked = 0
        for grants in trials:
            base = backward(grants)
            self.assertEqual(base, forward(grants))
            inferred = {p for p in base - grants if not p.startswith("!")}
            relevant = inferred | {"fusion", "divided", MIND, HEALED}
            for selected in subsets(relevant):
                checked += 1
                added = defaults(grants, selected)
                early = forward(grants | added)
                late = base | defaults(base, selected)
                self.assertEqual(early, backward(grants | added))
                # Predict the entire difference without closing either trial.
                premature = {"!" + p for p in inferred & selected if "!" + p not in base}
                expected = premature.copy()
                if ("union" in grants and "united" not in base
                        and {"!fusion", "!divided"} <= grants | added):
                    expected.add("united")
                if MAXIM in grants and "!" + MIND in added and "!" + HEALED not in late:
                    expected.add("!" + HEALED)
                self.assertEqual(early, late | expected)
                self.assertEqual(early - late, expected)
                self.assertEqual(forward(late), early - premature)
        self.assertEqual(checked, 848)

    def test_minimal_defaults_and_masking(self):
        empty_defaults = defaults(set(), QUESTIONS)
        self.assertEqual(forward(empty_defaults), empty_defaults)
        self.assertEqual(forward({MAXIM, "!" + MIND}), {MAXIM, "!" + MIND, "!" + HEALED})
        for key, needed in (("Vincent14", {"divided"}), ("431", {"divided", "fusion"}),
                            ("1994", {"divided", "fusion"}), ("681", {"divided", "fusion"})):
            grants = GRANTS[key]
            for selected in subsets({"fusion", "divided"}):
                early = forward(grants | defaults(grants, selected))
                self.assertEqual("united" in early, needed <= selected, (key, selected))
        rival = GRANTS["Vincent14"] - {"!fusion"}
        self.assertNotIn("united", forward(rival | defaults(rival, {"divided"})))
        self.assertIn("united", forward(rival | defaults(rival, {"fusion", "divided"})))
        self.assertNotIn("!" + HEALED, forward(GRANTS["Gregory101"] |
                                                defaults(GRANTS["Gregory101"], {MIND})))
        for grants in subsets({MAXIM, HEALED}):
            for selected in subsets({MIND, HEALED}):
                early = forward(grants | defaults(grants, selected))
                late = forward(grants) | defaults(forward(grants), selected)
                visible = MAXIM in grants and MIND in selected and (
                    HEALED in grants or HEALED not in selected)
                self.assertEqual(early - late, {"!" + HEALED} if visible else set())

    def test_replay_vincent(self):
        original = ["use none", "A uses Vincent14", "A ? united",
                    "A - divided", "A - united", "A ? united"]
        self.assertIn("\n".join(original), self.paper)
        for indices, verdict in [([], "both"), ([4], "supported"), ([3], "opposed"),
                                 ([3, 4], "open")]:
            lines = [line for i, line in enumerate(original) if i not in indices]
            answer = dialogue.trace_judgments(lines)[-1].answer
            self.assertEqual((answer.documents, answer.query, answer.verdict),
                             (("Vincent14",), "united", verdict))
            self.assertEqual(set(answer.assumptions),
                             {s for i, s in [(3, "!divided"), (4, "!united")] if i not in indices})
