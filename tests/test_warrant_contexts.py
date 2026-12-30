"""Can the same report answer both kinds of comparison in succession?"""

import unittest
from itertools import combinations

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import close, status
from casaubon.registry import ROOT
from casaubon.standpoints import Reader

C, I = "born(child,mary,human)", "sameperson(child,word)"
D, W = "god(word)", "born(word,mary,human)"
T = "theotokos(mary)"


def passage(key, locator):
    return frozenset(g for g, source in DOCS[key].claims.items() if source == locator)


def indistinguishable(answers, partners=None):
    """Refine equal answers by one operation until all remaining pairs persist."""
    if partners is None:
        partners = answers
    same = {(a, b) for a in answers for b in answers if answers[a] == answers[b]}
    while True:
        step = {(a, b) for a, b in same if all(
            (a & x, b & x) in same and (a | x, b | x) in same for x in partners)}
        if step == same:
            return same
        same = step


def guarded_pairs(answers, masks, admit):
    """Refine all pairs to stability. Only admitted retentions have successors."""
    def same_retention(left, right, relation):
        if not admit(left) or not admit(right):
            return admit(left) == admit(right)
        return (left, right) in relation

    guarded = {(a, b) for a in answers for b in answers if answers[a] == answers[b]}
    while True:
        step = {(a, b) for a, b in guarded if all(
            (a | p, b | p) in guarded and same_retention(a & p, b & p, guarded)
            for p in masks)}
        if step == guarded:
            return guarded
        guarded = step


