"""Document selections are occurrences, independent of case definitions."""
from dataclasses import FrozenInstanceError
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from casaubon import registry


class DocumentReferenceTests(unittest.TestCase):
    def test_definition_reuse_and_unselected_documents(self):
        self.assertTrue(hasattr(registry, "document_references"))
        refs = registry.document_references()
        self.assertEqual(list(refs), list(registry.DOCS))
        self.assertEqual(registry.DOCS["681"].case, "07-wills")
        self.assertEqual([(r.case, r.line, r.speaker, r.selector) for r in refs["681"]],
                         [("07-wills", 2, None, "681"),
                          ("11-counterpositions", 9, "Third", "681")])
        self.assertEqual(refs["2014"][0].line, 13)
        self.assertEqual(refs["Cyril12"], ())
        self.assertFalse(any(r.case == "10-premises" for rows in refs.values() for r in rows))
        with self.assertRaises(TypeError):
            refs["681"] = ()
        with self.assertRaises(FrozenInstanceError):
            refs["681"][0].line = 1

    def trial(self, text):
        folder = TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        case = registry.Case(Path(folder.name) / "14-trial", "Trial?", ())
        case.folder.mkdir()
        case.path.write_text(text, encoding="utf-8")
        return registry.document_references([case])

    def test_alias_overlap_repetition_and_discharge(self):
        self.assertTrue(hasattr(registry, "document_references"))
        before = registry.document_references()
        refs = self.trial("# use 2014\n\n use 681 seven 681 # use 2014\n"
                          "push\nA2\tuses\tseven\nA2 uses 681\nA2 uses 681\n"
                          "A2 uses none\npop\nuse none\nA2 ~ fusion # A2 uses 2014\n")
        self.assertEqual({key for key, rows in refs.items() if rows},
                         {"325", "381", "431", "451", "553", "681", "787"})
        for key, rows in refs.items():
            if rows:
                self.assertEqual([(r.line, r.speaker) for r in rows if r.selector == "seven"],
                                 [(3, None), (5, "A2")], key)
        self.assertEqual([(r.line, r.selector) for r in refs["681"]],
                         [(3, "681"), (3, "seven"), (3, "681"), (5, "seven"),
                          (6, "681"), (7, "681")])
        self.assertEqual(registry.document_references(), before)

    def test_decode_failure_identifies_transcript_and_aborts_batch(self):
        self.assertTrue(hasattr(registry, "document_references"))
        with TemporaryDirectory() as directory:
            first = registry.Case(Path(directory) / "14-first", "First?", ())
            second = registry.Case(Path(directory) / "15-second", "Second?", ())
            cases = [first, second]
            for case in cases:
                case.folder.mkdir()
            first.path.write_bytes(b"use 681\n")
            for data, offset in ((b"use 681\n# caf\xe9\n", 13), (b"\xe9", 0)):
                with self.subTest(data=data):
                    second.path.write_bytes(data)
                    with self.assertRaises(ValueError) as caught:
                        registry.document_references(cases)
                    error = caught.exception
                    self.assertIn("15-second/dialogue.txt", str(error))
                    self.assertIsInstance(error.__cause__, UnicodeDecodeError)
                    self.assertEqual(error.__cause__.encoding, "utf-8")
                    self.assertEqual(error.__cause__.start, offset)
                    self.assertIn(str(error.__cause__), str(error))
                    self.assertEqual(second.path.read_bytes(), data)

            second.path.write_text("use 681\n# café\n", encoding="utf-8")
            refs = registry.document_references(cases)
            self.assertEqual([(r.case, r.line, r.speaker, r.selector) for r in refs["681"]],
                             [("14-first", 1, None, "681"), ("15-second", 1, None, "681")])

    def test_reject_invalid_selection_with_location(self):
        self.assertTrue(hasattr(registry, "document_references"))
        for command in ("use 681 missing", "A uses none 681", "A uses # 681",
                        "A&B uses 681", "A_1 uses 681", "use\t681", "use uses 681"):
            with self.subTest(command=command):
                with self.assertRaisesRegex(ValueError, r"14-trial/dialogue\.txt:2 "):
                    self.trial("use 681\n" + command)
