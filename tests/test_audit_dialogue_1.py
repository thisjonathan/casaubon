"""Exercise the interactive prompt through rejection, recovery and EOF."""
from io import StringIO
import sys
import unittest
from unittest.mock import patch

from casaubon import dialogue


class Terminal(StringIO):
    def isatty(self):
        return True


TRIAL = """use 681
A uses 2014
A read will personal
A + created(word)
push
use none
A uses none
A read will natural
B ~ fusion
C uses 681 missing
A read will unknown
A&B ? god(icon)
C ? one will
D + god(icon)
E by title
B + fusion
A&B ? fusion
"""

OUTPUT = """Type 'use 431' then 'A ? theotokos(mary)'. Exit with Ctrl-D.
› Shared documents = 681
› A uses supplementary documents = 2014
› A reads will as personal from here on.
› BEFORE COMMITMENT  OPEN  created(word)
A commits to created(word).
› Supposition opened.
› Shared documents = none
› A uses supplementary documents = none
› A reads will as natural from here on.
› REPORTED  fusion  (no commitment)
› Unknown source missing. See --sources.
› Unknown reading. See --language.
› god argument 1 needs Person, got icon (Image).
› AMBIGUOUS  Choose a reading with NAME read will SENSE. will=natural → count(naturalwills,one) | will=personal → count(personalwills,one)
› ILL-TYPED  god argument 1 needs Person, got icon (Image).
› BLOCKED  title needs born(word,mary,human), god(word)
› BEFORE COMMITMENT  OPEN  fusion
B commits to fusion.
› SUPPORTED  fusion
  fusion  ←  B, turn 16
"""


class InteractiveDialogueTests(unittest.TestCase):
    def play(self, ending="", replies=""):
        # Keep the real session for inspection and let input() write each prompt.
        session = dialogue.Session()
        stdout, stderr = StringIO(), StringIO()
        with (patch.multiple(sys, stdin=Terminal(TRIAL + ending), stdout=stdout, stderr=stderr),
              patch.object(dialogue, "Session", return_value=session)):
            dialogue.main([])

        self.assertEqual(stderr.getvalue(), "")
        self.assertEqual(stdout.getvalue(), OUTPUT + replies + "› ")
        self.assertEqual(session.samples[:3], [
            (("681", "2014"), (), "created(word)", "open", "session line 4, A"),
            ((), (), "fusion", "open", "session line 16, B"),
            ((), ("created(word)", "fusion"), "fusion", "supported", "session line 17, A & B"),
        ])
        return session

    def test_eof_keeps_open_supposition(self):
        session = self.play()
        self.assertEqual(session.line, 17)
        self.assertEqual(len(session.samples), 3)
        self.assertEqual(len(session.stack), 1)
        self.assertEqual(session.books, ())
        self.assertEqual(session.voices, {
            "A": dialogue.Speaker((), {"will": "natural"}, {"created(word)": "A, turn 4"}),
            "B": dialogue.Speaker(claims={"fusion": "B, turn 16"}),
            "C": dialogue.Speaker(),
            "D": dialogue.Speaker(),
            "E": dialogue.Speaker(),
        })

    def test_pop_restores_original_context_and_keeps_history(self):
        session = self.play("pop\nA ? one will\n", """› Supposition discharged. Earlier context restored.
› SUPPORTED  count(personalwills,one)
  count(personalwills,one)  ←  2014 · §8, natural faculties and personal will
""")
        self.assertEqual(session.line, 19)
        self.assertEqual(session.stack, [])
        self.assertEqual(session.books, ("681",))
        self.assertEqual(session.voices, {
            "A": dialogue.Speaker(("2014",), {"will": "personal"}, {"created(word)": "A, turn 4"}),
        })
        self.assertEqual(session.samples[3:], [
            (("681", "2014"), ("created(word)",), "count(personalwills,one)", "supported",
             "session line 19, A"),
        ])
