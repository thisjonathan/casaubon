"""Compare nested case 07 scopes with the order on the two observed signs."""
from itertools import product
from pathlib import Path
import unittest

from casaubon.dialogue import close, run, status


class SignTransitionTests(unittest.TestCase):
    def test_personal_count_extensions(self):
        one = "count(personalwills,one)"
        two = "count(personalwills,two)"
        signs = {"open": set(), "supported": {one}, "opposed": {"!" + one},
                 "both": {one, "!" + one}}
        swap = {"open": "open", "supported": "opposed", "opposed": "supported",
                "both": "both"}
        observed = {}
        for cairo, objection in product((False, True), repeat=2):
            books = ("681", "2014") if cairo else ("681",)
            local = {two: "B"} if objection else {}
            known = close(books, local)
            self.assertEqual(one in known, cairo)
            self.assertEqual("!" + one in known, objection)
            if objection:
                self.assertEqual(known["!" + one].origin.split()[0],
                                 "personalwillsTwoExcludesOne")
            observed[frozenset(books) | frozenset(local)] = (
                status(known, one), status(known, "!" + one))

        pairs = set()
        for left, right in product(observed, repeat=2):
            if left <= right:
                v, opposite_v = observed[left]
                w, opposite_w = observed[right]
                self.assertEqual((opposite_v, opposite_w), (swap[v], swap[w]))
                pairs.add((v, w))
        self.assertEqual(pairs, {(v, w) for v, w in product(signs, repeat=2)
                                 if signs[v] <= signs[w]})
        self.assertEqual(len(pairs), 9)
        # Replacing Cairo with the objection loses a grant.
        self.assertEqual(observed[frozenset(("681", "2014"))][0], "supported")
        self.assertEqual(observed[frozenset(("681", two))][0], "opposed")
        self.assertNotIn(("supported", "opposed"), pairs)

    def test_checked_characterization_and_article(self):
        root = Path(__file__).resolve().parents[1]
        proof = root / "agda/SignSymmetry.agda"
        entry = root / "agda/All.agda"
        guide = root / "docs/laws/KnowledgeOrder.md"
        for path in (proof, entry, guide):
            self.assertTrue(path.is_file())
        _, marker, body = proof.read_text(encoding="utf-8").partition(
            "module GrantTransitions where")
        self.assertTrue(marker, "missing grant transition witnesses")
        article = guide.read_text(encoding="utf-8")
        self.assertIn("../../agda/SignSymmetry.agda", article)
        self.assertIn("`GrantTransitions`", article)
        for name in ("impossible", "realize", "oppositeChange"):
            self.assertRegex(body, rf"(?m)^ +{name} :")
            self.assertIn(f"`{name}`", article)
        imports = entry.read_text(encoding="utf-8")
        self.assertIn("import SignSymmetry", imports.splitlines())
        self.assertIn("SignSymmetry.GrantTransitions", imports)
        self.assertIn("status-monotone-inclusion", imports)
        for name in ("realizeOpposite", "noReversal"):
            self.assertIn(f"  {name} :", imports)
            self.assertIn(f"`{name}`", article)

        _, heading, section = article.partition("## Can a new count change an old answer?")
        self.assertTrue(heading)
        trials = section.split("```text\n")[1:3]
        self.assertEqual(len(trials), 2)
        turns = [line for block in trials for line in block.partition("```")[0].splitlines()]
        samples = run(turns, quiet=True).samples
        one = "count(personalwills,one)"
        two = "count(personalwills,two)"
        self.assertEqual([row[:4] for row in samples[-3:]], [
            (("681", "2014"), (two,), one, "both"),
            (("681", "2014"), (two,), "!" + one, "both"),
            (("681",), (two,), one, "opposed"),
        ])
