"""Bound complete changes of document support, then realize every survivor."""
from itertools import combinations, combinations_with_replacement, permutations
import unittest

from casaubon import catalog, dialogue, supports, theory
from casaubon.compare import compare
from casaubon.corpus import DOCS, PREDS, RULES
from casaubon.registry import ROOT
from casaubon.terms import GroundAtoms


ARTICLE = ROOT / "docs/research/masked-consensus.md"
JOINT = "jointorigin(spirit,father,word)"
SUFFERED = "suffered(word,human)"
CHILD = "suffered(child,human)"
WORSHIP = "coworship(spirit)"
FATHER = "proceeds(spirit,father)"
PASSION_QUESTIONS = {CHILD, "originates(mary,divine)", "requires(intellect)"}
PASSION = frozenset({SUFFERED, "crucified(word,human)"})
PROCESSION = frozenset({
    JOINT, "proceeds(spirit,father)", "proceeds(spirit,word)",
    "!soleorigin(spirit,father)", "count(principles,one)",
    "!count(principles,two)", "!count(principles,three)",
})


def subsets(items):
    for size in range(len(items) + 1):
        yield from map(frozenset, combinations(items, size))


def implications(solo, exclusive):
    """A missing q needs two distinct suppliers of p that avoid q."""
    signs = frozenset.union(*solo.values())
    owners = {p: {k for k in solo if p in solo[k]} for p in signs}
    fixed = set().union(*(s for s in owners.values() if len(s) == 1))
    eligible = {p: keys - fixed for p, keys in owners.items()}
    forces = {p: {q for q in signs if len(keys - owners[q]) < 2}
              for p, keys in eligible.items()}
    live = {p for p in signs if len(eligible[p]) >= (4 if exclusive else 2)}
    counts = [len(signs), len(live)]
    while True:
        keep = {p for p in live if forces[p] <= live}
        if keep == live:
            break
        live = keep
        counts.append(len(live))
    return counts, {s for s in subsets(live) if all(forces[p] <= s for p in s)}


def four_slots(grants, exclusive):
    """Independently choose one actual supplier per speaker in each record."""
    def pool(keys):
        return set(dialogue.close(local={p: k for k in keys for p in grants[k]}))

    live = pool(grants)
    solo = {k: pool([k]) for k in grants if pool(grants.keys() - {k}) == live}
    choose = combinations if exclusive else combinations_with_replacement
    pairs = [({a, b}, solo[a] & solo[b]) for a, b in choose(solo, 2)]
    needs = {p: [] for p in live}
    for (left, x), (right, y) in combinations(pairs, 2):
        if left.isdisjoint(right):
            for p in x & y:
                needs[p].append(x | y)

    def possible(s):
        return {p for p in s if any(required <= s for required in needs[p])}

    while (smaller := possible(live)) != live:
        live = smaller
    return {s for s in subsets(live) if possible(s) == s}


def projected_bound(solo, questions):
    """Bound common signs when the named answers must match across records."""
    observed = questions | {dialogue.flip(q) for q in questions}
    live = set().union(*solo.values())
    owners = {p: {k for k in solo if p in solo[k]} for p in live}

    def matches(a, b, c, d):
        # A's visible signs need suppliers on the other A side, alongside c.
        # Neither first-record supplier may recur, and d belongs to B.
        return all(any(solo[k] & solo[d] <= live for k in owners[q] - {a, b, d})
                   for q in (solo[a] & observed) - solo[c])

    def possible(a, b, c, d):
        return (solo[a] & solo[b] <= live and solo[c] & solo[d] <= live
                and matches(a, b, c, d) and matches(b, a, d, c)
                and matches(c, d, a, b) and matches(d, c, b, a))

    counts = [len(live)]
    while True:
        keep = {p for p in live if any(possible(*keys)
                                      for keys in permutations(owners[p], 4))}
        if keep == live:
            return counts, live
        live = keep
        counts.append(len(live))


class MaskedConsensusTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(ARTICLE.is_file(), ARTICLE)
        self.paper = ARTICLE.read_text(encoding="utf-8")

    def phrase_questions(self):
        readings = [dialogue.elaborate(text, {key: sense})
                    for text, (key, _) in dialogue.PHRASES.items()
                    for sense in dialogue.READINGS[key]]
        self.assertEqual((len(dialogue.PHRASES), len(readings), len(set(readings))),
                         (7, 16, 13))
        self.assertEqual(set(readings), {
            "count(essences,one)", "count(essences,three)",
            "count(hypostases,one)", "count(hypostases,three)",
            "count(naturalwills,one)", "count(naturalwills,two)",
            "count(personalwills,one)", "count(personalwills,two)",
            "united", "fusion", "count(natures,one)",
            SUFFERED, "suffered(word,divine)",
        })
        return set(readings)

    def record(self, a, b, common, suppliers, questions):
        left, right = tuple(a.split()), tuple(b.split())
        self.assertTrue(set(left).isdisjoint(right))
        result = compare(dialogue.Speaker(left), dialogue.Speaker(right))
        self.assertEqual(result["common"], [common])
        limit = 2 ** (len(left) + len(right))
        answer = supports.analyze(common, docs=left + right, max_checks=limit)
        self.assertEqual((answer["checked"], answer["truncated"]), (limit, False))
        self.assertEqual([s["documents"] for s in answer["supports"][common]],
                         [[k] for k in sorted(suppliers)])
        closures = [result[k] for k in ("left", "right", "pooled")]
        self.assertEqual(set(closures[2]), closures[0].keys() | closures[1].keys())
        return tuple(map(len, closures)), {
            q: tuple(dialogue.status(s, q) for s in closures) for q in questions}

    def test_bare_phrase_records(self):
        phrases = self.phrase_questions()
        expected = dict.fromkeys(phrases, ("open",) * 3)
        expected[SUFFERED] = ("supported",) * 3
        expected["suffered(word,divine)"] = ("opposed", "open", "opposed")
        for a, b, sizes, child in [
            ("431", "Cyril12", (14, 2, 15), ("supported", "open", "supported")),
            ("Gregory101", "Leo28", (5, 2, 6), ("open",) * 3),
        ]:
            actual, answers = self.record(a, b, SUFFERED, [a, b], phrases | {CHILD})
            self.assertEqual(actual, sizes)
            self.assertEqual(answers.pop(CHILD), child)
            self.assertEqual(answers, expected)
            moves = list(dialogue.iter_history([f"A uses {a}", f"A ? {CHILD}"]))
            self.assertEqual(moves[-1].reply[0].split()[0].lower(), child[0])

    def test_full_verdicts_do_not_identify_replacement(self):
        def observe(a, b):
            result = compare(a, b)
            self.assertEqual(result["common"], [SUFFERED])
            report = supports.analyze(SUFFERED, docs=(a, b), max_checks=4)
            self.assertEqual((report["checked"], report["truncated"]), (4, False))
            minima = [s["documents"] for s in report["supports"][SUFFERED]]
            self.assertCountEqual(minima, [[a], [b]])
            # Verdicts depend on signed keys. Proof origins can still differ.
            closures = tuple(set(result[k]) for k in ("left", "right", "pooled"))
            return closures, {key for [key] in minima}

        initial, original = observe("431", "Cyril12")
        replaced, new = observe("Gregory101", "Leo28")
        retained, continuing = observe("Gregory101", "Cyril12")
        self.assertEqual(dialogue.status(initial[0], CHILD), "supported")
        self.assertEqual(dialogue.status(replaced[0], CHILD), "open")
        self.assertEqual(replaced, retained)
        self.assertTrue(original.isdisjoint(new))
        self.assertEqual(original & continuing, {"Cyril12"})

    def test_disjoint_distinguishing_questions(self):
        vocabulary = set()
        for head in PREDS:
            atoms = GroundAtoms(head, limit=436)
            self.assertFalse(atoms.truncated)
            vocabulary.update(map(str, atoms))
        phrases = self.phrase_questions()
        self.assertEqual((len(vocabulary), len(vocabulary - phrases)), (436, 423))
        bare = [self.record(a, b, SUFFERED, [a, b], vocabulary)[1]
                for a, b in [("431", "Cyril12"), ("Gregory101", "Leo28")]]
        changed = {q for q in vocabulary if bare[0][q] != bare[1][q]}
        self.assertEqual(len(changed), 13)
        self.assertTrue(changed.isdisjoint(phrases))
        differences_by_pair = []
        for common, first, second, differences in [
            (SUFFERED, ("431 451 Nestorius", "Cyril12", ["431", "Cyril12"]),
             ("451 Gregory101 Nestorius", "Leo28", ["Gregory101", "Leo28"]),
             PASSION_QUESTIONS),
            (FATHER, ("1439", "325 381 Arius", ["1439", "381"]),
             ("Augustine5", "325 Arius John1526", ["Augustine5", "John1526"]),
             {WORSHIP}),
        ]:
            x, y = [self.record(a, b, common, keys, vocabulary)[1]
                    for a, b, keys in (first, second)]
            changed = {q for q in vocabulary if x[q] != y[q]}
            self.assertEqual(changed, differences)
            differences_by_pair.append(changed)
            self.assertTrue(phrases.isdisjoint(differences))
            if common == SUFFERED:
                for q, before, after in [
                    (CHILD, "supported", "open"),
                    ("originates(mary,divine)", "opposed", "open"),
                    ("requires(intellect)", "open", "supported"),
                ]:
                    self.assertEqual(x[q], (before, "open", before))
                    self.assertEqual(y[q], (after, "open", after))
            if common == FATHER:
                for answers in (x, y):
                    self.assertEqual(answers["priorabsence(word)"], ("open", "both", "both"))
                self.assertEqual(x[WORSHIP], ("open", "supported", "supported"))
                self.assertEqual(y[WORSHIP], ("open",) * 3)
        self.assertNotIn(WORSHIP, PASSION_QUESTIONS)
        # For every shorter list, at least one comparison still agrees.
        extras = vocabulary - phrases
        for size in (0, 1):
            for added in combinations(extras, size):
                self.assertTrue(any(delta.isdisjoint(added) for delta in differences_by_pair),
                                added)

    def test_withholding_shared_worship(self):
        passage = next(p for p in catalog.load() if p.id == "constantinople-spirit")
        self.assertEqual((passage.document, set(passage.grants)), ("381", {FATHER, WORSHIP}))
        grants = {k: set(doc.claims) for k, doc in DOCS.items()}
        self.assertEqual({k for k, g in grants.items() if WORSHIP in theory.closure(g)}, {"381"})
        grants["381"].remove(WORSHIP)

        def close(keys):
            return theory.closure(p for k in keys for p in grants[k])

        records = []
        for a, b, suppliers in [
            ({"1439"}, {"325", "381", "Arius"}, {"1439", "381"}),
            ({"Augustine5"}, {"325", "Arius", "John1526"}, {"Augustine5", "John1526"}),
        ]:
            left, right, pool = close(a), close(b), close(a | b)
            self.assertEqual(left & right, {FATHER})
            # Recompute minima under the altered grants, without assuming additivity.
            minima = set()
            for selection in subsets(a | b):
                if FATHER in close(selection) and not any(s <= selection for s in minima):
                    minima.add(selection)
            self.assertEqual(minima, {frozenset({k}) for k in suppliers})
            self.assertEqual((len(left), len(right), len(pool)), (7, 8, 14))
            records.append((left, right, pool))
        self.assertEqual(*records)

    def test_projected_supplier_bound(self):
        phrases = self.phrase_questions()
        solo = {k: set(dialogue.close((k,))) for k in DOCS}
        others = {"god(word)", "sameessence(word,father)", FATHER}
        self.assertEqual(projected_bound(solo, phrases),
                         ([65, 12, 11, 7, 6, 4], others | {SUFFERED}))
        counts, worship = projected_bound(solo, phrases | {WORSHIP})
        self.assertEqual((counts, worship), ([65, 12, 10, 6, 5, 2, 1], {SUFFERED}))
        for q in PASSION_QUESTIONS:
            start = 10 if q == "requires(intellect)" else 7
            counts, alternative = projected_bound(solo, phrases | {q})
            self.assertEqual(counts, [65, 10, 4, 3] if start == 10 else [65, 7, 3])
            self.assertEqual(alternative, others)
            # Branch on the positive bit shared by both named speakers.
            self.assertNotIn(SUFFERED, alternative)
            self.assertFalse(worship - {SUFFERED})
            self.assertEqual(projected_bound(solo, phrases | {q, WORSHIP}),
                             ([65, start, 2, 0], set()))

    def test_other_phrase_survivors(self):
        phrases = self.phrase_questions()
        for common, first, second in [
            ("god(word)", ("1994 Cyril12 Nestorius", "325", ["1994", "Nestorius", "325"]),
             ("431", "381", ["431", "381"])),
            ("sameessence(word,father)", ("325", "362", ["325", "362"]),
             ("381", "382", ["381", "382"])),
        ]:
            self.assertTrue(set(first[2]).isdisjoint(second[2]))
            self.assertEqual(*(self.record(a, b, common, keys, phrases)[1]
                               for a, b, keys in (first, second)))

    def test_independent_passion_readings(self):
        phrases = self.phrase_questions()
        cross = "crucified(word,human)"
        for gregory, leo, rounds in [
            (True, True, [65, 12, 10, 6, 5, 2, 1]),
            (False, True, [65, 12, 9, 5, 4, 1, 0]),
            (True, False, [65, 12, 10, 6, 4, 1, 0]),
            (False, False, [65, 11, 9, 5, 4, 1, 0]),
        ]:
            with self.subTest(gregory=gregory, leo=leo):
                grants = {k: set(doc.claims) for k, doc in DOCS.items()}
                if not gregory:
                    grants["Gregory101"].remove(SUFFERED)
                if not leo:
                    grants["Leo28"].remove(cross)
                audit = theory.audit(grants)
                self.assertEqual((len(grants), len(audit)), (22, 61))
                self.assertTrue(all(test.guards for test in audit.values()))
                solo = {k: theory.closure(g) for k, g in grants.items()}
                crucified = {k for k in solo if cross in solo[k]}
                suffered = {k for k in solo if SUFFERED in solo[k]}
                self.assertEqual(crucified, {"553", "Cyril12"} |
                                 ({"Leo28"} if leo else set()))
                self.assertEqual(suffered, crucified | {"431"} |
                                 ({"Gregory101"} if gregory else set()))
                for other in suffered - crucified:
                    self.assertIn("theotokos(mary)", solo["553"] & solo[other])
                self.assertEqual(projected_bound(solo, phrases | {WORSHIP}),
                                 (rounds, {SUFFERED} if gregory and leo else set()))

                # Recompute the witness from this trial's grants. By the audit,
                # all minimal supports are precisely the selected singletons.
                records = []
                for a, b, suppliers in [
                    ({"1439"}, {"325", "381", "Arius"}, {"1439", "381"}),
                    ({"Augustine5"}, {"325", "Arius", "John1526"}, {"Augustine5", "John1526"}),
                ]:
                    self.assertTrue(a.isdisjoint(b))
                    self.assertEqual({k for k in a | b if FATHER in solo[k]}, suppliers)
                    record = tuple(theory.closure(p for k in keys for p in grants[k])
                                   for keys in (a, b, a | b))
                    self.assertEqual(record[0] & record[1], {FATHER})
                    records.append(record)
                self.assertNotIn(WORSHIP, phrases)
                for first, second, difference in zip(*records, [set(), {WORSHIP}, {WORSHIP}]):
                    self.assertEqual(first - second, difference)
                    self.assertEqual(second - first, set())

    def test_passion_readings_article(self):
        paper = " ".join(self.paper.split())
        self.assertIn("The fixed minimum is two only when both attributions stand", paper)
        self.assertIn("| No | Yes | 65 → 12 → 9 → 5 → 4 → 1 → 0 | Empty |", paper)
        self.assertIn("| Yes | No | 65 → 12 → 10 → 6 → 4 → 1 → 0 | Empty |", paper)
        passages = {p.id: p for p in catalog.load()}
        for key in ("gregory-passion", "leo-cross"):
            passage = passages[key]
            for detail in (key, passage.document, passage.locator, passage.url):
                self.assertIn(detail, paper)

    def test_passion_readings_index(self):
        index = " ".join(ARTICLE.with_name("README.md").read_text(encoding="utf-8").split())
        self.assertIn("(masked-consensus.md#when-does-the-second-question-matter)", index)
        self.assertIn("With either attribution withheld, shared worship alone suffices", index)

    def test_phrase_article(self):
        paper = " ".join(self.paper.split())
        self.assertIn("The minimum questions guarantee a difference in verdicts "
                      "if every supplier changes", paper)
        self.assertIn("Even all 436 verdicts for each reader and the pool "
                      "cannot tell us whether B kept `Cyril12`", paper)
        self.assertIn("Two extra questions are necessary and sufficient in advance", paper)
        self.assertIn("If both affirm human suffering, the child’s suffering suffices", paper)
        self.assertIn("| Procession II | `Augustine5` | `325 Arius John1526` |", paper)

    def test_disclosure_control_article(self):
        paper = " ".join(self.paper.split())
        self.assertIn("Withholding only `coworship(spirit)` from `381`", paper)
        self.assertIn("the same 7 signs for A, 8 for B and 14 for the pool", paper)
        passage = next(p for p in catalog.load() if p.id == "constantinople-spirit")
        self.assertIn(passage.url, paper)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_masked_consensus", paper)
        index = ARTICLE.with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("(masked-consensus.md#what-if-the-editor-omits-shared-worship)", index)

    def test_phrase_index(self):
        index = " ".join(ARTICLE.with_name("README.md").read_text(encoding="utf-8").split())
        self.assertIn("Even a complete record of verdicts can leave us unsure "
                      "whether every supplier changed", index)
        self.assertIn("[phrase answers](masked-consensus.md#what-do-the-phrase-answers-conceal)", index)
        self.assertIn("two extra questions fixed in advance or one chosen after the answers", index)

    def test_all_selections(self):
        self.assertEqual((len(DOCS), len(RULES)), (22, 61))
        rows = []
        for label, count_only, report, exclusive, sizes in [
            ("Registered", False, False, False, [65, 25, 14, 9]),
            ("Augustine count alone", True, False, False, [65, 19, 7, 2]),
            ("Leo report alone", False, True, False, [65, 25, 12, 7]),
            ("Both restrictions", True, True, False, [65, 19, 5, 0]),
            ("Registered, exclusive", False, False, True, [65, 1, 0]),
        ]:
            grants = {k: set(d.claims) for k, d in DOCS.items()}
            if count_only:
                grants["Augustine5"].remove(JOINT)
            if report:
                grants["Leo28"].remove("crucified(word,human)")
            self.assertTrue(all(r.guards for r in theory.audit(grants).values()))
            solo = {k: theory.closure(g) for k, g in grants.items()}
            counts, candidates = implications(solo, exclusive)
            self.assertEqual(counts, sizes, label)
            self.assertEqual(candidates, four_slots(grants, exclusive), label)
            # Realize every predicted intersection, without assuming additivity.
            choices = {}
            if not exclusive and not count_only:
                choices["Augustine5"] = ("1439", PROCESSION)
            if not exclusive and not report:
                choices["Cyril12"] = ("Leo28", PASSION)

            def close(keys):
                return theory.closure(set().union(*(grants[k] for k in keys)))

            actual = set()
            for selected in subsets(choices):
                common = frozenset().union(*(choices[k][1] for k in selected))
                records = []
                sources = []
                for shared in (selected, {choices[k][0] for k in selected}):
                    a = close(shared | {"787"})
                    b = close(shared | {"Tert25"})
                    self.assertEqual(a & b, common)
                    records.append((a, b, close(shared | {"787", "Tert25"})))
                    sources.append({k for k in shared | {"787", "Tert25"}
                                    if solo[k] & common})
                self.assertEqual(*records)
                self.assertTrue(sources[0].isdisjoint(sources[1]))
                actual.add(common)
            self.assertEqual(candidates, actual, label)
            nonempty = sorted(len(s) for s in actual if s)
            rows.append(f"| {label} | {' → '.join(map(str, counts))} | "
                        f"{', '.join(map(str, nonempty)) or 'none'} |")
        self.assertIn("\n".join(rows), self.paper)

    def test_named_voices_and_minima(self):
        records = []
        for keys in (("Augustine5", "Cyril12"), ("1439", "Leo28")):
            a, b = (*keys, "787"), (*keys, "Tert25")
            self.assertIn(f"| `{' '.join(a)}` | `{' '.join(b)}` |", self.paper)
            result = compare(dialogue.Speaker(a), dialogue.Speaker(b))
            self.assertEqual(set(result["common"]), PROCESSION | PASSION)
            self.assertFalse(result["new"])
            record = tuple(set(result[k]) for k in ("left", "right", "pooled"))
            self.assertEqual(list(map(len, record)), [14, 12, 17])
            records.append(record)
            for p in result["common"]:
                answer = supports.analyze(p, docs=a + b, max_checks=16)
                self.assertEqual((answer["checked"], answer["truncated"]), (16, False))
                supplier = keys[1] if p in PASSION else keys[0]
                self.assertEqual([s["documents"] for s in answer["supports"][p]],
                                 [[supplier]])
        self.assertEqual(*records)
        self.assertNotEqual(records[0][0], records[1][1])

    def test_sharing_in_only_one_record(self):
        background = set(dialogue.close(("362", "451")))
        self.assertEqual(len(background), 27)
        self.assertEqual(set(dialogue.close(("553",))) - background, PASSION)
        records = []
        for a, b, shared, checks, minima in [
            (("362", "451", "553"), ("Cyril12",), set(), 16, [["553"], ["Cyril12"]]),
            (("362", "451", "Leo28"), ("Leo28",), {"Leo28"}, 8, [["Leo28"]]),
        ]:
            self.assertEqual(set(a) & set(b), shared)
            result = compare(dialogue.Speaker(a), dialogue.Speaker(b))
            record = tuple(set(result[k]) for k in ("left", "right", "pooled"))
            self.assertEqual(list(map(len, record)), [29, 2, 29])
            self.assertEqual(set(result["common"]), PASSION)
            records.append(record)
            for sign in sorted(PASSION):
                answer = supports.analyze(sign, docs=a + b, max_checks=checks)
                self.assertEqual((answer["checked"], answer["truncated"]), (checks, False))
                self.assertEqual([s["documents"] for s in answer["supports"][sign]], minima)
        self.assertEqual(*records)
        solo = {key: dialogue.close((key,)) for key in DOCS}
        self.assertEqual({k for k in solo if "crucified(word,human)" in solo[k]},
                         {"553", "Cyril12", "Leo28"})
        self.assertEqual({k for k in solo if JOINT in solo[k]}, {"Augustine5", "1439"})
        self.assertIn("| First | `362 451 553` | `Cyril12` |", self.paper)
        self.assertIn("| Second | `362 451 Leo28` | `Leo28` |", self.paper)
        self.assertIn("Joint origin requires sharing in both records", " ".join(self.paper.split()))

    def test_controls_and_sources(self):
        x = compare("431", "Cyril12")
        y = compare("Gregory101", "Leo28")
        self.assertEqual(x["common"], y["common"])
        self.assertEqual(x["common"], [SUFFERED])
        self.assertEqual([len(r["pooled"]) for r in (x, y)], [15, 6])
        self.assertIn("15 signs in the first pool and 6 in the second", self.paper)
        passages = {p.id: p for p in catalog.load()}
        for pid in ("augustine-principle", "florence-principle", "cyril-cross", "leo-cross"):
            passage = passages[pid]
            self.assertIn(passage.url, self.paper)
            self.assertEqual(set(passage.grants), set(DOCS[passage.document].claims))
        index = ARTICLE.with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("| [Can every source of agreement change?](masked-consensus.md) "
                      "| Exactly 2, 7 or 9 common signs can survive complete replacement "
                      "with unchanged pooled answers. The Passion needs sharing in at least "
                      "one record, joint origin in both. "
                      "| [Support test](../../tests/test_inquiry_masked_consensus.py) |", index)
