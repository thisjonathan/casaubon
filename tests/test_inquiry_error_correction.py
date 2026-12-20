"""Check the full answer vectors and the error bounds in error-correction.md."""
from functools import cache
from itertools import combinations, product
import unittest

from casaubon import dialogue
from casaubon.corpus import DOCS, RULES
from casaubon.readings import reading_table
from casaubon.registry import ROOT


RESEARCH = ROOT / "docs/research"
KEYS = tuple(DOCS)
VERDICTS = ("open", "opposed", "supported", "both")
DISTANCES = {
    "one hypostasis": [4],
    "three hypostases": [4],
    "one will": [2],
    "two wills": [2],
    "one nature": [4, 4, 3],
    "one incarnate nature": [4, 4, 3],
    "god suffered": [7],
}


@cache
def derives(key, literal):
    """Search backwards on the acyclic rules, without dialogue.close or status."""
    return literal in DOCS[key].claims or any(
        all(derives(key, premise) for premise in rule.premises)
        for rule in RULES.values() if rule.conclusion == literal
    )


def vectors(phrase):
    return {
        row["sense"]: tuple(cell["verdict"] for cell in row["cells"])
        for row in reading_table(phrase, KEYS)["rows"]
    }


def differences(a, b):
    return [i for i, (x, y) in enumerate(zip(a, b, strict=True)) if x != y]


def replace(word, i, value):
    return word[:i] + (value,) + word[i + 1:]


def substitutions(word, alphabet=VERDICTS):
    return {replace(word, i, value) for i, old in enumerate(word)
            for value in alphabet if old != value}


