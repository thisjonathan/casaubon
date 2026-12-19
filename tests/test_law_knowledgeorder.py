import unittest
from pathlib import Path

from casaubon.dialogue import close, run


class GrantInclusionTests(unittest.TestCase):
    def test_nested_document_proof_survives_local_denial(self):
        root = Path(__file__).resolve().parents[1]
        module = root / "agda" / "KnowledgeOrder.agda"
        self.assertTrue(module.is_file())
        source = module.read_text(encoding="utf-8")
        for name in ("transport", "status-monotone-inclusion", "transport-title"):
            self.assertRegex(source, rf"(?m)^ *{name} :")

        guide = root / "docs" / "laws" / "KnowledgeOrder.md"
        self.assertTrue(guide.is_file())
        _, fence, tail = guide.read_text(encoding="utf-8").partition("```text\n")
        self.assertTrue(fence)
        trial, end, _ = tail.partition("```")
        self.assertTrue(end)
        samples = run(trial.splitlines(), quiet=True).samples
        title = "theotokos(mary)"
        denial = "!" + title
        self.assertEqual([row[:4] for row in samples], [
            (("431",), (), title, "supported"),
            (("431",), (), denial, "opposed"),
            (("431",), (denial,), title, "both"),
            (("431",), (denial,), title, "both"),
        ])
        before = close(("431",))
        after = close(("431",), {denial: "A"})
        self.assertEqual(set(after), set(before) | {denial})
        self.assertEqual(after[title].origin.split()[0], "title")
        self.assertEqual(after[title].premises[0].origin.split()[0], "birth")
