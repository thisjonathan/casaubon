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

# Each entry lists the OPPOSED and SUPPORTED keys. All others are OPEN.
COLLISIONS = {
    ("Vincent14", "!fusion"): ("451 553 681 2014", ""),
    ("681", "count(natures,two)"): ("451 553 Vincent14", ""),
    ("2014", "!fusion"): ("451 553", ""),
    ("Nestorius", "!suffered(word,divine)"): ("431", "553 Gregory101"),
    ("Leo28", "crucified(word,human)"): ("431 Nestorius", "553 Gregory101"),
    ("451", "!suffered(word,divine)"): ("431 Nestorius", "Leo28 553 Gregory101"),
    ("553", "crucified(word,human)"): ("431 Nestorius", "Leo28 Gregory101"),
}


@cache
def derives(key, literal, withheld=None):
    """Search backwards on the acyclic rules, without dialogue.close or status."""
    return (literal != withheld and literal in DOCS[key].claims) or any(
        all(derives(key, premise, withheld) for premise in rule.premises)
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

    def test_single_grant_withdrawals(self):
        nature = ("one nature", "one incarnate nature")
        suffering = "god suffered"
        expected = {
            ("Vincent14", "!fusion"): (3, 4, 2),
            ("681", "count(natures,two)"): (4, 3, 2),
            ("2014", "!fusion"): (3, 3, 2),
            ("Nestorius", "!suffered(word,divine)"): (6,),
            ("Leo28", "crucified(word,human)"): (6,),
            ("451", "!suffered(word,divine)"): (6,),
            ("553", "crucified(word,human)"): (6,),
        }
        baseline = {phrase: vectors(phrase) for phrase in dialogue.PHRASES}
        claims = {phrase: {row["sense"]: row["claim"]
                           for row in reading_table(phrase, KEYS)["rows"]}
                  for phrase in baseline}

        def radius(profile):
            return (min(profile) - 1) // 2

        losses = {}
        trials = {}
        for i, key in enumerate(KEYS):
            grants = DOCS[key].claims
            for literal in grants:
                withdrawal = key, literal
                trials[withdrawal] = {}
                known = dialogue.close(local={p: key for p in grants if p != literal})
                for phrase, original in baseline.items():
                    trial = {sense: replace(word, i, dialogue.status(known, claims[phrase][sense]))
                             for sense, word in original.items()}
                    for sense, claim in claims[phrase].items():
                        signs = 2 * derives(key, claim, literal) + derives(key, "!" + claim, literal)
                        self.assertEqual(trial[sense][i], VERDICTS[signs], (withdrawal, phrase, sense))
                    trials[withdrawal][phrase] = trial
                    profile = tuple(len(differences(a, b))
                                    for a, b in combinations(trial.values(), 2))
                    if radius(profile) < radius(DISTANCES[phrase]):
                        losses[withdrawal, phrase] = profile

        self.assertEqual(len(trials), 114)
        self.assertEqual(len(losses), 10)
        self.assertEqual(losses, {
            (withdrawal, phrase): profile for withdrawal, profile in expected.items()
            for phrase in (nature if len(profile) == 3 else (suffering,))
        })
        self.assertEqual(COLLISIONS.keys(), expected.keys())
        for (withdrawal, phrase), profile in losses.items():
            opposed, supported = COLLISIONS[withdrawal]
            record = dict.fromkeys(opposed.split(), "opposed")
            record.update(dict.fromkeys(supported.split(), "supported"))
            self.assertLessEqual(record.keys(), DOCS.keys())
            mixed = tuple(record.get(k, "open") for k in KEYS)
            senses = ("fusion", "number") if phrase in nature else ("flesh", "divinity")
            for sense in senses:
                word = trials[withdrawal][phrase][sense]
                self.assertEqual(len(differences(mixed, word)), radius(profile) + 1,
                                 (withdrawal, phrase, sense))

        self.assertEqual(trials["Vincent14", "!changed"], baseline)
        for event in ("suffered", "crucified"):
            self.assertEqual(trials["Cyril12", f"{event}(word,human)"], baseline)
        for phrase in nature:
            rows = trials["451", "count(natures,two)"][phrase]
            profile = tuple(len(differences(a, b)) for a, b in combinations(rows.values(), 2))
            self.assertEqual((min(DISTANCES[phrase]), radius(DISTANCES[phrase])), (3, 1))
            self.assertEqual((min(profile), radius(profile)), (4, 1))
            for key in ("451", "553"):
                control = trials[key, "count(natures,two)"][phrase]
                self.assertEqual([len(differences(a, b)) for a, b in combinations(control.values(), 2)],
                                 [4, 4, 4])

            rows = trials["Vincent14", "!fusion"][phrase]
            mixed = replace(rows["fusion"], KEYS.index("681"), "opposed")
            self.assertEqual([mixed[KEYS.index(k)] for k in ("681", "2014")],
                             ["opposed", "opposed"])
            for sense in ("fusion", "number"):
                self.assertEqual(len(differences(mixed, rows[sense])), 1)

        record = {"431": "opposed", "Nestorius": "opposed",
                  "553": "supported", "Gregory101": "supported"}
        mixed = tuple(record.get(k, "open") for k in KEYS)
        rows = trials["Leo28", "crucified(word,human)"][suffering]
        for sense, keys in (("flesh", ["431", "Nestorius", "Cyril12"]),
                            ("divinity", ["451", "553", "Gregory101"])):
            self.assertEqual([KEYS[i] for i in differences(mixed, rows[sense])], keys)

        paper = (RESEARCH / "error-correction.md").read_text(encoding="utf-8")
        heading = "## Which withdrawals reduce the correction radius?"
        self.assertIn(heading, paper)
        section = " ".join(paper.partition(heading)[2].partition("\n## ")[0].split())
        self.assertIn("114 single withdrawals", section)
        self.assertIn("ten losses", section)
        for (key, literal), profile in expected.items():
            self.assertIn(f"* `{key}` without `{literal}` gives {', '.join(map(str, profile))}.",
                          section)
        for detail in ("minimum falls from 3 to 2", "radius from 1 to 0",
                       "minimum falls from 7 to 6", "radius from 3 to 2",
                       "`681` and `2014` both read OPPOSED",
                       "OPPOSED at `431` and `Nestorius`, SUPPORTED at `553` and `Gregory101`",
                       "`Vincent14` without `!changed`", "`Cyril12`", "`cross`",
                       "minimum rises from 3 to 4", "radius stays at 1"):
            self.assertIn(detail, section)
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](error-correction.md#which-withdrawals-reduce-the-correction-radius)", index)

    def test_collision_records_for_every_loss(self):
        heading = "### Which copies fit two readings after each withdrawal?"
        paper = (RESEARCH / "error-correction.md").read_text(encoding="utf-8")
        self.assertIn(heading, paper)
        section = paper.partition(heading)[2].partition("\n## ")[0]
        index = (RESEARCH / "README.md").read_text(encoding="utf-8")
        self.assertIn("](error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)", index)
        self.assertIn("4, 4, 4", section)
        self.assertIn("Withdrawn at | Grant | OPPOSED | SUPPORTED", section)
        self.assertIn("All other entries are OPEN", section)
        for (key, grant), (opposed, supported) in COLLISIONS.items():
            self.assertIn(f"{key} | `{grant}` | {opposed} | {supported or '—'}\n", section)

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
