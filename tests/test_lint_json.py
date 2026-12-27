"""Check editor coordinates against the original UTF-16 slices."""
from contextlib import redirect_stdout
import inspect
from io import BytesIO, TextIOWrapper
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import lint
from casaubon.registry import ROOT


class EditorDiagnosticsTests(unittest.TestCase):
    def cli(self, *args, data=b"", status=0):
        result = subprocess.run(
            [sys.executable, "-B", "-m", "casaubon.lint", *args],
            cwd=ROOT, input=data, capture_output=True)
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertEqual(result.stderr, b"")
        return json.loads(result.stdout)

    def test_shipped_transcripts_and_binding_definitions(self):
        paths = ["sources/07-wills/dialogue.txt", "sources/08-images/dialogue.txt"]
        baseline = self.cli("--json", "--bindings", *paths)
        rows = self.cli("--ranges", "--bindings", *paths)
        self.assertEqual([r["reason"] for r in rows],
                         ["ambiguous", "binding", "binding", "wrong_sort", "wrong_sort"])
        for row in rows:
            turn = (ROOT / row["file"]).read_text(encoding="utf-8").splitlines()[row["line"] - 1]
            self.assertEqual(row.pop("range"), {
                "start": {"line": row["line"] - 1, "character": 0},
                "end": {"line": row["line"] - 1, "character": len(turn)}})
            row.pop("reason")
        self.assertEqual(rows, baseline)

    def test_original_spelling_recovery_and_opening_line(self):
        self.assertIn("ranges", inspect.signature(lint.lint).parameters)
        lines = ["# header", "", "\t push  # trial", "  use 681 ξ́𐅀  # note",
                 "  A ? ONE   WILL  ", "B ? god(icon)", "A&B ? god(icon)",
                 "A read will unknown", "A by missing", "  ??? "]
        rows = lint.lint(iter(lines), "trial", ranges=True)
        self.assertEqual([(r["line"], r["reason"]) for r in rows], [
            (3, "unclosed"), (4, "unknown_source"), (5, "ambiguous"),
            (6, "wrong_sort"), (7, "wrong_sort"), (8, "unknown_reading"),
            (9, "unknown_rule"), (10, "syntax")])
        self.assertEqual([r["code"] for r in rows[3:5]], ["ILL-TYPED", "REJECTED"])
        for row, expected in zip(rows, ["push", "use 681 ξ́𐅀", "A ? ONE   WILL",
                                        "B ? god(icon)", "A&B ? god(icon)",
                                        "A read will unknown", "A by missing", "???"], strict=True):
            start, end = row["range"]["start"], row["range"]["end"]
            self.assertEqual(start["line"], row["line"] - 1)
            self.assertEqual(end["line"], start["line"])
            raw = lines[start["line"]].encode("utf-16-le")
            selected = raw[2 * start["character"]:2 * end["character"]]
            self.assertEqual(selected.decode("utf-16-le"), expected)

    def test_bad_bytes_and_later_files(self):
        data = "pop\rα".encode() + b"\xe2\x82"
        with TemporaryDirectory() as folder:
            bad, missing = Path(folder) / "bad", Path(folder) / "absent"
            bad.write_bytes(data)
            rows = self.cli("--json", "--ranges", bad, missing,
                            "sources/07-wills/dialogue.txt", status=2)
            self.assertEqual(self.cli("--json", bad, status=2), [
                {k: rows[0][k] for k in ("file", "line", "severity", "code", "message")}])
        stdin = self.cli("--ranges", data=data, status=2)[0]
        self.assertEqual([(r["line"], r["reason"]) for r in rows],
                         [(2, "invalid_utf8"), (None, "unreadable"), (3, "ambiguous")])
        self.assertEqual(stdin["line"], 1)
        for row in (rows[0], stdin):
            self.assertEqual(row["byte_range"], {"start": 6, "end": 8})
        self.assertTrue(all(r["range"] is None for r in [*rows[:2], stdin]))

    def test_unreadable_python_filenames(self):
        for name in (chr(0), chr(0xd800)):
            for path in (name, Path(name)):
                with self.subTest(path=path):
                    rows = lint.check_input(path, ranges=True)
                    self.assertEqual(len(rows), 1)
                    row = rows[0]
                    self.assertTrue(row["message"])
                    self.assertEqual(row, dict(file=name, line=None, severity="error",
                                               code="INPUT", message=row["message"],
                                               reason="unreadable", range=None))
                    self.assertEqual(lint.check_input(path), [
                        {k: row[k] for k in ("file", "line", "severity", "code", "message")}])

    def test_python_filename_batch_preserves_complete_array(self):
        class ShortWriter(BytesIO):
            def write(self, data):
                return super().write(data[:17])

        case = str(ROOT / "sources/07-wills/dialogue.txt")
        with TemporaryDirectory() as folder:
            first = Path(folder) / "α"
            first.write_bytes(("# header\r\n\r\n  use 681 ξ́𐅀  # note\r\n\tpop\r\n"
                               "A read will natural\r\nA ? one will\r\n  B ? ONE   WILL  \r\n").encode())
            for name in (chr(0), chr(0xd800)):
                for writer in (BytesIO, ShortWriter):
                    with self.subTest(name=name, writer=writer):
                        with TextIOWrapper(writer()) as out, redirect_stdout(out):
                            status = lint.main(["--ranges", str(first), name, case])
                            data = out.buffer.getvalue()
                        self.assertEqual(status, 2)
                        self.assertTrue(data.endswith(b"]\n"), data)
                        rows = json.loads(data)
                        self.assertEqual([(r["file"], r["line"], r["code"], r["reason"])
                                          for r in rows], [
                            (str(first), 3, "REJECTED", "unknown_source"),
                            (str(first), 4, "REJECTED", "unmatched_pop"),
                            (str(first), 7, "AMBIGUOUS", "ambiguous"),
                            (name, None, "INPUT", "unreadable"),
                            (case, 3, "AMBIGUOUS", "ambiguous")])
                        self.assertEqual(rows, [row for path in (first, name, case)
                                                for row in lint.check_input(path, ranges=True)])
                        self.assertEqual([r["severity"] for r in rows],
                                         ["error", "error", "warning", "error", "warning"])
                        with TextIOWrapper(writer()) as out, redirect_stdout(out):
                            status = lint.main(["--json", str(first), name, case])
                            plain = out.buffer.getvalue()
                        self.assertEqual(status, 2)
                        self.assertTrue(plain.endswith(b"]\n"), plain)
                        fields = ("file", "line", "severity", "code", "message")
                        self.assertEqual(json.loads(plain), [{k: r[k] for k in fields} for r in rows])

    def test_empty_stdin_one_byte_writes(self):
        class OneByteWriter(BytesIO):
            def write(self, data):
                return super().write(data[:1])

        for mode in ("--json", "--ranges"):
            with (self.subTest(mode=mode),
                  TextIOWrapper(BytesIO()) as stdin, patch.object(sys, "stdin", stdin),
                  TextIOWrapper(OneByteWriter()) as out, redirect_stdout(out)):
                self.assertEqual(lint.main([mode]), 0)
                self.assertEqual(out.buffer.getvalue(), b"[]\n")

    def test_stalled_output_does_not_report_batch_status(self):
        class StalledWriter(BytesIO):
            stalled = False
            result = None

            def write(self, data):
                if self.stalled:
                    raise AssertionError("retried a stalled write")
                self.stalled = True
                return self.result

        with TextIOWrapper(StalledWriter()) as out, redirect_stdout(out):
            with self.assertRaises(OSError):
                lint.main(["--ranges", chr(0)])

        with (TextIOWrapper(BytesIO()) as stdin, patch.object(sys, "stdin", stdin),
              TextIOWrapper(StalledWriter()) as out, redirect_stdout(out)):
            out.buffer.result = 0
            with self.assertRaises(OSError):
                lint.main(["--ranges"])

    def test_pooled_phrase_reasons_preserve_rejections_and_ranges(self):
        data = (b"A ~ fusion\nB ~ fusion\n"
                b"A&B ? one will\nA&B ? one  will\nA&B ? one\twill\n"
                b"A&B ? ! one will\nA&B ? !!one will\n"
                b"A&B ? !OnE  WiLL\nA&B ? ! !one will\n"
                b"A&C ? one  will\nA&B ? god(icon)\n")
        baseline = self.cli("--json", data=data, status=1)
        rows = self.cli("--ranges", data=data, status=1)
        self.assertEqual([row["code"] for row in rows], ["REJECTED"] * 9)
        self.assertEqual([row["reason"] for row in rows], [
            "pooled_phrase", "pooled_phrase", "pooled_phrase", "pooled_phrase", "syntax",
            "pooled_phrase", "syntax", "invalid_pool", "wrong_sort"])
        for index, end in ((1, 15), (4, 16)):
            self.assertEqual(rows[index]["range"], {
                "start": {"line": index + 2, "character": 0},
                "end": {"line": index + 2, "character": end}})
        for row in rows:
            row.pop("range")
            row.pop("reason")
        self.assertEqual(rows, baseline)

    def test_rejected_moves_and_strict_warnings(self):
        self.assertIn("ranges", inspect.signature(lint.check_input).parameters)
        data = b"pop\nA&B ? fusion\nA ? fusion\nB ? fusion\nA&B ? one will\n"
        rows = self.cli("--ranges", data=data, status=1)
        self.assertEqual([r["reason"] for r in rows],
                         ["unmatched_pop", "invalid_pool", "pooled_phrase"])
        warnings = b"A ? suffered(word)\nA ? god(missing)\nA ? missing\nA ? !?\n"
        rows = self.cli("--ranges", data=warnings)
        self.assertEqual(rows, self.cli("--ranges", "--strict", data=warnings, status=1))
        self.assertEqual([r["reason"] for r in rows],
                         ["arity", "unknown_term", "unknown_predicate", "syntax"])
