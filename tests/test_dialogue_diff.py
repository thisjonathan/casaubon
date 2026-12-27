"""Compare actual questions without treating other judgments as queries."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from casaubon.registry import CASES, ROOT


class DialogueDiffTests(unittest.TestCase):
    def setUp(self):
        self.assertIsNotNone(importlib.util.find_spec("casaubon.dialogue_diff"),
                             "missing transcript comparison")
        from casaubon import dialogue_diff
        self.diff = dialogue_diff

    def test_reading_line_shift_keeps_typed_match(self):
        left = ["A read will natural", "#", "A ? one will"]
        right = ["#", "A read will natural", "A ? one will"]
        row, = self.diff.compare(left, right)
        for side in ("left", "right"):
            self.assertIn("reading_lines", row[side])
        self.assertEqual(row["kind"], "typed")
        self.assertEqual(row["changes"], [])
        report = self.diff.render([row])
        for side, origin in (("left", 1), ("right", 2)):
            q = row[side]
            self.assertEqual(q["line"], 3)
            self.assertEqual(q["readings"], {"A": {"will": "natural"}})
            self.assertEqual(q["reading_lines"], {"A": {"will": origin}})
            self.assertEqual(q["formula"], "count(naturalwills,one)")
            self.assertEqual(q["verdict"], "OPEN")
            self.assertIn(f"readings {q['readings']}  reading lines {q['reading_lines']}", report)

    def test_reading_lines_follow_scope_and_reassignment(self):
        lines = ["A read will natural", "push", "A read will personal",
                 "A ? one will", "pop", "A ? one will",
                 "A read will natural # renewed", "A ? one will"]
        questions = [row["left"] for row in self.diff.compare(lines, [])]
        for q in questions:
            self.assertIn("reading_lines", q)
        self.assertEqual([(q["readings"]["A"], q["reading_lines"]["A"]) for q in questions],
                         [({"will": "personal"}, {"will": 3}),
                          ({"will": "natural"}, {"will": 1}),
                          ({"will": "natural"}, {"will": 7})])

    def test_reading_lines_for_pools_and_diagnostics(self):
        lines = ["A read will natural", "B ? one will", "B read will personal",
                 "A read nature union", "A&B ? count(naturalwills,one)", "A ? mind(icon)"]
        ambiguous, pooled, invalid = self.diff.compare(lines, [])
        for row in (ambiguous, pooled, invalid):
            self.assertIn("reading_lines", row["left"])
        self.assertIn("AMBIGUOUS", ambiguous["left"]["diagnostic"])
        self.assertEqual(ambiguous["left"]["reading_lines"], {"B": {}})
        self.assertEqual(pooled["left"]["reading_lines"],
                         {"A": {"will": 1, "nature": 4}, "B": {"will": 3}})
        self.assertIn("ILL-TYPED", invalid["left"]["diagnostic"])
        self.assertEqual(invalid["left"]["reading_lines"], {"A": {"will": 1, "nature": 4}})

    def test_wills(self):
        lines = CASES["07"].path.read_text(encoding="utf-8").splitlines()
        trial = [s.replace("A read will natural", "A read will personal")
                  .replace("B uses 2014", "B uses none") for s in lines]
        rows = self.diff.compare(lines, trial)
        left = {r["left"]["line"]: r for r in rows if r["left"]}
        self.assertEqual(left[3]["kind"], "diagnostic")
        self.assertIsNone(left[3]["right"])
        self.assertIn("AMBIGUOUS", left[3]["left"]["diagnostic"])
        self.assertEqual(left[5]["kind"], "meaning")
        self.assertEqual(left[5]["left"]["readings"]["A"], {"will": "natural"})
        self.assertEqual(left[5]["right"]["formula"], "count(personalwills,one)")
        self.assertEqual(left[11]["changes"], [])
        self.assertEqual(left[14]["changes"], ["verdict", "grounds"])
        self.assertEqual(left[14]["right"]["verdict"], "OPEN")
        self.assertEqual(left[14]["left"]["occurrence"], [2, 2])
        self.assertEqual(left[16]["left"]["actor"], "A&B")

    def test_typed_priority_and_proof_origins(self):
        old = ["use 681", "A read will natural", "A ? one will # original",
               "A ? !opposition", "B ? concord"]
        new = ["use 2014", "A read will personal", "A ? one will",
               "A ? count(naturalwills,one)", "A ? !opposition", "A ? concord"]
        rows = self.diff.compare(old, new)
        self.assertEqual([r["kind"] for r in rows],
                         ["typed", "typed", "deletion", "insertion", "insertion"])
        self.assertEqual(rows[0]["right"]["line"], 4)
        self.assertEqual(rows[0]["left"]["text"], old[2])
        self.assertEqual(rows[0]["changes"], ["grounds"])
        self.assertIn("2014", str(rows[0]["right"]["proofs"]))
        self.assertEqual(rows[1]["left"]["verdict"], "SUPPORTED")
        self.assertEqual(rows[1]["right"]["verdict"], "OPEN")

    def test_repeated_wording_across_distinct_readings(self):
        left = ["A read nature union", "A ? one nature",
                "A read nature fusion", "A ? one nature"]
        right = ["A read nature number", "A ? one nature"]
        rows = json.loads(json.dumps(self.diff.compare(left, right)))
        self.assertEqual([r["kind"] for r in rows], ["meaning", "deletion"])
        questions = [rows[0]["left"], rows[0]["right"], rows[1]["left"]]
        self.assertEqual([q["formula"] for q in questions],
                         ["united", "count(natures,one)", "fusion"])
        self.assertEqual([q["occurrence"] for q in questions], [[1, 1]] * 3)
        self.assertEqual(rows[0].get("wording_candidates"), {"left": 2, "right": 1})
        report = self.diff.render(rows)
        self.assertIn("wording candidates: left 2, right 1", report)
        self.assertEqual(report.count("occurrence 1/1"), 3)

        repeated = right + ["A ? ONE   nature # again", "A ? one nature"]
        rows = self.diff.compare(left, repeated)
        self.assertEqual([r["kind"] for r in rows], ["meaning", "meaning", "insertion"])
        self.assertEqual([r["wording_candidates"] for r in rows[:2]],
                         [{"left": 2, "right": 3}] * 2)

        # Reserve fusion for the typed pass and exclude the initial diagnostic.
        trial = ["A ? one nature"] + right + ["A read nature fusion", "A ? one nature"]
        rows = self.diff.compare(left, trial)
        self.assertEqual([r["kind"] for r in rows], ["meaning", "typed", "diagnostic"])
        self.assertEqual(rows[0]["wording_candidates"], {"left": 1, "right": 1})

    def test_restoration_and_repeated_queries(self):
        lines = ["A ~ concord", "push", "A read will natural", "A + concord",
                 "A ? concord", "pop", "A ? concord", "A ? one will", "A ? mind(icon)"]
        rows = self.diff.compare(lines, [""] + lines + ["A ? concord"])
        self.assertEqual([r["kind"] for r in rows],
                         ["typed", "typed", "diagnostic", "diagnostic",
                          "diagnostic", "diagnostic", "insertion"])
        self.assertEqual(rows[0]["changes"], [])
        self.assertEqual(rows[0]["left"]["pushes"], [2])
        self.assertEqual(rows[1]["right"]["occurrence"], [2, 3])
        self.assertEqual(rows[1]["left"]["verdict"], "OPEN")
        self.assertEqual(rows[1]["left"]["readings"]["A"], {})
        self.assertIn("ILL-TYPED", rows[3]["left"]["diagnostic"])
        self.assertIn("occurrence", self.diff.render(rows))

    def test_pool_keeps_both_signs_and_discards_trial_claims(self):
        lines = CASES["10"].path.read_text(encoding="utf-8").splitlines()
        trial = [s.replace("A - theotokos", "A ~ theotokos") for s in lines]
        rows = self.diff.compare(lines, trial)
        pooled = [r for r in rows if r["left"]["actor"] == "A&B"
                  and r["left"]["formula"] == "theotokos(mary)"]
        self.assertEqual([r["left"]["verdict"] for r in pooled],
                         ["OPEN", "SUPPORTED", "BOTH", "OPEN"])
        self.assertEqual(pooled[2]["right"]["verdict"], "SUPPORTED")
        self.assertEqual(pooled[2]["changes"], ["verdict", "grounds"])
        self.assertTrue(all(pooled[2]["left"]["proofs"].values()))
        self.assertEqual(pooled[3]["changes"], [])
        self.assertEqual(pooled[3]["left"]["pushes"], [])

    def test_file_diagnostics_and_repair(self):
        prefix = (b"use 681\nA read will natural\nA ? one will\nB read will personal\n"
                  b"B ? one will\nB uses 2014\nB ? one will\n")
        damaged = prefix + "# §8 ".encode() + b"\x96 Cairo\n"
        valid_prefix = damaged[:damaged.index(b"\x96")]
        self.assertEqual(valid_prefix, prefix + b"# \xc2\xa78 ")
        self.assertEqual((len(valid_prefix.decode()), len(valid_prefix)), (105, 106))
        revised = (b"use 681\nB read will personal\nB ? one will\nA read will personal\n"
                   b"A ? one will\nB ? one will\nA ? count(naturalwills,one) # exact\n")
        with tempfile.TemporaryDirectory() as directory:
            left = Path(directory) / "left.txt"
            right = Path(directory) / "right.txt"
            cmd = [sys.executable, "-B", "-m", "casaubon.dialogue_diff", str(left), str(right)]

            def assert_inputs_unchanged(before, after):
                self.assertEqual(set(Path(directory).iterdir()), {left, right})
                self.assertEqual(left.read_bytes(), before)
                self.assertEqual(right.read_bytes(), after)

            for options in ([], ["--json"]):
                for before, after, path, location in (
                    (b"", b"\x96", right, "1 Invalid UTF-8 at byte 1."),
                    (b"\x96", b"", left, "1 Invalid UTF-8 at byte 1."),
                    (prefix, damaged, right, "8 Invalid UTF-8 at byte 107."),
                    (damaged, b"\x96", left, "8 Invalid UTF-8 at byte 107."),
                    (b"pop", b"\x96", right, "1 Invalid UTF-8 at byte 1."),
                    (b"pop", b"B uses missing", left, "1 No open supposition."),
                    (prefix, b"B uses missing", right, "1 Unknown source missing."),
                    (b"", "#\r\n#\r#\u2028".encode() + b"\xe2", right, "4 Invalid UTF-8 at byte 10."),
                ):
                    with self.subTest(options=options, before=before, after=after):
                        left.write_bytes(before)
                        right.write_bytes(after)
                        result = subprocess.run(cmd + options, cwd=ROOT, capture_output=True)
                        self.assertEqual(result.returncode, 2)
                        self.assertEqual(result.stdout, b"")
                        self.assertIn(f"{path}:{location}", result.stderr.decode())
                        self.assertNotIn(b"Traceback", result.stderr)
                        assert_inputs_unchanged(before, after)

                repaired = damaged.replace(b"\x96", "–".encode())
                left.write_bytes(repaired)
                right.write_bytes(revised)
                result = subprocess.run(cmd + options, cwd=ROOT, capture_output=True)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertEqual(result.stderr, b"")
                assert_inputs_unchanged(repaired, revised)
                rows = self.diff.compare(repaired.decode().splitlines(), revised.decode().splitlines())
                self.assertEqual([(r["kind"], (r["left"] or {}).get("line"), r["right"]["line"])
                                  for r in rows],
                                 [("typed", 3, 7), ("typed", 5, 3), ("typed", 7, 6), ("insertion", None, 5)])
                self.assertEqual([((r["left"] or {}).get("verdict"), r["right"]["verdict"],
                                   r["changes"]) for r in rows],
                                 [("OPPOSED", "OPPOSED", []), ("OPEN", "OPEN", []),
                                  ("SUPPORTED", "OPEN", ["verdict", "grounds"]), (None, "OPEN", [])])
                if options:
                    self.assertEqual(json.loads(result.stdout), rows)
                else:
                    self.assertEqual(result.stdout.decode(),
                                     f"left = {left}\nright = {right}\n{self.diff.render(rows)}\n")

    def test_decode_error_escapes_path(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad\u202e.txt"
            path.write_bytes(b"\x96")
            result = subprocess.run([sys.executable, "-B", "-m", "casaubon.dialogue_diff",
                                     str(path), str(path)], cwd=ROOT, capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, b"")
            self.assertIn(rb"bad\u202e.txt:1 Invalid UTF-8 at byte 1.", result.stderr)
            self.assertNotIn("\u202e".encode(), result.stderr)

    def test_rejections_and_cli(self):
        for bad in ("pop", "push", "B uses missing", "A&B ? concord"):
            with self.subTest(bad=bad), self.assertRaisesRegex(ValueError, "right:2"):
                self.diff.compare(["A ? concord"], ["# comment", bad])
        path = CASES["07"].path
        cmd = [sys.executable, "-B", "-m", "casaubon.dialogue_diff", str(path)]
        result = subprocess.run(cmd + [str(path), "--json"], cwd=ROOT, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(len(json.loads(result.stdout)), 12)
        bad = subprocess.run(cmd + [__file__], cwd=ROOT, capture_output=True)
        self.assertEqual(bad.returncode, 2)
        self.assertFalse(bad.stdout)
        self.assertIn(b"test_dialogue_diff.py:1", bad.stderr)
