"""Compare all proof alternatives with forward closure on a fixed book pool."""
from itertools import combinations, permutations, product
from pathlib import Path
import unittest

from casaubon import dialogue, supports, theory
from casaubon.corpus import DOCS, RULES, SORTS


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

    def test_private_supply_and_singleton_minima(self):
        identity, child = "sameperson(child,word)", "born(child,mary,human)"
        word, god, title = "born(word,mary,human)", "god(word)", "theotokos(mary)"
        splits = [
            ("!healed(intellect)", ("requires(intellect)",), ("!mind(word)",)),
            (word, (identity,), (child,)),
            (EVENT, (identity,), ("suffered(child,human)",)),
            ("united", ("union",), ("!fusion", "!divided")),
            (title, (god,), (word,)),
            (title, (god, identity), (child,)),
            ("honourreaches(icon,word)", ("represents(icon,word)",),
             ("permitted(veneration,icon)",)),
        ]
        vocabulary = {p for r in RULES.values() for p in (*r.premises, r.conclusion)}
        self.assertEqual((len(RULES), len(vocabulary)), (61, 73))
        basis = theory.supports(vocabulary).requirements
        self.assertEqual(sum(map(len, basis.values())), 135)
        composite = {(q, s) for q, family in basis.items() for s in family if len(s) > 1}
        self.assertEqual(composite, {(q, frozenset(a + b)) for q, a, b in splits})
        self.assertEqual((len(composite), len({q for q, _ in composite})), (7, 6))

        # Cross-check with forward closure on every subcontext of each route.
        # The named birth is the only grant absent from the simultaneous split.
        def close(parts):
            return dialogue.close(local=dict.fromkeys(parts, "trial"))

        left, right = set(), set()
        for sign, a, b in splits:
            if word not in b:
                left.update(a)
                right.update(b)
            parts = a + b
            for n in range(len(parts) + 1):
                for subset in combinations(parts, n):
                    expected = "supported" if n == len(parts) else "open"
                    self.assertEqual(dialogue.status(close(subset), sign), expected, subset)
        for sign, _ in composite:
            for private in (left, right, ()):
                self.assertEqual(dialogue.status(close(private), sign), "open")
            self.assertEqual(dialogue.status(close(left | right), sign), "supported")

        # Independent predictions for every singleton, including alternative
        # proofs of suffering and both sources of procession from the Father.
        joint, sole = "jointorigin(spirit,father,word)", "soleorigin(spirit,father)"
        father, son = "proceeds(spirit,father)", "proceeds(spirit,word)"
        unary = {"crucified(word,human)": {EVENT},
                 joint: {father, son, "!" + sole}, sole: {father, "!" + son, "!" + joint}}
        for axis in SORTS["Axis"]:
            counts = {f"count({axis},{n})" for n in ("one", "two", "three")}
            for p in counts:
                unary[p] = {"!" + other for other in counts - {p}}
        self.assertEqual(sum(map(len, unary.values())), 55)
        for p in vocabulary:
            expected = {p} | unary.get(p, set())
            self.assertEqual(set(close([p])), expected)
            self.assertEqual({q for q, family in basis.items() if {p} in family}, expected)

        # Pool every book lacking the sign. By monotonicity this also tests
        # every smaller pool without an individual supplier.
        books = {k: dialogue.close([k]) for k in DOCS}
        self.assertEqual((len(books), sum(map(len, books.values()))), (22, 177))
        questions = vocabulary | dialogue.close(DOCS).keys()
        self.assertEqual(len(questions), 94)
        for q in questions:
            outside = [k for k, known in books.items() if q not in known]
            self.assertNotIn(q, dialogue.close(outside), q)
        self.assertIn(EVENT, books["431"])
        self.assertIn("mind(word)", books["Gregory101"])
        self.assertEqual(dialogue.status(books["Gregory101"], "healed(intellect)"), "open")

        source = (ROOT / "agda/GrantSupports.agda").read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        self.assertIn("module PrivateSupply where", source)
        for name in ("toSingle", "fromSingle", "byDeletion", "criterion", "recover",
                     "failure", "emptyPool", "emptyVoice"):
            self.assertRegex(source.split("module PrivateSupply where")[1], rf"(?m)^  {name} :")
            self.assertIn(f"`{name}`", guide)

        moves = [f"A + {identity}", "B + suffered(child,human)"]
        queries = [f"{voice} ? {EVENT}" for voice in ("A", "B", "A&B")]
        self.assertIn("\n".join(moves + queries), guide)
        for subset in (moves, moves[:1], moves[1:], []):
            rows = dialogue.run(subset + queries, quiet=True).samples[-3:]
            pooled = "supported" if subset == moves else "open"
            self.assertEqual([row[3] for row in rows], ["open", "open", pooled])

    def test_joint_classification_of_direct_signs(self):
        def classify(stock):
            # Expand all backward routes before discarding any supersets.
            # The registered ground dependency graph is acyclic.
            def leaves(sign):
                if sign in stock:
                    yield frozenset([sign])
                for rule in RULES.values():
                    if rule.conclusion == sign:
                        for parts in product(*(leaves(p) for p in rule.premises)):
                            yield frozenset().union(*parts)

            def close(grants):
                return dialogue.close(local=dict.fromkeys(grants, "trial"))

            targets = stock | {rule.conclusion for rule in RULES.values()}
            families = {q: minima(routes) for q in targets if (routes := set(leaves(q)))}
            self.assertEqual(families, theory.supports(stock).requirements)
            self.assertEqual(families.keys(), close(stock).keys())
            classes = {}
            for q, family in families.items():
                pools = all(len(s) == 1 for s in family)
                intersects = len(family) == 1
                classes[q] = pools, intersects
                for s in family:
                    self.assertIn(q, close(s))
                    if len(s) > 1:
                        a = {min(s)}
                        b = s - a
                        self.assertNotIn(q, close(a))
                        self.assertNotIn(q, close(b))
                        self.assertIn(q, close(a | b))
                for a, b in combinations(family, 2):
                    self.assertNotIn(q, close(a & b))
            return classes

        stock = set().union(*(doc.claims for doc in DOCS.values()))
        self.assertEqual(len(stock), 46)
        classes = classify(stock)
        self.assertEqual(len(classes), 65)
        honour = "honourreaches(icon,word)"
        expected = {
            (True, False): {"proceeds(spirit,father)", "proceeds(spirit,word)"},
            (False, True): {"united", honour},
            (False, False): {"born(word,mary,human)", EVENT, "theotokos(mary)"},
        }
        for pair, signs in expected.items():
            self.assertEqual({q for q, flags in classes.items() if flags == pair}, signs)
        self.assertEqual(list(classes.values()).count((True, True)), 58)

        objection, denial = "!mind(word)", "!healed(intellect)"
        self.assertTrue({objection, denial}.isdisjoint(classes))
        self.assertEqual(classify(stock | {objection}),
                         {**classes, objection: (True, True), denial: (False, True)})

    def test_principal_grant_and_the_definition(self):
        source = (ROOT / "agda/GrantSupports.agda").read_text(encoding="utf-8")
        guide = (ROOT / "docs/laws/KnowledgeOrder.md").read_text(encoding="utf-8")
        for name in ("findLeaf", "toPrincipal", "principalSupplies", "principalIntersects",
                     "vacuousIntersection", "noPrincipal"):
            self.assertRegex(source, rf"(?m)^ +{name} :")
            self.assertIn(f"`{name}`", guide)

        honour = "honourreaches(icon,word)"
        image, permission = "represents(icon,word)", "permitted(veneration,icon)"
        self.assertEqual(RULES["honour"].premises, (image, permission))
        self.assertNotIn(honour, DOCS["787"].claims)
        for sign in (image, permission, honour):
            self.assertEqual({k for k in DOCS if sign in dialogue.close([k])}, {"787"})
        self.assertNotIn(honour, dialogue.close(DOCS.keys() - {"787"}))
        moves = [f"A + {image}", f"B + {permission}"]
        questions = [f"{who} ? {honour}" for who in ("A", "B", "A&B")]
        self.assertIn("\n".join(moves + questions), guide)
        for subset in (moves, moves[:1], moves[1:], []):
            rows = dialogue.run(subset + questions, quiet=True).samples[-3:]
            self.assertEqual([r[3] for r in rows],
                             ["open", "open", "supported" if subset == moves else "open"])
