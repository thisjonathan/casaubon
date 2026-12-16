"""Regression tests for the dialogue surface and its Agda translation."""
import unittest

from casaubon.dialogue import (Session, close, SEVEN, DOCS, clashes, status, typed, SortError,
                               examples, validate, elaborate, Ambiguous)
from casaubon.certify import kernel, sessions
from casaubon.registry import AGDA


class CouncilTests(unittest.TestCase):
    def test_registry(self):
        validate()
        self.assertFalse(clashes(close(SEVEN)))
        for code in DOCS:
            with self.subTest(code=code):
                self.assertFalse(clashes(close((code,))))

    def test_arius(self):
        self.assertIn("beforeages(word)", close(("Arius",)))
        self.assertEqual(status(close(("325",)), "priorabsence(word)"), "opposed")
        self.assertEqual(status(close(("325", "Arius")), "priorabsence(word)"), "both")
        self.assertEqual(status(close(("325", "Arius")), "count(natures,two)"), "open")

    def test_381_and_later(self):
        restricted = close(("381",))
        for p in ("soleorigin(spirit,father)", "proceeds(spirit,word)", "created(spirit)"):
            self.assertEqual(status(restricted, p), "open")
        self.assertIn("!created(spirit)", close(("382",)))
        self.assertIn("proceeds(spirit,word)", close(("1439",)))
        self.assertNotIn("count(principles,two)", close(("1439",)))

    def test_attributes(self):
        c, n = close(("431",)), close(("Nestorius",))
        self.assertIn("!suffered(word,divine)", set(c) & set(n))
        self.assertIn("suffered(word,human)", c)
        self.assertNotIn("suffered(father,human)", c)
        self.assertIn("!originates(mary,divine)", c)
        self.assertIn("theotokos(mary)", c)
        self.assertEqual(status(n, "count(subjects,two)"), "open")
        self.assertEqual(status(n, "theotokos(mary)"), "open")
        self.assertIn("christotokos(mary)", close(("1994",)))

    def test_same_string(self):
        s = Session()
        s.turn("use 362")
        self.assertIn("AMBIGUOUS", s.turn("A + one hypostasis")[0])
        self.assertFalse(s.voices["A"].claims)
        s.turn("A read hypostasis essence")
        s.turn("B read hypostasis person")
        self.assertIn("SUPPORTED", s.turn("A ? one hypostasis")[0])
        self.assertIn("OPPOSED", s.turn("B ? one hypostasis")[0])
        self.assertIn("SUPPORTED", s.turn("B ? three hypostases")[0])
        self.assertRaises(Ambiguous, elaborate, "one nature", {})
        self.assertEqual(elaborate("one nature", {"nature":"union"}), "united")
        self.assertEqual(elaborate("one nature", {"nature":"fusion"}), "fusion")
        self.assertEqual(status(close(("553",)), "united"), "supported")
        self.assertEqual(status(close(("553",)), "fusion"), "opposed")

    def test_wills(self):
        for p in ("count(naturalwills,one)", "count(operations,one)"):
            self.assertEqual(status(close(("451",)), p), "open")
            self.assertEqual(status(close(("681",)), p), "opposed")
        self.assertIn("concord", close(("681",)))
        self.assertEqual(status(close(("681",)), "count(personalwills,one)"), "open")
        self.assertEqual(status(close(("681","2014")), "count(personalwills,one)"), "supported")

    def test_representation(self):
        evidence = close(("787",))
        self.assertIn("honourreaches(icon,word)", evidence)
        self.assertIn("!permitted(latria,icon)", evidence)
        self.assertIn("permitted(veneration,icon)", evidence)
        self.assertRaises(SortError, typed, "sameperson(icon,word)")
        self.assertRaises(SortError, typed, "born(divine,mary,human)")
        self.assertRaises(SortError, typed, "permitted(latria)")
        self.assertRaises(SortError, typed, "unknown(word)")
        self.assertRaises(SortError, typed, "suffered(word,divine)xxx")

    def test_voice_reporting_denials_and_rollback(self):
        s = Session()
        s.turn("A ~ !fusion")
        s.turn("A + born(divine,mary,human)")
        self.assertFalse(s.voices["A"].claims)
        s.turn("A - fusion")
        s.turn("B + fusion")
        self.assertIn("BOTH", s.turn("A&B ? fusion")[0])
        self.assertIn("OPPOSED", s.turn("A ? fusion")[0])
        self.assertIn("SUPPORTED", s.turn("B ? fusion")[0])
        s.turn("push")
        s.turn("A uses 553")
        s.turn("push")
        s.turn("A read nature union")
        self.assertIn("SUPPORTED", s.turn("A ? one nature")[0])
        s.turn("pop")
        self.assertIn("AMBIGUOUS", s.turn("A ? one nature")[0])
        s.turn("pop")
        self.assertIn("OPEN", s.turn("A ? union")[0])
        self.assertRaises(ValueError,s.turn,"pop")

    def test_pooled_consequence(self):
        s = Session()
        s.turn("A + born(child,mary,human)")
        s.turn("B + god(word)")
        s.turn("B + sameperson(child,word)")
        for who in ("A","B"):
            self.assertIn("OPEN", s.turn(who + " ? theotokos(mary)")[0])
        self.assertIn("SUPPORTED",s.turn("A&B ? theotokos(mary)")[0])
        self.assertIn("BLOCKED",s.turn("B by title")[0])
        self.assertRaises(ValueError,s.turn,"A&B + fusion")

    def test_certificates(self):
        data = examples()
        self.assertGreaterEqual(len(data), 137)
        self.assertEqual({row[3] for row in data},{"supported","opposed","both","open"})
        folder = AGDA
        self.assertEqual((folder / "Councils.agda").read_text(encoding="utf-8"),kernel())
        self.assertEqual((folder / "Sessions.agda").read_text(encoding="utf-8"),sessions(data))
        bad = [(("325",),(), "created(word)", "supported", "forgery")]
        self.assertRaises(ValueError, sessions, bad)
        self.assertRaises(ValueError, sessions, [((),(), "created(divine)","open","wrong sort")])


if __name__ == "__main__":
    unittest.main()
