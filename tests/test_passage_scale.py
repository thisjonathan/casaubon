"""Trace which passage cycles survive both closure and identification of witnesses."""
from itertools import combinations
import unittest

from casaubon import agreement
from casaubon.corpus import DOCS, RULES
from tests.test_agreement_topology import GRANTS, T, close, dimension, measure, skeleton


def passage_grants():
    return {(d, label): frozenset(g for g, ref in doc.claims.items() if ref == label)
            for d, doc in DOCS.items() for label in set(doc.claims.values())}


def layers(grants):
    least = {}
    for k, direct in grants.items():
        closed = close(direct)
        least[k] = closed - {r.conclusion for r in RULES.values()
                             if closed.issuperset(r.premises)}
        if not least[k] <= direct or close(least[k]) != closed:
            raise ValueError(f"Least presentation failed for {k}")
    return skeleton(least), skeleton(grants), skeleton(grants, True)


def rank(source, target, parent):
    """Images of source cycles modulo target triangle boundaries, over F₂."""
    vertices = {v: 1 << i for i, (v,) in enumerate(f for f in source if len(f) == 1)}
    edges = {f: 1 << (i + len(vertices)) for i, f in
             enumerate(f for f in target if len(f) == 2)}
    boundaries = [sum(edges[e] for e in combinations(t, 2)) for t in target if len(t) == 3]
    # In the span of (boundary, image) columns, projection onto the first
    # coordinates has kernel exactly the images of cycles in the second.
    first, both = [], []
    for edge in source:
        if len(edge) != 2:
            continue
        a, b = edge
        first.append(vertices[a] | vertices[b])
        x, y = parent(a), parent(b)
        both.append(first[-1] | (0 if x == y else edges[tuple(sorted((x, y)))]))
    return dimension(both + boundaries) - dimension(first) - dimension(boundaries)


def faces(layer, questions):
    return frozenset().union(*(layer.get(q, ()) for q in questions))


def census(sources, target, parent):
    rows = [[], [], []]
    for triple in combinations(sorted(target), 3):
        large = faces(target, triple)
        if not measure(large)[0]:
            continue
        # The three maps factor through one another, from least to full.
        for hits, layer in reversed(list(zip(rows, sources))):
            if not rank(faces(layer, triple), large, parent):
                break
            hits.append(triple)
    return rows


class PassageScale(unittest.TestCase):
    def test_all_triples(self):
        passages = passage_grants()
        self.assertEqual((len(passages), sum(map(len, passages.values()))), (37, 114))
        documents, parts = layers(GRANTS), layers(passages)
        self.assertEqual(len(documents[-1]), 65)
        self.assertEqual(parts[-1].keys(), documents[-1].keys())

        def identity(k):
            return k

        def parent(k):
            return k[0]

        for source, expected in ((documents, [213, 246, 270]), (parts, [2, 5, 8])):
            local = census(source, source[-1], identity)
            self.assertEqual(list(map(len, local)), expected)

        hits = census(parts, documents[-1], parent)
        self.assertEqual(list(map(len, hits)), [1, 2, 4])
        birth, title = "!born(word,mary,divine)", "christotokos(mary)"
        original = (birth, title, "union")
        self.assertEqual(hits[0], [original])
        self.assertEqual(agreement.triangle_class(faces(documents[-1], original),
                         ("431", "Nestorius", "1994")), "nonzero")
        for doc, extra in (("Nestorius", "union"), ("1994", birth)):
            # Changing the reading affects both the passage and its parent.
            trial = {k: g | {extra} if parent(k) == doc else g for k, g in passages.items()}
            verdicts = skeleton({**GRANTS, doc: GRANTS[doc] | {extra}}, True)
            self.assertEqual(rank(faces(layers(trial)[0], original),
                                  faces(verdicts, original), parent), 0)

        # Split the title paragraph before minimizing. Parent grants stay fixed.
        titles = frozenset((T, title))
        combined = passages.pop(("1994", "Union and Marian titles"))
        passages["1994", "argument"] = combined - titles
        passages["1994", "titles"] = titles
        self.assertIn(T, close(combined - titles))
        self.assertNotIn(T, close(titles - {T}))
        split = census(layers(passages), documents[-1], parent)
        replacement = ("!suffered(word,divine)", title, T)
        self.assertEqual(split[0], [replacement])
        self.assertEqual(agreement.triangle_class(faces(documents[-1], replacement),
                         ("Gregory101", "Nestorius", "1994")), "nonzero")

    def test_one_class_through_three_readings_of_1994(self):
        denied_birth, denied_passion = "!born(word,mary,divine)", "!suffered(word,divine)"
        title = "christotokos(mary)"
        questions = (denied_birth, title, "union", denied_passion, T)
        verdicts = skeleton(GRANTS, True)
        target = faces(verdicts, questions)
        self.assertEqual(measure(target)[0], 1)

        # Both rims contain the same edge, which occurs in no target boundary.
        c, g, n, d = "431", "Gregory101", "Nestorius", "1994"
        edge = tuple(sorted((n, d)))
        self.assertIn(edge, target)
        self.assertFalse(any(len(f) == 3 and set(edge) <= set(f) for f in target))

        def rim(*vertices):
            return set(combinations(sorted(vertices), 2))

        # A filling of the difference, using the two indicated verdicts.
        self.assertIn(tuple(sorted((c, g, n))), verdicts[denied_passion])
        self.assertIn(tuple(sorted((c, g, d))), verdicts[T])
        self.assertEqual(rim(c, n, d) ^ rim(g, n, d), rim(c, g, n) ^ rim(c, g, d))

        other = passage_grants()
        combined = other.pop((d, "Union and Marian titles"))
        titles = frozenset({T, title})
        birth = frozenset({"god(word)", "born(word,mary,human)"})
        self.assertEqual(combined - titles - birth, {"union", "count(subjects,one)"})
        marian = (d, "titles")
        nestorius = (n, DOCS[n].claims[title])
        gregory = (g, DOCS[g].claims[T])
        cyril = (c, DOCS[c].claims["union"])
        for window, third in ((titles, gregory), (titles | birth, None), (combined, cyril)):
            passages = {**other, marian: window}
            if combined - window:
                passages[d, "earlier"] = combined - window
            self.assertEqual(frozenset.union(*(v for k, v in passages.items() if k[0] == d)),
                             GRANTS[d])
            parents = {k: k[0] for k in passages}
            least, recorded, _ = layers(passages)
            for layer, via in ((least, third), (recorded, gregory)):
                with self.subTest(window=window, least=layer is least):
                    source = faces(layer, questions)
                    expected = int(via is not None)
                    self.assertEqual(rank(source, target, parents.__getitem__), expected)
                    self.assertEqual(agreement.map_rank(source, target, parents), expected)
                    if via is None:
                        self.assertEqual(measure(source)[0], 1)
                        neighbours = {v for f in source if len(f) == 2 and marian in f
                                      for v in f if v != marian}
                        self.assertEqual(neighbours, {nestorius})
                    else:
                        result = agreement.map_cycle(source, target, parents,
                                                     (marian, nestorius, via))
                        self.assertEqual(result["status"], "nonzero")
                        self.assertEqual(set(result["edges"]), rim(d, n, via[0]))
