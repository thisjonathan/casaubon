"""How much can change outside the signed questions of the dialogues?"""

from collections import Counter, defaultdict
from functools import cache
from itertools import product
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.dialogue import CASES, close, examples, flip, iter_history, status
from casaubon.registry import ROOT


RESEARCH = ROOT / "docs/research"
ARTICLE = RESEARCH / "failure-locality.md"
INDEX = (
    "| [How far can a missing premise go unnoticed?](failure-locality.md) "
    "| One withdrawal can cost three signs. Five pairs of individually silent "
    "withdrawals change recorded answers. "
    "| [Withdrawal test](../../tests/test_inquiry_failure_locality.py) |"
)
IDENTITY = "sameperson(child,word)"
CHILD = "born(child,mary,human)"
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
ESSENCE = "sameessence(word,father)"
GRANTS = {(d, p) for d in DOCS for p in DOCS[d].claims}


def trial(docs, local, omitted, added=()):
    remaining = {p for d in docs for p in DOCS[d].claims if (d, p) not in omitted}
    return set(close(local=dict.fromkeys(remaining.union(local, added), "trial")))


def dependencies(docs, local):
    """Backwards on the acyclic graph. None means no proof, empty means robust."""
    routes = defaultdict(list)
    for rule in RULES.values():
        routes[rule.conclusion].append(rule.premises)

    @cache
    def essential(p):
        ways = [{(d, p)} for d in docs if p in DOCS[d].claims]
        if p in local:
            ways.append(set())
        for premises in routes.get(p, ()):
            parts = [essential(q) for q in premises]
            if None not in parts:
                ways.append(set().union(*parts))
        return set.intersection(*ways) if ways else None

    domain = set(routes).union(local, *(DOCS[d].claims for d in docs))
    return {p: essential(p) for p in domain if essential(p) is not None}


def histories():
    for case in CASES.values():
        yield from iter_history(case.path.read_text(encoding="utf-8").splitlines())


