"""Hold the propositions fixed while varying their placement and force."""
from itertools import combinations
import json
import unittest
from unittest.mock import patch

from casaubon import agreement, catalog, conflicts, crosswalk, provenance, registry, retractions
from casaubon.theory import closure, supports
from tests.test_passage_scale import faces, layers, passage_grants, rank
from tests.test_agreement_topology import GRANTS, measure, skeleton, T


def both_titles():
    folder = registry.SOURCES / registry.DOCS["553"].case
    record = json.loads((folder / "case.json").read_text())["documents"]["553"]
    record["passages"]["Anathemas 2–3"].append(
        dict(literal=T, speaker="council", role="presupposed", grammar="apposition", grant=True))
    record["passages"]["Anathema 6"] = [
        dict(literal=T, speaker="council", role="argued", grammar="predicate", grant=True)]
    return registry._document("553", record, folder)


class OccurrenceTests(unittest.TestCase):
    def test_repeated_title_and_alternative_proof_costs(self):
        doc = both_titles()
        self.assertEqual(set(doc.claims), GRANTS["553"])
        self.assertEqual([o.role for o in doc.occurrences if o.literal == T],
                         ["presupposed", "argued"])
        keys = ("553", "Gregory101")
        fixed = {k: {g for p in catalog.load() if p.document == k for g in p.grants} for k in keys}
        two, six = ("553", "Anathemas 2–3"), ("553", "Anathema 6")
        gregory = ("Gregory101", registry.DOCS["Gregory101"].claims[T])
        for council, counts, routes in ((registry.DOCS["553"], (64, 208), [six]),
                                        (doc, (96, 224), [six, two])):
            with self.subTest(counts=counts), patch.dict(registry.DOCS, {"553": council}):
                rows = {(k, loc): grants for k in keys
                        for loc, grants in registry.DOCS[k].passage_grants().items()}
                self.assertEqual(len(rows), 8)
                shared = pooled = 0
                for n in range(9):
                    for choice in combinations(rows, n):
                        a, b = [fixed[k].union(*(rows[v] for v in choice if v[0] == k))
                                for k in keys]
                        shared += T in closure(a & b)
                        pooled += T in closure(a | b)
                self.assertEqual((shared, pooled), counts)
                self.assertEqual(crosswalk.minimum_shared_passage_additions(T, docs=keys),
                                 tuple((unit, gregory) for unit in routes))
                self.assertEqual(crosswalk.minimum_passage_additions(T, docs=keys),
                                 tuple((unit,) for unit in routes + [gregory]))

    def test_1994_extra_questions(self):
        fixed = {"!born(word,mary,divine)", "christotokos(mary)", "union",
                 "!suffered(word,divine)", T}
        birth = "born(word,mary,human)"
        verdicts = skeleton(GRANTS, True)
        for council, expected in ((registry.DOCS["553"], (birth, "sameperson(child,word)")),
                                  (both_titles(), (birth,))):
            with self.subTest(expected=expected), patch.dict(registry.DOCS, {"553": council}):
                rows = passage_grants()
                middle = frozenset({T, "christotokos(mary)", birth, "god(word)"})
                rows["1994", "titles"] = middle
                rows["1994", "earlier"] = rows.pop(("1994", "Union and Marian titles")) - middle
                least = layers(rows)[0]
                extra = sorted(verdicts.keys() - fixed)
                for n in range(len(expected) + 1):
                    solutions = []
                    for questions in combinations(extra, n):
                        selected = fixed.union(questions)
                        target = faces(verdicts, selected)
                        if rank(faces(least, selected), target, lambda v: v[0]):
                            self.assertEqual(measure(target)[0], 1)
                            self.assertEqual(agreement.triangle_class(
                                target, ("Gregory101", "Nestorius", "1994")), "nonzero")
                            solutions.append(questions)
                    self.assertEqual(solutions, [expected] if n == len(expected) else [])

    def test_withdrawals_and_reported_speech(self):
        record = dict(title="Trial", url="https://example.org", passages={
            "objection": [dict(literal="!union", speaker="visitor", role="quoted", grant=False)],
            "reply": ["union"], "recap": ["union"]})
        doc = registry._document("Trial", record, registry.SOURCES)
        self.assertEqual(doc.claims, {"union": "reply"})
        self.assertEqual(doc.passage_grants()["objection"], set())
        with patch.dict(registry.DOCS, {"Trial": doc}):
            graph = provenance.build_graph(["Trial"])
            self.assertNotIn("!union", graph)
            self.assertEqual([s["locator"] for s in graph["union"]], ["reply", "recap"])
            # Two uses at one witness cannot stand in for a second witness.
            shared = conflicts._shared_graph(["Trial", "381"], set(), "passage")
            self.assertNotIn("union", shared)
            routes = [{("Trial", "union"), "rule"}]
            self.assertEqual(provenance.passage_routes(routes, 0), (None, 0))
            projected, remaining = provenance.passage_routes(routes, 1)
            self.assertEqual(remaining, 0)
            self.assertEqual(projected, {frozenset({("Trial", loc), "rule"})
                                         for loc in ("reply", "recap")})
            for passages, count in ((True, 2), (False, 1)):
                report = retractions.analyze("union", docs=["Trial"], passages=passages)
                self.assertEqual(len(report["solutions"]), 1)
                self.assertEqual(len(report["solutions"][0]["remove"]), count)

    def test_chalcedon_cites_two_different_clauses_for_nestorius(self):
        passages = registry.DOCS["451"].passage_grants()
        requests = [("god(word)", "Nestorius"), ("!suffered(word,divine)", "Nestorius")]
        basis = supports(frozenset.union(*GRANTS.values())).requirements
        separate = agreement.passage_choices(passages, GRANTS, basis, requests)
        self.assertEqual(separate["eligible"], {
            requests[0]: {"Definition, final confession"},
            requests[1]: {"Definition, exclusions"}})
        self.assertFalse(separate["fixed"])
        whole = agreement.passage_choices({"451": GRANTS["451"]}, GRANTS, basis, requests)
        self.assertEqual(whole["fixed"], {"451"})

    def test_nicaea_reports_the_claim_it_rejects(self):
        statement = "priorabsence(word)"
        links = {p.id: set(p.grants) for p in catalog.load()}
        record = dict(title="Trial", url="https://example.org", passages={
            "quotation": [dict(literal=statement, speaker="opponents", role="quoted", grant=False)],
            "judgment": list(links["nicaea-before"])})
        doc = registry._document("Trial", record, registry.SOURCES)
        self.assertEqual(doc.passage_grants()["quotation"], set())
        self.assertEqual(closure(doc.claims), {"!" + statement})
        self.assertEqual(closure(links["arius-ages"]), {"beforeages(word)"})
        self.assertEqual(closure(links["arius-before"]), {statement})
        latin = links["nicaea-latin"]
        self.assertEqual(closure(latin), {"!created(word)", "sameessence(word,father)"})
        father = "begotten(word,father)"
        self.assertEqual(closure(latin | {father}) & closure(GRANTS["Arius"]), {father})
        self.assertNotIn("!" + statement, closure(latin | {father}))

    def test_nestorius_with_and_without_the_presupposition(self):
        warning = next(p for p in catalog.load() if p.id == "nestorius-passion")
        narrow = set(warning.grants)
        self.assertEqual(narrow, {"!suffered(word,divine)"})
        birth = {"born(word,mary,human)"}
        self.assertNotIn(T, closure(narrow | birth))
        wider = narrow | {"god(word)"}
        self.assertIn(T, closure(wider | birth))
        self.assertNotIn("!born(word,mary,divine)", closure(wider))
        self.assertNotIn("christotokos(mary)", closure(wider))

    def test_annotation_validation(self):
        for fields in ({"role": "unknown"}, {"grant": 1}, {"source": "other"},
                       {"grammar": " "}, {"speaker": ""}, {"literal": "bad!"}):
            item = dict(literal=T, role="conceded", grant=False) | fields
            record = dict(title="Trial", url="https://example.org", passages={"a": [item]})
            with self.subTest(fields=fields), self.assertRaisesRegex(ValueError, "Trial passage"):
                registry._document("Trial", record, registry.SOURCES)
