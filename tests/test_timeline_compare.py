"""Compare separate and pooled watches."""
import inspect
import json
import subprocess
import sys
import unittest
from unittest.mock import patch

from casaubon import dialogue, timeline
from casaubon.registry import CASES, ROOT


class ComparisonTests(unittest.TestCase):
    def test_saved_perspective_must_match_snapshot_speakers(self):
        title = "theotokos(mary)"
        lines = ["C + theotokos(mary)"]
        _, original = timeline.trace(lines, "A&B&C", title)
        _, fresh = timeline.trace(lines, "A&B", title)
        for options in ({}, {"max_checks": 3}):
            with self.subTest(options=options):
                saved = json.loads(json.dumps(original, sort_keys=True))
                rows = timeline.compare(saved, **options)
                self.assertEqual(rows, timeline.compare(original, **options))
                self.assertEqual(rows[0]["verdicts"], {
                    "A": "OPEN", "B": "OPEN", "C": "SUPPORTED", "A&B&C": "SUPPORTED"})
                self.assertEqual(rows[0]["distributed"], {})

                saved["perspective"] = "A&B"
                before = json.dumps(saved)
                with self.assertRaisesRegex(ValueError, "max_checks must be a nonnegative integer"):
                    timeline.compare(saved, max_checks=-1)
                with self.assertRaisesRegex(ValueError, "perspective|snapshot"):
                    timeline.compare(saved, **options)
                self.assertEqual(json.dumps(saved), before)

                row, = timeline.compare(fresh, **options)
                self.assertEqual(row["verdicts"], {"A": "OPEN", "B": "OPEN", "A&B": "OPEN"})
                self.assertEqual(row["distributed"], {})

    def test_evidence_history_rejects_relabeled_pool_before_computing_grounds(self):
        lines = ["C + theotokos(mary)"]
        title = "theotokos(mary)"
        _, original = timeline.trace(lines, "A&B&C", title)
        saved = json.loads(json.dumps(original, sort_keys=True))
        events = timeline.evidence_history(saved)
        self.assertEqual(events, timeline.evidence_history(original))
        self.assertEqual([(e["speaker"], e["kind"], e["change"]) for e in events],
                         [("C", "direct", "gained"), ("A&B&C", "direct", "gained")])

        _, fresh = timeline.trace(lines, "A&B", title)
        saved["perspective"] = "A&B"
        for filters in ({}, {"speaker": "A&B"}):
            with self.subTest(filters=filters):
                self.assertEqual(timeline.evidence_history(fresh, **filters), [])
                with patch.object(timeline, "_grounds", wraps=timeline._grounds) as grounds:
                    with self.assertRaisesRegex(ValueError, "perspective.*initial snapshot"):
                        timeline.evidence_history(saved, **filters)
                    grounds.assert_not_called()

    def test_saved_pool_order_must_match_duplicate_local_attribution(self):
        title = "theotokos(mary)"
        lines = ["A + theotokos(mary)", "B + theotokos(mary)"]
        a = ["theotokos(mary)  ←  A, turn 1"]
        b = ["theotokos(mary)  ←  B, turn 2"]
        first = (1, "gained", a)
        for pool, expected in (("A&B", [first]),
                               ("B&A", [first, (2, "retracted", a), (2, "gained", b)])):
            _, record = timeline.trace(lines, pool, title)
            saved = json.loads(json.dumps(record, sort_keys=True))
            self.assertEqual(timeline.evidence_history(saved), timeline.evidence_history(record))
            events = timeline.evidence_history(saved, speaker=pool)
            self.assertEqual([(e["line"], e["change"], e["proof"]) for e in events], expected)
            self.assertTrue(all(e["verdict"] == "SUPPORTED" for e in events))

        _, record = timeline.trace(lines, "A&B", title)
        saved = json.loads(json.dumps(record, sort_keys=True))
        saved["perspective"] = "B&A"
        with self.assertRaisesRegex(ValueError, "Expected one of B, A, B&A"):
            timeline.evidence_history(saved, speaker="A&B")
        with patch.object(timeline, "_grounds", wraps=timeline._grounds) as grounds:
            with self.assertRaisesRegex(ValueError, "perspective.*after line 2.*local"):
                timeline.evidence_history(saved)
            grounds.assert_not_called()
        with self.assertRaisesRegex(ValueError, "perspective.*after line 2.*local"):
            timeline.compare(saved)

    def test_saved_perspective_requires_a_string(self):
        _, record = timeline.trace(["C + theotokos(mary)"], "A&B&C", "theotokos(mary)")
        for fields in ({}, {"perspective": None}, {"perspective": ["A", "B", "C"]}):
            with self.subTest(fields=fields):
                saved = json.loads(json.dumps(record, sort_keys=True))
                del saved["perspective"]
                saved.update(fields)
                before = json.dumps(saved)
                with self.assertRaisesRegex(ValueError, "max_checks"):
                    timeline.compare(saved, max_checks=-1)
                with patch.object(dialogue, "close", wraps=dialogue.close) as close:
                    with self.assertRaises((ValueError, KeyError, AttributeError)) as error:
                        timeline.compare(saved)
                    self.assertIsInstance(error.exception, ValueError)
                    self.assertIn("perspective", str(error.exception))
                    close.assert_not_called()
                self.assertEqual(json.dumps(saved), before)

    def test_sorted_json_preserves_provider_order(self):
        lines = ["A + born(child,mary,human)", "B + sameperson(child,word)", "use Nestorius"]
        _, record = timeline.trace(lines, "B&A", "theotokos(mary)")
        saved = json.loads(json.dumps(record, sort_keys=True))
        rows = timeline.compare(saved)
        self.assertEqual(rows, timeline.compare(record))
        grants = rows[-1]["distributed"]["theotokos(mary)"]["grants"]
        shared = next(g for g in grants if g["claim"] == "god(word)")
        self.assertEqual(shared["providers"], ["B", "A"])
        self.assertEqual(shared["origin_providers"], ["B", "A"])

    def test_compare_checks_all_snapshots_before_computing_rows(self):
        _, record = timeline.trace(["A + god(word)", "B + god(word)"], "B&A", "god(word)")
        for location in ("initial", "before", "after"):
            with self.subTest(location=location):
                saved = json.loads(json.dumps(record, sort_keys=True))
                state = saved["initial"] if location == "initial" else saved["turns"][-1][location]
                state["speakers"]["C"] = state["speakers"]["A"].copy()
                with patch.object(dialogue, "close", wraps=dialogue.close) as close:
                    with self.assertRaisesRegex(ValueError, "perspective|snapshot"):
                        timeline.compare(saved)
                    close.assert_not_called()

    def test_alternatives_beyond_the_selected_birth_proof(self):
        self.assertIn("max_checks", inspect.signature(timeline.compare).parameters)
        title = "theotokos(mary)"
        lines = ["A + born(child,mary,human)", "B + sameperson(child,word)",
                 "B + born(word,mary,human)", "A + god(word)"]
        session, record = timeline.trace(lines, "A&B", title)
        original = json.dumps(record)
        default = timeline.compare(record)
        rows = timeline.compare(record, max_checks=3)
        detail = rows[-1]["distributed"][title]
        self.assertEqual(detail.pop("alternatives"), {
            "A": {"max_checks": 3, "checked": 3, "truncated": False,
                  "sets": [["born(word,mary,human)"], ["sameperson(child,word)"]]},
            "B": {"max_checks": 3, "checked": 1, "truncated": False,
                  "sets": [["god(word)"]]},
        })
        self.assertEqual(rows, default)
        self.assertEqual(detail["first_line"], 4)
        self.assertEqual([(g["claim"], g["new"]) for g in detail["grants"]],
                         [("born(word,mary,human)", False), ("god(word)", True)])
        self.assertEqual(detail["additions"], {"A": ["born(word,mary,human)"], "B": ["god(word)"]})
        limited = timeline.compare(record, max_checks=1)[-1]["distributed"][title]["alternatives"]
        self.assertEqual(limited["A"], {"max_checks": 1, "checked": 1, "truncated": True,
                                        "sets": [["born(word,mary,human)"]]})
        self.assertFalse(limited["B"]["truncated"])
        self.assertEqual(json.dumps(record), original)
        self.assertEqual(session, dialogue.run(lines, quiet=True))

    def test_first_distribution_uses_only_current_direct_grants(self):
        self.assertIn("max_checks", inspect.signature(timeline.compare).parameters)
        title = "theotokos(mary)"
        lines = ["A uses Nestorius", "B + born(child,mary,human)", "B + sameperson(child,word)",
                 "push", "B + born(word,mary,human)", "pop"]
        _, record = timeline.trace(lines, "B&A", "!" + title)
        rows = timeline.compare(record, max_checks=3)
        found = [r["line"] for r in rows if "alternatives" in r["distributed"].get(title, {})]
        self.assertEqual(found, [3])
        result = rows[2]["distributed"][title]["alternatives"]
        self.assertEqual(result["A"]["sets"], [["born(child,mary,human)", "sameperson(child,word)"]])
        self.assertEqual(result["B"]["sets"], [["god(word)"]])
        for limit in (-1, True, 1.5):
            with self.assertRaises(ValueError):
                timeline.compare(record, max_checks=limit)

    def test_bounded_comparison_cli(self):
        self.assertIn("max_checks", inspect.signature(timeline.compare).parameters)
        cmd = [sys.executable, "-B", "-m", "casaubon.timeline", "10", "A&B", "theotokos(mary)"]

        def invoke(*flags):
            return subprocess.run([*cmd, *flags], cwd=ROOT, capture_output=True, encoding="utf-8")

        self.assertNotEqual(invoke("--max-checks", "0").returncode, 0)
        output = invoke("--compare", "--max-checks", "0")
        self.assertEqual(output.returncode, 0, output.stderr)
        self.assertEqual(output.stdout.count("TRUNCATED"), 2)
        rows = json.loads(invoke("--compare", "--max-checks", "0", "--json").stdout)["turns"]
        result = next(r for r in rows if r["line"] == 8)["distributed"]["theotokos(mary)"]
        self.assertEqual(result["alternatives"]["A"],
                         {"max_checks": 0, "checked": 0, "truncated": True, "sets": []})

    def test_trial_against_separate_watches(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = CASES["10"].path.read_text(encoding="utf-8").splitlines()
        title = "theotokos(mary)"
        session, record = timeline.trace(lines, "A&B", "!" + title)
        original = json.dumps(record)
        rows = timeline.compare(record)
        self.assertEqual(json.dumps(record), original)
        self.assertEqual(session, dialogue.run(lines, quiet=True))
        for name in ("A", "B", "A&B"):
            _, single = timeline.trace(lines, name, "!" + title)
            self.assertEqual([(r["line"], r["verdicts"][name]) for r in rows],
                             [(t["line"], t["after"]["verdict"]) for t in single["turns"]])
        by_line = {r["line"]: r for r in rows}
        self.assertEqual([r["line"] for r in rows if r["distributed"]], list(range(8, 15)))
        proof = by_line[8]["distributed"][title]
        self.assertEqual(proof["first_line"], 8)
        self.assertTrue(proof["gained"])
        self.assertEqual(proof["additions"], {
            "A": ["god(word)", "sameperson(child,word)"], "B": ["born(child,mary,human)"]})
        self.assertEqual([(g["claim"], g["origin"]) for g in proof["grants"] if g["new"]],
                         [("sameperson(child,word)", "B, turn 8")])
        self.assertEqual(by_line[12]["verdicts"], {"A": "SUPPORTED", "B": "OPEN", "A&B": "BOTH"})
        self.assertFalse(by_line[12]["distributed"][title]["gained"])
        self.assertEqual(by_line[15]["verdicts"]["A&B"], "OPEN")

    def test_reduced_trial_by_deletion(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = ["A + born(child,mary,human)", "B + god(word)", "B + sameperson(child,word)"]
        title = "theotokos(mary)"
        _, record = timeline.trace(lines, "A&B", title)
        detail = timeline.compare(record)[-1]["distributed"][title]
        self.assertEqual(detail["first_line"], 3)
        for i in range(len(lines)):
            trial = dialogue.run(lines[:i] + lines[i+1:], quiet=True)
            self.assertNotIn(title, dialogue.close(*trial.context(["A", "B"])))
        for name, additions in detail["additions"].items():
            own = [line for line in lines if line.startswith(name + " ")]
            trial = dialogue.run(own + [f"{name} + {p}" for p in additions], quiet=True)
            self.assertIn(title, dialogue.close(*trial.context([name])))

    def test_shared_grant_and_restoration(self):
        self.assertTrue(hasattr(timeline, "compare"))
        lines = ["use Nestorius", "A + born(child,mary,human)", "B + sameperson(child,word)",
                 "push", "A uses 431", "pop"]
        title = "theotokos(mary)"
        _, record = timeline.trace(lines, "A&B", title)
        rows = timeline.compare(record)
        first = rows[2]["distributed"][title]
        self.assertEqual(first["additions"], {"A": ["sameperson(child,word)"],
                                              "B": ["born(child,mary,human)"]})
        self.assertIn("Nestorius · Reply", str(first["grants"]))
        self.assertEqual(next(g["providers"] for g in first["grants"] if g["claim"] == "god(word)"),
                         ["A", "B"])
        self.assertEqual(rows[4]["distributed"], {})
        restored = rows[5]["distributed"][title]
        self.assertEqual(restored["first_line"], 3)
        self.assertFalse(restored["gained"])
        self.assertFalse(any(g["new"] for g in restored["grants"]))

    def test_cli_supplement_is_not_distributed(self):
        self.assertTrue(hasattr(timeline, "compare"))
        cmd = [sys.executable, "-B", "-m", "casaubon.timeline", "07", "A&B",
               "count(personalwills,one)", "--compare"]

        def invoke(*flags):
            return subprocess.run([*cmd, *flags], cwd=ROOT, capture_output=True, encoding="utf-8")

        rows = json.loads(invoke("--json").stdout)["turns"]
        self.assertFalse(any(r["distributed"] for r in rows))
        self.assertIn("A OPEN  B SUPPORTED  A&B SUPPORTED", invoke().stdout)
        self.assertNotEqual(invoke("--evidence").returncode, 0)
