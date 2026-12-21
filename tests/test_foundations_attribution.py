"""Check what the two frames contribute to the case 01 judgments."""
import unittest

from casaubon import catalog, dialogue
from casaubon.observations import assess
from casaubon.registry import DOCS, ROOT


P = "priorabsence(word)"
N = "!" + P
STUDY = ROOT / "docs/studies/01-nicaea.md"


class AttributionTests(unittest.TestCase):
    def test_two_frames(self):
        self.assertTrue(STUDY.is_file())
        study = STUDY.read_text(encoding="utf-8")
        records = {r.id: r for r in catalog.load()}
        for rule in dialogue.RULES.values():
            self.assertTrue({P, N}.isdisjoint((*rule.premises, rule.conclusion)))

        rows = []
        for key, record, phrase, sign, place, rest, rival in [
            ("Arius", "arius-before", "πρὶν γεννηθῇ", P,
             "Church History I.4, close of letter",
             {"begotten(word,father)", "beforeages(word)"}, "Undivided list"),
            ("325", "nicaea-before", "πρὶν γεννηθῆναι", N,
             "Closing anathemas §2", {"begotten(word,father)", "!created(word)",
                                      "god(word)", "sameessence(word,father)"}, "Exclusion only"),
        ]:
            passage = records[record]
            self.assertEqual((passage.document, passage.grants), (key, (sign,)))
            self.assertIn(phrase, passage.excerpt)
            self.assertTrue(passage.excerpt.endswith("οὐκ ἦν"))
            self.assertIn("> " + passage.excerpt + "\n", study)
            self.assertEqual(DOCS[key].claims[sign], place)
            self.assertEqual(set(DOCS[key].claims), rest | {sign})
            choices = {"Excerpt": set(), rival: rest, "Registered": set(DOCS[key].claims)}
            if key == "325":
                choices["Assent stress test"] = rest | {P}
            result = assess(P, choices)
            for label, grants in choices.items():
                # Direct membership predicts the verdict independently of closure.
                expected = {(False, False): "open", (True, False): "supported",
                            (False, True): "opposed"}[P in grants, N in grants]
                self.assertEqual(result.verdicts[label], expected)
                rows.append(f"| `{key}` | {label} | {expected.upper()} |")
            without = set(dialogue.close(local=dict.fromkeys(rest, rival)))
            self.assertEqual(set(dialogue.close((key,))), without | {sign})

        # A grant read by a rule can change another verdict.
        title = "theotokos(mary)"
        base = set(DOCS["325"].claims) | {"born(word,mary,human)"}
        self.assertNotIn(title, base)
        self.assertEqual(assess(title, {"full": base, "omit": base - {"god(word)"}}).verdicts,
                         {"full": "supported", "omit": "open"})
        self.assertIn("\n".join(rows), study)
        self.assertIn("../research/attribution.md", study)
        self.assertIn("../research/observations.md", study)
        self.assertIn("python3.12 -B -m unittest tests.test_foundations_attribution", study)

    def test_reduced_questions(self):
        self.assertTrue(STUDY.is_file())
        original = (ROOT / "sources/01-nicaea/dialogue.txt").read_text(encoding="utf-8")
        reduced = [line for line in original.splitlines()
                   if " uses " in line or line.endswith("? " + P)]
        self.assertEqual(len(reduced), 5)
        expected = [(("Arius",), (), P, "supported"), (("325",), (), P, "opposed"),
                    (("Arius", "325"), (), P, "both")]
        for lines in (original.splitlines(), reduced):
            samples = dialogue.run(lines, quiet=True).samples
            self.assertEqual([s[:4] for s in samples if s[2] == P], expected)
        self.assertIn("\n".join(reduced), STUDY.read_text(encoding="utf-8"))
