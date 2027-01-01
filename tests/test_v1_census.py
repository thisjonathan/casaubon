"""Check the documentary coverage of the two Passion pairs."""
from itertools import combinations
import json
import re
import unittest

from casaubon import agreement, catalog, dialogue, theory
from casaubon.registry import DOCS, ROOT
from tests.test_agreement_topology import M, P, T, measure, skeleton


PAPER = ROOT / "docs/research/triangle-evidence.md"
LINKS = {
    "E04": ("Gregory101", T),
    "E05": ("Gregory101", M),
    "E09": ("553", M),
    "E10": ("553", T),
    "E11": ("553", "crucified(word,human)"),
}


class TriangleEvidence(unittest.TestCase):
    def test_passage_routes(self):
        # Follow the paper's line links to the excerpts and their context notes.
        paper = PAPER.read_text(encoding="utf-8") if PAPER.is_file() else ""
        packet = ROOT / "sources/_editions/passages.json"
        lines = packet.read_text(encoding="utf-8").splitlines()
        reached = set()
        for path, start, end in re.findall(r"\]\(([^)#]+)#L(\d+)-L(\d+)\)", paper):
            if (PAPER.parent / path).resolve() != packet.resolve():
                continue
            span = "\n".join(lines[int(start) - 1:int(end)])
            row = json.loads(span.rstrip(","))
            self.assertTrue(row["excerpt"] and row["context"])
            reached.add((row["id"], row["document"]))
        expected = {(key, doc) for key, (doc, _) in LINKS.items()}
        self.assertLessEqual(expected | {("E08", "553"), ("E12", "Gregory101")}, reached)

    def test_three_inventories(self):
        full = {key: frozenset(doc.claims) for key, doc in DOCS.items()}
        linked = dict.fromkeys(full, frozenset())
        for row in catalog.load():
            if row.document:
                linked[row.document] |= frozenset(row.grants)
        extended = linked.copy()
        for key, sign in LINKS.values():
            self.assertIn(sign, full[key] - extended[key])
            extended[key] |= {sign}

        for grants, count, signs, pairs in (
            (linked, 32, 30, 435), (extended, 37, 32, 496), (full, 114, 65, 2080)
        ):
            with self.subTest(links=count):
                self.assertEqual(sum(map(len, grants.values())), count)
                basis = theory.supports(frozenset.union(*grants.values())).requirements
                families = {q: facets for q, supports in basis.items()
                            if (facets := agreement.complex_data(grants, supports)["facets"])}
                # Independently close actual intersections for vertices, edges and
                # triangles, then reduce the boundary matrices as bit vectors.
                faces = skeleton(grants)
                self.assertEqual(families.keys(), faces.keys())
                self.assertEqual(len(faces), signs)
                for q, facets in families.items():
                    supplied = {face for facet in facets for size in (1, 2, 3)
                                for face in combinations(sorted(facet), size)}
                    self.assertEqual(supplied, faces[q], q)
                ranks = {(a, b): measure(faces[a] | faces[b])
                         for a, b in combinations(sorted(faces), 2)}
                self.assertEqual(len(ranks), pairs)
                exceptions = {pair: result for pair, result in ranks.items() if result[0]}
                expected = {} if grants is linked else {
                    (M, P): (1, "nonzero"), (P, T): (1, "nonzero")}
                self.assertEqual(exceptions, expected)
                self.assertEqual(agreement.census(families), [
                    dict(claims=list(pair), betti1=n) for pair, (n, _) in exceptions.items()])
                if grants is linked:
                    self.assertIn(P, faces)
                    self.assertTrue({M, T}.isdisjoint(faces))
                    self.assertFalse(grants["553"])
                    continue

                cautious = dict(grants, Gregory101=grants["Gregory101"] - {P})
                explicit = grants.copy()
                explicit["553"] |= {P}
                self.assertEqual(dialogue.status(theory.closure(cautious["Gregory101"]), P),
                                 "open")
                self.assertEqual(theory.closure(explicit["553"]), theory.closure(grants["553"]))
                for trial, cycle in ((cautious, "absent"), (explicit, "boundary")):
                    revised = skeleton(trial)
                    self.assertEqual(revised.keys(), faces.keys())
                    for q in M, T:
                        self.assertEqual(measure(revised[P] | revised[q]), (0, cycle))
