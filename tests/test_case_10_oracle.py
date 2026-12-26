"""Check case 10 certificates against local mappings and the study's two rules."""
from collections import defaultdict
import json
import unittest
from unittest.mock import patch

from casaubon import certify, dialogue
from casaubon.registry import SOURCES


CHILD = "born(child,mary,human)"
GOD = "god(word)"
IDENTITY = "sameperson(child,word)"
BIRTH = "born(word,mary,human)"
TITLE = "theotokos(mary)"
DENIAL = "!" + TITLE
ORIGIN = "originates(mary,divine)"
POOL = "A & B"
DISPUTED = (CHILD, DENIAL, GOD, IDENTITY)
TRANSCRIPT = SOURCES / "10-premises/dialogue.txt"

# Commitments on lines 3, 4, 8 and 12 ask about the prior context.
EXPECTED = (
    (3, "A", (), CHILD, "open"),
    (4, "B", (), GOD, "open"),
    (5, "B", (GOD,), TITLE, "open"),
    (6, POOL, (CHILD, GOD), TITLE, "open"),
    (8, "B", (GOD,), IDENTITY, "open"),
    (9, "B", (GOD, IDENTITY), TITLE, "open"),
    (10, "A", (CHILD,), TITLE, "open"),
    (11, POOL, (CHILD, GOD, IDENTITY), TITLE, "supported"),
    (12, "A", (CHILD,), DENIAL, "open"),
    (13, POOL, DISPUTED, TITLE, "both"),
    (14, POOL, DISPUTED, ORIGIN, "open"),
    (16, POOL, (CHILD, GOD), TITLE, "open"),
)


def document_cases():
    cases = defaultdict(list)
    for path in sorted(SOURCES.glob("[0-9][0-9]-*/case.json")):
        documents = json.loads(path.read_text(encoding="utf-8"))["documents"]
        for key, doc in documents.items():
            claims = [p for passage in doc["passages"].values() for p in passage]
            for n, claim in enumerate(claims, 1):
                cases[claim].append(f"from-{key}-{n}")
    return cases


def signed(literal):
    sign = "deny" if literal.startswith("!") else "affirm"
    pred, args = literal.lstrip("!").rstrip(")").split("(")
    return f"({sign} (p-{pred} t-{args.replace(',', ' t-')}))"


class Case10Oracle(unittest.TestCase):
    def setUp(self):
        self.cases = document_cases()
        self.assertEqual(self.cases[ORIGIN], [])
        self.assertEqual(self.cases["!" + ORIGIN], ["from-431-5"])

    def answer(self, source, number, row):
        _, grants, query, verdict, note = row
        name = f"answer-{number}"
        tag = "unsettled" if verdict == "open" else verdict
        header = f"  -- {note}\n  {name} : Status Grants {signed(query)} {tag}\n"
        scope, = [part for part in source.split("\nmodule Scope-") if header in part]
        lines = [line.strip() for line in scope.splitlines()]
        self.assertEqual([line for line in lines if " : Grants (" in line], [
            f"input-{n} : Grants (local {signed(p)})"
            for n, p in enumerate(sorted(grants), 1)
        ])
        equation, = [line for line in lines if line.startswith(name + " = ")]
        left, right = equation.removeprefix(name + " = ").split(" , ")
        return lines, (left, right)

    def check_lemma(self, lines, grants, literal, proved):
        """Find each dependency by type and check its entire declaration."""
        signature = f" : Derive Grants {signed(literal)}" + ("" if proved else " → ⊥")
        name, = [line.split()[0] for line in lines if line.endswith(signature)]
        body = [line[len(name) + 1:] for line in lines if line.startswith(name + " ")]
        expected = [signature.strip()]
        if not proved:
            expected.extend(f"({label} ())" for label in ("given", *self.cases[literal]))

        if literal in grants:
            self.assertTrue(proved)
            expected.append(f"= given input-{sorted(grants).index(literal) + 1}")
        elif literal in (TITLE, BIRTH):
            rule, first, second = (("title", BIRTH, GOD) if literal == TITLE
                                   else ("birth", IDENTITY, CHILD))
            if proved:
                a = self.check_lemma(lines, grants, first, True)
                b = self.check_lemma(lines, grants, second, True)
                expected.append(f"= rule-{rule} {a} {b}")
            else:
                # Only line 9 reaches a blocked birth with identity available.
                missing, pattern = (second, "_ h") if first in grants else (first, "h _")
                blocker = self.check_lemma(lines, grants, missing, False)
                expected.append(f"(rule-{rule} {pattern}) = {blocker} h")
        else:
            self.assertFalse(proved)
        self.assertCountEqual(body, expected, msg=literal)
        return name

    def test_original_judgments(self):
        rows = dialogue.replay(TRANSCRIPT, quiet=True).samples
        self.assertEqual(rows, [
            ((), grants, query, verdict, f"10-premises/dialogue.txt line {line}, {speaker}")
            for line, speaker, grants, query, verdict in EXPECTED
        ])
        kernel, source = certify.kernel(), certify.sessions(rows)
        self.assertIn(f"from-431-5 : Γ (book d-431) → Derive Γ {signed('!' + ORIGIN)}", kernel)
        roots = {}
        for n, (line, _, grants, query, verdict) in enumerate(EXPECTED, 1):
            lines, pair = self.answer(source, n, rows[n - 1])
            # Names are local to a scope. Equal numbers alone do not imply sharing.
            roots[line] = tuple((lines[0], root) for root in pair)
            with self.subTest(line=line):
                opposite = TITLE if query == DENIAL else "!" + query
                self.assertEqual(pair, (
                    self.check_lemma(lines, grants, query, verdict in ("supported", "both")),
                    self.check_lemma(lines, grants, opposite, verdict == "both"),
                ))
        self.assertEqual(roots[6], roots[16])
        self.assertEqual(roots[10], roots[12][::-1])

    def test_missing_cyril_exclusion_still_open(self):
        moves = TRANSCRIPT.read_text(encoding="utf-8").splitlines()
        rows = dialogue.run([moves[i - 1] for i in (3, 4, 14)], quiet=True).samples
        self.assertEqual(rows[-1][:4], ((), (CHILD, GOD), ORIGIN, "open"))
        # Withhold only the session emitter's alternative. Keep the kernel intact.
        kernel, baseline = certify.kernel(), certify.sessions(rows)
        self.assertIn("from-431-5 :", kernel)
        sources = [row for row in certify._sources() if row[2] != "from-431-5"]
        with patch.object(certify, "_sources", return_value=sources):
            trial = certify.sessions(rows)
        lines, (_, negative) = self.answer(trial, 3, rows[-1])
        omitted = f"  {negative} (from-431-5 ())\n"
        self.assertIn(omitted, baseline)
        self.assertEqual(trial, baseline.replace(omitted, ""))
        with self.assertRaisesRegex(AssertionError, "from-431-5"):
            self.check_lemma(lines, rows[-1][1], "!" + ORIGIN, False)
