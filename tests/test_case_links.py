"""Check question links against the physical transcript lines."""
from contextlib import redirect_stderr, redirect_stdout
from dataclasses import replace
from io import BytesIO, StringIO, TextIOWrapper
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from casaubon import index
from casaubon.registry import CASES
from tests.test_source_index import sections


class CaseLinksTests(unittest.TestCase):
    def test_first_undecodable_transcript_and_recovery(self):
        def export():
            with TextIOWrapper(BytesIO(), write_through=True) as out, StringIO() as err:
                with redirect_stdout(out), redirect_stderr(err):
                    try:
                        index.main([])
                    except SystemExit as error:
                        status = error.code
                    else:
                        status = 0
                return status, out.buffer.getvalue(), err.getvalue()

        baseline = index.render().encode("utf-8")
        with TemporaryDirectory() as folder:
            # Put 10 before 07 so insertion order cannot stand in for case order.
            cases = dict(reversed(CASES.items()))
            originals = {}
            for number in ("10", "07"):
                case = cases[number]
                originals[number] = case.path.read_bytes()
                cases[number] = replace(case, folder=Path(folder) / case.name)
                cases[number].folder.mkdir()

            with patch.dict(CASES, cases, clear=True):
                for damaged, first in [(("07",), "07"), (("10",), "10"), (("10", "07"), "07")]:
                    with self.subTest(damaged=damaged):
                        for number, data in originals.items():
                            cases[number].path.write_bytes(b"\x96" if number in damaged else data)
                        with self.assertRaises(ValueError) as caught:
                            index.render()
                        message = str(caught.exception)
                        self.assertIn(f"sources/{cases[first].name}/dialogue.txt", message)
                        self.assertIn("byte 0x96 in position 0: invalid start byte", message)
                        status, stdout, stderr = export()
                        self.assertEqual(status, 2)
                        self.assertEqual(stdout, b"")
                        self.assertIn(message, stderr)
                        self.assertEqual(stderr.count("dialogue.txt"), 1)
                        self.assertNotIn("Traceback", stderr)

                for number, data in originals.items():
                    cases[number].path.write_bytes(data)
                self.assertEqual(export(), (0, baseline, ""))

    def questions(self):
        blocks = sections(index.render())
        self.assertIn("ref-questions", blocks.keys())
        return blocks, {body.splitlines()[0].removeprefix("### "): body
                        for key, body in blocks.items() if key.startswith("ref-question-")}

    def test_all_question_occurrences(self):
        blocks, questions = self.questions()
        expected = []
        for number, case in CASES.items():
            for i, raw in enumerate(case.path.read_text(encoding="utf-8").splitlines(), 1):
                parts = raw.partition("#")[0].split()
                if parts[1:2] == ["?"]:
                    expected.append((" ".join(parts[2:]).lower(), number, i, parts[0]))
        actual = []
        for question, body in questions.items():
            for row in body.splitlines():
                if not row.startswith("- "):
                    continue
                match = re.match(r"- \[(\d+)\]\(#ref-case-\1\) · \[line (\d+)\]"
                                 r"\(#(ref-line-\1-\2)\) · `([^`]+)`", row)
                self.assertIsNotNone(match, row)
                number, line, anchor, names = match.groups()
                actual.append((question, number, int(line), names))
                self.assertEqual("pooled" in row, "&" in names)
                back = re.search(rf"\[Line {line}\]\(#(ref-question-[^)]+)\)", blocks[anchor])
                self.assertIsNotNone(back, anchor)
                self.assertEqual(blocks[back.group(1)], body)
        self.assertCountEqual(actual, expected)

    def test_minimal_read_declaration(self):
        trial = "use 362\nLucian read hypostasis essence\nLucian ? one hypostasis"
        path = CASES["02"].path
        read = type(path).read_text
        with patch.object(type(path), "read_text",
                          lambda p, **kw: trial if p == path else read(p, **kw)):
            page = index.render()
        row = next(r for r in page.splitlines() if "#ref-line-02-3)" in r)
        self.assertIn("[`hypostasis=essence`](#ref-read-02-2)", row)
        self.assertTrue(row.endswith(" · SUPPORTED"))
        self.assertEqual(page.count('<a id="ref-read-02-2">'), 1)
        self.assertIn("Lucian read hypostasis essence", sections(page)["ref-read-02-2"])

    def test_effective_declarations_in_cases(self):
        page = index.render()
        blocks = sections(page)
        for number, expected in [
            ("02", {3: None, 13: 12, 15: 4}),
            ("07", {3: None, 5: 4, 11: 10, 14: 10, 15: None, 16: None}),
        ]:
            transcript = CASES[number].path.read_text(encoding="utf-8").splitlines()
            for line, declaration in expected.items():
                with self.subTest(case=number, line=line):
                    row = next(r for r in page.splitlines() if f"#ref-line-{number}-{line})" in r)
                    links = re.findall(r"\]\(#(ref-read-[^)]+)\)", row)
                    if declaration is None:
                        self.assertEqual(links, [])
                        continue
                    target = f"ref-read-{number}-{declaration}"
                    self.assertEqual(links, [target])
                    self.assertEqual(page.count(f'<a id="{target}">'), 1)
                    self.assertIn(transcript[declaration - 1], blocks[target])

    def test_readings_and_repeated_trials(self):
        blocks, questions = self.questions()
        self.assertIn("A ? one will", blocks["ref-line-07-3"])
        will = questions["one will"]
        self.assertIn("Multiple speakers in [07](#ref-case-07)", will)
        self.assertNotIn("pooled", will)
        self.assertEqual(re.findall(r"^-.+ · ([A-Z-]+)$", will, re.M),
                         ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
        self.assertIn("will=natural", will)
        self.assertIn("#ref-claim-deny-count-naturalwills-one", will)
        self.assertIn("#ref-claim-affirm-count-personalwills-one", will)
        self.assertIn("[one will](#ref-question-", blocks["ref-claim-affirm-count-personalwills-one"])
        pooled = [row for row in questions["theotokos(mary)"].splitlines()
                  if "#ref-case-10)" in row and "pooled" in row]
        self.assertEqual([row.split()[-1] for row in pooled], ["OPEN", "SUPPORTED", "BOTH", "OPEN"])
        self.assertIn("ILL-TYPED", questions["born(divine,mary,human)"])
        opposite = blocks["ref-claim-deny-count-naturalwills-one"].split("Opposite asked as")[-1]
        self.assertIn("[count(naturalwills,one)]", opposite)
        self.assertIn("[one will]", opposite)
        self.assertIn("Asked as · [proceeds(spirit,father)]",
                      blocks["ref-claim-affirm-proceeds-spirit-father"])

    def test_active_documents_for_personal_reading(self):
        blocks, questions = self.questions()
        rows = questions["one will"].splitlines()
        for line, keys, answer in [(11, ["681"], "OPEN"), (14, ["681", "2014"], "SUPPORTED")]:
            with self.subTest(line=line):
                row = next(r for r in rows if f"#ref-line-07-{line})" in r)
                self.assertIn("`will=personal`", row)
                self.assertIn("#ref-claim-affirm-count-personalwills-one)", row)
                self.assertTrue(row.endswith(" · " + answer))
                self.assertCountEqual(re.findall(r"#ref-doc-(\w+)", row), keys)
                for key in keys:
                    self.assertIn(f"[`{key}`](#ref-doc-{key})", row)
                    self.assertIn("ref-doc-" + key, blocks)
        self.assertNotIn("Active documents", next(r for r in rows if "#ref-line-07-3)" in r))

    def test_active_documents_in_scopes_and_pools(self):
        trial = ("use 681\nA uses 381\nB read will personal\npush\nB uses 2014\n"
                 "B ? one will\nA&B ? count(personalwills,one)\npop\nB ? one will\n")
        path = CASES["07"].path
        read = type(path).read_text
        with patch.object(type(path), "read_text",
                          lambda p, **kw: trial if p == path else read(p, **kw)):
            blocks, questions = self.questions()
        for line, keys, answer in [(6, ["681", "2014"], "SUPPORTED"),
                                   (7, ["681", "381", "2014"], "SUPPORTED"),
                                   (9, ["681"], "OPEN")]:
            body = questions["count(personalwills,one)" if line == 7 else "one will"]
            row = next(r for r in body.splitlines() if f"#ref-line-07-{line})" in r)
            self.assertIn("Active documents", row)
            self.assertCountEqual(re.findall(r"#ref-doc-(\w+)", row), keys)
            self.assertTrue(row.endswith(" · " + answer))
        pooled = [r for r in questions["theotokos(mary)"].splitlines()
                  if "#ref-case-10)" in r and "pooled" in r]
        self.assertEqual(len(pooled), 4)
        for row in pooled:
            self.assertIn("Active documents · none", row)
            self.assertNotIn("#ref-doc-", row)
        self.assertIn("proof dependencies", blocks["ref-questions"])
        self.assertIn("hypothetical", blocks["ref-questions"])

    def test_signed_reading_restored_and_comment_escaped(self):
        trial = ("# A ? fusion\nA read will natural\npush\nA read will personal\n"
                 "A ? !ONE   WILL # <img> [bad](#fake)\npop\nA ? !one will\n")
        path = CASES["07"].path
        read = type(path).read_text
        with patch.object(type(path), "read_text",
                          lambda p, **kw: trial if p == path else read(p, **kw)):
            blocks, questions = self.questions()
        self.assertNotIn("ref-line-07-1", blocks)
        rows = [row for row in questions["!one will"].splitlines() if row.startswith("- ")]
        self.assertEqual(len(rows), 2)
        self.assertIn("will=personal", rows[0])
        self.assertIn("inside supposition", rows[0])
        self.assertIn("!count(personalwills,one)", rows[0])
        self.assertIn("will=natural", rows[1])
        self.assertNotIn("inside supposition", rows[1])
        self.assertIn("!count(naturalwills,one)", rows[1])
        self.assertNotIn("<img>", blocks["ref-line-07-5"])
        self.assertIn("#ref-read-07-4)", rows[0])
        self.assertIn("#ref-read-07-2)", rows[1])
