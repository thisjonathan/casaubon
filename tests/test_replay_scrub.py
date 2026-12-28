"""Inspect consecutive snapshots, including the transition out of a scope."""
from contextlib import redirect_stderr
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import replay_html
from casaubon.registry import CASES


class ReplayExportTests(unittest.TestCase):
    def assert_export_error(self, args, message):
        errors = StringIO()
        with redirect_stderr(errors), self.assertRaises(SystemExit) as stopped:
            replay_html.main(args)
        self.assertEqual(stopped.exception.code, 2)
        self.assertIn(message, errors.getvalue())
        return errors.getvalue()

    def test_partial_write_and_close_errors(self):
        for options in ([], ["--print-range", "1", "1"]):
            with self.subTest(options=options), TemporaryDirectory() as folder:
                self.check_retry(Path(folder), options, "write and close")

    def test_retry_after_output_error(self):
        for options in ([], ["--print-range", "1", "1"]):
            for failure in ("write", "short", "close", "replaced"):
                with self.subTest(options=options, failure=failure), TemporaryDirectory() as folder:
                    self.check_retry(Path(folder), options, failure)

    def check_retry(self, folder, options, failure):
        control = folder / "control.html"
        target = folder / "export.html"
        args = ["07", *options, "--output"]
        replay_html.main([*args, str(control)])
        expected = control.read_bytes()
        self.assertTrue(expected.endswith(b"</html>\n"))
        original_open = Path.open

        def faulty_open(path, mode="r", *args, **kwargs):
            stream = original_open(path, mode, *args, **kwargs)
            if mode != "x":
                return stream
            self.assertNotEqual(path, target)
            self.assertFalse(target.exists())
            write, close = stream.write, stream.close

            def partial_write(page):
                stream.buffer.write(page.encode("utf-8")[:128])
                stream.flush()
                self.assertEqual(path.read_bytes(), expected[:128])
                self.assertFalse(target.exists())
                raise OSError("injected write error")

            def failed_close():
                close()
                self.assertFalse(target.exists())
                if failure == "replaced":
                    control.replace(target)
                raise OSError("injected close error")

            if failure in ("write", "write and close"):
                stream.write = partial_write
            elif failure == "short":
                stream.write = lambda page: write(page[:128])
            if failure in ("close", "replaced", "write and close"):
                stream.close = failed_close
            return stream

        messages = {"write": "injected write error", "short": "short write"}
        with patch.object(Path, "open", faulty_open):
            message = messages.get(failure, "injected close error")
            diagnostic = self.assert_export_error([*args, str(target)], message)
        if failure == "replaced":
            self.assertEqual(target.read_bytes(), expected)
            self.assertEqual(list(folder.iterdir()), [target])
            return
        self.assertFalse(target.exists())
        self.assertEqual(list(folder.iterdir()), [control])
        self.assertEqual(control.read_bytes(), expected)
        replay_html.main([*args, str(target)])
        self.assertEqual(target.read_bytes(), expected)
        if failure == "write and close":
            self.assertIn("injected write error", diagnostic)
            self.assertLess(diagnostic.index("injected write error"),
                            diagnostic.index("injected close error"))

    def test_validation_and_exclusive_creation(self):
        with TemporaryDirectory() as folder:
            target = Path(folder) / "export.html"
            output = ["--output", str(target)]
            reversed_range = ["--print-range", "2", "1"]
            self.assert_export_error(["missing", *reversed_range, *output], "No such case")
            self.assertFalse(target.exists())
            self.assert_export_error(["07", *reversed_range, *output], "FIRST <= LAST")
            self.assertFalse(target.exists())
            with patch.object(Path, "read_text", return_value="pop\n"):
                self.assert_export_error(["07", *output], "dialogue.txt:1")
            self.assertFalse(target.exists())
            target.write_bytes(b"keep\x00")
            for options in ([], ["--print-range", "1", "1"]):
                self.assert_export_error(["07", *options, *output], str(target))
                self.assertEqual(target.read_bytes(), b"keep\x00")