class FailureLocality(unittest.TestCase):
    def test_single_changes(self):
        questions = defaultdict(set)
        record = defaultdict(set)
        samples = []
        for move in histories():
            for sample in move.samples:
                docs, local, q, verdict, _ = sample
                samples.append(sample[:4])
                record[docs, local].update((q, flip(q)))
                if move.op == "?":
                    questions[docs, local].update((q, flip(q)))
        self.assertEqual(samples, [s[:4] for s in examples()])
        self.assertEqual((len(GRANTS), len(samples), len(record)), (114, 150, 50))
        self.assertEqual(sum(len(m.samples) for m in histories() if m.op == "?"), 120)

        rows = []
        for reverse in (False, True):
            peaks = [dict(), dict()]
            detected = [set(), set()]
            for context in record:
                docs, local = context
                base = set(close(docs, dict.fromkeys(local)))
                needed = dependencies(docs, local)
                self.assertEqual(base, set(needed))
                for d, p in GRANTS:
                    if d not in docs:
                        continue
                    grant = (d, p)
                    after = trial(docs, local, {grant}, [flip(p)] if reverse else [])
                    delta = base ^ after
                    if not reverse:
                        self.assertEqual(delta, {q for q in needed if grant in needed[q]})
                    for i, observed in enumerate((questions, record)):
                        if context in observed:
                            peaks[i][grant] = max(peaks[i].get(grant, 0), len(delta))
                            if delta & observed[context]:
                                detected[i].add(grant)
            for n, peak, seen in zip((120, 150), peaks, detected, strict=True):
                silent = peak.keys() - seen
                counts = Counter(peak[g] for g in silent)
                self.assertEqual(max(counts), 3 + reverse)
                self.assertEqual({d for d, p in GRANTS - peak.keys()},
                                 {"Tert25", "Cyril12", "Leo28", "Vincent14"})
                self.assertEqual(peak["451", IDENTITY], max(counts))
                self.assertIn(("451", IDENTITY), silent)
                self.assertIn(("431", IDENTITY), seen)
                label = "Reverse" if reverse else "Withdraw"
                cells = [n, len(seen), len(GRANTS - peak.keys()), *(counts[i] for i in range(5))]
                rows.append(f"| {label} | " + " | ".join(map(str, cells)) + " |")
            if not reverse:
                joint = "jointorigin(spirit,father,word)"
                self.assertEqual({g for g, n in peaks[1].items() if n >= 4}, {
                    ("431", IDENTITY), ("1439", joint), ("Augustine5", joint)})
                self.assertEqual(detected[1] - detected[0], {
                    ("362", "count(essences,one)"), ("431", CHILD),
                    ("431", "god(word)"), ("787", "represents(icon,word)")})
        self.assertTrue(ARTICLE.is_file())
        self.assertIn("\n".join(rows), ARTICLE.read_text(encoding="utf-8"))
        self.assertIn(INDEX, (RESEARCH / "README.md").read_text(encoding="utf-8"))

    def test_joint_withdrawals(self):
        record = defaultdict(set)
        for docs, local, q, verdict, _ in examples():
            record[docs, local].update((q, flip(q)))
        silent = GRANTS.copy()
        for context, signs in record.items():
            needed = dependencies(*context)
            for sign in signs & needed.keys():
                silent -= needed[sign]
        self.assertEqual(len(silent), 60)

        def losses(omit):
            return {ctx: set(close(ctx[0], dict.fromkeys(ctx[1]))) - trial(*ctx, omit)
                    for ctx in record}

        def changed(delta):
            return {ctx: diff & record[ctx] for ctx, diff in delta.items() if diff & record[ctx]}

        # The five forbidden pairs and all maximal sets avoiding them.
        blocks = [[{("381", ESSENCE)}, {("382", ESSENCE)}]]
        for d in ("1994", "553"):
            blocks.append([{(d, TITLE)}, {(d, BIRTH), (d, "god(word)")}])
        for left, right in blocks:
            self.assertLessEqual(left | right, silent)
            d, p = next(iter(left))
            docs = ("381", "382") if p == ESSENCE else (d,)
            for other in right:
                self.assertEqual(changed(losses(left | {other})), {(docs, ()): {p}})
        upper = losses(silent)
        self.assertEqual(max(map(len, upper.values())), 14)
        self.assertEqual(len(changed(upper)), 3)
        missing = {"mind(word)", "god(word)", TITLE, "union", "united",
                   "!fusion", "!divided", "!separated", "count(subjects,one)",
                   "!count(subjects,two)", "!count(subjects,three)", "count(natures,two)",
                   "!count(natures,one)", "!count(natures,three)"}
        for kept in product(*blocks):
            delta = losses(silent.difference(*kept))
            self.assertEqual(changed(delta), {})
            self.assertEqual(delta[("681", "2014"), ()], missing)
        self.assertTrue(ARTICLE.is_file())
        self.assertIn("**14 signs**", ARTICLE.read_text(encoding="utf-8"))

    def test_chalcedon(self):
        lines = CASES["05"].path.read_text(encoding="utf-8").splitlines()
        original = list(iter_history(lines))
        reduced = [lines[1], lines[2], "A ? theotokos(mary)"]
        _, count, probe = list(iter_history(reduced))
        self.assertEqual(count.samples[0][:4], original[1].samples[0][:4])
        self.assertEqual(count.samples[0][:4], (("451",), (), "count(subjects,two)", "opposed"))
        self.assertEqual(probe.samples[0][:4], (("451",), (), TITLE, "supported"))
        pools = {m.line: m for m in iter_history(CASES["11"].path.read_text().splitlines())}
        self.assertIn("Chalcedon", pools[29].after.voices)
        self.assertEqual(pools[29].samples[0][:4],
                         (("431",), ("count(subjects,two)",), "count(subjects,two)", "both"))
        self.assertEqual(pools[34].samples[0][:4], (("451",), ("fusion",), "fusion", "both"))
        affected = [s for s in examples() if "451" in s[0]]
        self.assertEqual(len(affected), 18)
        for docs, local, q, verdict, _ in affected:
            for p in (IDENTITY, CHILD):
                after = trial(docs, local, {("451", p)})
                self.assertEqual(set(close(docs, dict.fromkeys(local))) - after, {p, BIRTH, TITLE})
                self.assertEqual(status(after, q), verdict)
                self.assertEqual(status(after, TITLE), "open")
        self.assertEqual(status(trial(("451",), (), {("451", "count(subjects,one)")}),
                                count.samples[0][2]), "open")
        self.assertTrue(ARTICLE.is_file())
        self.assertIn("\n".join(reduced), ARTICLE.read_text(encoding="utf-8"))
