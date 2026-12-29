"""Eusebius, Against Marcellus 2.2.37, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
import unittest

from casaubon import patristics, plurals
from casaubon.registry import ROOT


class MarcellusExclusionTests(unittest.TestCase):
    def test_two_exclusions_in_one_extract(self):
        ref = "2.2.37"
        texts = patristics.read_edition("marcellus")[2]
        chain, = patristics.marcellus_quotation_chains(ref)
        opening, continuation = chain
        self.assertEqual(opening[0], "2.2.36")
        (a, b), = opening[3]
        self.assertEqual(texts[opening[0]][a:b], "(Nr. 52)")
        self.assertEqual(continuation, (ref, 0, 369, ()))

        qualified = "οὐκ ὄντος ἑτέρου θεοῦ τοῦ συμπλάττειν αὐτῷ δυναμένου"
        broader = "πλὴν ἐμοῦ θεὸς ἕτερος οὐκ ἔστιν"
        self.assertEqual(texts[ref][129:181], qualified)
        self.assertEqual(texts[ref][243:274], broader)
        marked = patristics.punctuation_spans("marcellus", ref, guillemets=True)
        self.assertFalse(any(a < 181 and 129 < b for a, b in marked))
        self.assertIn((207, 274), marked)

        article = ROOT / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        section = article.read_text(encoding="utf-8").partition(
            "## The sculptor’s self-address")[2].split("\n#", 1)[0]
        paragraphs = [" ".join(p.split()) for p in section.split("\n\n")]
        comparison = next((p for p in paragraphs if qualified in p), "")
        for phrase in (broader, "capable of fashioning", "besides me there is no other god",
                       "without qualification", "could not help"):
            self.assertIn(phrase, comparison)

    def test_address_without_ability(self):
        scene = plurals.readings()["marcellus 2.2.37"]
        self.assertEqual({k: v for k, v in scene.relations.items() if v}, {
            "addresses": {("Father", "Word")},
            "joint": {("Father", "Word", "human")},
        })

        # Vary the classification of the same addressee. Actual work
        # entails ability. For the control retain only the address and
        # independently stipulate inability.
        def permitted(able):
            choices = (False, True)  # counts as another god
            narrow = {god for god in choices if not (god and able)}
            broad = {god for god in choices if not god}
            return narrow, broad

        self.assertEqual(permitted(able=True), ({False}, {False}))
        self.assertEqual(permitted(able=False), ({False, True}, {False}))
