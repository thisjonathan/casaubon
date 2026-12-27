"""Check dependencies against session declarations, including shared scopes."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import re
from tempfile import TemporaryDirectory
import unittest

from casaubon import certify, dialogue
from casaubon.dialogue import examples
from casaubon.registry import AGDA


class RuleTraceTests(unittest.TestCase):
    def test_emit_counts_one_shot_samples_before_writing(self):
        rows = dialogue.run(["C uses 431", "C by title"], quiet=True).samples
        self.assertEqual(len(rows), 1)
        with TemporaryDirectory() as folder:
            for module, samples in (("Empty", []), ("Short", rows)):
                path = Path(folder) / f"{module}.agda"
                expected = certify.sessions(samples, module=module).encode("utf-8")
                for kind in (list, iter):
                    with self.subTest(module=module, kind=kind):
                        notice = StringIO()
                        with redirect_stdout(notice):
                            dialogue.emit(kind(samples), path)
                        self.assertEqual(path.read_bytes(), expected)
                        self.assertEqual(notice.getvalue(),
                                         f"Wrote {len(samples)} query certificates to {path}.\n")
                        path.unlink()

                path.write_bytes(b"keep")
                notice = StringIO()
                with redirect_stdout(notice), self.assertRaises(FileExistsError):
                    dialogue.emit(iter(samples), path)
                self.assertEqual(path.read_bytes(), b"keep")
                self.assertEqual(notice.getvalue(), "")

            bad = Path(folder) / "Invalid.agda"
            invalid = (*rows[0][:3], "open", "invalid")
            notice = StringIO()
            with redirect_stdout(notice), self.assertRaisesRegex(ValueError, "sample 2"):
                dialogue.emit(iter([*rows, invalid]), bad)
            self.assertFalse(bad.exists())
            self.assertEqual(notice.getvalue(), "")

    def test_checked_in_answers(self):
        self.assertTrue(hasattr(certify, "session_trace"))
        rows = examples()
        source, answers = certify.session_trace(iter(rows))
        self.assertEqual(source.encode(), (AGDA / "Sessions.agda").read_bytes())
        kernel = certify.kernel()
        scopes = {part.split()[0]: part.splitlines()
                  for part in source.split("module ")[2:]}
        self.assertEqual(len(answers), len(rows))
        for n, (answer, row) in enumerate(zip(answers, rows), 1):
            with self.subTest(n=n):
                docs, local, query, verdict, note = row
                self.assertEqual((answer.number, answer.documents, answer.assumptions,
                                  answer.query, answer.verdict, answer.note),
                                 (n, tuple(sorted(set(docs))), tuple(sorted(set(local))),
                                  query, verdict, note))
                lines = scopes[answer.scope]
                self.assertIn(f"  {answer.name} = {answer.left} , {answer.right}", lines)
                self.assertEqual(answer.name, f"answer-{n}")
                needed = {answer.left, answer.right}
                for step in reversed(answer.lemmas):
                    needed.remove(step.name)
                    prefix = f"  {step.name} "
                    body = [line[len(prefix):] for line in lines if line.startswith(prefix)]
                    self.assertTrue(body[0].startswith(": Derive Grants "))
                    if step.constructor:
                        self.assertIn(f"  {step.constructor} :", kernel)
                        args = (step.grant,) if step.grant else step.premises
                        if step.grant:
                            self.assertTrue(any(line.startswith(f"    {step.grant} : Grants ")
                                                for line in lines))
                        self.assertEqual(body[1:], ["= " + " ".join((step.constructor, *args))])
                        needed.update(step.premises)
                    else:
                        cases = [f"({label} ())" for label in step.excluded]
                        self.assertEqual(body[1:1 + len(cases)], cases)
                        blocked = tuple(re.findall(r"\((rule-\w+) [h_ ]+\) = (absent-\d+) h",
                                                   "\n".join(body)))
                        self.assertEqual(step.blocked, blocked)
                        needed.update(lemma for _, lemma in blocked)
                self.assertFalse(needed)

    def test_shared_and_signed(self):
        self.assertTrue(hasattr(certify, "session_trace"))
        title = "theotokos(mary)"
        rows = [
            (["431"], [], "born(word,mary,human)", "supported", "first"),
            (["Nestorius"], [], title, "open", "reply"),
            (["431", "431"], [], title, "supported", "reuse"),
            (["431"], [], "!" + title, "opposed", "reverse"),
            (["431"], [], title, "supported", "repeat"),
            (["431"], [title, "!" + title], title, "both", "hypothetical"),
        ]
        source, (first, reply, reuse, reverse, repeat, local) = certify.session_trace(rows, "Trial")
        self.assertEqual(source, certify.sessions(rows, "Trial"))
        self.assertEqual(first.scope, reuse.scope)
        self.assertNotEqual(local.scope, reuse.scope)
        self.assertEqual(reuse.lemmas, repeat.lemmas)
        self.assertEqual((reverse.left, reverse.right), (reuse.right, reuse.left))
        rules = {s.constructor: s.premises for s in reuse.lemmas
                 if s.constructor and s.constructor.startswith("rule-")}
        self.assertEqual(list(rules), ["rule-birth", "rule-title"])
        self.assertEqual(rules["rule-title"][0], first.left)
        self.assertTrue(all(s.constructor is None for s in reply.lemmas))
        self.assertEqual([r for s in reply.lemmas for r, _ in s.blocked],
                         ["rule-birth", "rule-title"])
        self.assertEqual([(s.constructor, s.grant) for s in local.lemmas],
                         [("given", "input-2"), ("given", "input-1")])

    def test_unused_search_and_bad_verdict(self):
        self.assertTrue(hasattr(certify, "session_trace"))
        rows = [([], ["sameperson(child,word)", "crucified(word,human)"],
                 "suffered(word,human)", "supported", "hypothetical")]
        source, (answer,) = certify.session_trace(rows)
        self.assertIn("proof-1 = given input-2", source)
        self.assertEqual([s.constructor for s in answer.lemmas], ["given", "rule-cross", None])
        self.assertNotIn("proof-1", [s.name for s in answer.lemmas])
        with self.assertRaisesRegex(ValueError, "sample 2.*derived 'opposed'"):
            certify.session_trace(rows + [(["681"], [], "!concord", "open", "bad")])
