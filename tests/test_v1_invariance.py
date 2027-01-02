"""Replay the editorial comparison without installing the parallel documents."""
from itertools import combinations, product
import json
import re
import unittest

from casaubon import agreement, certify, dialogue, registry, theory
from casaubon.corpus import RULES, Rule
from casaubon.language import parse_phrase
from casaubon.reading_probes import pooled_probes
from tests.test_agreement_topology import M, P, T, measure, skeleton
from tests.test_research_witnesses import minima
from tests.test_v1_edition import DIVINE, EARLY, EDITION, EXCLUSIONS, PAIR, PASSION
from tests.test_warrant_scope_681 import QUESTIONS


PAPER = registry.ROOT / "docs/research/editorial-invariance.md"
G = "Gregory101"
X = "crucified(word,human)"


def grants(docs):
    return {k: frozenset(doc.claims) for k, doc in docs.items()}


class EditorialInvariance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.base = registry.discover()[1]
        data = json.loads(EDITION.read_text(encoding="utf-8"), object_pairs_hook=registry._unique)
        cls.changes = {
            k: registry._document(k, row, registry.SOURCES / cls.base[k].case)
            for k, row in data.items()}
        cls.parallel = cls.base | cls.changes

    def test_evidence_routes(self):
        article = PAPER.read_text(encoding="utf-8") if PAPER.is_file() else ""
        paths = {(PAPER.parent / href).resolve()
                 for href in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", article)
                 if not href.startswith("https://")}
        for target in (EDITION, EDITION.with_name("comparison.md"),
                       EDITION.with_name("passages.json"), PAPER.with_name("triangle-evidence.md"),
                       PAPER.with_name("parallel-passages.md"), registry.ROOT / "tests/test_v1_invariance.py"):
            self.assertIn(target, paths)
            self.assertTrue(target.is_file())

    def test_occurrences_and_closures(self):
        self.assertEqual(self.changes.keys(), {"553", G, "681", "1994"})
        # Compare occurrence multisets, including roles on retained grants.
        occurrence = registry.Occurrence
        for key, doc in self.parallel.items():
            original = self.base[key]
            expected = list(original.occurrences)
            if key == "553":
                expected.remove(occurrence(T, "Anathema 6"))
                expected.remove(occurrence(X, "Anathema 10"))
                expected.remove(occurrence("god(word)", "Anathema 10"))
            if key == G:
                for sign in (P, DIVINE, T):
                    expected.remove(occurrence(sign, PASSION))
            if key in ("681", "1994"):
                loc = EARLY if key == "681" else "Union and Marian titles"
                expected.extend(occurrence(q, loc) for q in EXCLUSIONS)
            annotations = {
                "553": [(T, PAIR, "presupposed", True, "council", "E07"),
                        (P, PAIR, "presupposed", True, "council", "E08"),
                        (T, "Anathema 6", "argued", True, "council", "E10"),
                        (X, "Anathema 10", "presupposed", True, "council", "E11"),
                        ("god(word)", "Anathema 10", "asserted", True, "council", "E11")],
                G: [("!" + T, PASSION, "quoted", False, "hypothetical dissenter", "E04"),
                    (T, PASSION, "argued", True, "Gregory", "E04")]}
            self.assertCountEqual([o for o in doc.occurrences if not o.grammar], expected)
            self.assertEqual([(o.literal, o.locator, o.role, o.grant, o.speaker, o.grammar.split()[0])
                              for o in doc.occurrences if o.grammar], annotations.get(key, []))
            before = theory.closure(original.claims)
            after = theory.closure(doc.claims)
            self.assertEqual(before - after, {P, DIVINE} if key == G else set())
            self.assertEqual(after - before, EXCLUSIONS | {"united"} if key in ("681", "1994") else set())
        self.assertEqual(self.parallel["553"].claims[T], PAIR)
        self.assertEqual(self.base["553"].claims[T], "Anathema 6")

    def test_opposing_answers_across_editions(self):
        # Compare independently concluded signs, never silence or a pooled proof.
        for choices in product((False, True), repeat=len(self.changes)):
            selected = {k: doc for (k, doc), use in zip(self.changes.items(), choices) if use}
            with self.subTest(replacements=sorted(selected)):
                docs = self.base | selected
                known = {k: theory.closure(d.claims) for k, d in docs.items()}
                unanswered = compatible = 0
                opposed = {}
                for a, b in combinations(sorted(known), 2):
                    other = {dialogue.flip(p) for p in known[b]}
                    if conflict := known[a] & other:
                        opposed[a, b] = conflict
                    elif known[a] & known[b]:
                        compatible += 1
                    else:
                        unanswered += 1
                self.assertEqual(opposed, {("325", "Arius"): {"!priorabsence(word)"}})
                self.assertEqual((unanswered, compatible),
                                 (155, 75) if G in selected else (152, 78))

    def test_judgments(self):
        original = dialogue.examples()
        self.assertEqual(len(original), 150)
        for docs in (self.base, self.parallel):
            direct = grants(docs)
            changes = []
            for books, local, question, old, label in original:
                inputs = frozenset(local).union(*(direct[key] for key in books))
                new = dialogue.status(theory.closure(inputs), question)
                backward = certify._Scope("Check", (), sorted(inputs))
                self.assertEqual(backward.resolve(question)[0], new, label)
                if new != old:
                    changes.append((label, question, old, new))
            self.assertEqual(changes, [] if docs is self.base else [
                ("12-gregory/dialogue.txt line 18, Author", P, "supported", "open")])
        self.assertEqual(registry.DOCS, self.base)
        self.assertEqual(dialogue.examples(), original)

    def test_transcript_reductions(self):
        for case, numbers, expected in (
                ("07-wills", (2, 3, 4, 5, 10, 11, 13, 14),
                 ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"]),
                ("12-gregory", (15, 18), ["SUPPORTED"])):
            lines = (registry.SOURCES / case / "dialogue.txt").read_text().splitlines()
            reduced = [lines[i-1] for i in numbers]
            for script in (lines, reduced):
                moves = list(dialogue.iter_history(script))
                questions = [m for m in moves
                             if m.text.strip() in {"A ? one will", "B ? one will", "Author ? " + P}]
                self.assertEqual([m.reply[0].split()[0] for m in questions], expected)
                answers = []
                for move in questions:
                    if not move.samples:
                        answers.append(move.reply[0].split()[0])
                        continue
                    (books, local, q, _, _), = move.samples
                    inputs = frozenset(local).union(*(self.parallel[k].claims for k in books))
                    answers.append(dialogue.status(theory.closure(inputs), q).upper())
                self.assertEqual(answers, expected if case == "07-wills" else ["OPEN"])
            for i in range(len(reduced)):
                shorter = reduced[:i] + reduced[i+1:]
                replies = [m.reply[0].split()[0] for m in dialogue.iter_history(shorter) if m.op == "?"]
                self.assertNotEqual(replies, expected)

    def selections(self, known, early, late, cautious):
        rows = [{k for k, c in known.items() if dialogue.status(c, str(a)) != dialogue.status(c, str(b))}
                for text in dialogue.PHRASES
                for a, b in combinations(parse_phrase(text).readings.values(), 2)]
        self.assertEqual(len(rows), 11)
        ordinary, robust = minima(rows, 1, 2), minima(rows, 2, 6)
        self.assertEqual(ordinary, {frozenset(("553", k)) for k in
                                    (["2014"] if early else ["681", "2014"])})
        suffering = {"431", "Nestorius", "Cyril12", "Leo28", "451", G}
        if cautious:
            suffering.remove(G)
        extras = [()]
        if early:
            extras = [("Vincent14",), ("1994",)] if late else [("Vincent14",)]
        self.assertEqual(robust, {frozenset(("553", "681", "2014", h, s, *extra))
                                  for h, s, extra in product(("362", "382", "Tert25"), suffering, extras)})
        for group in robust:
            for lost in group:
                self.assertTrue(all(row & (group - {lost}) for row in rows))
        return [f"{len(next(iter(groups)))} / {len(groups)}" for groups in (ordinary, robust)]

    def test_division_alone_blocks_ranking(self):
        direct = grants(self.base)
        direct["681"] |= {"!divided"}
        failures = {r: v for r, v in theory.audit(direct).items() if not v.guards}
        self.assertEqual(set(failures), {"united"})
        known = {k: theory.closure(g) for k, g in direct.items()}
        gains = {frozenset((a, b)): theory.closure(direct[a] | direct[b]) - known[a] - known[b]
                 for a, b in combinations(direct, 2)}
        self.assertEqual({pair: extra for pair, extra in gains.items() if extra},
                         {frozenset(("681", "Vincent14")): {"united"}})
        with self.assertRaisesRegex(ValueError, "preserve unions"):
            list(pooled_probes(direct))

    def probes(self, direct, label):
        probes = list(pooled_probes(direct))
        if label in ("v1", "All"):
            self.assertEqual((len(probes), len({p.pattern for p in probes})),
                             (3327, 824) if label == "v1" else (3056, 812))
        best = max(p.score for p in probes)
        self.assertEqual(best, (5, -1))
        winners = [p for p in probes if p.score == best]
        counts = ("count(subjects,one)", "!count(subjects,two)", "!count(subjects,three)")
        expected = {(frozenset((T, "union")), q, frozenset((G, "Vincent14"))) for q in counts}
        if label == "All":
            expected.update((frozenset(("!fusion", p)), q, frozenset(("431", "Vincent14")))
                            for p, q in product(counts, ("!divided", "!separated", "united")))
        self.assertEqual({(frozenset(p.premises), p.conclusion, pair)
                          for p in winners for pair in p.affected}, expected)
        if label in ("v1", "All"):
            for p in winners:
                trial = dict(RULES, probe=Rule(p.premises, p.conclusion, "Trial only"))
                for row in direct.values():
                    self.assertEqual(theory.closure(row, trial), theory.closure(row))
                changed = {frozenset((a, b)) for a, b in combinations(direct, 2)
                           if theory.closure(direct[a] | direct[b], trial)
                           != theory.closure(direct[a] | direct[b])}
                self.assertEqual(changed, p.affected)
        return f"{len(winners)} / {len({p.pattern for p in winners})}"

    def test_findings(self):
        article = PAPER.read_text(encoding="utf-8") if PAPER.is_file() else ""
        table = [[s.strip(" `") for s in line.strip("|").split("|")]
                 for line in article.splitlines() if line.startswith("|")]
        for label, keys in [("v1", []), *((k, [k]) for k in self.changes),
                            ("All", list(self.changes))]:
            with self.subTest(edition=label):
                docs = self.base | {k: self.changes[k] for k in keys}
                direct = grants(docs)
                known = {k: theory.closure(g) for k, g in direct.items()}
                early, late = "681" in keys, "1994" in keys
                sizes = self.selections(known, early, late, G in keys)
                audit = theory.audit(direct)
                self.assertEqual(len(audit), 61)
                self.assertEqual({r for r, test in audit.items() if not test.guards}, set())
                self.assertEqual(len(direct), 22)
                for a, b in combinations(direct, 2):
                    self.assertEqual(theory.closure(direct[a] | direct[b]), known[a] | known[b])
                faces = skeleton(direct)
                self.assertEqual(len(faces), 65)
                checks = {q: theory.lattice_test(direct, q) for q in faces}
                self.assertFalse(any(test.outside_proves for test in checks.values()))
                failures = {q for q, test in checks.items() if not test.common_proves}
                self.assertEqual(failures, {P, T, "born(word,mary,human)",
                                            "proceeds(spirit,father)", "proceeds(spirit,word)"})
                cycle = "absent" if G in keys else "boundary" if "553" in keys else "nonzero"
                for q in (M, T):
                    self.assertEqual(measure(faces[q] | faces[P]), (int(cycle == "nonzero"), cycle))
                if label in ("v1", "All"):
                    positive = {frozenset((a, b)) for a, b in combinations(faces, 2)
                                if measure(faces[a] | faces[b])[0]}
                    self.assertEqual(positive, set() if keys else {frozenset((P, q)) for q in (M, T)})
                    self.assertEqual(sum(map(len, direct.values())), 121 if keys else 114)
                    self.assertEqual(sum(len(d.occurrences) for d in docs.values()), 123 if keys else 114)
                    self.assertEqual(sum(map(len, known.values())), 185 if keys else 177)
                wills = frozenset().union(*(faces[q] for q in QUESTIONS))
                rank = agreement.betti1(wills)
                self.assertEqual(rank, int(not early))
                self.assertEqual(agreement.triangle_class(wills, ("451", "681", "2014")),
                                 "boundary" if early else "nonzero")
                winners = self.probes(direct, label)
                self.assertEqual([row for row in table if row[0] == label],
                                 [[label, *sizes, cycle, str(rank), winners]])
