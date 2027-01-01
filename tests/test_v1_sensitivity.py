"""Check the five parallel readings against the published comparison."""
from itertools import combinations, product
import json
import re
import unittest

from casaubon import agreement, dialogue, theory
from casaubon.language import parse_phrase
from casaubon.reading_probes import pooled_probes
from casaubon.registry import ROOT
from tests.test_agreement_topology import GRANTS, skeleton
from tests.test_research_witnesses import minima
from tests.test_warrant_scope_681 import QUESTIONS


FOUR = frozenset({"!fusion", "!changed", "!divided", "!separated"})
EMPTY = frozenset()
EDITIONS = (
    (EMPTY, EMPTY),
    ({"!fusion"}, EMPTY),
    ({"!divided"}, EMPTY),
    (FOUR, EMPTY),
    (FOUR, FOUR),
)


class ParallelPassages(unittest.TestCase):
    def selections(self, known, early, late):
        rows = []
        for text in dialogue.PHRASES:
            for a, b in combinations(parse_phrase(text).readings.values(), 2):
                rows.append({k for k, c in known.items()
                             if dialogue.status(c, str(a)) != dialogue.status(c, str(b))})
        self.assertEqual(len(rows), 11)
        ordinary = minima(rows, 1, 2)
        robust = minima(rows, 2, 6)
        partners = {"2014"} if "!fusion" in early else {"681", "2014"}
        self.assertEqual(ordinary, {frozenset(("553", k)) for k in partners})
        extras = [()]
        if "!fusion" in early:
            extras = [("Vincent14",), ("1994",)] if late else [("Vincent14",)]
        expected = {frozenset(("553", "681", "2014", h, s, *extra))
                    for h, s, extra in product(
                        ("362", "382", "Tert25"),
                        ("431", "Nestorius", "Cyril12", "Leo28", "451", "Gregory101"),
                        extras)}
        self.assertEqual(robust, expected)
        for group in robust:
            for lost in group:
                self.assertTrue(all(row & (group - {lost}) for row in rows))
        return [f"{len(next(iter(groups)))} / {len(groups)}" for groups in (ordinary, robust)]

    def winners(self, grants, late):
        probes = list(pooled_probes(grants))
        best = max(p.score for p in probes)
        self.assertEqual(best, (5, -1))
        winners = [p for p in probes if p.score == best]
        counts = ("count(subjects,one)", "!count(subjects,two)", "!count(subjects,three)")
        expected = {(frozenset(("theotokos(mary)", "union")), q,
                     frozenset(("Gregory101", "Vincent14"))) for q in counts}
        if late:
            expected.update((frozenset(("!fusion", p)), q, frozenset(("431", "Vincent14")))
                            for p, q in product(counts, ("!divided", "!separated", "united")))
        self.assertEqual({(frozenset(p.premises), p.conclusion, pair)
                          for p in winners for pair in p.affected}, expected)
        return len({p.pattern for p in winners})

    def test_parallel_table(self):
        self.assertEqual(sum(map(len, GRANTS.values())), 114)
        self.assertTrue(FOUR <= GRANTS["451"])
        expected = []
        for early, late in EDITIONS:
            grants = GRANTS | {"681": GRANTS["681"] | early, "1994": GRANTS["1994"] | late}
            known = {k: theory.closure(g) for k, g in grants.items()}
            sizes = self.selections(known, early, late)
            shared = skeleton(grants)
            faces = frozenset().union(*(shared[q] for q in QUESTIONS))
            rank = agreement.betti1(faces)
            self.assertEqual(rank, int("!divided" not in early))
            self.assertEqual(agreement.triangle_class(faces, ("451", "681", "2014")),
                             "nonzero" if rank else "boundary")
            failures = {r for r, test in theory.audit(grants).items() if not test.guards}
            mixed = early == {"!divided"}
            self.assertEqual(failures, {"united"} if mixed else set())
            pairs = {frozenset((a, b)): theory.closure(grants[a] | grants[b]) - known[a] - known[b]
                     for a, b in combinations(grants, 2)}
            self.assertEqual(len(pairs), 231)
            changes = {pair: signs for pair, signs in pairs.items() if signs}
            self.assertEqual(changes, {frozenset(("681", "Vincent14")): {"united"}} if mixed else {})
            patterns = "—" if failures else str(self.winners(grants, late))
            labels = ["four" if add == FOUR else next(iter(add), "—") for add in (early, late)]
            expected.append([*labels, *sizes, str(rank), str(len(changes)), patterns])

        paper = ROOT / "docs/research/parallel-passages.md"
        article = paper.read_text(encoding="utf-8") if paper.is_file() else ""
        links = re.findall(r"\]\(([^)#]+passages\.json)(?:#[^)]*)?\)", article)
        packet = ROOT / "sources/_editions/passages.json"
        self.assertIn(packet, [(paper.parent / link).resolve() for link in links])
        records = json.loads(packet.read_text(encoding="utf-8"))
        self.assertEqual({r["id"]: r["document"] for r in records
                          if r["id"] in {"E01", "E02", "E03"}},
                         {"E01": "451", "E02": "681", "E03": "1994"})
        rows = [[cell.strip(" `") for cell in line.strip("|").split("|")]
                for line in article.splitlines() if line.startswith("|")]
        self.assertCountEqual([row for row in rows if row[0] in {"—", "!fusion", "!divided", "four"}],
                              expected)