class ReplayScrubTests(unittest.TestCase):
    def pages(self, lines):
        steps = replay_html.trace(lines)
        html = replay_html.render("trial", "What changed?", steps)
        nav = html.split("<nav")[-1].split("</nav>")[0]
        self.assertIn('id="speaker"', nav)
        self.assertIn('href="#line-1"', nav)
        return [part.split("</article>")[0] for part in html.split("<article ")[1:]]

    def test_wills(self):
        pages = self.pages(CASES["07"].path.read_text(encoding="utf-8").splitlines())
        self.assertIn("AMBIGUOUS", pages[2])
        self.assertNotIn("Evidence changed", pages[2])
        self.assertNotIn("will = natural", pages[2])
        self.assertIn("Reading will · none → natural", pages[3])
        self.assertNotIn("2014", pages[10])
        self.assertIn("OPEN", pages[10])
        a, b = pages[12].split("<section>")[1:]
        self.assertNotIn("2014", a)
        self.assertIn("Supplementary documents · none → 2014", b)
        self.assertIn("count(personalwills,one)  ←  2014 · §8", b)
        self.assertIn("SUPPORTED", pages[13])
        self.assertNotIn("Evidence changed", pages[13])

    def test_filtered_pooled_proof_keeps_hypothetical_origin(self):
        page = self.pages(["Third uses 681", "Monothelite + count(naturalwills,one)",
                           "Third&Monothelite ? count(naturalwills,two)"])[-1]
        # Selecting Third hides Monothelite's section but leaves the move visible.
        move, state = page.split("<aside>")
        self.assertIn("<strong>BOTH</strong>", move)
        self.assertIn("count(naturalwills,two)  ←  681 · Exposition, natural volitions and action", move)
        self.assertIn("!count(naturalwills,two)  ←  naturalwillsOneExcludesTwo", move)
        self.assertIn("count(naturalwills,one)  ←  Monothelite, turn 2", move)
        self.assertIn("Direct signed grants", state)
        self.assertIn("Premises marked with a turn number are hypothetical.", move)

    def test_counterpositions_qualify_only_the_count_in_dispute(self):
        pages = self.pages(CASES["11"].path.read_text(encoding="utf-8").splitlines())
        for line, faculty, origin in (
            (40, "naturalwills", "Monothelite, turn 38"),
            (41, "operations", None),
            (42, "naturalwills", None),
            (43, "operations", "Monoenergist, turn 39"),
        ):
            with self.subTest(line=line):
                move = pages[line - 1].split("<aside>")[0]
                self.assertIn(f"count({faculty},two)  ←  681 · Exposition, natural volitions and action", move)
                if origin:
                    self.assertIn("<strong>BOTH</strong>", move)
                    self.assertIn(f"count({faculty},one)  ←  {origin}", move)
                    self.assertIn("Premises marked with a turn number are hypothetical.", move)
                else:
                    self.assertIn("<strong>SUPPORTED</strong>", move)
                    self.assertEqual(move.count("<pre>"), 1)
                    self.assertNotIn("hypothetical", move.lower())

    def test_requested_rule_alone_uses_turn_premises(self):
        page = self.pages(["use 681", "A + born(child,mary,human)",
                           "A + sameperson(child,word)", "A by title"])[-1]
        move = page.split("<aside>")[0]
        disclosure, judgment = move.split("</details>")
        self.assertIn("requested rule", disclosure)
        self.assertIn("born(child,mary,human)  ←  A, turn 2", disclosure)
        self.assertIn("theotokos(mary)  ←  681 · Exposition", judgment)
        self.assertNotIn(", turn ", judgment)
        self.assertIn("Premises marked with a turn number are hypothetical.", move)

    def test_withdrawn_proof_keeps_hypothetical_origin(self):
        page = self.pages(["push", "B + fusion", "pop"])[-1]
        self.assertIn("No speakers in scope.", page)
        departed = page.split('<div class="departed">')[1]
        self.assertIn("Commitment fusion · B, turn 2 → none", departed)
        self.assertIn("<b>Before only</b><pre>fusion  ←  B, turn 2</pre>", departed)
        self.assertIn("Premises marked with a turn number are hypothetical.", departed)

    def test_nested_restoration(self):
        pages = self.pages(["A read will natural", "A - fusion", "push",
                            "A read will personal", "A - fusion", "push",
                            "a + fusion", "pop", "pop", "A ~ fusion"])
        self.assertNotIn("turn 5", "".join(pages[:4]))
        self.assertIn("Commitment !fusion · A, turn 2 → A, turn 5", pages[4])
        self.assertIn("Speaker a left scope", pages[7])
        self.assertIn("Commitment fusion · a, turn 7 → none", pages[7])
        self.assertIn("Reading will · personal → natural", pages[8])
        self.assertIn("Commitment !fusion · A, turn 5 → A, turn 2", pages[8])
        self.assertIn("!fusion  ←  A, turn 2", pages[8])
        self.assertNotIn("turn 5", pages[9])
        self.assertNotIn("Evidence changed", pages[9])

    def test_shared_order_changes_premise_without_changing_rule(self):
        pages = self.pages(["A ~ union", "use 681 2014", "use 2014 681", "use none"])
        self.assertIn("Shared · 681, 2014 → 2014, 681", pages[2])
        proofs = pages[2].split("<section>")[1]
        self.assertEqual(proofs.count("united  ←  united ·"), 2)
        self.assertLess(proofs.index("\n  union  ←  681"), proofs.index("\n  union  ←  2014"))
        self.assertIn("Before only", pages[3])
        self.assertNotIn("After only", pages[3])

    def test_no_judgments_and_no_future_speaker(self):
        pages = self.pages(["", "A by title", "A ~ fusion", "A ? one will", "B + fusion"])
        for page in pages[:4]:
            self.assertNotIn("<strong>", page)
            self.assertNotIn("B, turn", page)
            self.assertNotIn('class="speaker-id">B', page)
            self.assertNotIn("Evidence changed", page)
        self.assertIn("After only", pages[4])
