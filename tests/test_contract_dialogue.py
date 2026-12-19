"""Check comparison of independently derived dialogue consequences."""
from contextlib import redirect_stdout
from io import StringIO
import unittest

from casaubon import dialogue


class DialogueContractTests(unittest.TestCase):
    def test_common_includes_conclusions_reached_by_different_rules(self):
        # Case 04 derives human suffering by passion in 431 and cross in Leo28.
        # Neither document grants it directly.
        output = StringIO()
        with redirect_stdout(output):
            dialogue.main(["--common", "431", "Leo28"])

        self.assertEqual(output.getvalue().strip(), "suffered(word,human)")
