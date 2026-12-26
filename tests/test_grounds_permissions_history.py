"""Separate the common reading of Augustine from permission to distribute it."""
import unittest

from casaubon.corpus import DOCS, RULES
from casaubon.registry import ROOT
from casaubon.standpoints import Reader, compare, grounds


class ProcessionPermissions(unittest.TestCase):
    def test_distributing_joint_origin(self):
        father, son = "proceeds(spirit,father)", "proceeds(spirit,word)"
        joint, sole = "jointorigin(spirit,father,word)", "soleorigin(spirit,father)"
        disputed = {"jointfather", "jointson"}
        augustine = set(DOCS["Augustine5"].claims)
        self.assertEqual(augustine, {joint, "count(principles,one)"})
        study = ROOT / "docs/studies/13-procession.md"
        self.assertTrue(study.is_file())
        paper = study.read_text(encoding="utf-8")
        for extra, lost in [(None, {father, son}), ("John1526", {son}), ("Quicumque", set())]:
            with self.subTest(extra=extra):
                grants = augustine.union(DOCS[extra].claims if extra else ())
                left = Reader(grants, RULES)
                right = Reader(grants, RULES.keys() - disputed)
                self.assertEqual(left.closure() - right.closure(), lost)
                self.assertLessEqual(right.closure(), left.closure())
                cells = ["Augustine5" + (f" + {extra}" if extra else "")]
                for sign, rule in [(father, "jointfather"), (son, "jointson")]:
                    routes = {Reader({joint}, {rule})}
                    if sign not in lost:
                        routes.add(Reader({sign}, set()))
                    self.assertEqual(grounds(grants, disputed, sign), routes)
                    verdict = "open" if sign in lost else "supported"
                    self.assertEqual(compare(left, right, sign), dict(
                        editor="supported", left="supported", right=verdict, shared=verdict))
                    cells.append(verdict.upper())
                for question in (sole, "count(principles,two)"):
                    self.assertEqual(compare(left, right, question),
                                     dict.fromkeys(("editor", "left", "right", "shared"), "opposed"))
                    cells.append("OPPOSED")
                self.assertIn("| " + " | ".join(cells) + " |", paper.splitlines())

        # The collective trial replaces both direct attributions with joint origin.
        collective = {"!created(spirit)", joint}
        pool = augustine | collective
        for sign in (father, son):
            self.assertEqual(compare(Reader(pool, RULES), Reader(pool, RULES.keys() - disputed),
                                     sign), dict(editor="supported", left="supported",
                                                 right="open", shared="open"))
