"""Replay the offline trial inputs independently of the browser."""
import unittest

from casaubon import atlas, dialogue
from casaubon.corpus import RULES
from tests.test_atlas import snapshot


class AtlasLocalTests(unittest.TestCase):
    def test_trial_inputs_and_published_answers(self):
        page = atlas.render()
        data = snapshot(page)
        self.assertIn("trial", data)
        trial = data["trial"]
        atoms = sorted({q["formula"] for q in data["questions"] if "formula" in q})
        self.assertEqual(trial["choices"], [p for a in atoms for p in (a, "!" + a)])
        self.assertNotIn("suffered(icon,human)", trial["choices"])
        self.assertEqual([data["rules"][p][i]["name"] for p, i in trial["steps"]],
                         list(RULES))
        for key, doc in data["documents"].items():
            published = dialogue.close([key])
            self.assertEqual(doc["statuses"], {
                p: dialogue.status(published, p).upper() for p in atoms})
        for label in ("Hypothetical grant", "Changed answers", "Reset trial"):
            self.assertIn(label, page)

    def test_joint_premises_conflict_and_reset(self):
        data = snapshot(atlas.render())
        self.assertIn("trial", data)
        doc = data["documents"]["Nestorius"]
        target = "suffered(word,human)"
        identity, child = "sameperson(child,word)", "suffered(child,human)"
        for grants, expected in [
            ([identity], "OPEN"),
            ([identity, child], "SUPPORTED"),
            ([identity, child, "!" + target], "BOTH"),
            (["!" + target], "OPPOSED"),
            ([], "OPEN"),
        ]:
            with self.subTest(grants=grants):
                known = set(doc["grants"])
                for grant in grants:
                    self.assertIn(grant, data["trial"]["choices"])
                    known.add(grant)
                while True:
                    before = len(known)
                    for p, i in data["trial"]["steps"]:
                        if known.issuperset(data["rules"][p][i]["premises"]):
                            known.add(p)
                    if len(known) == before:
                        break
                reference = dialogue.close(["Nestorius"], dict.fromkeys(grants, "trial"))
                self.assertEqual(known, set(reference))
                self.assertEqual(dialogue.status(known, target).upper(), expected)
                self.assertEqual(doc["statuses"][target], "OPEN")
                self.assertNotIn(identity, doc["grants"])
