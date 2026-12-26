"""Reconstruction from a whole record of answers."""

from itertools import combinations, product
import unittest

from casaubon.dialogue import DOCS, PHRASES, READINGS, RULES, close, elaborate, flip, iter_history
from casaubon.registry import ROOT
from casaubon.theory import minimal, supports


RESEARCH = ROOT / "docs/research"
ARTICLE = RESEARCH / "alternative-grants.md"
N = "count(natures,two)"
K = "crucified(word,human)"
EXTRA = {N, K, "union", "!divided", "sameperson(child,word)", "suffered(child,human)"}


def questions():
    claims = [elaborate(phrase, {axis: sense})
              for phrase, (axis, _) in PHRASES.items() for sense in READINGS[axis]]
    return claims, set(claims).union(map(flip, claims))


def derive(stock):
    return set(close(local=dict.fromkeys(stock, "trial")))


def components(full):
    blocks = [{p} for p in full]
    for rule in RULES.values():
        if full.issuperset(rule.premises):
            edge = set(rule.premises) | {rule.conclusion}
            touching = [b for b in blocks if b & edge]
            blocks = [b for b in blocks if not b & edge] + [set.union(*touching)]
    return blocks


def enumerate_bases(stock, blocks, target):
    """Enumerate all local masks, including supersets. Combine independent choices."""
    count = 1
    families = []
    for block in blocks:
        available = sorted(stock & block)
        winners = []
        for size in range(len(available) + 1):
            for choice in combinations(available, size):
                if target & block <= derive(choice):
                    winners.append(frozenset(choice))
        count *= len(winners)
        families.append([s for s in winners if not any(t < s for t in winners)])
    return count, {frozenset().union(*parts) for parts in product(*families)}


def joint(requirements, target):
    family = {frozenset()}
    for p in sorted(target):
        family = minimal(a | b for a in family for b in requirements[p])
    return family


def supersets(stock, family):
    """Inclusion-exclusion over the upward sets of the minimal supports."""
    return sum((-1) ** (size + 1) * 2 ** len(stock - set().union(*group))
               for size in range(1, len(family) + 1)
               for group in combinations(family, size))


def describe(result):
    count, family = result
    return f"{count} ({', '.join(map(str, sorted(map(len, family))))})"


class AlternativeGrants(unittest.TestCase):
    def test_records(self):
        claims, signed = questions()
        self.assertEqual((len(DOCS), len(claims), len(signed)), (22, 16, 26))
        rows = []
        totals = [0, 0]
        for key, doc in DOCS.items():
            direct = set(doc.claims)
            full = set(close([key]))
            roots = full - {r.conclusion for r in RULES.values()
                            if full.issuperset(r.premises)}
            blocks = components(full)
            self.assertLessEqual(max(map(len, blocks)), 7)
            answers = full & signed
            cells = []
            for i, stock in enumerate((direct, full)):
                totals[i] += 2 ** len(stock)
                exact = enumerate_bases(stock, blocks, full)
                self.assertEqual(exact, (2 ** (len(stock) - len(roots)), {frozenset(roots)}))
                observed = enumerate_bases(stock, blocks, answers)
                family = joint(supports(stock).requirements, answers)
                self.assertLessEqual(len(family), 8)
                self.assertEqual(observed, (supersets(stock, family), family))
                if i == 0:
                    self.assertEqual(len(family), 2 if key == "Cyril12" else 1)
                cells.extend([str(exact[0]), describe(observed)])
            if len(observed[1]) > 1:
                rows.append(f"| `{key}` | {len(direct)}/{len(full)}/{len(roots)} | "
                            + " | ".join(cells) + " |")
        self.assertEqual(totals, [51346, 36063130])
        self.assertTrue(ARTICLE.is_file())
        article = ARTICLE.read_text(encoding="utf-8")
        self.assertEqual(len(rows), 7)
        self.assertEqual([line for line in article.splitlines() if line.startswith("| `")], rows)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("| [How many ways can a document be reconstructed from its consequences?]"
                      "(alternative-grants.md) | Exact closure has a least basis. For phrase answers, "
                      "six extra questions restore one across all 22 fragments. "
                      "| [Reconstruction test](../../tests/test_inquiry_alternative_grants.py) |", index)

    def test_chalcedon(self):
        self.assertTrue(ARTICLE.is_file())
        article = ARTICLE.read_text(encoding="utf-8")
        self.assertIn("```text\n", article)
        transcript = article.split("```text\n")[1].split("```")[0]
        lines = transcript.splitlines()
        self.assertEqual(len(lines), 7)
        for prefix, expected in [
            (["use 451", lines[3]], ["opposed", "supported", "supported"]),
            (lines[:4], ["opposed", "open", "supported"]),
            (lines[:2] + ["A + " + N, lines[3]], ["opposed", "supported", "supported"]),
            (lines[2:4], ["opposed", "open", "open"]),
        ]:
            moves = iter_history(prefix + lines[4:])
            self.assertEqual([m.samples[0][3] for m in moves if m.op == "?"], expected)

    def test_extra_questions(self):
        _, signed = questions()
        needed = {}
        for key in DOCS:
            full = set(close([key]))
            roots = {p for p in full if p not in derive(full - {p})}
            requirements = supports(full).requirements
            self.assertTrue(full.isdisjoint(map(flip, EXTRA)))
            augmented = (full & signed) | (full & EXTRA)
            self.assertEqual(joint(requirements, augmented), {frozenset(roots & augmented)})
            for p in EXTRA & full:
                # Even every other root together might fail to recover a phrase.
                if not full & signed <= derive(roots - {p}):
                    needed.setdefault(key, set()).add(p)
                    self.assertGreater(len(joint(requirements, augmented - {p})), 1)
        self.assertEqual(set().union(*needed.values()), EXTRA)
        self.assertEqual(needed["451"], {N, "union", "!divided"})
        self.assertEqual(needed["Cyril12"], {K})
        self.assertEqual(needed["431"], {"sameperson(child,word)", "suffered(child,human)"})
        full = set(close(["451"]))
        family = joint(supports(full).requirements, (full & signed) | {N})
        self.assertEqual(sorted(map(len, family)), [4, 5])
        self.assertFalse(full & signed <= derive(frozenset.intersection(*family)))