class ErrorCorrectionTests(unittest.TestCase):
    def test_vectors_and_sharp_bounds(self):
        self.assertEqual(len(KEYS), 22)
        self.assertEqual(DISTANCES.keys(), dialogue.PHRASES.keys())
        for phrase, expected in DISTANCES.items():
            rows = vectors(phrase)
            table = reading_table(phrase, KEYS)
            self.assertEqual(table["documents"], list(KEYS))
            for row in table["rows"]:
                claim = row["claim"]
                backward = tuple(VERDICTS[2 * derives(k, claim) + derives(k, "!" + claim)]
                                 for k in KEYS)
                self.assertEqual(rows[row["sense"]], backward, (phrase, claim))

            pairs = list(combinations(rows.values(), 2))
            self.assertEqual([len(differences(a, b)) for a, b in pairs], expected, phrase)
            # At the first radius beyond the guarantee, split a closest pair.
            a, b = min(pairs, key=lambda pair: len(differences(*pair)))
            diff = differences(a, b)
            radius = (len(diff) - 1) // 2
            mixed = a
            for i in diff[:radius + 1]:
                mixed = replace(mixed, i, b[i])
            self.assertEqual(max(len(differences(w, mixed)) for w in (a, b)), radius + 1)
            self.assertEqual(tuple(x for i, x in enumerate(a) if i not in diff),
                             tuple(x for i, x in enumerate(b) if i not in diff))

    def test_unknown_error_and_known_erasure(self):
        collisions = {}
        for phrase in dialogue.PHRASES:
            rows = vectors(phrase)
            for i in range(len(KEYS)):
                self.assertEqual(len({w[:i] + w[i + 1:] for w in rows.values()}), len(rows))
            for a, b in combinations(rows.values(), 2):
                common = substitutions(a) & substitutions(b)
                if common:
                    self.assertEqual([KEYS[i] for i in differences(a, b)], ["681", "2014"])
                    self.assertEqual(common, {replace(a, i, b[i]) for i in differences(a, b)})
                    collisions[phrase] = {tuple(w[KEYS.index(k)] for k in ("681", "2014"))
                                          for w in common}
        self.assertEqual(collisions, {
            "one will": {("open", "opposed"), ("opposed", "supported")},
            "two wills": {("open", "supported"), ("supported", "opposed")},
        })

    def test_joint_will_records(self):
        self.assertEqual(len(KEYS), 22)
        for phrase in ("one will", "two wills"):
            table = reading_table(phrase, KEYS)
            self.assertEqual(table["key"], "will")
            self.assertEqual(table["documents"], list(KEYS))
            self.assertEqual([row["sense"] for row in table["rows"]], ["natural", "personal"])
            for row in table["rows"]:
                claim = dialogue.elaborate(phrase, {"will": row["sense"]})
                self.assertEqual(row["claim"], claim)
                self.assertEqual([cell["document"] for cell in row["cells"]], list(KEYS))

        one, two = vectors("one will"), vectors("two wills")
        natural, personal = (tuple(zip(one[s], two[s], strict=True))
                             for s in ("natural", "personal"))
        neither = ("open", "open")
        faculties = ("opposed", "supported")
        subject = ("supported", "opposed")
        self.assertEqual(natural, tuple(faculties if k in ("681", "2014") else neither
                                        for k in KEYS))
        self.assertEqual(personal, tuple(subject if k == "2014" else neither for k in KEYS))

        a, b = (tuple(answer for pair in record for answer in pair)
                for record in (natural, personal))
        self.assertEqual((len(a), len(b)), (44, 44))
        self.assertEqual(len(differences(a, b)), 4)
        left, right = substitutions(a), substitutions(b)
        self.assertEqual((len(left), len(right)), (132, 132))
        self.assertTrue(left.isdisjoint(right))

        self.assertEqual([KEYS[i] for i in differences(natural, personal)], ["681", "2014"])
        pairs = tuple(product(VERDICTS, repeat=2))
        left, right = substitutions(natural, pairs), substitutions(personal, pairs)
        self.assertEqual((len(left), len(right)), (330, 330))
        self.assertEqual(left & right, {
            replace(natural, KEYS.index("681"), neither),
            replace(natural, KEYS.index("2014"), subject),
        })
        for i, key in enumerate(KEYS):
            self.assertNotEqual(natural[:i] + natural[i + 1:],
                                personal[:i] + personal[i + 1:], key)
        for mixed in left & right:
            for original in (natural, personal):
                self.assertEqual(len(differences(mixed, original)), 1)
                self.assertEqual(sum(len(differences(x, y))
                                     for x, y in zip(mixed, original, strict=True)), 2)

    def test_joint_recording_section(self):
        path = RESEARCH / "error-correction.md"
        self.assertTrue(path.is_file(), path)
        paper = path.read_text(encoding="utf-8")
        heading = "## Does recording both will questions help?"
        self.assertIn(heading, paper)
        section = " ".join(paper.partition(heading)[2].partition("\n## ")[0].split())
        self.assertIn("44 answers differ in 4 positions", section)
        self.assertIn("22 blocks differ in 2 positions", section)
        self.assertIn("`681` (OPEN, OPEN) and `2014` (OPPOSED, SUPPORTED)", section)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](error-correction.md#does-recording-both-will-questions-help)", index)
        witness = "`681` (OPPOSED, SUPPORTED) and `2014` (SUPPORTED, OPPOSED)"
        with self.subTest(guide="error-correction.md"):
            self.assertIn(witness, section)
            self.assertIn("**one answer**", section)
            self.assertIn("**zero blocks**", section)
            self.assertIn("All 22 single-block erasures", section)
        with self.subTest(guide="README.md"):
            summary = " ".join(index.split())
            self.assertIn(witness, summary)
            self.assertIn("44 answers have distance 4 and correction radius 1", summary)
            self.assertIn("22 document pairs have distance 2 and correction radius 0", summary)

    def test_withholding_vincents_denial(self):
        grants = set(DOCS["Vincent14"].claims)
        self.assertEqual(grants, {"union", "!changed", "!fusion"})
        trial = dialogue.close(local=dict.fromkeys(grants - {"!fusion"}, "trial"))
        i = KEYS.index("Vincent14")
        for phrase in ("one nature", "one incarnate nature"):
            trial_rows = []
            for row in reading_table(phrase, KEYS)["rows"]:
                word = tuple(c["verdict"] for c in row["cells"])
                trial_rows.append(replace(word, i, dialogue.status(trial, row["claim"])))
            _, fusion, number = trial_rows
            self.assertEqual([len(differences(a, b)) for a, b in combinations(trial_rows, 2)],
                             [3, 4, 2])
            self.assertEqual([KEYS[j] for j in differences(fusion, number)], ["681", "2014"])
            self.assertEqual(len(substitutions(fusion) & substitutions(number)), 2)

    def test_reduced_dialogue(self):
        path = RESEARCH / "error-correction.md"
        self.assertTrue(path.is_file(), path)
        paper = path.read_text(encoding="utf-8")
        original = (ROOT / "sources/07-wills/dialogue.txt").read_text(encoding="utf-8").splitlines()
        reduced = paper.partition("```text\n")[2].partition("\n```")[0].splitlines()
        self.assertEqual(reduced, [original[n - 1] for n in (2, 3, 4, 5, 10, 11, 13, 14)])
        for lines in (original, reduced):
            questions = [m for m in dialogue.iter_history(lines) if m.text.endswith("? one will")]
            self.assertEqual([m.reply[0].split()[0] for m in questions],
                             ["AMBIGUOUS", "OPPOSED", "OPEN", "SUPPORTED"])
            self.assertEqual([m.post_context() for m in questions],
                             [(("681",), {})] * 3 + [(("681", "2014"), {})])

    def test_paper_and_index(self):
        path = RESEARCH / "error-correction.md"
        self.assertTrue(path.is_file(), path)
        paper = path.read_text(encoding="utf-8")
        lines = []
        for phrase in dialogue.PHRASES:
            rows = vectors(phrase)
            distances = [len(differences(a, b)) for a, b in combinations(rows.values(), 2)]
            d = min(distances)
            values = ", ".join(map(str, distances))
            lines.append(f"| {phrase} | {', '.join(rows)} | {values} | {d} | {(d - 1) // 2} | {d - 1} |")
        self.assertEqual([line for line in paper.splitlines() if line.startswith("| ")][2:], lines)
        self.assertIn("python3.12 -B -m unittest tests.test_inquiry_error_correction", paper)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](error-correction.md) | Only the two will phrases can be confused "
                      "by one wrong verdict. All seven survive one known erasure. "
                      "| [Exhaustive check](../../tests/test_inquiry_error_correction.py)", index)
