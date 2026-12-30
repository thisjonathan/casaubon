"""When does leaving Mary's title to inference cost a common proof?"""
import unittest

from casaubon import supports
from casaubon.corpus import DOCS
from casaubon.theory import closure


class EphesusGrantTests(unittest.TestCase):
    def test_title_and_identity(self):
        losses = getattr(supports, "trial_grant_losses", None)
        self.assertTrue(callable(losses), "Missing trial_grant_losses")
        letter = set(DOCS["431"].claims)
        title = "theotokos(mary)"
        birth = "born(word,mary,human)"
        identity = "sameperson(child,word)"
        self.assertTrue(letter.isdisjoint({title, birth}))
        self.assertEqual(len(closure(letter)), 14)
        chalcedon = set(DOCS["451"].claims)
        for extra, changed in [
            (set(), {"1994", "553", "681", "Gregory101"}),
            ({birth}, {"681", "Gregory101"}),
        ]:
            with self.subTest(extra=extra):
                reduced = letter | extra
                full = reduced | {title}
                self.assertEqual(closure(full), closure(reduced))
                self.assertEqual(closure(reduced), closure(letter))
                common = closure(reduced & chalcedon)
                self.assertIn(title, common)
                self.assertEqual(closure(full & chalcedon), common)
                self.assertEqual(losses("431", title, grants=full), {
                    "local": set(), "conclusions": {},
                    "grounds": {key: {title} for key in changed},
                })
                self.assertEqual(full, reduced | {title})

        report = losses("431", identity, grants=letter)
        self.assertEqual(report["local"], {
            identity, birth, title, "suffered(word,human)",
        })
        self.assertEqual(report["conclusions"]["451"], {identity, birth, title})
        self.assertEqual(report["grounds"]["451"], {identity, birth, title})
        self.assertEqual(report["grounds"]["553"], {identity})
        self.assertEqual(losses("431", title, grants=[title])["local"], {title})
        with self.assertRaises(ValueError):
            losses("431", title, grants=letter)
        self.assertEqual(set(DOCS["431"].claims), letter)
