"""Campaign integrations and implementation proposals in disposable repositories."""

from pathlib import Path

from test_evidence import StubRepo

from research_manager.fake import answer, negative
from research_manager.store import encode, parse

ROLL = "--rolling-head"
CHILDREN = "--implementation-followups"
LAND = "--fast-n-loose"


def proposal(question, role="implement"):
    return {"role": role, "question": question, "why": "A new case", "accept": ["Cover this case"]}


class Rolling(StubRepo):
    def run_campaign(self, *options, cid="demo", **info):
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), **info}))
        return parse(self.cli("run", cid, "--worker", "codex", "--jobs", "1", "--json", *options))

    def test_integration_reaches_ready_work_and_implementation_children(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Independent second patch")
        pinned = dict(a, role="experiment", key="c", question="Repeat a", depends_on=["a"])
        self.add(dict(self.patch, seeds=[a, b, pinned]))
        run = self.run_campaign(
            LAND,
            ROLL,
            CHILDREN,
            by_question={
                a["question"]: {"new.py": "first = 1\n"},
                b["question"]: {"old.py": "second = 2\n"},
                "Extend a": {"tests/test_extension.py": "# third\n"},
            },
            result_by_question={a["question"]: dict(negative(), followups=[proposal("Extend a")])},
        )
        self.assertEqual(list(run["integrated"]), ["T001", "T002", "T004"])
        a, b, pinned, child = (self.show(f"T00{i}") for i in range(1, 5))
        self.assertEqual(b["base_oid"], run["integrated"]["T001"])
        self.assertEqual(pinned["base_oid"], a["candidate_oid"])
        self.assertEqual(child["base_oid"], run["integrated"]["T002"])
        self.assertEqual(child["parent"], "T001")
        self.assertCountEqual(parse(child["scope"]), self.patch["paths"])
        self.assertEqual(self.git("show", "HEAD:old.py"), "second = 2")
        self.assertEqual(self.git("show", "HEAD:new.py"), "first = 1")
        for task in (a, b, child):
            work, critic = task["attempts"]
            self.assertEqual(work["base_oid"], task["base_oid"])
            self.assertEqual(critic["base_oid"], task["candidate_oid"])
            self.assertEqual(parse(task["dedupe_key"])[0], task["base_oid"])
        self.assertTrue(run["rolling_head"] and run["implementation_followups"])
        self.assertIn("rolling HEAD", self.cli("log", "demo"))

    def test_defaults_preserve_snapshots_and_authority(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", role="research", question="Independent investigation")
        self.add(dict(self.patch, seeds=[a, b]))
        self.run_campaign(
            LAND,
            by_question={a["question"]: {"new.py": "first = 1\n"}},
            result_by_question={a["question"]: dict(negative(), followups=[proposal("Extend a")])},
        )
        self.assertEqual(self.show("T002")["base_oid"], self.head)
        self.assertEqual(self.db("SELECT reason FROM suggestions"), [{"reason": "requires authority"}])
        self.assertFalse(self.db("SELECT 1 FROM tasks WHERE parent IS NOT NULL"))

    def test_seed_paths_bound_author_critic_and_followups(self):
        paths = ["new.py", "tests/test_seed.py"]
        self.patch["seeds"][0]["paths"] = paths
        self.pending_patch()
        self.assertEqual(parse(self.show("T002")["scope"]), paths)
        for aid in (1, 2):
            prompt = parse((self.state / "evidence" / str(aid) / "prompt").read_text().splitlines()[-1])
            self.assertEqual(prompt["allowed_edits"], paths if aid == 1 else [])
            self.assertCountEqual(prompt["implementation_followup_paths"], paths)

    def pending_patch(self):
        self.add(self.patch)
        self.run_campaign(
            CHILDREN,
            write={"new.py": "# parent\n"},
            result=dict(negative(), followups=[proposal("Extend")]),
        )
        self.assertEqual(self.show()["state"], "inbox")
        self.assertFalse(self.db("SELECT 1 FROM tasks WHERE parent IS NOT NULL"))
        self.cli("integrate", "T001", LAND)
        self.assertEqual(self.show("T002")["state"], "queued")
        return self.git("rev-parse", "HEAD")

    def test_restart_uses_recorded_integration_without_reauthorizing_new_proposals(self):
        landed = self.pending_patch()
        run = self.run_campaign(
            ROLL,
            LAND,
            write={"old.py": "# child\n"},
            result=dict(negative(), followups=[proposal("Still more")]),
        )
        self.assertEqual(self.show("T002")["base_oid"], landed)
        self.assertEqual(run["campaign_calls"], 4)
        self.assertFalse(run["implementation_followups"])
        self.assertEqual(run["declined"], {"requires authority": 1})
        self.assertEqual(self.git("rev-parse", "HEAD^"), landed)

    def test_external_commit_pauses_before_spending_or_changing_base(self):
        self.pending_patch()
        old = self.show("T002")["base_oid"]
        self.git("commit", "--allow-empty", "-qm", "outside campaign")
        run = self.run_campaign(ROLL, LAND)
        self.assertEqual(run["calls"], 0)
        self.assertIn("outside the campaign", run["stop_reason"])
        self.assertEqual(self.show("T002")["base_oid"], old)

    def test_revision_keeps_first_snapshot(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Working patch")
        self.add(dict(self.patch, seeds=[a, b]))
        self.run_campaign(
            LAND,
            ROLL,
            by_question={b["question"]: {"old.py": "# sibling\n"}},
            result_by_question={a["question"]: dict(negative(), outcome="partial")},
        )
        self.assertNotEqual(self.git("rev-parse", "HEAD"), self.head)
        self.cli("decide", "T001", "revise", "--revision", "1", "--note", "Complete the evidence")
        self.run_campaign(ROLL, write={"new.py": "# revised\n"})
        revision = self.show("T001")
        self.assertEqual(revision["revision"], 2)
        self.assertEqual(revision["base_oid"], self.head)
        self.assertEqual(revision["attempts"][1]["base_oid"], self.head)

    def test_investigation_proposes_patch_and_ordinary_followup_tracks_head(self):
        a = dict(self.demo["seeds"][0], priority=90)
        b = dict(a, role="implement", key="b", question="An independent patch", priority=89)
        self.add(dict(self.patch, seeds=[a, b]))
        self.run_campaign(
            ROLL,
            CHILDREN,
            LAND,
            by_question={b["question"]: {"old.py": "# first\n"}, "Fix": {"new.py": "# second\n"}},
            result_by_question={
                a["question"]: dict(
                    negative(), followups=[proposal("Fix"), proposal("Probe", "experiment")]
                )
            },
        )
        self.assertEqual(self.show()["state"], "accepted")
        self.assertEqual(self.show("T003")["base_oid"], self.git("rev-parse", "HEAD^"))
        self.assertEqual(self.show("T004")["base_oid"], self.git("rev-parse", "HEAD"))
        self.assertEqual(parse(self.show("T004")["scope"]), [])
        for aid in (1, 2):
            prompt = parse((self.state / "evidence" / str(aid) / "prompt").read_text().splitlines()[-1])
            self.assertEqual(prompt["allowed_edits"], [])
            self.assertEqual(prompt["implementation_followup_paths"], self.patch["paths"])

    def test_critic_proposal_requires_patch_campaign_and_review_still_applies(self):
        self.add()
        self.cli("run", "demo", CHILDREN, code=2)
        self.assertFalse(self.db("SELECT 1 FROM attempts"))
        self.add(dict(self.patch, id="p", seeds=self.demo["seeds"], limits={"max_depth": 1}))
        self.run_campaign(
            CHILDREN,
            cid="p",
            critic={"followups": [proposal("Fix")]},
            by_question={"Fix": {"new.py": "# candidate\n"}},
        )
        self.assertEqual(self.show("T002")["state"], "accepted")
        self.assertEqual(self.show("T003")["state"], "inbox")
        self.assertEqual(self.show("T003")["role"], "implement")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.cli("integrate", "T003", LAND)
        self.assertIn("depth limit", str(self.db("SELECT reason FROM suggestions")))

    def test_scoped_investigation_stays_read_only_and_bounds_descendants(self):
        paths = ["new.py", "tests/test_fix.py"]
        a = dict(self.demo["seeds"][0], followup_paths=paths)
        self.add(dict(self.patch, seeds=[a]))
        self.run_campaign(
            CHILDREN,
            result_by_question={
                a["question"]: dict(negative(), followups=[proposal("Probe", "experiment")]),
                "Probe": dict(negative(), followups=[proposal("Fix")]),
            },
            by_question={"Fix": {"new.py": "value = 42\n"}},
        )
        for tid in ("T001", "T002"):
            self.assertEqual(parse(self.show(tid)["scope"]), [])
        for aid in range(1, 5):
            prompt = parse((self.state / "evidence" / str(aid) / "prompt").read_text().splitlines()[-1])
            self.assertEqual(prompt["allowed_edits"], [])
            self.assertEqual(prompt["implementation_followup_paths"], paths)
        self.assertEqual(parse(self.show("T003")["scope"]), paths)
        self.assertEqual(self.show("T003")["state"], "inbox")

    def test_narrow_promotion_scope_survives_research_hop(self):
        self.add()
        self.cli("run", "demo", *self.script({"work": {"kind": "negative"}}))
        self.cli("promote", "T001", "--as", "regression-test", "--id", "tests")
        q = self.show("T002")["question"]
        self.run_campaign(
            LAND,
            ROLL,
            CHILDREN,
            cid="tests",
            by_question={
                q: {"tests/test_rmgr_t001.py": "# allowed\n"},
                "Extend": {"tests/another.py": "# outside\n"},
            },
            result_by_question={
                q: dict(negative(), followups=[proposal("Probe", "experiment")]),
                "Probe": dict(negative(), followups=[proposal("Extend")]),
            },
        )
        self.assertEqual(parse(self.show("T004")["scope"]), ["tests/test_rmgr_t001.py"])
        self.assertEqual(self.show("T004")["reason"], "quarantine")
        self.assertFalse((self.repo / "tests/another.py").exists())

    def test_unresolved_critique_never_triggers_a_patch(self):
        self.add(dict(self.patch, seeds=self.demo["seeds"]))
        script = {
            "work": {"kind": "negative"},
            "critic": {
                "result": dict(
                    answer("critic"), unresolved=["missing witness"], followups=[proposal("Fix")]
                )
            },
        }
        self.cli("run", "demo", CHILDREN, *self.script(script))
        self.assertEqual(self.show()["state"], "inbox")
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "Reviewed the finding only")
        self.assertFalse(self.db("SELECT 1 FROM tasks WHERE parent IS NOT NULL"))
        self.assertIn(
            "independent assessment incomplete", str(self.db("SELECT reason FROM suggestions"))
        )

    def test_author_experiments_do_not_crowd_out_reviewed_implementation(self):
        self.add(dict(self.patch, seeds=self.demo["seeds"], limits={"max_children": 1, "max_tasks": 2}))
        self.run_campaign(
            CHILDREN,
            LAND,
            result_by_question={
                self.demo["seeds"][0]["question"]: dict(
                    negative(),
                    followups=[proposal("First", "experiment"), proposal("Second", "research")],
                )
            },
            critic={"followups": [proposal("Fix")]},
            by_question={"Fix": {"new.py": "# implementation\n"}},
        )
        self.assertEqual(self.show("T002")["role"], "implement")
        self.assertEqual(self.git("show", "HEAD:new.py"), "# implementation")
        self.assertEqual(len(self.db("SELECT * FROM suggestions WHERE reason='fan-out limit'")), 2)
        screen = self.cli("monitor", "demo", "--once")
        self.assertIn("Commits 1 · Patches 0 active, 0 queued, 0 in review", screen)
        self.assertIn("Tasks 2/2", screen)
