"""Recover one missing grant from verdicts at Cyril's 431 alone."""
from functools import cache
from itertools import combinations
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, PREDS, RULES
from casaubon.language import parse_phrase
from casaubon.registry import ROOT
from casaubon.terms import GroundAtoms


PAPER = ROOT / "docs/research/grant-bundles.md"
TITLE = "theotokos(mary)"
BIRTH = "born(word,mary,human)"
HUMAN = "suffered(word,human)"
DIVINE = "suffered(word,divine)"
GRANTS = dict(zip("IGBDOUSFC", (
    "sameperson(child,word)", "god(word)", "born(child,mary,human)",
    "!born(word,mary,divine)", "!originates(mary,divine)", "union",
    "suffered(child,human)", "!suffered(word,divine)", "count(subjects,one)",
), strict=True))


def backward_losses(atoms, fixed):
    """For each sign, intersect the necessary leaves of all possible last steps."""
    @cache
    def necessary(sign):
        routes = [{key} for key, grant in GRANTS.items() if grant == sign]
        if sign in fixed:
            routes.append(set())
        for rule in RULES.values():
            if rule.conclusion == sign:
                needs = [necessary(p) for p in rule.premises]
                if None not in needs:
                    routes.append(set().union(*needs))
        return set.intersection(*routes) if routes else None

    return {s: necessary(s) for a in atoms for s in (a, "!" + a)
            if necessary(s) is not None}


def costs(groups, cuts):
    """Fixed menus hit every tied pair. Adaptive depth charges the larger branch."""
    pairs = [set(pair) for group in groups for pair in combinations(group, 2)]
    for size in range(len(cuts) + 1):
        winners = [menu for menu in combinations(cuts, size)
                   if all(any(len(pair & cuts[q]) == 1 for q in menu) for pair in pairs)]
        if winners:
            break
    else:
        raise AssertionError("An inseparable pair")

    @cache
    def depth(group):
        if len(group) <= 1:
            return 0
        return 1 + min(max(depth(group & cut), depth(group - cut))
                       for cut in cuts.values() if group & cut and group - cut)

    return size, winners, max(map(depth, groups))


class GrantBundlesTests(unittest.TestCase):
    def test_omissions(self):
        self.assertEqual(set(GRANTS.values()), DOCS["431"].claims.keys())
        atoms = set()
        for head in PREDS:
            domain = GroundAtoms(head, limit=436)
            self.assertFalse(domain.truncated)
            atoms.update(map(str, domain))
        self.assertEqual(len(atoms), 436)

        original = (ROOT / "sources/04-ephesus/dialogue.txt").read_text(encoding="utf-8")
        session = dialogue.Session()
        for line in original.splitlines():
            session.turn(line)
        saved = [(q, v) for docs, local, q, v, _ in session.samples
                 if docs == ("431",) and not local]
        reduced = dialogue.Session()
        for number in (2, 4, 9, 10, 11, 12, 15, 16):
            reduced.turn(original.splitlines()[number - 1])
        self.assertEqual(reduced.context(["C"]), (("431",), {}))
        self.assertEqual([(q, v) for _, _, q, v, _ in reduced.samples], saved)
        self.assertEqual(saved, [("!" + DIVINE, "supported"), (BIRTH, "supported"),
                                 (TITLE, "supported"), ("originates(mary,divine)", "opposed"),
                                 ("born(word,mary,divine)", "opposed"), (HUMAN, "supported")])
        readings = [str(q) for p in dialogue.PHRASES for q in parse_phrase(p).readings.values()]
        self.assertEqual((len(readings), len(set(readings))), (16, 13))
        records = {"Phrases": set(readings), "Dialogue": {q.lstrip("!") for q, _ in saved}}
        rows = []
        for label, fixed in (("Inferred", set()), ("Direct", {TITLE})):
            needed = backward_losses(atoms, fixed)
            baseline = dialogue.close(local=dict.fromkeys(set(GRANTS.values()) | fixed, "C"))
            self.assertEqual(baseline.keys(), needed.keys())
            self.assertEqual(len(baseline), 14)
            self.assertEqual(needed[TITLE], set() if fixed else set("IGB"))
            self.assertEqual({a: dialogue.status(baseline, a) for a in records["Phrases"]
                              if dialogue.status(baseline, a) != "open"},
                             {HUMAN: "supported", DIVINE: "opposed"})
            losses = {}
            for key, grant in GRANTS.items():
                remaining = (set(GRANTS.values()) - {grant}) | fixed
                known = dialogue.close(local=dict.fromkeys(remaining, "C"))
                self.assertEqual(known.keys(), {s for s, deps in needed.items() if key not in deps})
                losses[key] = {a for a in atoms
                               if dialogue.status(known, a) != dialogue.status(baseline, a)}
                self.assertEqual(losses[key], {s.lstrip("!") for s in baseline.keys() - known.keys()})
                self.assertTrue(all(dialogue.status(known, a) == "open" for a in losses[key]))

            for record, queries in records.items():
                partition = {}
                for key, lost in losses.items():
                    partition.setdefault(frozenset(lost & queries), set()).add(key)
                groups = list(map(frozenset, partition.values()))
                cuts = {a: frozenset(k for k in losses if a in losses[k])
                        for a in set.union(*losses.values()) - queries}
                size, winners, depth = costs(groups, cuts)
                count = len(winners)
                classes = " / ".join(sorted("".join(sorted(g)) for g in groups))
                rows.append(f"| {label} | {record} | {classes} | {size} | {count} | {depth} |")
                if record == "Phrases":
                    self.assertEqual(partition[frozenset({HUMAN})], set("IS"))
                    self.assertEqual(partition[frozenset({DIVINE})], {"F"})
                    self.assertEqual({a for a, cut in cuts.items() if len(cut & set("IS")) == 1},
                                     {BIRTH, GRANTS["I"], GRANTS["S"]} | ({TITLE} - fixed))
                    self.assertEqual((size, depth), (5, 5 if fixed else 4))
                    plain = [set(menu) for menu in winners if TITLE not in menu]
                    self.assertEqual(len(plain), 13)
                    self.assertTrue(all(BIRTH in menu for menu in plain))
                    self.assertIn({BIRTH, "god(word)", "born(word,mary,divine)",
                                   "originates(mary,divine)", "union"}, plain)
                    self.assertEqual(count - len(plain), 0 if fixed else 30)
                else:
                    self.assertEqual(partition[frozenset()], set("GUC" if fixed else "UC"))
                    self.assertEqual((size, depth), (2, 2) if fixed else (1, 1))

        self.assertTrue(PAPER.is_file(), PAPER)
        article = PAPER.read_text(encoding="utf-8")
        self.assertIn("\n".join(rows), article)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_grant_bundles", article)
        guide = PAPER.with_name("README.md").read_text(encoding="utf-8")
        self.assertTrue(any("(grant-bundles.md)" in line and
                            "(../../tests/test_inquiry_grant_bundles.py)" in line
                            for line in guide.partition("## Investigations")[2].splitlines()))