class ContextTests(unittest.TestCase):
    def test_separate_questions_miss_a_mixed_context(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        closures = {s: Reader(s, RULES).closure() for s in states}
        answers = {s: status(c, T) for s, c in closures.items()}
        # Independent truth condition without consulting the rule table.
        for s in states:
            expected = D in s and (W in s or {C, I} <= s)
            self.assertEqual(answers[s], "supported" if expected else "open", s)

        pool = {s: tuple(answers[s | y] for y in states) for s in states}
        keep = {s: tuple(answers[s & x] for x in states) for s in states}
        short = frozenset({C, I})
        full = short | {W}
        self.assertEqual(closures[short], closures[full])
        self.assertEqual(pool[short], pool[full])
        self.assertEqual(keep[short], keep[full])

        # Divinity alone cannot detect any change in the route to birth.
        for query in (T, D):
            observed = {s: status(c, query) for s, c in closures.items()}
            rows = {s: tuple(observed[(s & x) | y] for x in states for y in states)
                    for s in states}
            same = indistinguishable(observed)
            self.assertEqual(same, {(a, b) for a in states for b in states
                                    if rows[a] == rows[b]})
            self.assertEqual(all((a, b) in same for a, b in combinations(states, 2)
                                 if closures[a] == closures[b]), query == D)
            self.assertEqual(len(set(rows.values())), 2 if query == D else 16)
            splits = {(s, g) for s in states for g in closures[s] - s
                      if g in inventory and rows[s] != rows[s | {g}]}
            self.assertEqual(splits, set() if query == D else {(short, W), (short | {D}, W)})

        table = []
        for label, s in (("CI", short), ("CIW", full)):
            results = [answers[s | {D}], answers[s & {W}], answers[(s & {W}) | {D}]]
            table.append("| " + " | ".join([label, *map(str.upper, results)]) + " |")
        self.assertEqual([answers[(s & {W}) | {D}] for s in (short, full)],
                         ["open", "supported"])
        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        self.assertIn("\n".join(table), paper.read_text(encoding="utf-8"))

    def test_whole_passage_equivalence(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        partners = {passage(key, loc).intersection(inventory)
                    for key, doc in DOCS.items() for loc in set(doc.claims.values())}
        self.assertTrue(all(C not in p or I in p for p in partners))
        self.assertEqual(passage("451", "Definition, final confession").intersection(inventory),
                         {C, I, D})

        def classes(masks):
            same = indistinguishable(answers, masks)
            return {frozenset(b for b in states if (a, b) in same) for a in states}

        registered = classes(partners)
        self.assertEqual(len(registered), 12)
        self.assertEqual({group for group in registered if len(group) > 1},
                         {frozenset((s, s | {I})) for s in states if not s & {C, I}})
        discrete = {frozenset((s,)) for s in states}
        trial = classes(partners | {frozenset({C})})
        self.assertEqual(trial, discrete)
        self.assertEqual(len(trial), 16)
        for extra in states:
            self.assertEqual(classes(partners | {extra}),
                             discrete if C in extra and I not in extra else registered, extra)

        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        self.assertIn(f"**{len(registered)} messages** for the {len(trial)} records",
                      paper.read_text(encoding="utf-8"))

    def test_shortest_whole_passage_comparison(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        masks = {passage(key, loc).intersection(inventory)
                 for key, doc in DOCS.items() for loc in set(doc.claims.values())}
        self.assertEqual(masks, {frozenset(s) for s in ((), (D,), (D, W), (C, I, D), (I, W))})
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        empty, child = frozenset(), frozenset({C})

        # Compare answer vectors for all words up to each depth. Prefixing
        # one move gives the next round, including words with repeated masks.
        rows = answers
        partitions = []
        for depth in range(5):
            partitions.append({frozenset(t for t in states if rows[t] == rows[s])
                               for s in states})
            self.assertEqual(rows[empty] == rows[child], depth < 3)
            if depth == 4:
                break
            rows = {s: (answers[s], tuple((rows[s | p], rows[s & p]) for p in masks))
                    for s in states}
        counts = list(map(len, partitions[:4]))
        self.assertEqual(counts, [2, 6, 10, 12])
        self.assertEqual(partitions[4], partitions[3])

        birth = passage("553", "Anathemas 2–3").intersection(inventory)
        confession = passage("451", "Definition, final confession").intersection(inventory)
        cross = passage("553", "Anathema 10").intersection(inventory)
        pair = [((s | birth) & confession) | cross for s in (empty, child)]
        self.assertEqual(pair, [{I, D}, {C, I, D}])
        self.assertEqual([answers[s] for s in pair], ["open", "supported"])

        proof = ROOT / "agda/Contextual.agda"
        self.assertTrue(proof.is_file())
        self.assertTrue(any(line.strip().startswith("short-separator :")
                            for line in proof.read_text(encoding="utf-8").splitlines()))
        paper = ROOT / "docs/research/minimal-pool.md"
        self.assertTrue(paper.is_file())
        finding = ", ".join(map(str, counts[:-1])) + f" and {counts[-1]} classes"
        self.assertIn(finding, paper.read_text(encoding="utf-8"))

    def test_guarded_whole_passage_comparison(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        masks = {passage(key, loc).intersection(inventory)
                 for key, doc in DOCS.items() for loc in set(doc.claims.values())}
        self.assertEqual(len(masks), 5)
        empty, identity = frozenset(), frozenset({I})
        self.assertIn((empty, identity), indistinguishable(answers, masks))

        # None ends the attempt. Even an empty pool has an ordinary answer.
        def retain(s, p):
            return s & p or None

        birth = passage("553", "Anathemas 2–3").intersection(inventory)
        confession = passage("451", "Definition, final confession").intersection(inventory)
        self.assertIsNone(retain(empty, birth))
        self.assertEqual(answers[retain(identity, birth)], "open")

        left, right = frozenset({C, W}), frozenset({I, W})
        rows = answers
        counts = []
        for depth in range(3):
            counts.append(len(set(rows.values())))
            self.assertEqual(rows[left] == rows[right], depth < 2)
            if depth < 2:
                rows = {s: (answers[s], tuple((rows[s | p], rows.get(retain(s, p)))
                                              for p in masks)) for s in states}
        self.assertEqual(counts, [2, 11, 16])
        first = [retain(s, confession) for s in (left, right)]
        self.assertEqual(first, [{C}, {I}])
        self.assertEqual([retain(s, birth) for s in first], [None, identity])

        proof = ROOT / "agda/Contextual.agda"
        self.assertTrue(proof.is_file())
        lines = proof.read_text(encoding="utf-8").splitlines()
        for theorem in ("guarded-necessary", "guarded-sufficient"):
            self.assertTrue(any(line.strip().startswith(theorem + " :") for line in lines),
                            theorem)

    def test_guarded_recovery_by_retention_only_availability(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        masks = {passage(key, loc).intersection(inventory)
                 for key, doc in DOCS.items() for loc in set(doc.claims.values())}
        self.assertEqual(masks, {frozenset(s) for s in ((), (D,), (D, W), (C, I, D), (I, W))})
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        ordinary = indistinguishable(answers, masks)

        # Nonempty words only. Close the masks under one more intersection
        # independently of both verdicts and the guarded transition system.
        meets = masks.copy()
        while (extended := meets | {x & p for x in meets for p in masks}) != meets:
            meets = extended
        self.assertEqual(meets - masks, {frozenset({I}), frozenset({W})})
        hits = {s: frozenset(x for x in meets if s & x) for s in states}
        availability = {(a, b) for a in states for b in states if hits[a] == hits[b]}
        joint = ordinary & availability

        def count(relation):
            return len({frozenset(b for b in states if (a, b) in relation) for a in states})

        self.assertEqual((count(availability), count(ordinary), count(joint)), (10, 12, 16))
        # Identity suffices for admission on either reading of Cyril II.
        # A second retention can isolate W, while pooling D tests the title.
        cyril = passage("431", "Cyril II, union and birth").intersection(inventory)
        birth = passage("553", "Anathemas 2–3").intersection(inventory)
        declaration = passage("1994", "Union and Marian titles").intersection(inventory)
        retained = [s & birth for s in (cyril, cyril | {W})]
        self.assertEqual(retained, [{I}, {I, W}])
        self.assertEqual([answers[s] for s in retained], ["open", "open"])
        self.assertEqual([bool(s & declaration) for s in retained], [False, True])
        self.assertEqual([answers[s | {D}] for s in retained], ["open", "supported"])

        guarded = guarded_pairs(answers, masks, bool)
        self.assertEqual(joint, guarded)
        self.assertEqual(joint, {(s, s) for s in states})

        proof = ROOT / "agda/Contextual.agda"
        self.assertTrue(proof.is_file())
        lines = proof.read_text(encoding="utf-8").splitlines()
        for theorem in ("separated-necessary", "separated-sufficient"):
            self.assertTrue(any(line.strip().startswith(theorem + " :") for line in lines),
                            theorem)

    def test_monotone_admission_directions(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        masks = {passage(key, loc).intersection(inventory)
                 for key, doc in DOCS.items() for loc in set(doc.claims.values())}
        self.assertEqual(len(answers), 16)
        self.assertEqual(masks, {frozenset(s) for s in ((), (D,), (D, W), (C, I, D), (I, W))})
        ordinary = indistinguishable(answers, masks)
        cross = passage("553", "Anathema 10").intersection(inventory)
        confession = passage("451", "Definition, final confession").intersection(inventory)
        birth = passage("553", "Anathemas 2–3").intersection(inventory)
        self.assertEqual((cross, confession, birth), ({D}, {C, I, D}, {I, W}))

        def two(s):
            return len(s) >= 2

        pair = frozenset(), frozenset({I})
        self.assertIn(pair, ordinary)
        # Every first retention fails, so no longer retention can succeed.
        self.assertFalse(any(two(s & p) for s in pair for p in masks))
        retained = [(s | cross) & confession for s in pair]
        self.assertEqual(retained, [{D}, {I, D}])
        self.assertEqual([two(s) for s in retained], [False, True])
        self.assertEqual([answers[s] for s in retained], ["open", "open"])
        self.assertNotIn(pair, guarded_pairs(answers, masks, two))

        def child(s):
            return C in s

        readings = frozenset({C, I}), frozenset({C, I, W})
        guarded = guarded_pairs(answers, masks, child)
        self.assertIn(readings, guarded)
        self.assertIn(tuple(s | cross for s in readings), guarded)
        self.assertNotIn(readings, ordinary)
        rejected = [s & birth for s in readings]
        self.assertEqual(rejected, [{I}, {I, W}])
        self.assertEqual([child(s) for s in rejected], [False, False])
        self.assertEqual([answers[s] for s in rejected], ["open", "open"])
        self.assertEqual([answers[s | cross] for s in rejected], ["open", "supported"])

        proof = ROOT / "agda/Contextual.agda"
        self.assertTrue(proof.is_file())
        lines = proof.read_text(encoding="utf-8").splitlines()
        for theorem in ("split-transfer", "split-sufficient", "recover-ordinary",
                        "recover-retentions"):
            self.assertTrue(any(line.strip().startswith(theorem + " :") for line in lines),
                            theorem)

    def test_retention_equivalence_under_permitted_supplies(self):
        inventory = (C, I, D, W)
        states = [frozenset(s) for n in range(5) for s in combinations(inventory, n)]
        answers = {s: status(Reader(s, RULES).closure(), T) for s in states}
        empty = passage("451", "Definition, exclusions").intersection(inventory)
        confession = passage("451", "Definition, final confession").intersection(inventory)
        cross = passage("553", "Anathema 10").intersection(inventory)
        self.assertEqual((empty, confession, cross), (set(), {C, I, D}, {D}))

        def admit(s):
            return {I, D} <= s

        identity = frozenset({I})
        self.assertFalse(admit(identity))
        self.assertFalse(admit(cross))
        self.assertTrue(admit(identity | cross))
        pair = empty, identity
        restricted = {empty, confession}
        for masks, stable in ((restricted, True), (restricted | {cross}, False)):
            with self.subTest(masks=masks):
                # The masks here are already closed under nonempty intersections.
                self.assertTrue(all(x & y in masks for x in masks for y in masks))
                rows = {s: frozenset(p for p in masks if admit(s & p)) for s in states}
                same = {(a, b) for a in states for b in states if rows[a] == rows[b]}
                self.assertEqual(len(same), 160)
                self.assertIn(pair, same)
                failures = {(a, b, p) for a, b in same for p in masks
                            if (a | p, b | p) not in same}
                self.assertEqual(not failures, stable)

                # A constant observation isolates legality from title verdicts.
                live = guarded_pairs(dict.fromkeys(states), masks, admit)
                self.assertEqual(live, same - {(a, b) for a, b, _ in failures})
                self.assertEqual(live == same, stable)
                self.assertEqual(len(live), 160 if stable else 96)
                ordinary = indistinguishable(answers, masks)
                self.assertIn(pair, ordinary)
                self.assertEqual(guarded_pairs(answers, masks, admit), ordinary & live)
                if not stable:
                    self.assertIn((*pair, cross), failures)
                    self.assertNotIn(pair, live)

        retained = [(s | cross) & confession for s in pair]
        self.assertEqual(retained, [{D}, {I, D}])
        self.assertEqual([admit(s) for s in retained], [False, True])
        self.assertEqual([answers[s] for s in retained], ["open", "open"])

        proof = ROOT / "agda/Contextual.agda"
        self.assertTrue(proof.is_file())
        lines = proof.read_text(encoding="utf-8").splitlines()
        for theorem in ("retain-equivalent", "append-keeps", "live-retentions",
                        "stable-sufficient", "stable-necessary", "stable-responses"):
            self.assertTrue(any(line.strip().startswith(theorem + " :") for line in lines),
                            theorem)

    def test_two_passages_of_553(self):
        cyril = frozenset(DOCS["431"].claims)
        readings = (cyril, cyril | {W})
        birth = passage("553", "Anathemas 2–3")
        cross = passage("553", "Anathema 10")
        self.assertEqual(birth, {I, W})
        self.assertEqual(cross, {D, "crucified(word,human)"})

        def observe(records):
            return [status(Reader(s, RULES).closure(), T) for s in records]

        self.assertEqual(observe(readings), ["supported"] * 2)
        for p in (birth, cross):
            self.assertEqual(observe(s & p for s in readings), ["open"] * 2)
            self.assertEqual(observe(s | p for s in readings), ["supported"] * 2)
        self.assertEqual(observe((s & birth) | cross for s in readings),
                         ["open", "supported"])

    def test_full_mappings_and_an_independent_birth_route(self):
        cyril = frozenset(DOCS["431"].claims)
        self.assertTrue({C, I, D, "!originates(mary,divine)"} <= cyril)
        self.assertFalse({W, T} & cyril)
        trial = cyril | {W}
        self.assertEqual(set(close(["431"])), set(close(["431"], {W: "trial"})))
        for key, expected in (("1994", ["open", "supported"]),
                              ("451", ["supported", "supported"]),
                              ("553", ["open", "supported"])):
            witness = Reader(DOCS[key].claims, RULES)
            common = [Reader(s, RULES).common(witness) for s in (cyril, trial)]
            self.assertEqual([status(r.closure(), T) for r in common], expected)
            for r in common:
                self.assertNotIn(T, r.grants)
                self.assertEqual(set(close(local=dict.fromkeys(r.grants, key))), r.closure())
            expected_grants = {"1994": [{D}, {D, W}], "451": [{C, I, D}] * 2,
                               "553": [{I, D}, {I, D, W}]}
            self.assertEqual([r.grants & {C, I, D, W} for r in common], expected_grants[key])

        # Entering the title itself in Cyril bypasses the disputed birth step.
        declaration = Reader(DOCS["1994"].claims, RULES)
        for s in (cyril, trial):
            shared = Reader(s | {T}, RULES).common(declaration)
            self.assertIn(T, shared.grants)
            self.assertEqual(status(shared.closure(), T), "supported")
