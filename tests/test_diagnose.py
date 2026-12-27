"""Opt-in dialogue binding histories, from accepted turns only."""
import json
from inspect import signature
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from casaubon.lint import check_input, lint
from casaubon.registry import ROOT


class BindingTests(unittest.TestCase):
    def test_unreadable_nul_path(self):
        path = chr(0)
        try:
            rows = check_input(path, bindings=True, ranges=True)
        except ValueError as error:
            self.fail(f"Expected an INPUT diagnostic, got {error!r}")
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual((row["file"], row["severity"], row["code"], row["reason"],
                          row["line"], row["range"]),
                         (path, "error", "INPUT", "unreadable", None, None))
        self.assertTrue(row["message"])

    def test_programmatic_batch_continues_after_nul_path(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            bad, good = root / "bad", root / "good"
            bad.write_bytes(b"A read will natural\nA read will invalid\npop\nA ? one will\n")
            good.write_bytes(b"A read will natural\nA + two wills\npush\nA read will personal\n"
                             b"A ? one will\nA + count(naturalwills,two)\n"
                             b"A ? count(naturalwills,one)\npop\nA ? one will\nA read will personal\n")
            before = {p: p.read_bytes() for p in root.iterdir()}
            # OS arguments cannot carry NUL. Construct the middle filename in Python.
            program = (
                "import sys\n"
                "from casaubon.lint import main\n"
                "sys.exit(main(['--ranges', '--proof-links', sys.argv[1], "
                "'bad' + chr(0) + 'path', sys.argv[2]]))"
            )
            result = subprocess.run([sys.executable, "-B", "-c", program, bad, good],
                                    cwd=ROOT, capture_output=True)
            self.assertEqual(result.returncode, 2, result.stderr)
            self.assertEqual(result.stderr, b"")
            self.assertEqual({p: p.read_bytes() for p in root.iterdir()}, before)
            rows = json.loads(result.stdout)
            self.assertEqual([(r["file"], r["line"], r["code"], r["reason"]) for r in rows],
                             [(str(bad), 2, "REJECTED", "unknown_reading"),
                              (str(bad), 3, "REJECTED", "unmatched_pop"),
                              ("bad\0path", None, "INPUT", "unreadable"),
                              *((str(good), n, "BINDING", "binding") for n in (1, 2, 4, 6, 10))])
            self.assertEqual(rows, [row for path in (bad, "bad\0path", good)
                                    for row in check_input(path, ranges=True, proof_links=True)])
            self.assertEqual((rows[2]["severity"], rows[2]["range"]), ("error", None))
            # Check the history independently of the check_input call shared by both paths.
            history = rows[3:]
            self.assertEqual([(r["line"], r["state"], r["end"], r["shadows"], r["queries"])
                              for r in history],
                             [(1, "superseded", 10, [[4, 8]], [9]),
                              (2, "active", None, [[6, 8]], [9]),
                              (4, "popped", 8, [], [5]),
                              (6, "popped", 8, [], [7]),
                              (10, "active", None, [], [])])
            self.assertEqual({r["line"]: r["proof_links"] for r in history if r["kind"] == "reading"},
                             {1: [{"commitment": 2, "query": 9}], 4: [], 10: []})

    def cli(self, *args, data="", status=0):
        result = subprocess.run([sys.executable, "-B", "-m", "casaubon.lint", *args],
                                cwd=ROOT, input=data.encode(), capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout.decode()

    def bindings(self, *paths, data=""):
        rows = json.loads(self.cli("--bindings", "--json", *paths, data=data))
        return {row["line"]: row for row in rows if row["code"] == "BINDING"}

    def test_reading_proof_links(self):
        self.assertIn("proof_links", signature(lint).parameters)
        self.assertIn("proof_links", signature(check_input).parameters)
        lines = ["A read will natural", "A + two wills", "A ? count(naturalwills,one)"]
        data = "\n".join(lines) + "\n"
        rows = lint(lines, "<stdin>", proof_links=True)
        self.assertEqual(rows, json.loads(self.cli("--proof-links", "--json", data=data)))
        reading, commitment = rows
        self.assertEqual((reading["line"], reading["proof_links"]),
                         (1, [{"commitment": 2, "query": 3}]))
        self.assertEqual((reading["queries"], reading["utterances"]), ([], [2]))
        self.assertEqual(commitment["queries"], [3])
        self.assertIn("query 3 via commitment 2", self.cli("--proof-links", data=data))
        ordinary = lint(lines, "<stdin>", bindings=True)
        self.assertNotIn("proof_links", ordinary[0])
        self.assertIn("never queried", ordinary[0]["message"])
        self.assertEqual(ordinary[1], commitment)
        self.assertEqual(lint(lines, "<stdin>"), [])

        lines.insert(2, "A read will personal")
        first, _, replacement = lint(lines, "trial", proof_links=True)
        self.assertEqual(first["proof_links"], [{"commitment": 2, "query": 4}])
        self.assertEqual(replacement["proof_links"], [])

    def test_proof_links_follow_selected_commitments_across_scopes(self):
        self.assertIn("proof_links", signature(lint).parameters)
        lines = """A read will natural
A ~ two wills
A + two wills
push
A read will natural
A + two wills
push
use 681
A ? count(naturalwills,one)
pop
B read will natural
B + two wills
A&B&A&B ? count(naturalwills,one)
pop
A ? one will
""".splitlines()
        rows = {r["line"]: r for r in lint(lines, "trial", proof_links=True)}
        self.assertEqual(rows[1]["utterances"], [2, 3])
        self.assertEqual(rows[1]["queries"], [15])
        self.assertEqual(rows[1]["proof_links"], [{"commitment": 3, "query": 15}])
        self.assertEqual(rows[5]["proof_links"], [{"commitment": 6, "query": 13}])
        self.assertEqual(rows[11]["proof_links"], [])
        self.assertEqual([m["line"] for m in rows[6]["masked"]], [9])
        self.assertEqual(rows[12]["masked"], [{"line": 13, "origin": "A, turn 6"}])

    def test_shipped_readings_and_pooled_derivations(self):
        wills = self.bindings("sources/07-wills/dialogue.txt")
        self.assertEqual({n: r["queries"] for n, r in wills.items()}, {4: [5, 6], 10: [11, 14]})
        trial = self.bindings("sources/10-premises/dialogue.txt")
        self.assertEqual({n: r["queries"] for n, r in trial.items()},
                         {3: [11, 13], 4: [11, 13], 8: [11, 13], 12: [13]})
        self.assertEqual(trial[12]["value"], "!theotokos(mary)")
        self.assertEqual((trial[8]["state"], trial[8]["end"]), ("popped", 15))

    def test_nested_restoration_same_value_and_independent_voices(self):
        data = """A read will natural
B read will personal
push
A read will personal
push
A read will personal
A ? ! ONE  WILL # inner
B ? one will
pop
A ? two wills
A read will natural
pop
A ? one will
"""
        self.assertEqual(self.cli(data=data), "")
        rows = self.bindings(data=data)
        self.assertEqual([(n, r["state"], r["end"], r["queries"]) for n, r in rows.items()],
                         [(1, "active", None, [13]), (2, "active", None, [8]),
                          (4, "superseded", 11, [10]), (6, "popped", 9, [7]),
                          (11, "popped", 12, [])])
        self.assertEqual(rows[1]["shadows"], [[4, 12]])
        self.assertEqual(rows[4]["shadows"], [[6, 9]])
        self.assertIn("never queried", rows[11]["message"])
        self.assertIn("restored", self.cli("--bindings", data=data))

    def test_signed_rebinding_and_proof_selection(self):
        data = """A + fusion
A - fusion
A - !fusion
B + fusion
push
A + fusion
A&B ? !fusion
pop
B&A ? fusion
A ? fusion
A ? union
"""
        rows = self.bindings(data=data)
        self.assertEqual((rows[1]["state"], rows[1]["end"]), ("superseded", 3))
        self.assertEqual(rows[3]["shadows"], [[6, 8]])
        self.assertEqual([r["queries"] for r in rows.values()],
                         [[], [7, 9, 10], [10], [9], [7]])
        self.assertEqual(rows[3]["masked"], [{"line": 9, "origin": "B, turn 4"}])

    def test_document_precedence_and_temporary_reading(self):
        rows = self.bindings("sources/02-hypostasis/dialogue.txt")
        self.assertEqual(rows[4]["shadows"], [[12, 14]])
        self.assertEqual(rows[4]["queries"], [15])
        self.assertEqual(rows[5]["queries"], [])
        self.assertEqual([item["line"] for item in rows[5]["masked"]], [8, 15])
        self.assertTrue(all(item["origin"].startswith("362 · ") for item in rows[5]["masked"]))

    def test_reports_and_assertions_are_not_questions(self):
        data = "A read nature fusion\nA ~ one nature\nA + one nature\nA ? fusion\n"
        rows = self.bindings(data=data)
        self.assertEqual(rows[1]["queries"], [])
        self.assertEqual(rows[1]["utterances"], [2, 3])
        self.assertEqual(rows[3]["queries"], [4])
        self.cli("--bindings", "--strict", data=data)

    def test_incomplete_input_keeps_only_normal_diagnostics(self):
        for error in ("bad move", "A read will unknown", "push"):
            with self.subTest(error=error):
                data = f"A + fusion\n{error}\nA read will natural\n"
                baseline = self.cli("--json", data=data, status=1)
                self.assertEqual(self.cli("--bindings", "--json", data=data, status=1), baseline)
