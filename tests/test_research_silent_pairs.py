"""Check the article's partition, whole-document pools and hypothetical trials."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import unittest

from casaubon import dialogue
from casaubon.language import parse_phrase


RESEARCH = Path(__file__).resolve().parents[1] / "docs/research"
DOCS = dialogue.DOCS
SYMBOL = {"open": ".", "supported": "+", "opposed": "-", "both": "B"}


def vector(known, questions):
    return "".join(SYMBOL[dialogue.status(known, q)] for q in questions)


def independent_vector(grants, questions):
    """Search backwards from each sign using only the acyclic rule inputs."""
    def follows(sign):
        return sign in grants or any(
            all(follows(p) for p in rule.premises)
            for rule in dialogue.RULES.values() if rule.conclusion == sign
        )

    return "".join(".+-B"[follows(q) + 2 * follows("!" + q)] for q in questions)


class SilentPairsTests(unittest.TestCase):
    def setUp(self):
        article = RESEARCH / "silent-pairs.md"
        self.assertTrue(article.is_file(), article)
        self.paper = article.read_text(encoding="utf-8")
        self.questions = [str(q) for phrase in dialogue.PHRASES
                          for q in parse_phrase(phrase).readings.values()]
        self.groups = defaultdict(list)
        for key in DOCS:
            row = vector(dialogue.close([key]), self.questions)
            self.assertEqual(row, independent_vector(DOCS[key].claims, self.questions), key)
            self.groups[row].append(key)
        self.ties = [pair for group in self.groups.values() for pair in combinations(group, 2)]

    def test_partition_and_every_third_key(self):
        self.assertEqual((len(DOCS), len(dialogue.PHRASES), len(self.questions),
                          len(set(self.questions)), len(self.groups), len(self.ties)),
                         (22, 7, 16, 13, 11, 39))
        table = [f"| `{row}` | {', '.join(keys)} |" for row, keys in self.groups.items()]
        self.assertEqual([line for line in self.paper.splitlines() if line.startswith("| `")],
                         table)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](silent-pairs.md) | No split in 780 comparisons. | "
                      "[Exhaustive check](../../tests/test_research_silent_pairs.py)", index)
        singles = {key: set(dialogue.close([key])) for key in DOCS}
        pools = {}
        for a, b in combinations(DOCS, 2):
            grants = DOCS[a].claims.keys() | DOCS[b].claims.keys()
            actual = vector(dialogue.close([a, b]), self.questions)
            self.assertEqual(actual, independent_vector(grants, self.questions), (a, b))
            self.assertEqual(actual, vector(singles[a] | singles[b], self.questions), (a, b))
            pools[frozenset((a, b))] = actual
        trials = [(a, b, c) for a, b in self.ties for c in DOCS if c not in (a, b)]
        self.assertEqual((len(pools), len(trials)), (231, 780))
        self.assertEqual([(a, b, c) for a, b, c in trials
                          if pools[frozenset((a, c))] != pools[frozenset((b, c))]], [])
        self.assertIn("0 of 39 ties broke in 780 comparisons", self.paper)

    def test_split_requires_both_denials_without_union(self):
        targets = set(self.questions) | {"!" + q for q in self.questions}
        joins = {name: rule.premises for name, rule in dialogue.RULES.items()
                 if rule.conclusion in targets and len(rule.premises) > 1}
        self.assertEqual(joins, {
            "passion": ("sameperson(child,word)", "suffered(child,human)"),
            "united": ("union", "!fusion", "!divided"),
        })
        inputs = sorted(set().union(*joins.values()))
        self.assertEqual(len(inputs), 5)
        self.assertTrue(all(rule.conclusion not in inputs for rule in dialogue.RULES.values()))
        for premise, keys in [("!divided", {"451", "553", "2014"}),
                              ("suffered(child,human)", {"431"})]:
            self.assertEqual({k for k in DOCS if premise in DOCS[k].claims}, keys)
            for key in keys:
                self.assertTrue(all(set(ps) <= DOCS[key].claims.keys()
                                    for ps in joins.values() if premise in ps))

        expected = {frozenset(("431", "Gregory101"))}
        expected.update(frozenset(("1994", key)) for key in self.groups["." * 16]
                        if key != "1994")
        self.assertEqual(len(expected), 9)
        for size in range(len(inputs) + 1):
            for extra in combinations(inputs, size):
                rows = {k: targets.intersection(dialogue.close([k], dict.fromkeys(extra, "trial")))
                        for k in DOCS}
                splits = {frozenset((a, b)) for a, b in self.ties if rows[a] != rows[b]}
                separates = {"!fusion", "!divided"} <= set(extra) and "union" not in extra
                self.assertEqual(splits, expected if separates else set(), extra)
        self.assertIn("4 of 32 subsets broke the same 9 ties", self.paper)

    def test_single_grant_deletions_from_third_witness(self):
        questions = sorted(set(self.questions))
        self.assertEqual(len(questions), 13)
        for key, count in [("451", 14), ("553", 15), ("2014", 8)]:
            grants = DOCS[key].claims
            self.assertEqual(len(grants), count)
            self.assertIn("union", grants)
            self.assertEqual(dialogue.status(dialogue.close([key]), "united"), "supported")
            for drop in grants:
                with self.subTest(key=key, drop=drop):
                    local = {p: "trial" for p in grants if p != drop}
                    third = dialogue.close(local=local)
                    cyril = dialogue.close(["431"], local)
                    gregory = dialogue.close(["Gregory101"], local)
                    differences = {q for q in questions
                                   if dialogue.status(cyril, q) != dialogue.status(gregory, q)}
                    self.assertEqual(differences, {"united"} if drop == "union" else set())
                    if drop == "union":
                        expected = ["open", "supported", "open"]
                    elif drop in ("!fusion", "!divided"):
                        expected = ["open"] * 3
                    else:
                        expected = ["supported"] * 3
                    self.assertEqual([dialogue.status(c, "united")
                                      for c in (third, cyril, gregory)], expected)
        self.assertIn("Only withholding `union` split the pair in each mapping.",
                      " ".join(self.paper.split()))

    def test_transcripts_and_deletions(self):
        human = "suffered(word,human)"
        self.assertIn(human, DOCS["Gregory101"].claims)
        rival = DOCS["Gregory101"].claims.keys() - {human}
        self.assertEqual(independent_vector(rival, [human, "suffered(word,divine)"]), ".-")
        self.assertEqual(dialogue.close(["431"])[human].origin.split()[0], "passion")
        blocks = [part.split("\n```", 1)[0].splitlines()
                  for part in self.paper.split("```text\n")[1:]]
        self.assertEqual(len(blocks), 2)
        start = ["use none", "A uses 431", "B uses Gregory101"]
        queries = ["C ? united", "A&C ? united", "B&C ? united"]
        for moves, middle, verdicts in [
            (blocks[0], ["C uses 2014"], ["supported"] * 3),
            (blocks[1], ["C - fusion", "C - divided"], ["open", "supported", "open"]),
        ]:
            self.assertEqual(moves, start + middle + queries)
            session = dialogue.run(moves, quiet=True)
            self.assertEqual([s[3] for s in session.samples if s[2] == "united"], verdicts)
        for drop in ("C - fusion", "C - divided"):
            session = dialogue.run([m for m in blocks[1] if m != drop], quiet=True)
            self.assertEqual([s[3] for s in session.samples if s[2] == "united"], ["open"] * 3)
