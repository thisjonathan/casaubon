"""Independent certificate checks for the hidden bridges study."""

import json
from pathlib import Path
import re
import unittest

from casaubon.corpus import DOCS, RULES, Rule
from casaubon.dialogue import close, status
from casaubon.theory import audit, closure


DOCUMENTS = {key: set(doc.claims) for key, doc in DOCS.items()}
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
TRIAL = dict(RULES, incarnation=Rule(("union",), BIRTH, "hypothetical"))


def trace(grants, rules):
    """Record one enabled rule for each new sign in each round."""
    known = set(grants)
    steps = []
    while True:
        ready = {r.conclusion: name for name, r in rules.items()
                 if r.conclusion not in known and known.issuperset(r.premises)}
        if not ready:
            return steps
        steps.extend(ready.values())
        known.update(ready)


def checked_row(grants, rules, steps):
    """Require both a derivation of every entry and closure under every rule."""
    row = set(grants)
    for name in steps:
        rule = rules[name]
        if rule.conclusion in row or not row.issuperset(rule.premises):
            raise ValueError("invalid derivation")
        row.add(rule.conclusion)
    for rule in rules.values():
        if row.issuperset(rule.premises) and rule.conclusion not in row:
            raise ValueError("unclosed row")
    return row


def guarded(rule, premise, rows):
    return premise in rule.premises and all(
        premise not in row or rule.conclusion in row for row in rows.values())


def criterion(documents, rules, traces, guards):
    if traces.keys() != documents.keys() or guards.keys() != rules.keys():
        return False
    rows = {d: checked_row(grants, rules, traces[d]) for d, grants in documents.items()}
    return all(guarded(rule, guards[name], rows) for name, rule in rules.items())


def failure(documents, rules, name, witnesses, traces):
    rule = rules[name]
    if len(witnesses) != len(rule.premises) or set(witnesses) != traces.keys():
        return False
    rows = {d: checked_row(documents[d], rules, steps) for d, steps in traces.items()}
    return all(p in rows[d] and rule.conclusion not in rows[d]
               for p, d in zip(rule.premises, witnesses))


CERTIFICATE = re.compile(r"^~~~json\n(.*?)^~~~$", re.MULTILINE | re.DOTALL)


def study_failure(text):
    """Check the published witness pair and replay its traces as data."""
    blocks = CERTIFICATE.findall(text)
    if len(blocks) != 1:
        return False
    try:
        name, witnesses, traces = json.loads(blocks[0])
        return (name == "title" and witnesses == ["Vincent14", "325"]
                and isinstance(traces, dict)
                and all(isinstance(steps, list) for steps in traces.values())
                and failure(DOCUMENTS, TRIAL, name, witnesses, traces))
    except (KeyError, TypeError, ValueError):
        return False


class CriterionTests(unittest.TestCase):
    def test_published_failure_certificate(self):
        article = Path(__file__).resolve().parents[1] / "docs/research/hidden-bridges.md"
        self.assertTrue(article.is_file(), article)
        text = article.read_text(encoding="utf-8")
        self.assertTrue(study_failure(text), "missing or invalid title certificate")
        self.assertFalse(study_failure(CERTIFICATE.sub("", text)))
        self.assertFalse(study_failure(text.replace('["incarnation"]', '[]')))

    def test_registered_certificate(self):
        traces = {d: trace(g, RULES) for d, g in DOCUMENTS.items()}
        self.assertEqual((len(traces), sum(map(len, traces.values()))), (22, 63))
        for d, steps in traces.items():
            self.assertEqual(checked_row(DOCUMENTS[d], RULES, steps), set(close([d])))
        guards = {name: row.guards[0] for name, row in audit(DOCUMENTS).items()}
        self.assertEqual(len(guards), 61)
        self.assertTrue(criterion(DOCUMENTS, RULES, traces, guards))
        for invalid in ("god(word)", "!mind(word)"):
            self.assertFalse(criterion(DOCUMENTS, RULES, traces, dict(guards, title=invalid)))
        self.assertFalse(criterion(DOCUMENTS, RULES, {}, guards))

    def test_old_rule_loses_its_guard(self):
        traces = {d: trace(g, TRIAL) for d, g in DOCUMENTS.items()}
        rows = {d: checked_row(DOCUMENTS[d], TRIAL, steps) for d, steps in traces.items()}
        for d, row in rows.items():
            delta = {BIRTH} if d in ("Vincent14", "681", "2014") else set()
            self.assertEqual(row, set(close([d])) | delta, d)
        self.assertTrue(guarded(TRIAL["incarnation"], "union", rows))
        self.assertEqual([name for name, r in TRIAL.items()
                          if not any(guarded(r, p, rows) for p in r.premises)], ["title"])
        guards = {name: row.guards[0] for name, row in audit(DOCUMENTS).items()}
        guards["incarnation"] = "union"
        self.assertFalse(criterion(DOCUMENTS, TRIAL, traces, guards))
        del guards["title"]
        self.assertFalse(criterion(DOCUMENTS, TRIAL, traces, guards))

        self.assertFalse(failure(DOCUMENTS, TRIAL, "title", ["Vincent14"],
                                 {"Vincent14": ["incarnation"]}))
        self.assertFalse(failure(DOCUMENTS, TRIAL, "title", ["681", "325"],
                                 {d: traces[d] for d in ("681", "325")}))
        pair = DOCUMENTS["Vincent14"] | DOCUMENTS["325"]
        self.assertEqual(status(closure(pair), TITLE), "open")
        self.assertEqual(status(closure(pair, TRIAL), TITLE), "supported")
        for d in ("Vincent14", "325"):
            self.assertEqual(status(rows[d], TITLE), "open")
        self.assertEqual(status(rows["431"], TITLE), "supported")
        richer = DOCUMENTS["Vincent14"] | {"god(word)"}
        self.assertEqual(status(closure(richer), TITLE), "open")
        self.assertEqual(status(closure(richer, TRIAL), TITLE), "supported")

    def test_cycle_and_empty_body(self):
        rules = {"forward": Rule(("p",), "q", ""), "back": Rule(("q",), "p", ""),
                 "join": Rule(("q", "!p"), "r", "")}
        docs = {"A": {"p"}, "B": {"!p"}}
        self.assertTrue(failure(docs, rules, "join", ["A", "B"], {"A": ["forward"], "B": []}))
        with self.assertRaisesRegex(ValueError, "invalid derivation"):
            checked_row(docs["B"], rules, ["forward", "back", "join"])
        with self.assertRaisesRegex(ValueError, "unclosed row"):
            checked_row(docs["A"], rules, [])
        rules["fact"] = Rule((), "q", "")
        self.assertTrue(failure(docs, rules, "fact", [], {}))
        self.assertFalse(guarded(rules["fact"], "q", {}))
        self.assertEqual(checked_row(set(), rules, ["fact", "back"]), {"p", "q"})
        self.assertIn("r", checked_row(docs["B"], rules, ["fact", "back", "join"]))

    def test_one_row_can_witness_two_positions(self):
        rules = {"join": Rule(("p", "p", "s"), "r", "")}
        docs = {"A": {"p", "!r"}, "B": {"s"}}
        self.assertTrue(failure(docs, rules, "join", ["A", "A", "B"], {"A": [], "B": []}))
        self.assertFalse(failure(docs, rules, "join", ["A", "B"], {"A": [], "B": []}))
        docs["A"].add("r")
        self.assertFalse(failure(docs, rules, "join", ["A", "A", "B"], {"A": [], "B": []}))
