"""Recompute the case 01 attribution table and all its column projections."""
import unittest
from itertools import combinations, product

from casaubon import catalog, dialogue
from casaubon.compare import compare
from casaubon.registry import DOCS, ROOT


P = "priorabsence(word)"
N = "!" + P
PAPER = ROOT / "docs/research/attribution.md"
KEYS = ("Arius", "325")
SIGNS = {"+": {P}, "-": {N}, "0": set()}
VERDICT = {frozenset(s): v for s, v in [
    ([], "OPEN"), ([P], "SUPPORTED"), ([N], "OPPOSED"), ([P, N], "BOTH"),
]}


def trial(key, sign):
    """Replace the disputed grant in a private copy, retaining passage labels."""
    claims = dict(DOCS[key].claims)
    original = P if key == "Arius" else N
    locator = claims.pop(original)
    if sign != "0":
        claims[P if sign == "+" else N] = locator
    return dialogue.Speaker(claims={
        p: f"{key} · {where}" for p, where in claims.items()
    })


class AttributionTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")

    def test_sources_and_index(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("| [Who endorses prior absence?](attribution.md) | "
                      "Shared and pooled verdicts divide nine assignments into six classes. "
                      "| [Exhaustive check](../../tests/test_research_attribution.py) |",
                      index)
        records = {p.id: p for p in catalog.load()}
        for pid, key, grant in [("arius-before", "Arius", P), ("nicaea-before", "325", N)]:
            record = records[pid]
            self.assertEqual((record.document, record.grants), (key, (grant,)))
            self.assertIn(grant, DOCS[key].claims)
            self.assertIn(f"**`{key}` · {record.locator}**", self.paper)
            self.assertIn(f"[{pid}]({record.url})", self.paper)
            self.assertIn(f"> {record.excerpt}\n>\n> {record.gloss}", self.paper)
        original = (ROOT / "sources/01-nicaea/dialogue.txt").read_text(encoding="utf-8")
        reduced = [line for line in original.splitlines()
                   if " uses " in line or ("&" not in line and line.endswith("? " + P))]
        self.assertIn("\n".join(reduced), self.paper)
        samples = dialogue.run(reduced, quiet=True).samples
        self.assertEqual([sample[:4] for sample in samples], [
            (("Arius",), (), P, "supported"), (("325",), (), P, "opposed"),
        ])

    def test_table_and_minimum(self):
        # Independent model: membership in the direct grants suffices only
        # because no rule reads or writes either sign.
        for rule in dialogue.RULES.values():
            self.assertTrue({P, N}.isdisjoint((*rule.premises, rule.conclusion)))
        baseline = compare(*KEYS, P)
        self.assertEqual(baseline["common"], ["begotten(word,father)"])
        rows = {}
        for x, y in product(SIGNS, repeat=2):
            actual = compare(trial("Arius", x), trial("325", y), P)
            if x + y == "+-":
                for field in ("left", "right", "common", "pooled", "query"):
                    self.assertEqual(actual[field], baseline[field])
            for field, key, sign in zip(("left", "right"), KEYS, (x, y)):
                self.assertEqual(set(actual[field]), (set(DOCS[key].claims) - {P, N}) | SIGNS[sign])
            q = actual["query"]
            row = (q["left"], q["right"], dialogue.status(actual["common"], P), q["pooled"])
            a, b = SIGNS[x], SIGNS[y]
            expected = tuple(VERDICT[frozenset(s)] for s in (a, b, a & b, a | b))
            rows[x + y] = tuple(v.upper() for v in row)
            self.assertEqual(rows[x + y], expected, x + y)
        self.assertEqual(len(rows), 9)
        table = ["| Assignment | A | C | Shared | Pool |", "| --- | --- | --- | --- | --- |"]
        table.extend(f"| `{key}` | " + " | ".join(row) + " |" for key, row in rows.items())
        self.assertIn("\n".join(table), self.paper.split("\n\n"))
        counts = {}
        for size in range(5):
            for cols in combinations(range(4), size):
                counts[cols] = len({tuple(row[i] for i in cols) for row in rows.values()})
        self.assertEqual(len(counts), 16)
        self.assertEqual([n for cols, n in counts.items() if len(cols) == 2], [9, 5, 7, 5, 7, 6])
        self.assertEqual([cols for cols, n in counts.items() if n == 9 and len(cols) <= 2],
                         [(0, 1)])
        self.assertEqual(rows["+-"][2:], rows["-+"][2:])
        self.assertNotEqual(rows["+-"][:2], rows["-+"][:2])

        # Outside the nine rows, one inconsistent witness can mimic the split.
        letter = trial("Arius", "+")
        letter.claims[N] = "hypothetical additional denial"
        control = compare(letter, trial("325", "0"), P)
        self.assertEqual(control["query"], dict(claim=P, left="both", right="open", pooled="both"))
        self.assertEqual(control["common"], baseline["common"])

    def test_report_can_disappear(self):
        # Even a named verdict cannot attest a speech act.
        question = f"Voice ? {P}"
        report = f"Voice ~ {P}"
        self.assertIn(f"\n{report}\n{question}\n", self.paper)
        session = dialogue.Session()
        self.assertEqual(session.turn(report), [f"REPORTED  {P}  (no commitment)"])
        self.assertEqual(session.turn(question), [f"OPEN  {P}"])
        self.assertEqual(dialogue.Session().turn(question), [f"OPEN  {P}"])
