"""Compare simultaneous layers, in-place scans and emitted proof roots."""
from collections import Counter
import unittest
from unittest.mock import patch

from casaubon import dialogue
from casaubon.certify import session_trace
from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import close, examples, run
from casaubon.registry import ROOT


TITLE = "theotokos(mary)"
WORD = "born(word,mary,human)"
IDENTITY = "sameperson(child,word)"
CHILD = "born(child,mary,human)"
GOD = "god(word)"


def layers(grants, rules):
    first = dict.fromkeys(grants, 0)
    # Each growing round adds at least one previously unseen head.
    for n in range(1, len(rules) + 2):
        fresh = {r.conclusion for r in rules
                 if r.conclusion not in first and all(p in first for p in r.premises)}
        if not fresh:
            return first
        first.update(dict.fromkeys(fresh, n))
    raise AssertionError("no fixed point")


class RecoveryTests(unittest.TestCase):
    def test_rounds_and_certificate_roots(self):
        rows = examples()
        _, answers = session_trace(rows)
        self.assertEqual(len(answers), 150)
        counts = Counter()
        second_round = []
        for answer in answers:
            grants = set(answer.assumptions)
            for key in answer.documents:
                grants.update(DOCS[key].claims)
            first = layers(grants, RULES.values())
            known = close(answer.documents, dict.fromkeys(answer.assumptions, "local"))
            self.assertEqual(first.keys(), known.keys())
            steps = {s.name: s for s in answer.lemmas}

            def depth(name):
                step = steps[name]
                if step.constructor is None:
                    return None
                if step.grant:
                    self.assertIn(step.literal, grants)
                    return 0
                rule = RULES[step.constructor.removeprefix("rule-")]
                self.assertEqual(rule.conclusion, step.literal)
                self.assertEqual(rule.premises, tuple(steps[i].literal for i in step.premises))
                return 1 + max((depth(i) for i in step.premises), default=0)

            q = answer.query
            opposite = q[1:] if q.startswith("!") else "!" + q
            for root, literal in ((answer.left, q), (answer.right, opposite)):
                self.assertEqual(steps[root].literal, literal)
                height = depth(root)
                self.assertEqual(height, first.get(literal), answer.note)
                counts[height] += 1
                if height == 2:
                    second_round.append((answer.number, literal, answer.verdict))
        self.assertEqual(counts, {None: 175, 0: 97, 1: 25, 2: 3})
        self.assertEqual(second_round, [
            (29, TITLE, "supported"), (93, TITLE, "supported"), (95, TITLE, "both"),
        ])

    def test_direct_title_roots_also_admit_a_one_step_proof(self):
        _, answers = session_trace(examples())
        rule = RULES["title"]
        self.assertEqual((rule.premises, rule.conclusion), ((WORD, GOD), TITLE))
        for number, key, constructor in ((35, "1994", "from-1994-5"), (60, "553", "from-553-9")):
            with self.subTest(answer=number):
                answer = answers[number - 1]
                self.assertEqual((answer.number, answer.documents, answer.assumptions,
                                  answer.query, answer.verdict),
                                 (number, (key,), (), TITLE, "supported"))
                root = next(s for s in answer.lemmas if s.name == answer.left)
                self.assertEqual((root.literal, root.constructor, root.grant, root.premises),
                                 (TITLE, constructor, "read-" + key, ()))
                grants = DOCS[key].claims
                self.assertEqual(layers(grants, RULES.values())[root.literal], 0)
                # Measure the rule tree separately, even though its head is already present.
                leaves = set(grants).intersection(rule.premises)
                self.assertEqual(leaves, {WORD, GOD})
                self.assertEqual(layers(leaves, (rule,))[TITLE], 1)

        proof = (ROOT / "agda/Recovery.agda").read_text(encoding="utf-8")
        for number in (35, 60):
            self.assertIn(f"  distinct{number} : inferred{number} ≢ Base.fst answer-{number}",
                          proof.splitlines())
        guide = (ROOT / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        self.assertIn("`Recovery.TitleAlternatives`", guide)

    def test_marian_round_and_missing_identity(self):
        lines = (ROOT / "sources/04-ephesus/dialogue.txt").read_text().splitlines()
        reduced = [lines[1], lines[9]]
        self.assertEqual(reduced, ["C uses 431", "C by title"])
        expected = (("431",), (), TITLE, "supported")
        self.assertEqual(examples()[28][:4], expected)
        self.assertEqual(run(reduced, quiet=True).samples[-1][:4], expected)
        seeds = (IDENTITY, GOD, CHILD, "!born(word,mary,divine)", "!originates(mary,divine)")
        self.assertEqual(tuple(DOCS["431"].claims)[:5], seeds)
        rules = (RULES["birth"], RULES["title"])
        for order in (rules, rules[::-1]):
            self.assertEqual(layers(seeds, order), {**dict.fromkeys(seeds, 0), WORD: 1, TITLE: 2})
            self.assertEqual(layers(seeds[1:], order), dict.fromkeys(seeds[1:], 0))
        moves = ["C + " + p for p in (CHILD, GOD, IDENTITY)] + ["C ? " + TITLE]
        for trial, verdict in ((moves, "supported"), (moves[:2] + moves[3:], "open")):
            row = run(trial, quiet=True).samples[-1]
            self.assertEqual(row[3], verdict)
            answer, = session_trace([row])[1]
            roots = {s.name: s.constructor for s in answer.lemmas}
            self.assertEqual(roots[answer.left], "rule-title" if verdict == "supported" else None)
            self.assertIsNone(roots[answer.right])

        loop = (Rule((TITLE,), TITLE, "hypothetical"),)
        self.assertEqual(layers(("!" + TITLE,), loop), {"!" + TITLE: 0})

    def test_marian_scan_order(self):
        seeds = tuple(DOCS["431"].claims)[:5]
        expected = {*seeds, WORD, TITLE}
        self.assertEqual(layers(seeds, (RULES["birth"], RULES["title"])).keys(), expected)
        proof = dialogue.Proof

        class TracedRules(dict):
            def items(self):
                # close starts a new traversal even for the final unchanged scan.
                if len(scans) >= len(self) + 1:
                    raise AssertionError("scan bound exceeded")
                scans.append([])
                return super().items()

        def record(claim, origin, premises=()):
            if scans:
                scans[-1].append(claim)
            return proof(claim, origin, premises)

        for order, additions in (
            (("birth", "title"), [[WORD, TITLE], []]),
            (("title", "birth"), [[WORD], [TITLE], []]),
            (("birth",), [[WORD], []]),
        ):
            with self.subTest(order=order):
                scans = []
                rules = TracedRules((key, RULES[key]) for key in order)
                with patch.object(dialogue, "RULES", rules), patch.object(dialogue, "Proof", record):
                    known = close(local=dict.fromkeys(seeds, "431 fragment"))
                self.assertEqual(scans, additions)
                self.assertEqual(known.keys(), expected if "title" in rules else expected - {TITLE})

    def test_first_proof_in_full_traversal(self):
        target = "suffered(word,human)"
        order = list(RULES)
        i, j = order.index("passion"), order.index("cross")
        self.assertLess(i, j)
        order[i], order[j] = order[j], order[i]
        exchanged = {key: RULES[key] for key in order}
        pool = ("431", "Leo28")
        expected = layers([p for d in pool for p in DOCS[d].claims], RULES.values())
        self.assertEqual(len(expected), 15)
        for rules, winner in ((RULES, "passion"), (exchanged, "cross")):
            with self.subTest(winner=winner), patch.object(dialogue, "RULES", rules):
                known = close(pool)
                self.assertEqual(known.keys(), expected.keys())
                self.assertEqual(dialogue.status(known, target), "supported")
                for doc, route, leaves in (
                    ("431", "passion", (IDENTITY, "suffered(child,human)")),
                    ("Leo28", "cross", ("crucified(word,human)",)),
                ):
                    single = close((doc,))[target]
                    self.assertEqual(single.origin, route + " · " + RULES[route].reason)
                    self.assertEqual(single.premises, tuple(
                        dialogue.Proof(p, doc + " · " + DOCS[doc].claims[p]) for p in leaves))
                    if winner == route:
                        self.assertEqual(known[target], single)
                direct = close((*pool, "Cyril12"))[target]
                self.assertEqual(direct, dialogue.Proof(target, "Cyril12 · Twelve Anathemas, 12"))

        proof = (ROOT / "agda/Recovery.agda").read_text(encoding="utf-8")
        for name in ("firstComplete", "orderIndependent", "passionSaved", "crossSaved",
                     "differentProofs", "sameClosure"):
            self.assertIn(f"{name} :", proof, name)
        guide = (ROOT / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        self.assertIn("`orderIndependent`", guide)
        self.assertIn("Filius Dei crucifixus dicitur", guide)

    def test_ranked_first_discovery_and_self_dependency(self):
        # A derived premise can be prepared before either contender fires.
        seeds = (IDENTITY, CHILD, GOD)
        direct = Rule((GOD,), TITLE, "hypothetical shortcut")
        for order, expected in (
            (("title", "birth", "direct"), "direct"),
            (("birth", "title", "direct"), "title"),
        ):
            rules = {k: direct if k == "direct" else RULES[k] for k in order}
            with patch.object(dialogue, "RULES", rules):
                known = close(local=dict.fromkeys(seeds, "trial"))
            self.assertEqual(known.keys(), {*seeds, WORD, TITLE})
            self.assertEqual(known[TITLE].origin, expected + " · " + rules[expected].reason)

        # Both rules become enabled, yet only cross can introduce the head.
        target = "suffered(word,human)"
        loop = Rule((target,), target, "hypothetical repetition")
        for order in (("loop", "cross"), ("cross", "loop")):
            rules = {k: loop if k == "loop" else RULES[k] for k in order}
            with patch.object(dialogue, "RULES", rules):
                known = close(("Leo28",))
            self.assertEqual(known.keys(), {"crucified(word,human)", target})
            self.assertTrue(all(p in known for r in rules.values() for p in r.premises))
            self.assertEqual(known[target].origin, "cross · " + RULES["cross"].reason)

        proof = (ROOT / "agda/Recovery.agda").read_text(encoding="utf-8")
        for name in ("Decreasing", "realize", "converse", "competingRoots", "orderMatters",
                     "bothEnabled", "onlyBase", "independent", "noRank"):
            self.assertIn(f"{name} :", proof, name)
        guide = (ROOT / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        for name in ("realize", "converse", "onlyBase"):
            self.assertIn(f"`{name}`", guide)

    def test_checked_scans_and_guide(self):
        path = ROOT / "agda/Recovery.agda"
        self.assertTrue(path.is_file())
        proof = path.read_text(encoding="utf-8")
        for name in ("completeScan", "visitProof", "scanProof", "byScan", "fromScan",
                     "finiteRound", "eventual", "reverseTooEarly", "scanAgrees", "reverseAgrees"):
            self.assertIn(f"{name} :", proof, name)
        self.assertIn("oneScan : scans birthFirst 1 title", proof)
        self.assertIn("twoScans : scans titleFirst 2 title", proof)
        guide = (ROOT / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        self.assertIn("Why can one scan do the work of two rounds?", guide)
        self.assertIn("`finiteRound`", guide)

    def test_checked_translation_and_guide(self):
        path = ROOT / "agda/Recovery.agda"
        self.assertTrue(path.is_file(), "missing finite-round correspondence")
        proof = path.read_text(encoding="utf-8")
        self.assertIn("import Recovery", (ROOT / "agda/All.agda").read_text().splitlines())
        for name in ("forward", "backward", "schedule", "stable", "tooEarly", "agrees", "noRound"):
            self.assertIn(f"\n  {name} :", proof)
        self.assertIn("recovered ≡ Base.fst answer-29", proof)
        guide = (ROOT / "docs/laws/Conversation.md").read_text(encoding="utf-8")
        self.assertIn("../../agda/Recovery.agda", guide)
        self.assertIn("C uses 431\nC by title", guide)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_certificates", guide)
