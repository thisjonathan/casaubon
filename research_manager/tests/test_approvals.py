"""Exercise the campaign-wide override using local fixtures only."""

from pathlib import Path

from test_evidence import StubRepo

from research_manager import policy
from research_manager.fake import negative
from research_manager.store import encode, parse


def experiment(question):
    return {"role": "experiment", "question": question, "accept": ["Count"], "why": "Different case"}


class Approvals(StubRepo):
    def batch(self, *options):
        return parse(self.cli("approve-all", "demo", "--json", *options))

    def test_mixed_report_reissues_only_computations_and_preserves_original(self):
        report = negative()
        fact = report["claims"][0]
        report["claims"].append(
            dict(fact, kind="interpretation", statement="An editorial preference")
        )
        report["followups"] = [experiment("Count again?")]
        self.launch(self.demo, result=report, critic={"criteria_basis": "human_judgment"})
        old = self.show()
        self.assertEqual(old["reason"], "human assessment required")
        preview = self.batch()
        self.assertEqual(preview["reviews"]["T001"]["accepted_kind"], "computation")
        self.assertEqual(preview["queued"], ["T002"])
        self.assertEqual(self.show()["digest"], old["digest"])
        self.assertFalse(self.batch("--reckless", "--exclude", "T001")["reviews"])
        Path(self.env["FAKE"]).write_text(encode({"result": negative()}))
        run = parse(self.cli("run", "demo", "--auto-revise", "--json"))
        self.assertEqual(run["calls"], 2)  # Only the child and its critic.
        t = self.show()
        self.assertEqual((t["state"], t["revision"]), ("accepted", 2))
        self.assertEqual(t["packet"]["evidence"]["previous_digest"], old["digest"])
        self.assertEqual(t["decisions"][0]["packet_digest"], t["digest"])
        self.assertEqual(
            self.db("SELECT digest FROM packets WHERE revision=1 AND task='T001'")[0]["digest"],
            old["digest"],
        )
        edge = self.db("SELECT * FROM dependencies")[0]
        self.assertEqual((edge["required_revision"], edge["evidence_hash"]), (2, t["digest"]))
        prompt = (self.state / "evidence/3/prompt").read_text()
        prior = parse(prompt.splitlines()[-1])["prior"][0]["evidence"]
        self.assertEqual(prior["accepted_claims"], [fact])
        self.assertNotIn("An editorial preference", prompt)
        self.assertFalse(self.batch()["reviews"])

    def test_incomplete_experiment_retry_and_owner_question(self):
        seed = self.demo["seeds"][0]
        owner = dict(seed, key="b", question="Can the environment support this?")
        partial = dict(negative(), outcome="partial", limitations=["Missing last case"])
        self.launch(
            dict(self.demo, seeds=[seed, owner]),
            result=partial,
            result_by_question={
                owner["question"]: dict(partial, question_for_owner="Provide runtime?")
            },
        )
        batch = self.batch("--reckless")
        self.assertEqual(batch["revisions"]["T001"]["reason"], "partial")
        self.assertIn("T002", batch["skipped"])
        self.assertFalse(batch["reviews"])
        self.assertIn("Missing last case", self.show()["decisions"][0]["note"])
        Path(self.env["FAKE"]).write_text(encode({"result": negative()}))
        run = parse(self.cli("run", "demo", "--auto-revise", "--json"))
        self.assertEqual(run["by_purpose"], {"work": 1, "critic": 1})
        self.assertEqual(self.show()["state"], "accepted")
        self.assertEqual(self.show("T002")["state"], "inbox")

    def test_mixed_report_requires_complete_independent_review_and_no_deferral(self):
        report = negative()
        report["claims"].append(dict(report["claims"][0], kind="interpretation"))
        seed = self.demo["seeds"][0]
        more = dict(seed, key="b", question="Two requirements?", accept=["First", "Second"])
        self.launch(
            dict(self.demo, seeds=[seed, more]),
            result=report,
            critic={"criteria_basis": "human_judgment", "observed": ["Counted"]},
        )
        self.cli("decide", "T001", "defer", "--revision", "1", "--note", "Revisit")
        self.cli("run", "demo", "--auto-revise")
        result = self.batch("--reckless")
        self.assertEqual(set(result["skipped"]), {"T001", "T002"})
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.show("T002")["revision"], 1)

    def test_repeated_partial_stops_without_bulk_acceptance(self):
        self.launch(self.demo, result=dict(negative(), outcome="partial"))
        run = parse(self.cli("run", "demo", "--auto-revise", "--json"))
        self.assertEqual(run["calls"], 2)
        self.assertEqual(self.batch("--reckless")["skipped"]["T001"], "automatic revision limit")
        self.assertEqual(self.show()["state"], "inbox")

    def test_only_declared_artifact_whitespace_is_retryable(self):
        seed = dict(self.demo["seeds"][0], role="experiment")
        bad = dict(seed, key="b", question="Outside the tree?")
        report = dict(negative(), artifacts=["result"])
        claim = report["claims"][0]
        self.launch(
            dict(self.demo, seeds=[seed, bad]),
            write={".rmgr-scratch/result": "old evidence"},
            result=dict(report, claims=[dict(claim, evidence=[" .rmgr-scratch/result#1"])]),
            result_by_question={
                bad["question"]: dict(report, claims=[dict(claim, evidence=[" ../result"])])
            },
        )
        self.assertEqual(self.show()["reason"], "quarantine")
        preview = self.batch()
        self.assertEqual(preview["revisions"]["T001"]["reason"], "citation typo")
        self.assertIn("T002", preview["skipped"])
        Path(self.env["FAKE"]).write_text(encode({"result": negative()}))
        run = parse(self.cli("run", "demo", "--auto-revise", "--json"))
        self.assertEqual(run["by_purpose"], {"work": 1, "critic": 1})
        context = parse((self.state / "evidence/3/prompt").read_text().splitlines()[-1])
        self.assertEqual(context["previous"], [])
        self.assertNotIn("previous_patch", context)
        self.assertEqual(self.show()["state"], "accepted")
        self.assertEqual(self.show("T002")["reason"], "quarantine")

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

    def test_refutation_requeued_without_approval_and_quarantine_skipped(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Outside scope")
        self.launch(
            dict(self.patch, seeds=[a, b]),
            by_question={
                a["question"]: {"new.py": "# change\n"},
                b["question"]: {"bad.py": "# out\n"},
            },
            critic={"verdict": "refuted"},
        )
        original = self.show()
        events = self.db("SELECT * FROM events")
        expected = {"T001": {"revision": 1, "verdict": "refuted", "round": 1}}
        self.assertEqual(self.batch("--merge")["revisions"], expected)
        self.assertEqual(events, self.db("SELECT * FROM events"))
        self.assertFalse(self.batch("--reckless", "--exclude", "T001")["revisions"])
        self.assertFalse(self.db("SELECT 1 FROM decisions"))
        result = self.batch("--reckless", "--merge")
        self.assertEqual(result["skipped"], {"T002": "no completed author receipt"})
        self.assertEqual(result["revisions"], expected)
        self.assertFalse(result["reviews"] or result["merged"] or result["patches"])
        t = self.show()
        self.assertEqual((t["state"], t["revision"], t["candidate_oid"]), ("queued", 2, None))
        self.assertEqual(t["budget"]["spent"], original["budget"]["spent"])
        self.assertEqual(t["decisions"][0]["action"], "revise")
        self.assertEqual(t["decisions"][0]["packet_digest"], original["digest"])
        self.assertIn("Limited data", t["decisions"][0]["note"])
        self.assertFalse(self.batch("--reckless")["revisions"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_auto_revise_repeated_rejection_stops_even_after_restart(self):
        self.add(self.patch)
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "write": {"new.py": "# failed proposal\n"},
                    "critic": {"verdict": "challenge", "unresolved": ["Wrong count"]},
                }
            )
        )
        run = parse(self.cli("run", "demo", "--worker", "codex", "--auto-revise", "--json"))
        self.assertTrue(run["auto_revise"])
        self.assertEqual(run["revisions"], [{"id": "T001", "revision": i} for i in (1, 2)])
        self.assertEqual(run["by_purpose"], {"work": 3, "critic": 3})
        self.assertIn("2 sent back for correction", self.cli("summary", "demo"))
        self.assertIn("auto-revise", self.cli("log", "demo"))
        self.assertIn("automatic revision limit", self.cli("monitor", "demo", "--once"))
        self.assertEqual(
            parse(self.cli("monitor", "demo", "--json"))["automatic_revisions"], {"T001": 2}
        )
        self.assertEqual(self.batch("--reckless")["skipped"]["T001"], "automatic revision limit")
        self.assertEqual(parse(self.cli("run", "demo", "--auto-revise", "--json"))["calls"], 0)
        t = self.show()
        self.assertEqual((t["revision"], t["state"]), (3, "inbox"))
        self.assertTrue(all(d["author"] == policy.AUTO_REVISER for d in t["decisions"]))
        self.assertIn("Wrong count", t["decisions"][0]["note"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_auto_revise_respects_deferral_pause_budget_and_scope(self):
        step = {"write": {"new.py": "# patch\n"}, "critic": {"verdict": "refuted"}}
        self.launch(**step)
        self.launch(dict(self.patch, id="other"), **step)
        self.cli("pause", "demo")
        self.assertFalse(self.batch("--reckless")["revisions"])
        self.cli("resume", "demo")
        self.cli("decide", "T001", "defer", "--revision", "1", "--note", "Hold")
        self.assertFalse(self.batch("--reckless")["revisions"])
        self.assertEqual(parse(self.cli("run", "demo", "--auto-revise", "--json"))["calls"], 0)
        self.assertEqual(self.show("T002")["revision"], 1)
        limited = parse(self.cli("run", "other", "--auto-revise", "--max-calls", "3", "--json"))
        self.assertEqual(limited["calls"], 0)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.show("T002")["state"], "inbox")

    def test_auto_revise_never_revises_research_or_ambiguous_assessments(self):
        self.launch(self.demo, critic={"verdict": "refuted"})
        self.assertFalse(self.batch("--reckless")["revisions"])
        self.assertEqual(self.show()["state"], "inbox")
        for i, critic in enumerate(({"verdict": "inconclusive"}, {"unresolved": ["unclear"]})):
            self.launch(
                dict(self.patch, id=f"other{i}"), write={"new.py": "# patch\n"}, critic=critic
            )
            self.cli("run", f"other{i}", "--auto-revise")
        self.assertFalse(self.db("SELECT * FROM decisions"))

    def test_reckless_reserves_room_for_one_pair_and_shares_the_runner_limit(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Another rejected patch")
        self.launch(
            dict(self.patch, seeds=[a, b], limits={"calls": 8}),
            write={"new.py": "# rejected\n"},
            critic={"verdict": "refuted"},
        )
        result = self.batch("--reckless", "--exclude", "T002")
        self.assertEqual(list(result["revisions"]), ["T001"])
        # The extra pair belongs to T001. T002 stays explicitly deferred.
        self.cli("decide", "T002", "defer", "--revision", "1", "--note", "Inspect")
        run = parse(self.cli("run", "demo", "--auto-revise", "--json"))
        self.assertEqual(run["revisions"], [{"id": "T001", "revision": 2}])
        self.assertEqual(run["calls"], 4)
        self.assertEqual(self.show()["state"], "inbox")
        self.assertEqual(self.show("T002")["revision"], 1)
        self.assertEqual(self.batch()["skipped"]["T001"], "automatic revision limit")

    def test_reckless_batch_does_not_overbook_the_remaining_pair(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Another rejected patch")
        self.launch(
            dict(self.patch, seeds=[a, b], limits={"calls": 6}),
            write={"new.py": "# rejected\n"},
            critic={"verdict": "refuted"},
        )
        result = self.batch("--reckless")
        self.assertEqual(list(result["revisions"]), ["T001"])
        self.assertIn("insufficient calls", result["skipped"]["T002"])
        self.assertFalse(self.batch("--reckless")["revisions"])
        self.assertEqual(self.show("T002")["state"], "inbox")
        self.assertEqual(self.show()["budget"]["spent"], 4)

    def test_requeued_patch_requires_a_fresh_review_even_under_bulk_approval(self):
        self.launch(write={"new.py": "# bad\n"}, critic={"verdict": "refuted"})
        self.batch("--reckless")
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": dict(
                        negative(), outcome="partial", question_for_owner="Please check"
                    ),
                    "write": {"new.py": "# still incomplete\n"},
                }
            )
        )
        self.cli("run", "demo")
        result = self.batch("--reckless", "--merge")
        self.assertIn("T001", result["skipped"])
        self.assertEqual(self.show()["state"], "inbox")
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
