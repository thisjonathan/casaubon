"""Compare static excerpts with ordinary dialogue replay."""
from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch
from xml.etree import ElementTree

from casaubon import dialogue, replay_html
from casaubon.registry import CASES


def text(element):
    return "".join(element.itertext())


class PrintRangeTests(unittest.TestCase):
    def setUp(self):
        help_text = StringIO()
        with redirect_stdout(help_text), self.assertRaises(SystemExit):
            replay_html.main(["--help"])
        self.assertIn("--print-range", help_text.getvalue())
        self.help_text = help_text.getvalue()
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / "excerpt.html"

    def export(self, case, first, last, *options):
        replay_html.main([case, "--output", str(self.path), "--print-range",
                          str(first), str(last), *options])
        html = self.path.read_text(encoding="utf-8")
        self.assertIn("@media print", html)
        for tag in ("<script", "<details", "<select"):
            self.assertNotIn(tag, html)
        body = ElementTree.fromstring(html[html.index("<body>"):html.index("</html>")])
        self.initial = text(body.find(".//*[@id='initial']"))
        self.key = text(body.find(".//*[@id='evidence']"))
        self.evidence = body.find(".//*[@id='evidence']")
        return list(body.iter("article"))

    def test_catalog_references_by_document_and_signed_grant(self):
        self.assertIn("--excerpts", self.help_text)
        original, = self.export("01", 11, 11)
        self.assertNotIn("arius-before", self.key)
        self.assertNotIn("nicaea-before", self.key)
        self.path.unlink()
        move, = self.export("01", 11, 11, "--excerpts")
        self.assertEqual(ElementTree.tostring(move), ElementTree.tostring(original))
        self.assertEqual(move.findtext("p/strong"), "BOTH")
        self.assertEqual([p.text.strip() for p in move.findall("pre")], [
            "priorabsence(word)  ←  Arius · Church History I.4, close of letter",
            "!priorabsence(word)  ←  325 · Closing anathemas §2",
        ])
        rows = []
        for element in self.evidence:
            if element.tag == "h3":
                document = element.text.split(" · ")[0]
            elif element.tag == "ul":
                for item in element.findall("li"):
                    rows.append((document, item.findtext("code"),
                                 [text(ref) for ref in item.findall("small")]))
        bilingual = ["Catalog · nicaea-son (grc) · Profession, clause on the Son",
                     "Catalog · nicaea-latin (la) · Latin profession, clause on the Son"]
        self.assertEqual(rows, [
            ("Arius", "beforeages(word)", ["Catalog · arius-ages (grc) · §3, Arius states his own position"]),
            ("Arius", "priorabsence(word)", ["Catalog · arius-before (grc) · §4, opening clause"]),
            ("Arius", "begotten(word,father)", []),
            ("325", "begotten(word,father)", []),
            ("325", "!created(word)", bilingual),
            ("325", "sameessence(word,father)", bilingual),
            ("325", "god(word)", []),
            ("325", "!priorabsence(word)", [
                "Catalog · nicaea-before (grc) · Closing anathemas, second reported proposition"]),
        ])

    def test_catalog_gaps_preserve_wills_sheet(self):
        self.assertIn("--excerpts", self.help_text)
        self.export("07", 10, 14)
        original = self.path.read_bytes()
        self.path.unlink()
        moves = self.export("07", 10, 14, "--excerpts")
        self.assertEqual([v.text for m in moves for v in m.iter("strong")],
                         ["OPEN", "SUPPORTED"])
        self.assertNotIn("Catalog ·", self.key)
        self.assertEqual(self.path.read_bytes(), original)

    def test_excerpts_require_print_range(self):
        self.assertIn("--excerpts", self.help_text)
        err = StringIO()
        with redirect_stderr(err), self.assertRaises(SystemExit) as error:
            replay_html.main(["01", "--excerpts", "--output", str(self.path)])
        self.assertEqual(error.exception.code, 2)
        self.assertIn("--excerpts requires --print-range", err.getvalue())
        self.assertFalse(self.path.exists())

    def test_wills_matches_full_replay(self):
        moves = self.export("07", 10, 14)
        lines = CASES["07"].path.read_text(encoding="utf-8").splitlines()
        session = dialogue.Session()
        replies = [session.turn(line) for line in lines]
        self.assertIn("681", self.initial)
        self.assertIn("will = natural", self.initial)
        self.assertNotIn("Speaker B", self.initial)
        self.assertEqual([m.get("id") for m in moves], [f"line-{i}" for i in range(10, 15)])
        self.assertEqual([m.findtext("h2/code") for m in moves], lines[9:14])
        self.assertEqual([v.text for m in moves for v in m.iter("strong")],
                         [replies[i][0].split()[0] for i in (10, 13)])
        self.assertIn("Reading will · none → personal", text(moves[0]))
        self.assertIn("Supplementary documents · none → 2014", text(moves[3]))
        self.assertIn(replies[13][1].strip(), text(moves[-1]))
        self.assertIn("will = personal", self.key)
        self.assertIn("§8, natural faculties and personal will", self.key)
        self.assertIn("Exposition, natural volitions and action", self.key)

    def test_trial_claim_inherited_outside_supposition(self):
        move, = self.export("11", 40, 40)
        for context in (self.initial, self.key):
            self.assertIn("Scope depth 0", context)
            self.assertIn("count(naturalwills,one) (Monothelite, turn 38)", context)
            self.assertIn("Trial claims are hypothetical", context)
            self.assertIn("Speaker names do not establish historical attribution", context)
        self.assertEqual(move.findtext("p/strong"), "BOTH")
        self.assertIn("count(naturalwills,two)  ←  681 · Exposition", text(move))
        self.assertIn("count(naturalwills,one)  ←  Monothelite, turn 38", text(move))
        grants = self.key.split("Document mappings across the range")[1]
        self.assertIn("count(naturalwills,two) · Exposition, natural volitions and action", grants)
        self.assertNotIn("count(naturalwills,one)", grants)

    def test_single_pop_inherits_then_discharges_hypothetical_claim(self):
        move, = self.export("05", 20, 20)
        self.assertIn("Scope depth 1", self.initial)
        self.assertIn("Hypothetical", self.initial)
        self.assertIn("B, turn 16", self.initial)
        self.assertEqual(move.findtext("h2/code"), "pop")
        self.assertIn("Commitment fusion · B, turn 16 → none", text(move))
        self.assertIn("Scope depth 0", self.key)
        self.assertNotIn("B, turn 16", self.key)
        self.assertIn("!fusion", self.key)

    def test_from_empty_through_requested_rules_without_future_documents(self):
        moves = self.export("04", 1, 10)
        self.assertIn("No speakers in scope", self.initial)
        self.assertIn("BLOCKED", text(moves[7]))
        self.assertIn("APPLIES  title · requested rule", text(moves[9]))
        self.assertEqual(len(moves[9].findall("pre")), 2)
        self.assertNotIn("1994", self.initial + "".join(map(text, moves)) + self.key)

    def test_retry_after_partial_buffer_flush(self):
        args = ["07", "--print-range", "1", "1", "--output"]
        control = self.path.with_name("control.html")
        replay_html.main([*args, str(control)])
        expected = control.read_bytes()
        self.assertGreater(len(expected), 1024)
        original_open = Path.open
        prefixes = []

        def limited_open(path, mode="r", *args, **kwargs):
            stream = original_open(path, mode, *args, **kwargs)
            if mode == "x":
                # Let the buffer retry a real short byte write, then fail
                # every remaining flush, including any retry during close.
                raw = stream.buffer.raw
                write = raw.write

                def limited_write(data):
                    remaining = 1024 - raw.tell()
                    if remaining > 0:
                        return write(data[:remaining])
                    self.assertFalse(self.path.exists())
                    prefixes.append(path.read_bytes())
                    raise OSError("injected file size limit")

                raw.write = limited_write
            return stream

        def failed_export():
            err = StringIO()
            with redirect_stderr(err), self.assertRaises(SystemExit) as error:
                replay_html.main([*args, str(self.path)])
            self.assertEqual(error.exception.code, 2)
            self.assertIn(str(self.path), err.getvalue())
            return err.getvalue()

        with patch.object(Path, "open", limited_open):
            self.assertIn("injected file size limit", failed_export())
        self.assertTrue(prefixes)
        self.assertEqual(set(prefixes), {expected[:1024]})
        self.assertFalse(self.path.exists())
        self.assertEqual(list(self.path.parent.iterdir()), [control])

        replay_html.main([*args, str(self.path)])
        self.assertEqual(self.path.read_bytes(), expected)
        self.path.write_bytes(b"keep\x00original")
        failed_export()
        self.assertEqual(self.path.read_bytes(), b"keep\x00original")
        self.assertCountEqual(self.path.parent.iterdir(), [control, self.path])

    def test_interactive_export_never_removes_a_competing_file(self):
        original_open = Path.open
        args = ["07", "--output", str(self.path)]
        for replace_stage in (False, True):
            with self.subTest(replace_stage=replace_stage):
                def competing_open(path, mode="r", *args, **kwargs):
                    stream = original_open(path, mode, *args, **kwargs)
                    if mode == "x":
                        write = stream.write

                        def inject(page):
                            write(page)
                            stream.flush()
                            self.assertFalse(self.path.exists())
                            other = path if replace_stage else self.path
                            rival = self.path.with_name("rival")
                            rival.write_bytes(b"other writer")
                            rival.replace(other)
                            if replace_stage:
                                raise OSError("write failed")
                            return len(page)

                        stream.write = inject
                    return stream

                errors = StringIO()
                with patch.object(Path, "open", competing_open), redirect_stderr(errors), \
                        self.assertRaises(SystemExit) as error:
                    replay_html.main(args)
                self.assertEqual(error.exception.code, 2)
                self.assertIn(str(self.path), errors.getvalue())
                existing, = self.path.parent.iterdir()
                self.assertEqual(existing.read_bytes(), b"other writer")
                self.assertEqual(existing == self.path, not replace_stage)
                existing.unlink()

        replay_html.main(args)
        self.assertTrue(self.path.read_text(encoding="utf-8").startswith("<!doctype html>"))

    def test_invalid_bounds_leave_no_file(self):
        for first, last in [(0, 1), (3, 2), (1, 18)]:
            with self.subTest(first=first, last=last):
                err = StringIO()
                with redirect_stderr(err), self.assertRaises(SystemExit) as error:
                    replay_html.main(["07", "--print-range", str(first), str(last),
                                      "--output", str(self.path)])
                self.assertEqual(error.exception.code, 2)
                self.assertIn("1 <= FIRST <= LAST <= 17", err.getvalue())
                self.assertFalse(self.path.exists())
