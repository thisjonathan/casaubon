"""Check the alternative subject assignments in the Ephesus study."""
from itertools import combinations
import unittest

from casaubon import catalog, dialogue
from casaubon.corpus import RULES
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


GUIDE = ROOT / "docs/studies/04-ephesus.md"
C, I, D = "born(child,mary,human)", "sameperson(child,word)", "god(word)"
W, T = "born(word,mary,human)", "theotokos(mary)"
H, P, X = "suffered(child,human)", "suffered(word,human)", "crucified(word,human)"
ORIGIN = "!originates(mary,divine)"
FIXED = {D, ORIGIN, "!born(word,mary,divine)", "!suffered(word,divine)",
         "union", "count(subjects,one)"}
READINGS = {
    "Explicit identity": FIXED | {C, I, H},
    "Birth alone": FIXED | {W, H},
    "Both events": FIXED | {W, P},
    "Unresolved": FIXED | {C, H},
    "Reply": set(DOCS["Nestorius"].claims),
}


class BirthReadings(unittest.TestCase):
    def test_reduced_exchange(self):
        original = (ROOT / "sources/04-ephesus/dialogue.txt").read_text(encoding="utf-8").splitlines()
        reduced = [original[n - 1] for n in (2, 3, 8, 10)]
        session = dialogue.Session()
        replies = [session.turn(line) for line in reduced]
        self.assertEqual(replies[2], [f"BLOCKED  title needs {W}"])
        self.assertEqual(replies[3][-1], f"SUPPORTED  {T}")
        self.assertEqual([row[:4] for row in session.samples], [(("431",), (), T, "supported")])
        self.assertEqual(dialogue.Session().turn("N by title"), [f"BLOCKED  title needs {W}, {D}"])
        self.assertTrue(GUIDE.is_file())
        self.assertIn("\n".join(reduced), GUIDE.read_text(encoding="utf-8"))

    def test_study_table_and_minimal_grounds(self):
        self.assertTrue(GUIDE.is_file())
        guide = GUIDE.read_text(encoding="utf-8")
        records = {p.id: p for p in catalog.load()}
        for key, doc, phrase, grant in (
            ("cyril-birth", "431", "τὴν ἀρχὴν τοῦ εἶναι", ORIGIN),
            ("nestorius-passion", "Nestorius", "πάθους σωματικοῦ δεκτικήν",
             "!suffered(word,divine)"),
        ):
            record = records[key]
            self.assertEqual((record.document, set(record.grants)), (doc, {grant}))
            self.assertIn(phrase, record.excerpt)
            self.assertIn(record.excerpt, guide)
            self.assertTrue(assess(T, {key: record.grants}).underdetermined)

        self.assertEqual(READINGS["Explicit identity"], set(DOCS["431"].claims))
        self.assertEqual(READINGS["Reply"], {
            D, "!born(word,mary,divine)", "!suffered(word,divine)", "christotokos(mary)"})
        answers = {q: assess(q, READINGS) for q in (I, W, T, P)}
        self.assertEqual(answers[T].supporters, {"Explicit identity", "Birth alone", "Both events"})
        self.assertFalse(answers[T].opponents)
        self.assertTrue(assess(ORIGIN, {k: v for k, v in READINGS.items() if k != "Reply"}).robust)
        table = ["| Reading | Variable grants | I | W | T | P |",
                 "| --- | --- | --- | --- | --- | --- |"]
        symbols = {C: "C", I: "I", W: "W", H: "H", P: "P"}
        for name, grants in READINGS.items():
            label = "Nestorius" if name == "Reply" else " ".join(
                symbol for q, symbol in symbols.items() if q in grants)
            # Predict from the two routes, independently of proof selection.
            word = W in grants or {C, I} <= grants
            passion = P in grants or {I, H} <= grants
            flags = (I in grants, word, word and D in grants, passion)
            expected = ["supported" if flag else "open" for flag in flags]
            self.assertEqual([a.verdicts[name] for a in answers.values()], expected, name)
            table.append(f"| {name} | {label} | " + " | ".join(v.upper() for v in expected) + " |")

            if name not in answers[T].supporters:
                continue
            leaves = {C, I, D} if I in grants else {W, D}
            for removed in grants:
                known = dialogue.close(local=dict.fromkeys(grants - {removed}, name))
                self.assertEqual(dialogue.status(known, T),
                                 "open" if removed in leaves else "supported", (name, removed))
            proof = dialogue.close(local=dict.fromkeys(grants, name))[T]
            self.assertEqual([p.claim for p in proof.premises], [W, D])
            self.assertEqual([p.claim for p in proof.premises[0].premises],
                             [I, C] if I in grants else [])
        self.assertIn("\n".join(table), guide)

    def test_when_the_two_birth_routes_differ_elsewhere(self):
        # Check the dependency boundary against the entire registered rule set.
        affected = {k for k, r in RULES.items() if {C, I, W, T, P} & set(r.premises)}
        self.assertEqual(affected, {"birth", "passion", "title"})
        heads = {k: r.premises for k, r in RULES.items()
                 if r.conclusion in {C, I, D, W, T, H, P, X}}
        self.assertEqual(heads, {"birth": (I, C), "title": (W, D),
                                 "cross": (X,), "passion": (I, H)})
        # The four possible inputs to the passion comparison, including bypasses.
        for n in range(5):
            for subset in combinations((H, I, P, X), n):
                background = set(subset)
                left = set(dialogue.close(local=dict.fromkeys(background | {C, I}, "explicit")))
                right = set(dialogue.close(local=dict.fromkeys(background | {W}, "resolved")))
                difference = {P} if background == {H} else set()
                self.assertEqual(left - {C, I}, (right - {C, I}) | difference, subset)
                self.assertTrue(right.isdisjoint(difference))

        # Stress tests outside the family. A direct title bypasses both premises.
        trials = {"bare": {T}, "denied": {W, D, "!" + T}, "no divinity": {W}}
        self.assertEqual(assess(T, trials).verdicts,
                         {"bare": "supported", "denied": "both", "no divinity": "open"})
        self.assertTrue(assess(W, {"bare": {T}}).underdetermined)
