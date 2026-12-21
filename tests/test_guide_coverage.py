"""Follow the two opposed answers at Constantinople III to their sources."""
import re
import unittest

from casaubon import catalog, certify, coverage, dialogue, registry


class CoverageGuideTests(unittest.TestCase):
    def test_direct_and_derived_denials_without_excerpts(self):
        guide = registry.ROOT / "docs/coverage/README.md"
        sessions = registry.ROOT / "agda/Sessions.agda"
        self.assertTrue(guide.is_file())
        self.assertTrue(sessions.is_file())
        links = re.compile(r"\(\.\./\.\./agda/Sessions\.agda#L(\d+)-L(\d+)\)")
        lines = sessions.read_text(encoding="utf-8").splitlines()
        entries = guide.read_text(encoding="utf-8").splitlines()

        report = coverage.audit(registry.DOCS, catalog.load())
        council = next(doc for doc in report["documents"] if doc["key"] == "681")
        rows = {row["grant"]: row["excerpts"] for row in council["grants"]}
        known = dialogue.close(["681"])
        _, answers = certify.session_trace(dialogue.examples())
        for query, premise in (("opposition", "!opposition"),
                               ("count(naturalwills,one)", "count(naturalwills,two)")):
            with self.subTest(query=query):
                ranges = [span for entry in entries if f"`{premise}`" in entry
                          for span in links.findall(entry)]
                self.assertTrue(ranges, f"Missing certificate link for {premise}")
                excerpts = ["\n".join(lines[int(start) - 1:int(end)])
                            for start, end in ranges]
                answer, = [a for a in answers if a.note.startswith("07-wills/")
                           and a.documents == ("681",) and a.query == query]
                self.assertEqual(answer.verdict, "opposed")
                self.assertEqual(dialogue.status(known, query), answer.verdict)
                self.assertEqual(rows[premise], [])
                denial = dialogue.flip(query)
                self.assertEqual(denial in rows, denial == premise)
                steps = {step.name: step for step in answer.lemmas}
                root = steps[answer.right]
                self.assertEqual(root.literal, denial)
                leaf = root if denial == premise else steps[root.premises[0]]
                self.assertEqual((leaf.literal, leaf.grant), (premise, "read-681"))
                self.assertTrue(any(
                    f"{answer.name} = {answer.left} , {answer.right}" in block
                    and f"{root.name} = {root.constructor} " in block
                    and f"{leaf.name} = {leaf.constructor} {leaf.grant}" in block
                    for block in excerpts
                ), f"Missing proof and grant for {answer.note}")
