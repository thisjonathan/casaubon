"""Bound complete changes of document support, then realize every survivor."""
from itertools import combinations, combinations_with_replacement
import unittest

from casaubon import catalog, dialogue, supports, theory
from casaubon.compare import compare
from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT


ARTICLE = ROOT / "docs/research/masked-consensus.md"
JOINT = "jointorigin(spirit,father,word)"
SUFFERED = "suffered(word,human)"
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


class MaskedConsensusTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(ARTICLE.is_file(), ARTICLE)
        self.paper = ARTICLE.read_text(encoding="utf-8")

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
