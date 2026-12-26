"""Compare replay after withdrawal with the sets of indispensable speakers."""
from collections import Counter
from itertools import product
import unittest

from casaubon import catalog, dialogue, patristics
from casaubon.registry import ROOT


PAPER = ROOT / "docs/research/voice-compression.md"
P = "priorabsence(word)"
N = "!" + P
VOICES = "ABC"


def observations(positive, negative):
    session = dialogue.Session(voices={
        v: dialogue.Speaker(claims={s: v for s, owners in ((P, positive), (N, negative))
                                    if v in owners})
        for v in VOICES
    })
    private = {v: dialogue.close(*session.context((v,))) for v in VOICES}
    for lost in (None, *VOICES):
        live = [v for v in VOICES if v != lost]
        pooled = dialogue.close(*session.context(live))
        verdict = dialogue.status(pooled, P)
        dispute = any(x != y and P in private[x] and N in private[y]
                      for x in live for y in live)
        yield verdict, verdict == "both", dispute


def records(names):
    subsets = [frozenset(v for v, present in zip(names, bits) if present)
               for bits in product((False, True), repeat=len(names))]
    for p, n in product(subsets, repeat=2):
        for a, b in product(p or (None,), n or (None,)):
            yield p, n, p & {a}, n & {b}


def signature(p, n):
    # None means no witness. An empty intersection means a resilient yes.
    def core(edges):
        return set.intersection(*edges) if edges else None

    pairs = [{a, b} for a in p for b in n]
    return ((core([{v} for v in p]), core([{v} for v in n])),
            core(pairs), core([e for e in pairs if len(e) == 2]))


class VoiceCompressionTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(PAPER.is_file(), PAPER)
        self.paper = PAPER.read_text(encoding="utf-8")

    def test_passages_and_replay(self):
        index = PAPER.with_name("README.md").read_text(encoding="utf-8")
        self.assertIn("| [Does one supplier per sign preserve disagreement?](voice-compression.md) | "
                      "Of 169 choices, 52 preserve pooled BOTH and 52 preserve opposition "
                      "between speakers. Only 34 preserve both tests. | "
                      "[Withdrawal test](../../tests/test_inquiry_voice_compression.py) |", index)
        entries = {e.id: e for e in catalog.load()}
        section = patristics.read_edition("arians-1")[2]["11"]
        self.assertIn("γράφοντες εἰρήκατε, ‘ οὐκ ἦν ὁ Υἱὸς πρὶν γεννηθῇ", section)
        for detail in ("γράφοντες εἰρήκατε", "arians-1", "CC BY-SA 4.0",
                       "tlg2035.tlg130.1st1K-grc1.xml#L518-L525"):
            self.assertIn(detail, self.paper)
        for key, book, sign in (("arius-before", "Arius", P), ("nicaea-before", "325", N)):
            entry = entries[key]
            self.assertEqual((entry.document, entry.grants), (book, (sign,)))
            for detail in (entry.url, entry.locator, entry.excerpt, sign):
                self.assertIn(detail, self.paper)
        self.assertFalse(any({P, N}.intersection((*rule.premises, rule.conclusion))
                             for rule in dialogue.RULES.values()))

        def replay(lines):
            session = dialogue.Session()
            answers = []
            for line in lines:
                reply = session.turn(line)
                if line.endswith("? " + P):
                    answers.append(reply[0].split()[0])
            self.assertFalse(session.stack)
            return answers

        source = "sources/01-nicaea/dialogue.txt"
        self.assertIn("../../" + source, self.paper)
        original = (ROOT / source).read_text(encoding="utf-8").splitlines()
        self.assertEqual(replay(original), ["SUPPORTED", "OPPOSED", "BOTH"])
        short = [s for s in original if " uses " in s or s == "Reader&Defender ? " + P]
        self.assertIn("\n".join(short), self.paper)
        self.assertEqual(replay(short), ["BOTH"])
        trial = [f"A + {P}", f"B - {P}", f"C + {P}",
                 *(f"{who} ? {P}" for who in ("A&B&C", "B&C", "A&C", "A&B"))]
        self.assertIn("\n".join(trial), self.paper)
        reduced = trial[:3] + [trial[4]]
        for lines, full, compressed in (
            (trial, ["BOTH", "BOTH", "SUPPORTED", "BOTH"],
             ["BOTH", "OPPOSED", "SUPPORTED", "BOTH"]),
            (reduced, ["BOTH"], ["OPPOSED"]),
        ):
            self.assertEqual(replay(lines), full)
            self.assertEqual(replay([f"C ~ {P}" if s == trial[2] else s for s in lines]),
                             compressed)

    def test_all_withdrawals(self):
        profiles = {}
        for p, n, _, _ in records(VOICES):
            if (p, n) in profiles:
                continue
            profiles[p, n] = list(observations(p, n))
            (yes, no), pool, separate = signature(p, n)
            for lost, actual in zip((None, *VOICES), profiles[p, n], strict=True):
                pos, neg, both, opposed = (s is not None and lost not in s
                                           for s in (yes, no, pool, separate))
                verdict = (("open", "opposed"), ("supported", "both"))[pos][neg]
                self.assertEqual(actual, (verdict, both, opposed), (p, n, lost))
        self.assertEqual(len(profiles), 64)
        successes = Counter()
        errors = Counter()
        for p, n, a, b in records(VOICES):
            pairs = list(zip(profiles[p, n], profiles[a, b]))
            observed = tuple(all(x[k] == y[k] for x, y in pairs) for k in range(3))
            predicted = tuple(x == y for x, y in zip(signature(p, n), signature(a, b)))
            self.assertEqual(observed, predicted, (p, n, a, b))
            successes[observed] += 1
            for k in range(3):
                errors[k] += sum(x[k] != y[k] for x, y in pairs[1:])
        self.assertEqual(successes, {(True, True, True): 16, (False, True, True): 18,
                                     (False, True, False): 18, (False, False, True): 18,
                                     (False, False, False): 99})
        self.assertEqual(sum(successes.values()), 169)
        table = ["| Observation | Choices preserving it | Wrong answers after a withdrawal |",
                 "| --- | ---: | ---: |"]
        for k, label in enumerate(("Exact pooled verdict", "Pooled BOTH", "Distinct speakers")):
            good = sum(count for flags, count in successes.items() if flags[k])
            table.append(f"| {label} | {good} | {errors[k]} |")
        self.assertEqual(tuple(errors[k] for k in range(3)), (207, 171, 213))
        self.assertIn("\n".join(table), self.paper.split("\n\n"))

    def test_equal_totals_do_not_generalize(self):
        for size in range(1, 6):
            counts = Counter()
            for p, n, a, b in records(range(size)):
                _, pool, separate = signature(p, n)
                _, short_pool, short_separate = signature(a, b)
                counts[pool == short_pool, separate == short_separate] += 1
            self.assertEqual(sum(counts.values()), (1 + size * 2 ** (size - 1)) ** 2)
            self.assertEqual(counts[True, False], 2 * size * (2 ** (size - 1) - 1))
            self.assertEqual(counts[False, True], 3 * size * (size - 1))
            if size == 4:
                self.assertEqual((counts[True, False], counts[False, True]), (56, 36))
                self.assertIn("56 and 36", self.paper)
