"""Exercise the campaign-wide override using local fixtures only."""

from test_evidence import StubRepo

from research_manager.fake import negative
from research_manager.store import parse


def experiment(question):
    return {"role": "experiment", "question": question, "accept": ["Count"], "why": "Different case"}


class Approvals(StubRepo):
    def batch(self, *options):
        return parse(self.cli("approve-all", "demo", "--json", *options))

    def test_depth_reconsideration_is_explicit_and_idempotent(self):
        self.add(dict(self.demo, limits={"max_depth": 1, "max_children": 1}))
        script = {
            "a/work": {"result": dict(negative(), followups=[experiment("child")])},
            "T002/work": {
                "result": dict(negative(), followups=[experiment("grandchild"), experiment("sibling")])
            },
        }
        self.cli("run", "demo", *self.script(script))
        self.assertEqual(
            [x["reason"] for x in self.db("SELECT reason FROM suggestions")],
            ["admitted", "depth limit", "depth limit"],
        )
        before = self.db("SELECT * FROM campaigns")
        events = self.db("SELECT * FROM events")
        self.assertEqual(self.batch("--extend-depth", "6")["queued"], ["T003"])
        self.assertEqual(self.db("SELECT * FROM events"), events)
        self.assertEqual(self.db("SELECT * FROM campaigns"), before)
        self.assertEqual(
            self.batch("--reckless", "--extend-depth", "6", "--exclude", "T002")["queued"], []
        )
        self.assertEqual(self.batch("--reckless", "--extend-depth", "6")["queued"], ["T003"])
        self.assertEqual(self.batch("--reckless", "--extend-depth", "6")["queued"], [])
        after = self.db("SELECT * FROM campaigns")[0]
        self.assertEqual(after["calls_reserved"], before[0]["calls_reserved"])
        self.assertEqual(after["deadline"], before[0]["deadline"])
        self.assertEqual(parse(after["limits"]), dict(parse(before[0]["limits"]), max_depth=6))
        self.assertEqual(self.show("T003")["parent"], "T002")
        self.assertEqual(self.show("T003")["depth"], 2)
        self.assertIn("fan-out limit", str(self.db("SELECT reason FROM suggestions")))
        self.cli("approve-all", "demo", "--extend-depth", "2", "--reckless", code=2)

    def test_preview_accept_then_separate_merge(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Second patch")
        c = dict(a, key="c", role="experiment", question="Human interpretation")
        self.launch(
            dict(self.patch, seeds=[a, b, c]),
            result_by_question={
                a["question"]: dict(
                    negative(), outcome="partial", question_for_owner="Missing compiler"
                ),
                c["question"]: dict(negative(), followups=[experiment("Test again")]),
            },
            by_question={
                a["question"]: {"new.py": "# first\n"},
                b["question"]: {"old.py": "# second\n"},
            },
            critic={"reproduction_status": "not_reproduced"},
        )
        before = self.db("SELECT * FROM events")
        preview = self.batch("--merge")
        self.assertEqual(list(preview["reviews"]), ["T001", "T002", "T003"])
        self.assertEqual(preview["patches"], ["T001", "T002"])
        self.assertEqual(preview["queued"], ["T004"])
        self.assertEqual(self.db("SELECT * FROM events"), before)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        result = self.batch("--reckless")
        self.assertEqual(result["queued"], preview["queued"])
        self.assertFalse(result["merged"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.show("T003")["state"], "accepted")
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 3)
        self.cli("integrate", "T001", "--fast-n-loose", code=3)
        result = self.batch("--reckless", "--merge")
        self.assertEqual(list(result["merged"]), ["T001", "T002"])
        self.assertEqual(self.git("rev-parse", "HEAD~2"), self.head)
        self.assertEqual(self.show()["integration"]["mode"], "reckless")
        self.assertFalse(self.batch("--merge", "--reckless")["merged"])
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 3)

    def test_safety_boundaries_and_campaign_isolation(self):
        self.launch(write={"new.py": "# first\n"}, critic={"unresolved": ["counterexample"]})
        self.add(dict(self.demo, id="other"))
        self.cli("run", "other")
        self.cli("approve-all", "demo", "--exclude", "T002", code=2)
        self.cli("approve-all", "demo", "--reck", code=2)
        self.cli("approve-all", "demo", "--dry-run", "--reckless", code=2)
        self.assertIn("T001", self.batch("--reckless", "--merge")["skipped"])
        self.assertFalse(self.db("SELECT 1 FROM decisions"))
        self.assertEqual(self.show("T002")["state"], "inbox")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_refutation_and_quarantine_are_not_missing_assessments(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Outside scope")
        self.launch(
            dict(self.patch, seeds=[a, b]),
            by_question={a["question"]: {"new.py": "# change\n"}, b["question"]: {"bad.py": "# out\n"}},
            critic={"verdict": "refuted"},
        )
        self.assertEqual(
            self.batch("--reckless", "--merge")["skipped"],
            {"T001": "substantive critic objection", "T002": "no completed author receipt"},
        )
        self.assertFalse(self.db("SELECT 1 FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_no_decisions_on_dirty_target_or_tampered_evidence(self):
        self.launch(write={"new.py": "# first\n"})
        (self.repo / "dirty").write_text("keep")
        self.cli("approve-all", "demo", "--merge", "--reckless", code=3)
        self.assertFalse(self.db("SELECT 1 FROM decisions"))
        self.db("UPDATE tasks SET packet='{}'")
        self.cli("approve-all", "demo", "--reckless", code=3)
        self.assertFalse(self.db("SELECT 1 FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
