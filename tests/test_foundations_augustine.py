"""Check the V.14.15 study against complete, separately closed assignments."""
import ast
from itertools import combinations
import re
import unittest

from casaubon import catalog, certify, dialogue
from casaubon.corpus import RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


ONE, TWO, THREE = (f"count(principles,{n})" for n in ("one", "two", "three"))
FATHER, SON = "proceeds(spirit,father)", "proceeds(spirit,word)"
JOINT, SOLE = "jointorigin(spirit,father,word)", "soleorigin(spirit,father)"
GRANTS = {"N": ONE, "F": FATHER, "S": SON, "D": "!" + SOLE, "J": JOINT}
QUESTIONS = (ONE, TWO, THREE, FATHER, SON, SOLE, JOINT, "created(spirit)")


def consequences(grants):
    """Compute both signs by simultaneous rounds without dialogue.close."""
    known = set(grants)
    while True:
        heads = {r.conclusion for r in RULES.values() if known.issuperset(r.premises)}
        if heads <= known:
            return known
        known.update(heads)


class AugustineReadings(unittest.TestCase):
    def test_study_assignments_and_verdicts(self):
        guide = (ROOT / "docs/studies/13-procession.md").read_text(encoding="utf-8")
        record, = (p for p in catalog.load() if p.id == "augustine-principle")
        self.assertEqual(record.document, "Augustine5")
        self.assertEqual(record.excerpt, "sic relative ad Spiritum Sanctum unum principium")
        self.assertIn(record.excerpt, guide)
        self.assertEqual(set(record.grants), {ONE, JOINT})
        self.assertEqual(DOCS[record.document].claims.keys(), {ONE, JOINT})

        assignments = {"Count": "N", "Participants": "N F S",
                       "Exclusion": "N F S D", "Context": "N J"}
        family = {name: tuple(GRANTS[k] for k in keys.split())
                  for name, keys in assignments.items()}
        results = {q: assess(q, family) for q in QUESTIONS}
        self.assertEqual(results[SON].supporters, {"Participants", "Exclusion", "Context"})
        self.assertEqual(results[SOLE].opponents, {"Exclusion", "Context"})
        self.assertEqual(results[JOINT].supporters, {"Context"})
        self.assertTrue(results["created(spirit)"].underdetermined)
        shared = set.intersection(*(consequences(g) for g in family.values()))
        self.assertEqual(shared, {ONE, "!" + TWO, "!" + THREE})

        header = "| Reading | Grants | One | Two | Three | Father | Son | Sole | Joint | Created |"
        self.assertIn(header, guide)
        table = guide.split(header, 1)[1].split("\n\n", 1)[0]
        expected = []
        for name, grants in family.items():
            known = consequences(grants)
            cells = [name, assignments[name]]
            for q, result in results.items():
                verdict = "supported" if q in known else "open"
                if "!" + q in known:
                    verdict = "both" if q in known else "opposed"
                self.assertEqual(result.verdicts[name], verdict, (name, q))
                cells.append(verdict.upper())
            expected.append("| " + " | ".join(cells) + " |")
        self.assertEqual(table.strip().splitlines()[1:], expected)

    def test_minimal_grounds_and_loss_of_count(self):
        subsets = [frozenset(keys) for n in range(len(GRANTS) + 1)
                   for keys in combinations(GRANTS, n)]
        closures = {s: consequences(GRANTS[k] for k in s) for s in subsets}
        self.assertEqual(len(closures), 32)
        for claim, bases in ((ONE, "N"), ("!" + TWO, "N"), ("!" + THREE, "N"),
                             (FATHER, "FJ"), (SON, "SJ"), ("!" + SOLE, "DJ"), (JOINT, "J")):
            supports = [s for s in subsets if claim in closures[s]]
            minimal = {s for s in supports if not any(t < s for t in supports)}
            self.assertEqual(minimal, {frozenset([k]) for k in bases}, claim)

        # Keep even the strongest participant premise while withholding the numeral.
        control = {"Joint alone": (JOINT,)}
        for q in (ONE, TWO, THREE):
            self.assertTrue(assess(q, control).underdetermined)
        self.assertTrue(assess(SON, control).robust)
        self.assertTrue(assess("!" + SOLE, control).robust)

    def test_disposable_certificates(self):
        guide = (ROOT / "docs/studies/13-procession.md").read_text(encoding="utf-8")
        example = re.search(r"^python3\.12 -B - <<'PY'\n(.*?)^PY$", guide, re.M | re.S)
        self.assertIsNotNone(example, "Missing disposable Augustine certificate example")
        code = example[1]
        for fragment in ("TemporaryDirectory()", "certify.kernel()", "certify.sessions(rows)",
                         "dialogue.close(books, dict.fromkeys(local, name))",
                         "rows.append((books, local, q, dialogue.status(known, q), name))",
                         "agda --safe --without-K --no-libraries Sessions.agda"):
            self.assertIn(fragment, code)

        # Read just the literal inputs. Never execute the study or invoke Agda here.
        inputs = {node.targets[0].id: ast.literal_eval(node.value)
                  for node in ast.parse(code).body if isinstance(node, ast.Assign)
                  and isinstance(node.targets[0], ast.Name)
                  and node.targets[0].id in ("contexts", "questions")}
        self.assertEqual(inputs["questions"], QUESTIONS)
        self.assertEqual(inputs["contexts"], (
            ("Count", (), (ONE,)),
            ("Participants", (), (ONE, FATHER, SON)),
            ("Exclusion", (), (ONE, FATHER, SON, "!" + SOLE)),
            ("Context", ("Augustine5",), ()),
            ("Joint", (), (JOINT,)),
        ))

        verdicts = {(True, False): "supported", (False, True): "opposed",
                    (False, False): "unsettled", (True, True): "both"}
        rows, expected = [], []
        for i, (name, books, local) in enumerate(inputs["contexts"], 1):
            known = dialogue.close(books, dict.fromkeys(local, name))
            grants = DOCS["Augustine5"].claims if books else local
            signs = consequences(grants)
            for q in QUESTIONS:
                rows.append((books, local, q, dialogue.status(known, q), name))
                verdict = verdicts[q in signs, "!" + q in signs]
                expected.append((f"Scope-{i}", books, tuple(sorted(local)), q, verdict))

        source, answers = certify.session_trace(rows)
        self.assertEqual(source, certify.sessions(rows))
        self.assertEqual(re.findall(r"^module (Scope-\d+) where$", source, re.M),
                         [f"Scope-{i}" for i in range(1, 6)])
        declarations = re.findall(r"^  answer-(\d+) : Status Grants .* (\w+)$", source, re.M)
        self.assertEqual([n for n, _ in declarations], [str(i) for i in range(1, 41)])
        self.assertEqual([(a.scope, a.documents, a.assumptions, a.query, verdict)
                          for a, (_, verdict) in zip(answers, declarations, strict=True)], expected)
        books_for = {JOINT: ("from-1439-1", "from-Augustine5-2"),
                     ONE: ("from-1439-2", "from-Augustine5-1")}
        for number in (14, 33, 34, 35):
            answer = answers[number - 1]
            self.assertEqual(answer.verdict, "open")
            steps = {step.name: step for step in answer.lemmas}
            yes, no = steps[answer.left], steps[answer.right]
            self.assertEqual((yes.literal, no.literal), (answer.query, "!" + answer.query))
            for step in steps.values():
                self.assertIsNone(step.constructor)
                self.assertEqual(step.excluded, ("given", *books_for.get(step.literal, ())))
            self.assertEqual(yes.blocked, ())
            blocked = {rule: steps[dep].literal for rule, dep in no.blocked}
            if number == 14:
                self.assertEqual(blocked, {"rule-jointnotsole": JOINT})
            else:
                counts = {"One": ONE, "Two": TWO, "Three": THREE}
                target = next(k for k, q in counts.items() if q == answer.query)
                self.assertEqual(blocked, {
                    f"rule-principles{k}Excludes{target}": q
                    for k, q in counts.items() if k != target})
