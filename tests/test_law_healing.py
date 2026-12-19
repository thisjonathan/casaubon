import unittest
from itertools import product
from pathlib import Path

from casaubon.dialogue import Session, close


class HealingTests(unittest.TestCase):
    def test_two_routes_to_conflict(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "Healing.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        for name in ("invert", "necessary", "trialDenial", "noReverse", "noConstructiveMaxim"):
            self.assertRegex(source, rf"(?m)^  {name} :")

        guide = root / "docs" / "laws" / "Healing.md"
        self.assertTrue(guide.is_file())
        _, start, tail = guide.read_text(encoding="utf-8").partition("```text\n")
        self.assertTrue(start)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        session = Session()
        queries = []
        for move in trial.splitlines():
            session.turn(move)
            if " ? " in move:
                queries.append(session.samples[-1][:4])
        self.assertEqual(session.snapshot().depth, 0)
        maxim, healing, mind = "requires(intellect)", "healed(intellect)", "mind(word)"
        base = (maxim, healing)
        via_rule = base + ("!" + mind,)
        direct = base + ("!" + healing,)
        self.assertEqual(queries, [
            ((), via_rule, healing, "both"), ((), via_rule, mind, "opposed"),
            ((), direct, healing, "both"), ((), direct, mind, "open"),
        ])
        derived = close(local=dict.fromkeys(via_rule, "trial"))["!" + healing]
        self.assertEqual([p.claim for p in derived.premises], [maxim, "!" + mind])
        self.assertEqual(close(local=dict.fromkeys(direct, "trial"))["!" + healing].origin,
                         "trial")

    def test_local_condition_for_inversion(self):
        maxim, denial, objection = "requires(intellect)", "!healed(intellect)", "!mind(word)"
        for flags in product((False, True), repeat=4):
            with self.subTest(flags=flags):
                grants = (maxim, "healed(intellect)", denial, objection)
                local = {p: "trial" for p, present in zip(grants, flags) if present}
                known = close(local=local)
                self.assertEqual(objection in known, objection in local)
                self.assertEqual(denial in known,
                                 denial in local or {maxim, objection} <= local.keys())
                reverse = denial not in known or objection in known
                self.assertEqual(reverse, denial not in local or objection in known)
