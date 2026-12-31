"""Can the Spirit clause preserve the answers while losing the Son article?"""
import re
import unittest

from casaubon import catalog, crosswalk, dialogue
from casaubon.registry import DOCS, ROOT, get_case


ESSENCE = "sameessence(word,father)"


def questions(lines):
    return [move.samples[0][2:4] for move in dialogue.iter_history(lines)
            if move.op == "?"]


class ConstantinopleSpiritTests(unittest.TestCase):
    def setUp(self):
        entries = {entry.id: entry for entry in catalog.load()}
        self.assertIn("constantinople-spirit", entries)
        entry = entries["constantinople-spirit"]
        self.assertEqual(entry.document, "381")
        self.assertCountEqual(entry.grants, ["proceeds(spirit,father)", "coworship(spirit)"])
        self.local = dict.fromkeys(entry.grants, entry.id)

    def test_signed_losses_and_exclusive_reading(self):
        excerpt = set(dialogue.close(local=self.local))
        self.assertEqual(excerpt, set(self.local))
        full = set(dialogue.close(docs=("381",)))
        self.assertEqual(full - excerpt, {
            "begotten(word,father)", "!created(word)", ESSENCE, "beforeages(word)", "god(word)",
        })
        self.assertLess(excerpt, full)

        sole = "soleorigin(spirit,father)"
        trial = dialogue.close(local={**self.local, sole: "trial"})
        self.assertEqual(set(trial) - excerpt, {
            sole, "!proceeds(spirit,word)", "!jointorigin(spirit,father,word)",
        })
        self.assertEqual(dialogue.status(trial, "created(spirit)"), "open")

    def test_letter_masks_only_the_shared_essence_answer(self):
        lines = get_case("03").path.read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines.count("use 381"), 1)
        self.assertEqual(lines.count("A uses 382"), 1)
        restricted = lines.copy()
        start = lines.index("use 381")
        restricted[start:start + 1] = ["use none", *(f"A + {p}" for p in self.local)]
        original = questions(lines)
        self.assertEqual([status for _, status in original], [
            "supported", "open", "supported", "open", "open",
            "opposed", "opposed", "supported", "opposed",
        ])
        self.assertEqual(questions(restricted), original)

        # Without an identified subject neither excerpt link is available.
        unidentified = lines.copy()
        unidentified[start] = "use none"
        changes = [(query, old, new) for (query, old), (_, new) in
                   zip(original, questions(unidentified), strict=True) if old != new]
        self.assertEqual(changes, [
            ("coworship(spirit)", "supported", "open"),
            ("proceeds(spirit,father)", "supported", "open"),
        ])

        lines.remove("A uses 382")
        restricted.remove("A uses 382")
        differences = [(a, b) for a, b in zip(questions(lines), questions(restricted), strict=True)
                       if a != b]
        self.assertEqual(differences, [((ESSENCE, "supported"), (ESSENCE, "open"))])

    def test_answer_22_and_independent_letter(self):
        rows = crosswalk.build("03")["rows"]
        answer, = [a for row in rows for a in row["answers"] if a["name"] == "answer-22"]
        self.assertEqual((answer["query"], answer["verdict"]), (ESSENCE, "supported"))
        root, = [s for s in answer["lemmas"] if s["name"] == answer["left"]]
        self.assertEqual((root["document"], root["constructor"]), ("381", "from-381-3"))
        self.assertEqual([s["document"] for s in root["unused_alternatives"]], ["382"])
        self.assertEqual(questions(["use 382", f"A ? {ESSENCE}"]), [(ESSENCE, "supported")])

    def test_reduced_dialogue_in_study(self):
        study = ROOT / "docs/research/catalog-sufficiency.md"
        self.assertTrue(study.is_file())
        blocks = re.findall(r"^```plaintext\n(.*?)^```$", study.read_text(encoding="utf-8"),
                            re.MULTILINE | re.DOTALL)
        trials = [block.splitlines() for block in blocks if ESSENCE in block]
        self.assertEqual(len(trials), 1)
        moves = list(dialogue.iter_history(trials[0]))
        self.assertEqual([m.op for m in moves], ["use", "+", "+", "?", "uses", "?"])
        for move, docs, verdict in [(moves[3], (), "open"), (moves[5], ("382",), "supported")]:
            books, grants, query, status = move.samples[0][:4]
            self.assertCountEqual(grants, self.local)
            self.assertEqual((books, query, status), (docs, ESSENCE, verdict))
            self.assertEqual(move.text.partition("#")[2].strip(), verdict.upper())
        self.assertEqual(questions(["use 381", f"A ? {ESSENCE}"]), [(ESSENCE, "supported")])

    def test_letter_ties_for_one_answer_but_only_son_recovers_all_seven(self):
        son = ("381", "Exposition of the 150, Son")
        letter = ("382", "Letter to the western bishops, confession of the Trinity")
        grants = DOCS["381"].claims
        self.assertEqual(len(grants), 7)
        pooled = dialogue.close(("382",), local=self.local)
        missing = grants.keys() - pooled.keys()
        self.assertEqual(missing, {
            "begotten(word,father)", "!created(word)", "beforeages(word)", "god(word)",
        })
        for sign in missing:
            self.assertEqual(dialogue.status(pooled, sign), "open", sign)
        restore = crosswalk.minimum_joint_passage_additions
        self.assertEqual(restore(self.local, docs=("381",)), ((),))
        self.assertEqual(restore((ESSENCE,), docs=("381", "382")), ((son,), (letter,)))
        for docs in (("381",), ("381", "382")):
            self.assertEqual(restore(grants, docs=docs), ((son,),))
