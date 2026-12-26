"""Which distinctions survive a change of response labels?"""

from itertools import product
from pathlib import Path
import unittest

from casaubon.corpus import DOCS
from casaubon.dialogue import close, status


class CoarseningTests(unittest.TestCase):
    def test_selected_and_recoded_rows(self):
        bits = (0, 1)
        origins = tuple(product(bits, repeat=2))
        full = tuple((0, x) for x, _ in origins)
        pairs = tuple(product(range(len(origins)), repeat=2))

        def ties(rows):
            return {(i, j) for i, j in pairs if rows[i] == rows[j]}

        same = ties(full)
        for size in range(3):
            for pick in product(bits, repeat=size):
                selected = [tuple(row[c] for c in pick) for row in full]
                raw = ties(selected)
                for labels in product(range(3), repeat=2):
                    rows = [tuple(labels[value] for value in row) for row in selected]
                    tied = ties(rows)
                    self.assertLessEqual(raw, tied)
                    if labels[0] != labels[1]:
                        self.assertEqual(tied, raw)
                    self.assertEqual(tied == same, 1 in pick and labels[0] != labels[1],
                                     (pick, labels))
                    if pick == bits and labels == (0, 0):
                        self.assertIn((0, 2), tied - same)
                        self.assertEqual({row[1] for row, code in zip(full, rows, strict=True)
                                          if code == rows[0]}, {0, 1})

    def test_suffering_reports(self):
        questions = ("suffered(word,human)", "suffered(word,divine)")
        rows = [tuple(status(known, q) for q in questions)
                for known in (close(["431"]), close(["Leo28"]))]
        self.assertEqual(rows, [("supported", "opposed"), ("supported", "open")])
        # Both projections merge verdicts, but only one merges these rows.
        for signs, expected in (({"supported", "both"}, [(True, False), (True, False)]),
                                ({"opposed", "both"}, [(False, True), (False, False)])):
            self.assertEqual([tuple(v in signs for v in row) for row in rows], expected)

    def test_coarsest_suffering_partition(self):
        questions = ("suffered(word,human)", "suffered(word,divine)")
        rows = [tuple(status(known, q) for q in questions)
                for known in map(close, (["431"], ["Arius"], ["Leo28"]))]
        s, d, o = "supported", "opposed", "open"
        self.assertEqual(rows, [(s, d), (o, o), (s, o)])

        # Every partition has a labelling by at most three labels.
        # Store just the unordered pairs identified by each labelling.
        pairs = ((s, d), (s, o), (d, o))
        partitions = set()
        for labels in product(range(3), repeat=3):
            code = dict(zip((s, d, o), labels, strict=True))
            partitions.add(frozenset(p for p in pairs if code[p[0]] == code[p[1]]))
        self.assertEqual(len(partitions), 5)

        def compare(table):
            def tied(x, y, merged):
                return all(a == b or (a, b) in merged or (b, a) in merged
                           for a, b in zip(x, y, strict=True))

            lossless = set()
            for merged in partitions:
                if all(x == y or not tied(x, y, merged) for x, y in product(table, repeat=2)):
                    lossless.add(merged)
            greatest = {p for p in lossless if all(q <= p for q in lossless)}
            return lossless, greatest

        discrete = frozenset()
        signed = frozenset([(s, d)])
        self.assertEqual(compare(rows[:2]),
                         ({discrete, signed, frozenset([(s, o)]), frozenset([(d, o)])},
                          set()))
        self.assertEqual(compare(rows), ({discrete, signed}, {signed}))

    def test_unused_verdict_changes_greatest_partition(self):
        questions = ("suffered(word,human)", "suffered(word,divine)")
        rows = [tuple(status(known, q) for q in questions)
                for known in map(close, (["431"], ["Arius"], ["Leo28"]))]
        s, d, o, b = "supported", "opposed", "open", "both"
        self.assertEqual(rows, [(s, d), (o, o), (s, o)])

        # Insert the next verdict into each block or start a fresh block.
        # Removing it again gives a unique parent for each partition.
        def partitions(domain):
            if not domain:
                yield ()
                return
            last = frozenset([domain[-1]])
            for blocks in partitions(domain[:-1]):
                yield blocks + (last,)
                for i, block in enumerate(blocks):
                    yield blocks[:i] + (block | last,) + blocks[i + 1:]

        for domain, expected in (((s, d, o), (5, 2, 1)), ((s, d, o, b), (15, 7, 0))):
            choices = list(partitions(domain))
            self.assertEqual(len(set(map(frozenset, choices))), len(choices))
            lossless = []
            for blocks in choices:
                code = {v: block for block in blocks for v in block}
                self.assertEqual(set(code), set(domain))
                self.assertEqual(sum(map(len, blocks)), len(domain))
                if len({(code[x], code[y]) for x, y in rows}) == len(set(rows)):
                    lossless.append(blocks)
            greatest = [p for p in lossless if all(
                any(block <= target for target in p) for q in lossless for block in q)]
            self.assertEqual((len(choices), len(lossless), len(greatest)), expected)
            if b in domain:
                for v in (s, d, o):
                    self.assertTrue(any({b, v} in p for p in lossless))

    def test_constant_report_on_identical_suffering_rows(self):
        questions = ("suffered(word,human)", "suffered(word,divine)")
        rows = [tuple(status(known, q) for q in questions)
                for known in map(close, (["431"], ["Arius"], ["Leo28"]))]
        copies = [rows[0]] * 3
        self.assertEqual(copies, [("supported", "opposed")] * 3)
        verdicts = ("supported", "opposed", "open", "both")

        def lossless(table, pick, report):
            def observed(row):
                return tuple(report[row[i]] for i in pick)

            return all(x == y or observed(x) != observed(y)
                       for x, y in product(table, repeat=2))

        constant = dict.fromkeys(verdicts, verdicts[0])
        self.assertTrue(lossless(copies, (0, 1), constant))
        self.assertFalse(lossless(rows, (0, 1), constant))
        # Cyril and Leo agree on the human question before any recoding.
        self.assertFalse(lossless(rows, (0,), {v: v for v in verdicts}))

        # All.agda checks the constructor and returned function by reduction.
        path = Path(__file__).resolve().parents[1] / "agda" / "Manifestation.agda"
        self.assertTrue(path.is_file())
        source = path.read_text(encoding="utf-8")
        header = "module RecodingChecks where"
        self.assertIn(header, source.splitlines())
        checks = source.partition(header)[2]
        self.assertIn("identicalRows : report Copies.decide ≡ just (λ _ → just supported)", checks)
        for name in ("identicalRows", "occurringStates", "unusedState", "inadequate", "emptyStates"):
            self.assertIn(f"  {name} = refl", checks.splitlines())

    def test_recovery_targets_on_the_same_suffering_rows(self):
        keys = ("431", "Arius", "Leo28", "Cyril12")
        human, divine = "suffered(word,human)", "suffered(word,divine)"
        closures = {key: close([key]) for key in keys}
        rows = {key: (status(known, human), status(known, divine))
                for key, known in closures.items()}
        direct = {key: human in DOCS[key].claims for key in keys}
        s, d, o = "supported", "opposed", "open"
        self.assertEqual(rows, {"431": (s, d), "Arius": (o, o),
                                "Leo28": (s, o), "Cyril12": (s, o)})
        self.assertEqual(rows["Leo28"], rows["Cyril12"])
        self.assertEqual(set(closures["Leo28"]), set(closures["Cyril12"]))
        self.assertFalse(direct["Leo28"])
        self.assertTrue(direct["Cyril12"])
        self.assertEqual({k for k in keys if direct[k]}, {"Cyril12"})

        # Number blocks in order of first appearance in (s, d, o).
        partitions = [(0, b, c) for b in range(2) for c in range(b + 2)]
        self.assertEqual(len(set(partitions)), 5)

        def compare(target):
            adequate = {}
            for labels in partitions:
                code = dict(zip((s, d, o), labels, strict=True))
                reported = {k: (code[x], code[y]) for k, (x, y) in rows.items()}
                if all(reported[x] != reported[y] or target[x] == target[y]
                       for x, y in product(keys, repeat=2)):
                    adequate[labels] = {(x, y) for x, y in product(code, repeat=2)
                                        if code[x] == code[y]}
            greatest = {p for p, ties in adequate.items()
                        if all(other <= ties for other in adequate.values())}
            return set(adequate), greatest

        identity, signs, denial_open = (0, 1, 2), (0, 0, 1), (0, 1, 1)
        self.assertEqual(compare(rows), ({identity, signs}, {signs}))
        self.assertEqual(compare({k: rows[k][0] for k in keys}),
                         ({identity, signs, denial_open}, set()))
        self.assertEqual(compare(direct), (set(), set()))
        # Trial reading only. A direct grant for Leo removes the collision.
        self.assertEqual(compare(dict(direct, Leo28=True)), ({identity, signs}, {signs}))

    def test_target_decision_checks(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Manifestation.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Manifestation.agda").read_text(encoding="utf-8")
        self.assertIn("module TargetChecks where", source.splitlines())
        checks = source.partition("module TargetChecks where")[2]
        for name, module, outcome in (("bothAnswers", "Both", "greatest"),
                                      ("humanAnswer", "Human", "incomparable"),
                                      ("directGrant", "Direct", "unrecoverable")):
            self.assertIn(f"  {name} : {module}.outcome {module}.decide ≡ {outcome}",
                          checks.splitlines())
            self.assertIn(f"  {name} = refl", checks.splitlines())

    def test_article_links_declarations(self):
        agda = Path(__file__).resolve().parents[1] / "agda"
        for name in ("Manifestation.agda", "README.md"):
            self.assertTrue((agda / name).is_file(), name)
        source = (agda / "Manifestation.agda").read_text(encoding="utf-8")
        article = (agda / "README.md").read_text(encoding="utf-8")
        for namespace, names in (("Postprocessing", ("preserve", "reflect", "necessary")),
                                 ("FiniteRecoding", ("decideLossless", "candidate",
                                                     "coversPairs", "least", "decide")),
                                 ("Unused", ("agreement", "constant")),
                                 ("FiniteTargetRecoding", ("decideAdequate", "decide")),
                                 ("TargetChecks", ("bothAnswers", "humanAnswer",
                                                   "directGrant", "collision")),
                                 ("RecodingChecks", ("identicalRows", "occurringStates",
                                                     "unusedState", "inadequate", "emptyStates")),
                                 ("DemoPostprocessing", ("classification", "eraseLoses",
                                                         "noDecoder")),
                                 ("Suffering", ("mergeSupport", "mergeDenial",
                                                "incompatible", "noCoarsest"))):
            header = f"module {namespace} "
            self.assertTrue(any(line.startswith(header) for line in source.splitlines()), header)
            body = source.partition(header)[2].partition("\nmodule ")[0]
            for name in names:
                self.assertIn(f"\n  {name} :", body)
                self.assertIn(f"[{namespace}.{name}](Manifestation.agda)", article)
        for name in ("isolate", "necessary", "sufficient"):
            self.assertIn(f"[TargetRecoding.{name}](Manifestation.agda)", article)
        self.assertIn("\nmodule Recoding ", source)
        recoding = source.partition("\nmodule Recoding ")[2].partition("\nmodule ")[0]
        self.assertIn("\n  record Coarsest ", recoding)
        for name in ("merge", "isolate", "necessary", "sufficient"):
            self.assertIn(f"\n    {name} :", recoding)
            self.assertIn(f"[Recoding.{name}](Manifestation.agda)", article)
