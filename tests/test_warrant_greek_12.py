"""Eusebius, Against Marcellus 2.2.37–38, ed. Klostermann.

Greek from Open Greek and Latin, First1KGreek, CC BY-SA 4.0.
See sources/_texts/first1k/README.md.
"""
from pathlib import Path
import re
import unittest

from casaubon import patristics, plurals
from casaubon.explore import Model, enumerate_homomorphisms, product


def scene(rows, act, principal):
    """Forget the kind of act in R only. Keep both local predicates available."""
    facts = {"R": rows, "consults": set(), "exhorts": set()}
    if act:
        facts[act] = rows
    names = {} if principal is None else {"principal": principal}
    vertices = tuple(dict.fromkeys(x for row in rows for x in row))
    return Model(vertices, facts, names, {key: 2 for key in facts})


class InvitationTests(unittest.TestCase):
    def test_two_invitations(self):
        sections = patristics.read_edition("marcellus")[2]
        text = sections["2.2.38"]
        self.assertEqual([m.span() for m in re.finditer("ποιήσωμεν", text)],
                         [(679, 688), (836, 845)])
        workshop, pivot, creation = text.partition("οὕτως")
        self.assertTrue(pivot)
        self.assertIn("ἀνδριαντοποιὸς", workshop)
        self.assertIn("χαλκοῦ", workshop)
        self.assertTrue(workshop.rstrip().endswith(
            "πρὸς αὐτὸν ὡς πρὸς ἕτερον παρακελεύεται λέγων· "
            "ἄγε ποιήσωμεν, ἄγε πλάσωμεν ἀνδριάντα·"))
        self.assertIn("θεὸς τὸν ἔμψυχον ἐκ γῆς ἀνδριάντα", creation)
        self.assertIn("τῷ ἑαυτοῦ λόγῳ παρακελεύεται λέγων· »ποιήσωμεν ἄνθρωπον«",
                      creation)
        self.assertIn("πρὸς ὃν ὁ πατὴρ »ποιήσωμεν ἄνθρωπον«", sections["2.2.37"])

    def witnesses(self, left, right, *, loop=True, act=None):
        target = product(left, right)
        query = scene({("p", "p" if loop else "q")}, act,
                      "p" if target.names else None)
        result = enumerate_homomorphisms(query, target, limit=16)
        self.assertFalse(result.truncated)
        return {m["p" if loop else "q"] for m in result.maps}

    def test_principal_and_kind_of_act(self):
        hearts = plurals.heart_trials()
        shared = hearts["shared"].relations["consults"]
        separate = hearts["separate"].relations["consults"]
        divine = plurals.readings()["marcellus 2.2.37"].relations["addresses"]
        self.assertEqual(divine, {("Father", "Word")})
        # The artist addresses his reason about bronze. Vary only the
        # bearers of the divine roles in the invitation to make a human.
        workshop = {("artist", "artist")}
        both = workshop | divine
        free = self.witnesses(scene(shared, "consults", None),
                              scene(both, "exhorts", None))
        self.assertEqual(free, {("God", "artist")})

        heart = scene(shared, "consults", "God")
        distinct = scene(both, "exhorts", "Father")
        self.assertEqual(self.witnesses(heart, distinct), set())
        self.assertEqual(self.witnesses(heart, distinct, loop=False), {("God", "Word")})

        same = scene(workshop | {("Father", "Father")}, "exhorts", "Father")
        fixed = self.witnesses(heart, same)
        self.assertEqual(fixed, {("God", "Father")})
        adviser = scene(separate, "consults", "God")
        self.assertEqual(self.witnesses(adviser, same), set())
        self.assertEqual(self.witnesses(adviser, same, loop=False), {("heart", "Father")})

        artist = scene(workshop, "exhorts", "artist")
        self.assertEqual(self.witnesses(heart, artist), free)
        for other in (artist, same):
            for act in ("consults", "exhorts"):
                self.assertEqual(self.witnesses(heart, other, act=act), set())
        self.assertEqual(self.witnesses(heart, heart, act="consults"), {("God", "God")})
        self.assertEqual(self.witnesses(artist, artist, act="exhorts"), {("artist", "artist")})

        # Check that the essay identifies the two different witnesses.
        article = Path(__file__).resolve().parents[1] / "docs/history/divine-plurals.md"
        self.assertTrue(article.is_file())
        discussion = article.read_text(encoding="utf-8").partition(
            "### Does God consult someone else?")[2].split("\n#", 1)[0]
        for x, y in sorted(free | fixed):
            self.assertIn(f"({x}, {y})", discussion)
