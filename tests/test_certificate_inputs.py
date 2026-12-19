"""Public inputs to the independent Agda certificate generator."""
from enum import Enum
import unittest
from weakref import proxy

from casaubon.certify import kernel, sessions
from casaubon.dialogue import examples
from casaubon.registry import AGDA


ROW = (("681",), (), "concord", "supported", "trial")


class Book(str, Enum):
    COUNCIL = "681"


class CertificateInputs(unittest.TestCase):
    def rejected(self, samples, pattern, module="Sessions"):
        try:
            sessions(samples, module)
        except ValueError as error:
            self.assertRegex(str(error), pattern)
        except Exception as error:
            self.fail(f"expected ValueError, got {error!r}")
        else:
            self.fail("invalid input accepted")

    def test_sample_shape(self):
        for samples in (None, "", b"", 42):
            with self.subTest(samples=samples):
                self.rejected(samples, "samples")
        for row in (None, 42, "abcde", b"abcde", (), ROW[:-1], ROW + ("extra",),
                    dict.fromkeys(ROW), set(ROW)):
            with self.subTest(row=row):
                self.rejected(iter([ROW, row]), "sample 2.*five")

    def test_grant_collections(self):
        for i, field in enumerate(("document", "assumption")):
            for value in (None, 681, "", "681", b"", bytearray(), memoryview(b""),
                          [[], "681"], ["681", 681], [681], [None]):
                with self.subTest(field=field, value=value):
                    row = list(ROW)
                    row[i] = value
                    self.rejected([ROW, row], f"sample 2.*{field}")
        self.rejected([ROW, (["missing"], *ROW[1:])], "sample 2.*unknown document.*missing")

    def test_proxy_is_not_a_string(self):
        document = proxy(Book.COUNCIL)
        self.assertIsInstance(document, str)
        self.rejected([ROW, ([document], *ROW[1:])], "sample 2.*documents item 1.*string")

    def test_literals_and_fields(self):
        for literal in (None, 3, [], b"fusion", "fusion()", "!!fusion", "Fusion",
                        "concord ", "one will", "missing", "god(icon)", "god",
                        "count(natures, two)", "count(natures,two)\n"):
            with self.subTest(literal=literal):
                self.rejected([ROW, ((), (), literal, "open", "")], "sample 2.*query")
                self.rejected([ROW, ((), [literal], "union", "open", "")],
                              "sample 2.*assumption")
        for verdict in (None, [], 1, "OPEN", "unsettled", "supported "):
            with self.subTest(verdict=verdict):
                self.rejected([ROW, (*ROW[:3], verdict, "")], "sample 2.*verdict")
        for note in (None, 5, b"text", "\ud800"):
            with self.subTest(note=repr(note)):
                self.rejected([ROW, (*ROW[:4], note)], "sample 2.*note")

    def test_mismatched_verdicts(self):
        for query, wrong, actual in (("concord", "open", "supported"),
                                     ("!concord", "both", "opposed")):
            self.rejected([ROW, (ROW[0], (), query, wrong, "")],
                          f"sample 2.*{query}.*expected '{wrong}'.*derived '{actual}'")

    def test_module_validation_precedes_iteration(self):
        for name in (None, 4, [], "", "open", "1Trial", "A.B", "A\nB", "A_", "Δ",
                     "Base", "BASE", "BaSe", "Councils", "COUNCILS", "CoUnCiLs"):
            labels = [name]
            if isinstance(name, str):
                labels.append(Enum("Label", {"Trial": name}, type=str).Trial)
            for label in labels:
                with self.subTest(label=label):
                    rows = iter([ROW])
                    self.rejected(rows, "module", label)
                    self.assertIs(next(rows, None), ROW)
        for name in ("Base2", "CouncilsTrial", "Sessions"):
            self.assertIn(f"module {name} where", sessions([], name))

    def test_enum_text_and_duplicate_order(self):
        values = Enum("Text", {"bad\nname": "Sessions", "q": "concord",
                               "v": "supported", "n": "trial"}, type=str)
        expected = sessions([ROW]).encode()
        for docs in (["681", "681"], ["681", Book.COUNCIL], [Book.COUNCIL, "681"]):
            with self.subTest(docs=docs):
                self.assertEqual(sessions([(docs, *ROW[1:])]).encode(), expected)
        row = (ROW[0], (), values.q, values.v, values.n)
        self.assertEqual(sessions([row], values["bad\nname"]).encode(), expected)
        self.assertEqual(sessions([((), [values.q, "concord"], *ROW[2:])]),
                         sessions([((), ["concord"], *ROW[2:])]))

    def test_subclass_formatting_never_reaches_source(self):
        class Label(str):
            def __str__(self):
                return "spoofed"

            def __format__(self, spec):
                return "spoofed\nmodule Extra where"

        row = ([Label("681")], [Label("!fusion")], Label("concord"),
               Label("supported"), Label("trial"))
        plain = (["681"], ["!fusion"], *ROW[2:])
        self.assertEqual(sessions([row], Label("Sessions")), sessions([plain]))

    def test_iterators_sharing_and_unicode(self):
        rows = [
            (["681", "2014", "681"], ["!fusion", "!fusion"], "fusion", "opposed",
             "λόγος\r\n-- λόγος\u2028世界"),
            (["681"], [], "!fusion", "open", ""),
            (["2014", "681"], ["!fusion"], "!fusion", "supported", ""),
            (["681"], ["fusion", "!fusion"], "!fusion", "both", ""),
        ]
        result = sessions(iter((iter(d), iter(a), *rest)) for d, a, *rest in rows)
        self.assertEqual(result, sessions(rows))
        self.assertIn("-- λόγος -- λόγος 世界\n", result)
        self.assertEqual(result.count("module Scope-"), 3)
        self.assertEqual(result.count("read-2014 :"), 1)
        for i in range(1, 5):
            self.assertEqual(result.count(f"answer-{i} :"), 1)

    def test_generated_bytes(self):
        self.assertEqual(kernel().encode(), (AGDA / "Councils.agda").read_bytes())
        self.assertEqual(sessions(iter(examples())).encode(), (AGDA / "Sessions.agda").read_bytes())
