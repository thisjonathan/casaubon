"""Compare all proof alternatives with forward closure on a fixed book pool."""
from itertools import combinations, permutations, product
from pathlib import Path
import unittest

from casaubon import dialogue, supports
from casaubon.corpus import DOCS, RULES


ROOT = Path(__file__).resolve().parents[1]
POOL = ("431", "451", "Cyril12", "Leo28")
EVENT = "suffered(word,human)"


def routes(sign):
    """Keep occurrences and alternatives until the entire tree has been built."""
    for key in POOL:
        if sign in DOCS[key].claims:
            yield "direct", (key,)
    for name, rule in RULES.items():
        if rule.conclusion == sign:
            for children in product(*(routes(p) for p in rule.premises)):
                yield name, tuple(key for _, leaves in children for key in leaves)


def minima(sets):
    return {s for s in sets if not any(t < s for t in sets)}


class GrantSupportTests(unittest.TestCase):
    def test_all_realizations_and_all_subsets(self):
        self.assertCountEqual(routes(EVENT), [
            ("direct", ("Cyril12",)),
            ("cross", ("Cyril12",)),
            ("cross", ("Leo28",)),
            ("passion", ("431", "431")),
            ("passion", ("451", "431")),
        ])
        forward = {frozenset(group): dialogue.close(group)
                   for size in range(len(POOL) + 1) for group in combinations(POOL, size)}
        report = supports.analyze(EVENT, docs=POOL, max_checks=16)
        self.assertEqual((len(forward), report["checked"], report["truncated"]), (16, 16, False))
        for sign in (EVENT, "!" + EVENT):
            realized = {frozenset(keys) for _, keys in routes(sign)}
            successes = {s for s, known in forward.items() if sign in known}
            self.assertEqual(successes, {s for s in forward if any(t <= s for t in realized)})
            self.assertEqual(minima(successes), minima(realized))
            self.assertEqual(minima(realized), {
                frozenset(row["documents"]) for row in report["supports"][sign]})
            if sign == EVENT:
                self.assertEqual((len(successes), len(realized)), (14, 4))
                self.assertEqual(minima(realized), {frozenset([k]) for k in POOL if k != "451"})
                # This proof uses both grants, yet one can replace its identity leaf.
                self.assertEqual(realized - minima(realized), {frozenset(("431", "451"))})
            else:
                self.assertFalse(realized)

    def test_separate_local_grants(self):
        parts = ("sameperson(child,word)", "suffered(child,human)")
        self.assertTrue(set(parts) <= DOCS["431"].claims.keys())
        self.assertEqual(RULES["passion"].premises, parts)
        for size in range(3):
            for group in combinations(parts, size):
                known = dialogue.close(local=dict.fromkeys(group, "trial"))
                self.assertEqual(dialogue.status(known, EVENT),
                                 "supported" if size == 2 else "open")

        # Removing the direct Cyril attribution leaves the other route.
        cross = DOCS["Cyril12"].claims.keys() - {EVENT}
        self.assertEqual(cross, {"crucified(word,human)"})
        self.assertEqual(cross, DOCS["Leo28"].claims.keys())
        inferred = dialogue.close(local=dict.fromkeys(cross, "trial"))
        self.assertEqual(inferred[EVENT].origin.split()[0], "cross")
        self.assertEqual(dialogue.status(dialogue.close(), EVENT), "open")

    def test_single_pass_deletion_orders(self):
        def sweep(order, *, local=False):
            current = frozenset(order)
            for grant in order:
                trial = current - {grant}
                known = (dialogue.close(local=dict.fromkeys(trial, "trial"))
                         if local else dialogue.close(sorted(trial)))
                if EVENT in known:
                    current = trial
            return current

        mixed = ("451", "431")
        self.assertIn(("passion", mixed), list(routes(EVENT)))
        self.assertEqual([sweep(order) for order in permutations(mixed)],
                         [frozenset({"431"})] * 2)
        # Removing a book removes all its clauses, including repeated uses.
        self.assertEqual(sweep(("431", "431")), frozenset({"431"}))
        self.assertEqual(sweep(("431", "Cyril12", "431")), frozenset({"Cyril12"}))
        results = [sweep(order) for order in permutations(POOL)]
        self.assertEqual(len(results), 24)
        self.assertCountEqual(results, [frozenset({key})
                                        for key in ("431", "Cyril12", "Leo28")] * 8)
        pair = ("sameperson(child,word)", "suffered(child,human)")
        self.assertEqual([sweep(order, local=True) for order in permutations(pair)],
                         [frozenset(pair)] * 2)

        # Withhold just Cyril's identity mapping, retaining the child's suffering.
        trial = dict.fromkeys(DOCS["431"].claims.keys() - {pair[0]}, "trial")
        self.assertEqual(dialogue.status(dialogue.close(local=trial), EVENT), "open")
        self.assertEqual(dialogue.status(dialogue.close(("451",), trial), EVENT), "supported")

        source = (ROOT / "agda/GrantSupports.agda").read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        for name in ("sweep", "staysFailed", "indispensable", "extract",
                     "fromProof", "orderComplete", "onProof"):
            self.assertRegex(source, rf"(?m)^  {name} :")
            self.assertIn(f"`{name}`", guide)
        for phrase in ("Cyril II, union and birth", "Definition, final confession",
                       "24 orders", "decidable grant equality"):
            self.assertIn(phrase, guide)

    def test_checked_theorem_and_reduced_dialogue(self):
        module = ROOT / "agda/GrantSupports.agda"
        self.assertTrue(module.is_file(), module)
        source = module.read_text(encoding="utf-8")
        self.assertIn("import GrantSupports", (ROOT / "agda/All.agda").read_text().splitlines())
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        self.assertIn("(../../agda/GrantSupports.agda)", guide)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_supports", guide)
        for name in ("inside", "rebuild", "exhausts", "toLeaves", "toPremises",
                     "redundant", "twoGrants"):
            self.assertRegex(source, rf"(?m)^ *{name} :")
            self.assertIn(f"`{name}`", guide)

        full = ["use 431", "A uses 451 Cyril12 Leo28", f"A ? {EVENT}"]
        for lines, books, verdict in (
            (full, POOL, "supported"),
            (full[::2], ("431",), "supported"),
            (["use 451", full[-1]], ("451",), "open"),
        ):
            self.assertIn("\n".join(lines), guide)
            rows = dialogue.run(lines, quiet=True).samples
            self.assertEqual([row[:4] for row in rows], [(books, (), EVENT, verdict)])
