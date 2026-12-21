"""End-to-end rehearsals in a disposable repository. The CLI fixture never contacts a provider."""

import subprocess
import sys
from pathlib import Path

from test_evidence import StubRepo

from research_manager import verify
from research_manager.fake import negative
from research_manager.store import encode, parse

TEST = """import unittest
from pathlib import Path

class Coverage(unittest.TestCase):
    def test_observation(self):
        self.assertEqual(Path("README.md").read_text().splitlines(), ["fixture"])
"""


class Integration(StubRepo):
    def setUp(self):
        super().setUp()
        for package in ("tests", "casaubon"):
            (self.repo / package).mkdir()
            (self.repo / package / "__init__.py").touch()
        (self.repo / "casaubon/__main__.py").write_text('print("OPEN")\n')
        (self.repo / "tests/test_existing.py").write_text(TEST)
        (self.repo / "Makefile").write_text("test:\n\t$(PYTHON) -m unittest discover -s tests\n")
        self.git("add", ".")
        self.git("commit", "-qm", "verification fixture")
        self.head = self.git("rev-parse", "HEAD")

    def preview(self, *args):
        return parse(self.cli("integrate", *args, "--json"))

    def terminal(self, answers, *args, code=0, setup=""):
        program = (
            """import sys
from research_manager.__main__ import main
sys.stdin.isatty = sys.stdout.isatty = lambda: True
"""
            + setup
            + "\nsys.exit(main())"
        )
        proc = subprocess.run(
            [sys.executable, "-c", program, "integrate", *args],
            cwd=self.repo,
            env=self.env,
            text=True,
            input=answers,
            capture_output=True,
            timeout=30,
            check=False,
        )
        self.assertEqual(proc.returncode, code, proc.stderr)
        return proc.stdout + proc.stderr if code else proc.stdout

    def check_batch(self, *args, code=0):
        batch = self.preview(*args)
        output = self.cli("integrate", *args, "--trusted", batch["preview"], "--json", code=code)
        if not code:
            return parse(output)

    def promote_pair(self, second=TEST):
        seed = self.demo["seeds"][0]
        self.add(
            dict(
                self.demo,
                limits={"calls": 4, "max_tasks": 2},
                seeds=[seed, dict(seed, key="b", question="Check another case?")],
            )
        )
        self.cli("run", "demo", *self.script({"work": {"kind": "negative"}}))
        self.git("commit", "--allow-empty", "-qm", "newer checkout")
        self.head = self.git("rev-parse", "HEAD")
        command = (
            "promote",
            "--campaign",
            "demo",
            "--as",
            "regression-test",
            "--id",
            "night",
            "--wall-minutes",
            "1440",
            "--json",
        )
        plan = parse(self.cli(*command, "--dry-run"))
        self.assertTrue(all(item["base_changed"] for item in plan["sources"]))
        self.assertEqual(len(self.db("SELECT * FROM campaigns")), 1)
        created = parse(self.cli(*command))
        self.assertEqual(parse(self.cli(*command)), created)
        self.assertEqual(created["limits"]["wall_minutes"], 1440)
        self.assertEqual(created["limits"], plan["limits"])
        self.assertEqual(created["limits"]["calls"], 96)
        self.assertEqual(created["limits"]["max_tasks"], 48)
        self.assertEqual(self.show()["budget"]["remaining"], 0)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 4)
        return {"tests/test_rmgr_t001.py": TEST, "tests/test_rmgr_t002.py": second}

    def pair(self, second=TEST):
        files = self.promote_pair(second)
        Path(self.env["FAKE"]).write_text(encode({"result": negative(), "by_path": files}))
        self.cli("run", "night", "--worker", "codex")
        for index, tid in enumerate(("T003", "T004")):
            t = self.show(tid)
            self.assertEqual(t["state"], "inbox", t["reason"])
            self.assertEqual(t["base_oid"], self.head)
            self.assertEqual(parse(t["scope"]), [list(files)[index]])
            folder = self.state / "evidence" / str(t["attempts"][0]["id"])
            prior = parse((folder / "prompt").read_text().splitlines()[-1])["prior"][0]
            self.assertEqual(prior["task"], t["seed"])
            self.assertEqual(prior["evidence"]["accepted_claims"], negative()["claims"])
        return ("--campaign", "night")

    def test_overnight_promotion_runs_followups_past_four_calls(self):
        files = self.promote_pair()
        proposal = {
            "role": "experiment",
            "question": "Count the words on the pinned tree?",
            "accept": ["Report the count"],
            "why": "Check a different property",
        }
        # As in unfettered, both critics and the second author proposed experiments.
        second = self.show("T004")["question"]
        author = dict(negative(), followups=[dict(proposal, question="Count characters?")])
        reply = {
            "result": negative(),
            "result_by_question": {second: author},
            "critic": {"followups": [proposal]},
            "by_path": files,
        }
        Path(self.env["FAKE"]).write_text(encode(reply))
        run = parse(
            self.cli("run", "night", "--worker", "codex", "--fast-n-loose", "--until", "+24h", "--json")
        )
        self.assertEqual(set(run["integrated"]), {"T003", "T004"})
        self.assertEqual(run["stop_reason"], "drained")
        self.assertEqual(run["calls"], 10)
        self.assertEqual(run["call_limit"], 96)
        children = self.db(
            "SELECT parent, state, scope FROM tasks WHERE role='experiment' ORDER BY parent"
        )
        self.assertEqual([t["parent"] for t in children], ["T003", "T004", "T004"])
        for child in children:
            self.assertEqual(child["state"], "accepted")
            self.assertEqual(parse(child["scope"]), [])

    def test_explicit_promotion_limits(self):
        self.add()
        self.cli("run", "demo", *self.script({"work": {"kind": "negative"}}))
        command = ("promote", "T001", "--as", "regression-test", "--calls", "9", "--max-tasks", "1")
        self.cli(*command)
        self.cli("run", "promote-T001", "--until", "+30m")
        limits = parse(self.cli(*command, "--json"))["limits"]
        self.assertEqual(limits["calls"], 9)
        self.assertEqual(limits["max_tasks"], 1)

    def test_campaign_to_one_verified_commit(self):
        args = self.pair()
        self.assertIn("./rmgr integrate --campaign night", self.cli("summary", "night"))
        subset = self.preview(*args, "--exclude", "T004")
        self.assertEqual([t["id"] for t in subset["tasks"]], ["T003"])
        self.assertIn("--exclude T004", subset["next"])
        self.cli("integrate", *args, "--exclude", "T002", code=2)
        self.cli("integrate", *args, "--trusted", subset["preview"], code=3)
        before = self.db("SELECT * FROM events")
        text = self.cli("integrate", *args)
        self.assertIn("tests/test_rmgr_t001.py", text)
        self.assertIn("tests/test_rmgr_t002.py", text)
        self.assertEqual(before, self.db("SELECT * FROM events"))
        self.cli("integrate", *args, "--trusted", "stale", code=3)
        self.assertEqual(self.show("T003")["revision"], 1)
        ready = self.check_batch(*args)
        self.assertIn("combined", ready["checks"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.show("T003")["revision"], 2)
        token = ready["confirmation"]
        self.cli("integrate", "--confirm", token[:-1] + ("1" if token[-1] == "0" else "0"), code=3)
        self.assertIn(
            "Integrated T003, T004", self.cli("integrate", "--confirm", token, "--note", "Reviewed")
        )
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.head)
        self.assertEqual(self.git("rev-parse", "HEAD"), ready["commit"])
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(len(list((self.repo / "tests").glob("test_rmgr_*.py"))), 2)
        for tid in ("T003", "T004"):
            task = self.show(tid)
            self.assertEqual(task["state"], "accepted")
            self.assertEqual(task["integration"]["commit"], ready["commit"])
            self.assertEqual(task["decisions"][0]["packet_digest"], task["digest"])
            self.assertEqual(task["decisions"][0]["note"], "Reviewed")
        self.assertIn("Already integrated", self.cli("integrate", "--confirm", token))
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integrated'")), 2)
        self.assertFalse(self.preview(*args)["tasks"])

    def test_inbox_groups_checks_but_keeps_deferred_and_disputed_tasks_visible(self):
        self.pair()
        self.launch(
            write={"tests/test_disputed.py": TEST},
            campaign=dict(self.patch, id="dispute"),
            critic={"verdict": "refuted", "reproduction_status": "not_reproduced"},
        )
        before = self.db("SELECT * FROM events")
        text = self.cli("inbox")
        self.assertIn("night · 2 awaiting local checks and approval · T003, T004", text)
        self.assertIn("./rmgr integrate T003 T004 --dry-run", text)
        self.assertIn("critic refutation", text)
        self.assertNotIn("verification required", text)
        self.assertEqual(len(parse(self.cli("inbox", "--json"))["tasks"]), 3)
        self.assertEqual(before, self.db("SELECT * FROM events"))
        self.cli("decide", "T003", "defer", "--revision", "1", "--note", "Inspect later")
        self.assertIn("./rmgr review T003", self.cli("inbox"))
        screen = self.cli("monitor", "night", "--once")
        self.assertIn("1 awaiting local checks", screen)
        self.assertIn("./rmgr review T003", screen)
        self.assertNotIn("./rmgr review T004", screen)

    def test_auto_verify_backlog_checks_combined_tree_and_uses_no_model_calls(self):
        self.pair()
        result = parse(self.cli("run", "night", "--auto-verify", "--json"))
        self.assertEqual(result["auto_verify"]["rollback"], self.head)
        self.assertIsNone(result["fast_n_loose"])
        self.assertEqual(result["calls"], 0)
        self.assertEqual(list(result["integrated"]), ["T003", "T004"])
        self.assertEqual(self.git("rev-parse", "HEAD~2"), self.head)
        self.assertIn("Auto-verify", self.cli("summary", "night"))
        for tid in result["integrated"]:
            task = self.show(tid)
            self.assertEqual(task["state"], "accepted")
            self.assertEqual(task["revision"], 2)
            self.assertEqual(task["decisions"][0]["author"], "rmgr --auto-verify")
            self.assertEqual(task["decisions"][0]["packet_digest"], task["digest"])
            self.assertEqual(task["integration"]["mode"], "auto-verified")
            checks = task["packet"]["evidence"]["verification"]
            self.assertTrue(checks and all(c["status"] == "pass" for c in checks.values()))
        plans = self.db("SELECT payload FROM events WHERE kind='integration_ready' ORDER BY seq")
        self.assertIn("combined", parse(plans[1]["payload"])["checks"])
        self.assertFalse(parse(self.cli("run", "night", "--auto-verify", "--json"))["integrated"])

    def test_blind_reading_and_synthesis_share_the_budget(self):
        catalog = self.repo / "sources/catalog.json"
        catalog.parent.mkdir()
        catalog.write_text(encode([dict(id="augustine-principle", language="la",
            excerpt="unum principium", document="Augustine5", gloss="one principle",
            grants=["secret-grant"])]))
        self.git("add", ".")
        self.git("commit", "-qm", "local excerpt")
        seeds = [dict(self.patch["seeds"][0], key=f"k{i}", question=f"test {i}",
                      paths=[f"tests/test_check{i}.py"]) for i in (1, 2)]
        self.add(dict(self.patch, seeds=seeds, paths=["tests"], limits={"calls": 8, "jobs": 1}))
        historian = dict(quotation="unum", minimal_reading="A count", rival_reading="A label",
                         missing_evidence="The subject")
        finding = dict(task="T001", finding="A repeatable check", limitation="Small domain")
        review = dict(results=[finding], common_theorem="Not established",
                      duplicate_definitions="None", modeling_choices="A single fixture",
                      historical_objection="Which subject?", retire="Repeats", next_result="A rival")
        Path(self.env["FAKE"]).write_text(encode(dict(
            result=negative(), by_question={f"test {i}": {f"tests/test_check{i}.py": TEST}
                                            for i in (1, 2)},
            result_by_question={
                "Read-only historian review after 2 calls.": historian,
                "Read-only synthesis review after 3 calls.": review,
                "Read-only historian review after 6 calls.": dict(historian, quotation="invented"),
                "Read-only synthesis review after 7 calls.": dict(review, results=[dict(finding, task="T999")]),
            })))
        options = ("--worker", "codex", "--auto-verify", "--rolling-head",
                   "--historian-every", "1", "--synthesis-every", "1", "--json")
        run = parse(self.cli("run", "demo", *options))
        self.assertEqual(run["by_purpose"], {"work": 2, "critic": 2, "historian": 2, "synthesis": 2})
        self.assertEqual(run["calls"], 8)
        self.assertEqual(run["task_count"], 2)
        def prompt(aid):
            return parse((self.state / f"evidence/{aid}/prompt").read_text().splitlines()[-1])
        initial = prompt(3)
        self.assertEqual(initial["excerpt"], "unum principium")
        self.assertEqual(set(initial), {"role", "question", "allowed_edits", "scratch_dir",
                                       "language", "excerpt"})
        self.assertEqual(initial["allowed_edits"], [])
        self.assertEqual(prompt(4)["allowed_edits"], [])
        self.assertEqual(prompt(4)["changes"][0]["task"], "T001")
        self.assertEqual(prompt(4)["historians"][0]["report"], historian)
        self.assertEqual(prompt(8)["previous"][0]["report"], review)
        self.assertEqual([e["task"] for e in prompt(8)["changes"]], ["T002"])
        for kind, result in (("historian", historian), ("synthesis", review)):
            failed, passed = parse(self.cli(kind, "demo", "--history", "--json"))
            self.assertEqual(failed["state"], "failed")
            self.assertIsNone(failed["report"])
            self.assertEqual(passed["report"], result)
            self.assertIn("verified integrations", self.cli(kind, "demo", "--history"))
        self.assertFalse(self.db("SELECT * FROM suggestions"))
        self.assertEqual(parse(self.cli("run", "demo", *options))["calls"], 0)

    def test_synthesis_options_require_verified_rolling_head(self):
        self.add(self.patch)
        for flag in ("--synthesis-every", "--historian-every"):
            self.cli("run", "demo", flag, "1", code=2)
            self.cli("run", "demo", "--auto-verify", "--rolling-head", flag, "0", code=2)
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_editorial_reviews_follow_changed_verified_studies(self):
        paths = [f"docs/studies/0{i}-example.md" for i in (1, 2, 3)]
        seeds, changes = [], {}
        for i, path in enumerate(paths, 1):
            test = f"tests/test_study_{i}.py"
            question = f"Write case {i}?"
            seeds.append(
                dict(self.patch["seeds"][0], key=f"a{i}", question=question, paths=[path, test])
            )
            changes[question] = {
                path: f"# Case {i}\n\nThe term in argument {i}.\nRepeated\nRepeated\n",
                test: (
                    TEST + f'        self.assertTrue(Path("{path}").exists())\n'
                    f'        self.assertIn("argument {i}", Path("{path}").read_text())\n'
                ),
            }
        self.add(
            dict(self.patch, seeds=seeds, paths=["docs", "tests"], limits={"calls": 10, "jobs": 1})
        )
        first, second = [
            {"path": p, "quote": f"The term in argument {i}."} for i, p in enumerate(paths[:2], 1)
        ]
        finding = {
            "kind": "terminology",
            "observation": "Different senses of the term",
            "recommendation": "Explain the change.",
            "references": [first, second],
        }
        result = {
            "reviewed": paths[:2],
            "findings": [
                finding,
                dict(finding, references=[first, first]),
                dict(finding, references=[first, dict(second, quote="Repeated")]),
                dict(finding, references=[first, dict(second, path="../unauthorized.md")]),
            ],
        }
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "by_question": changes,
                    "result_by_question": {
                        "Compare verified case studies after 4 calls.": result,
                        "Compare verified case studies after 7 calls.": {
                            "reviewed": paths,
                            "findings": [],
                        },
                    },
                }
            )
        )
        options = (
            "--worker",
            "codex",
            "--auto-verify",
            "--rolling-head",
            "--editorial-minutes",
            "60",
            "--json",
        )
        self.assertEqual(parse(self.cli("editorial", "demo", "--json")), [])
        run = parse(self.cli("run", "demo", *options))
        self.assertEqual(run["by_purpose"], {"work": 3, "critic": 3, "editorial": 1})
        self.assertEqual(run["task_count"], 3)
        self.assertEqual(run["followups"], [])
        self.assertIn("./rmgr editorial demo", self.cli("summary", "demo"))
        prompt = parse((self.state / "evidence/5/prompt").read_text().splitlines()[-1])
        self.assertEqual(prompt["allowed_edits"], [])
        self.assertEqual(prompt["role"], "editorial")
        self.assertEqual(prompt["inputs"], paths[:2])
        self.assertEqual(prompt["oid"], run["integrated"]["T002"])
        (review,) = parse(self.cli("editorial", "demo", "--json"))
        self.assertEqual(review["state"], "accepted")
        self.assertEqual(review["base"], prompt["oid"])
        self.assertEqual(review["changed"], paths[:2])
        self.assertTrue(review["report"]["complete"])
        self.assertEqual(len(review["report"]["excluded"]), 3)
        self.assertEqual(
            review["report"]["findings"],
            [dict(finding, references=[dict(first, line=3), dict(second, line=3)])],
        )
        self.assertIn(f"{paths[1]}:3", self.cli("editorial", "demo"))
        self.assertFalse(self.db("SELECT id FROM tasks WHERE state='inbox'"))
        self.assertEqual(parse(self.cli("run", "demo", *options))["calls"], 0)
        # The third integration is eligible only after the original interval expires.
        self.db(
            "UPDATE events SET payload=json_set(payload,'$.started',0) WHERE kind='editorial_round'"
        )
        self.assertEqual(parse(self.cli("run", "demo", *options))["by_purpose"], {"editorial": 1})
        latest, earlier = parse(self.cli("editorial", "demo", "--history", "--json"))
        self.assertEqual(latest["changed"], paths[2:])
        self.assertEqual(latest["report"], {"complete": True, "findings": [], "excluded": []})
        self.assertEqual(earlier["report"], review["report"])
        self.db(
            "UPDATE events SET payload=json_set(payload,'$.started',0) WHERE kind='editorial_round'"
        )
        self.assertEqual(parse(self.cli("run", "demo", *options))["calls"], 0)

    def test_editorial_requires_verified_versions_and_explicit_activation(self):
        paths = ["docs/studies/01-a.md", "docs/studies/02-b.md"]
        self.patch.update(paths=["docs", "tests"], limits={"jobs": 1, "calls": 4})
        self.add(self.patch)
        options = ("--worker", "codex", "--rolling-head", "--auto-verify", "--json")
        self.cli("run", "demo", "--editorial-minutes", "1", code=2)
        self.cli("run", "demo", *options, "--editorial-minutes", "0", code=2)
        self.assertFalse(self.db("SELECT 1 FROM attempts"))
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "by_question": {
                        self.patch["seeds"][0]["question"]: {
                            paths[0]: "first",
                            paths[1]: "second",
                            "docs/studies/README.md": "collection",
                            "tests/test_a.py": TEST
                            + f'        self.assertTrue(Path("{paths[0]}").exists())\n',
                        }
                    },
                    "result_by_question": {
                        "Compare verified case studies after 2 calls.": {
                            "reviewed": paths[:1],
                            "findings": [],
                        },
                    },
                }
            )
        )
        self.assertEqual(
            parse(self.cli("run", "demo", *options))["by_purpose"], {"work": 1, "critic": 1}
        )
        enabled = (*options, "--editorial-minutes", "5")
        event = parse(self.db("SELECT payload FROM events WHERE kind='integrated'")[0]["payload"])
        for bad in (dict(event, mode="fast-n-loose"), dict(event, digest="old")):
            self.db("UPDATE events SET payload=? WHERE kind='integrated'", encode(bad))
            self.assertEqual(parse(self.cli("run", "demo", *enabled))["calls"], 0)
        self.db("UPDATE events SET payload=? WHERE kind='integrated'", encode(event))
        # A trusted checkpoint is not a verified revision of the article.
        for content in ("unreviewed edit", "second"):
            self.cli("pause", "demo", "--wait")
            (self.repo / paths[1]).write_text(content)
            self.git("commit", "-qam", "Operator edit")
            self.cli("resume", "demo", "--checkpoint", self.git("rev-parse", "HEAD"))
            if content == "unreviewed edit":
                self.assertEqual(parse(self.cli("run", "demo", *enabled))["calls"], 0)
        self.assertEqual(parse(self.cli("run", "demo", *enabled))["calls"], 1)
        (review,) = parse(self.cli("editorial", "demo", "--json"))
        self.assertEqual(sorted(review["studies"]), paths)
        self.assertFalse(review["report"]["complete"])
        self.assertIn("Incomplete review", self.cli("editorial", "demo"))
        self.assertEqual(parse(self.cli("run", "demo", *enabled))["calls"], 0)

    def test_periodic_planner_proposes_bounded_verified_work(self):
        paths = ["tests/test_a.py", "tests/test_b.py"]
        self.patch["seeds"][0]["paths"] = paths
        self.patch["limits"] = {"jobs": 1, "calls": 5}
        self.add(self.patch)
        question = self.patch["seeds"][0]["question"]
        proposal = {"parent": "T001", "question": "Second regression?", "accept": ["Cover"],
                    "why": "An independent control"}
        result = {"proposals": [
            dict(proposal, parent="T999"),
            dict(proposal, question=question.upper()),
            proposal,
            dict(proposal, question="Unrelated?"),
        ]}
        Path(self.env["FAKE"]).write_text(encode({
            "result": negative(),
            "result_by_question": {"Plan improvements from verified work after 2 calls.": result},
            "by_question": {question: {paths[0]: TEST}, proposal["question"]: {paths[1]: TEST}},
        }))
        options = ("--worker", "codex", "--auto-verify", "--rolling-head",
                   "--implementation-followups", "--replan-minutes", "90", "--json")
        run = parse(self.cli("run", "demo", *options))
        self.assertEqual(run["calls"], 5)
        self.assertEqual(run["by_purpose"], {"work": 2, "critic": 2, "replan": 1})
        self.assertEqual(list(run["integrated"]), ["T001", "T003"])
        self.assertEqual(self.show("T003")["base_oid"], run["integrated"]["T001"])
        self.assertEqual(self.show("T003")["parent"], "T001")
        self.assertEqual(parse(self.show("T003")["scope"]), paths)
        self.assertEqual(len(self.show("T003")["attempts"]), 2)
        self.assertEqual(self.show("T002")["reason"], "planning round added 1 tasks")
        prompt = parse((self.state/"evidence/3/prompt").read_text().splitlines()[-1])
        self.assertEqual(prompt["allowed_edits"], [])
        self.assertEqual(prompt["eligible"]["T001"]["paths"], paths)
        self.assertEqual(len(self.db("SELECT * FROM suggestions WHERE child IS NULL")), 3)
        self.assertEqual(parse(self.cli("run", "demo", *options))["calls"], 0)

    def test_periodic_clock_and_review_reservations(self):
        import os

        from research_manager import replan
        from research_manager.store import Store

        self.launch(write={"tests/test_a.py": TEST})
        # Model a previous round that predates this verified integration.
        self.db("INSERT INTO events(campaign,kind,payload,utc) VALUES('demo','planning_round',?,?)",
                encode({"started": 100, "eligible": {}}), "2026-01-01T00:00:00+00:00")
        self.cli("run", "demo", "--auto-verify")
        old = os.getcwd()
        self.addCleanup(os.chdir, old)
        os.chdir(self.repo)
        s = Store(self.state.parent)
        self.addCleanup(s.db.close)
        with s.write():
            c = s.campaign("demo")
            self.assertIsNone(replan.schedule(s, c, 5499, 90, 3, False))
            self.assertIsNone(replan.schedule(s, c, 5500, 90, 2, False))
            self.assertEqual(replan.schedule(s, c, 5500, 90, 3, False)["role"], "planner")
            self.assertIsNone(replan.schedule(s, c, 11000, 90, 3, True))

    def test_planning_is_opt_in_and_empty_round_does_not_loop(self):
        self.add(self.patch)
        self.cli("run", "demo", "--replan-minutes", "4", code=2)
        options = ("--worker", "codex", "--auto-verify", "--rolling-head",
                   "--implementation-followups", "--json")
        self.cli("run", "demo", *options, "--replan-minutes", "0", code=2)
        self.assertFalse(self.db("SELECT 1 FROM attempts"))
        Path(self.env["FAKE"]).write_text(encode({
            "result": negative(),
            "by_question": {self.patch["seeds"][0]["question"]: {"tests/test_a.py": TEST}},
            "result_by_question": {"Plan improvements from verified work after 2 calls.": {"proposals":[]}},
        }))
        self.assertEqual(parse(self.cli("run", "demo", *options))["calls"], 2)
        settings = (*options, "--replan-minutes", "90")
        self.assertEqual(parse(self.cli("run", "demo", *settings))["calls"], 1)
        self.assertEqual(parse(self.cli("run", "demo", *settings))["calls"], 0)
        self.assertEqual(len(self.db("SELECT 1 FROM attempts WHERE purpose='replan'")), 1)

    def test_operator_checkpoint_requires_exact_single_commit_and_preserves_budget(self):
        self.add(self.patch)
        self.cli("pause", "demo", "--wait")
        self.cli("run", "demo", "--max-calls", "2")
        before = self.db("SELECT started,deadline,limits,calls_reserved FROM campaigns")
        self.git("commit", "-qm", "operator work", "--allow-empty")
        oid = self.git("rev-parse", "HEAD")
        self.cli("resume", "demo", "--checkpoint", oid[:12], code=3)
        self.cli("resume", "demo", "--checkpoint", self.head, code=3)
        self.cli("run", "demo", "--auto-verify", code=3)
        self.cli("resume", "demo", "--checkpoint", oid)
        self.assertEqual(before, self.db("SELECT started,deadline,limits,calls_reserved FROM campaigns"))
        self.cli("run", "demo", "--auto-verify", "--rolling-head")
        self.assertEqual(self.show()["base_oid"], oid)
        self.assertFalse(self.db("SELECT 1 FROM events WHERE kind='integrated'"))
        self.cli("pause", "demo", "--wait")
        for _ in range(2):
            self.git("commit", "-qm", "unrelated", "--allow-empty")
        self.cli("resume", "demo", "--checkpoint", self.git("rev-parse", "HEAD"), code=3)

    def test_auto_verify_new_work_and_followups(self):
        self.add(self.patch)
        a = self.patch["seeds"][0]
        child = {
            "role": "implement",
            "question": "More tests?",
            "why": "Another case",
            "accept": ["Cover"],
        }
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "result_by_question": {a["question"]: dict(negative(), followups=[child])},
                    "by_question": {
                        a["question"]: {"tests/test_a.py": TEST},
                        child["question"]: {"tests/test_b.py": TEST},
                    },
                }
            )
        )
        result = parse(
            self.cli(
                "run",
                "demo",
                "--worker",
                "codex",
                "--auto-verify",
                "--implementation-followups",
                "--rolling-head",
                "--json",
            )
        )
        self.assertEqual(result["calls"], 4)
        self.assertEqual(list(result["integrated"]), ["T001", "T002"])
        self.assertEqual(self.show("T002")["base_oid"], result["integrated"]["T001"])
        self.assertEqual(result["stop_reason"], "drained")

    def test_auto_revise_backlog_then_verify_only_the_corrected_patch(self):
        a = self.patch["seeds"][0]
        b = dict(a, key="b", question="Downstream coverage", depends_on=[a["key"]])
        self.launch(
            dict(self.patch, seeds=[a, b]),
            write={"tests/test_repair.py": "# previous attempt\n"},
            critic={"verdict": "refuted", "unresolved": ["Counterexample"]},
        )
        old = self.show()
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "by_question": {
                        a["question"]: {"tests/test_repair.py": TEST},
                        b["question"]: {"tests/test_child.py": TEST},
                    },
                }
            )
        )
        run = parse(self.cli("run", "demo", "--auto-verify", "--auto-revise", "--json"))
        self.assertEqual(run["revisions"], [{"id": "T001", "revision": 1}])
        self.assertEqual(run["by_purpose"], {"work": 2, "critic": 2})
        self.assertEqual(list(run["integrated"]), ["T001", "T002"])
        t = self.show()
        self.assertEqual([d["action"] for d in t["decisions"]], ["revise", "accept"])
        self.assertEqual(t["integration"]["mode"], "auto-verified")
        self.assertNotEqual(t["candidate_oid"], old["candidate_oid"])
        self.assertEqual(t["base_oid"], old["base_oid"])
        self.assertEqual((self.repo / "tests/test_repair.py").read_text(), TEST)
        author = parse((self.state / "evidence/3/prompt").read_text().splitlines()[-1])
        critic = parse((self.state / "evidence/4/prompt").read_text().splitlines()[-1])
        self.assertIn("Counterexample", author["history"][0]["note"])
        self.assertIn("# previous attempt", author["previous_patch"])
        self.assertEqual(author["allowed_edits"], self.patch["paths"])
        self.assertNotIn("previous_patch", critic)
        self.assertNotIn("history", critic)
        self.assertFalse(critic["allowed_edits"])
        self.assertFalse(self.show("T002")["stale"])

    def test_auto_verify_skips_failed_deferred_disputed_and_other_campaigns(self):
        self.pair()
        self.cli("decide", "T003", "defer", "--revision", "1", "--note", "Later")
        self.launch(dict(self.patch, id="other"), write={"tests/test_other.py": TEST})
        result = parse(self.cli("run", "night", "--auto-verify", "--json"))
        self.assertEqual(list(result["integrated"]), ["T004"])
        for tid in ("T003", "T005"):
            self.assertEqual(self.show(tid)["revision"], 1)
            self.assertEqual(self.show(tid)["state"], "inbox")
        self.launch(
            dict(self.patch, id="bad"), write={"tests/test_bad.py": TEST, "new.py": "# change\n"}
        )
        self.launch(
            dict(self.patch, id="dispute"),
            write={"tests/test_c.py": TEST},
            critic={"unresolved": ["counterexample"]},
        )
        before = self.git("rev-parse", "HEAD")
        for cid in ("bad", "dispute", "bad"):
            result = parse(self.cli("run", cid, "--auto-verify", "--json"))
            self.assertFalse(result["integrated"])
        self.assertEqual(self.git("rev-parse", "HEAD"), before)
        self.assertEqual(self.show("T006")["reason"], "verification incomplete")
        self.assertEqual(self.show("T006")["revision"], 2)
        self.assertEqual(self.show("T007")["revision"], 1)

    def test_auto_verify_refuses_different_target_or_bypass(self):
        self.add(self.patch)
        self.cli("run", "demo", "--auto-verify", "--fast-n-loose", code=2)
        branch = self.git("branch", "--show-current")
        self.git("checkout", "-qb", "unrelated")
        self.cli("run", "demo", "--auto-verify", code=3)
        self.git("checkout", "-q", branch)
        self.git("commit", "--allow-empty", "-qm", "unexpected commit")
        self.cli("run", "demo", "--auto-verify", code=3)
        self.assertFalse(self.db("SELECT * FROM attempts"))

    def test_auto_verify_combined_failure_leaves_second_patch_for_review(self):
        self.pair(TEST + '        self.assertFalse(Path("tests/test_rmgr_t001.py").exists())\n')
        result = parse(self.cli("run", "night", "--auto-verify", "--json"))
        self.assertEqual(list(result["integrated"]), ["T003"])
        self.assertIn("combined verification incomplete", result["integration_blocked"]["T004"])
        self.assertEqual(self.git("rev-parse", "HEAD"), result["integrated"]["T003"])
        self.assertEqual(self.show("T004")["state"], "inbox")
        self.assertIn("./rmgr review T004", self.cli("inbox"))
        self.assertIn("combined verification incomplete", self.cli("inbox"))
        self.assertIn("combined verification incomplete", self.cli("monitor", "night", "--once"))

    def test_auto_verify_respects_deferral_during_checks(self):
        self.launch(write={"tests/test_extra.py": TEST})
        proc = self.start(
            "--auto-verify",
            inject="""
import sys
from research_manager import policy, verify
original = verify.verify_packet
def postpone(s, t):
    policy.decide(s, t['id'], 'defer', t['revision'], 'Wait for review')
    return original(s, t)
verify.verify_packet = postpone
""",
        )
        self.assertEqual(proc.wait(timeout=30), 0)
        self.assertEqual(self.show()["state"], "inbox")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertIn("operator decision during verification", self.cli("summary", "demo"))

    def break_commit(self, *, legacy=False):
        # Simulate a hostname change *after* a successful startup check.
        failure = (
            'raise integrate.Conflict("git commit-tree failed. Check checkout, revision and permissions.")'
            if legacy else
            'integrate.git(s.root, "config", "--unset", "user.email")'
        )
        proc = self.start("--auto-verify", inject=f"""
import sys
from research_manager import integrate
original = integrate.combine
def fail(s, batch):
    {failure}
    return original(s, batch)
integrate.combine = fail
""")
        self.assertEqual(proc.wait(timeout=30), 0)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.show()["reason"], "verification required")

    def test_commit_identity_recovery_reverifies_without_new_workers(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.git("config", "user.useConfigOnly", "true")
        self.break_commit()
        self.assertIn("Git cannot resolve", self.cli("monitor", "demo", "--once"))
        self.cli("run", "demo", "--auto-verify", code=3)
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integration_blocked'")), 1)
        self.git("config", "user.email", "restored@example.invalid")
        result = parse(self.cli("run", "demo", "--auto-verify", "--json"))
        self.assertEqual(list(result["integrated"]), ["T001"])
        self.assertEqual(self.git("log", "-1", "--format=%ce"), "restored@example.invalid")
        self.assertTrue(self.show()["packet"]["evidence"]["verification"])
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 2)

    def test_legacy_commit_retry_honors_deferrals(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.break_commit(legacy=True)
        self.cli("decide", "T001", "defer", "--revision", "1", "--note", "Wait")
        self.cli("run", "demo", "--auto-verify")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.show()["state"], "inbox")

    def test_legacy_commit_retry_uses_task_priority_and_checks_both_patches(self):
        seed = self.patch["seeds"][0]
        other = dict(seed, key="b", question="Additional test?", priority=100)
        self.launch(
            dict(self.patch, seeds=[dict(seed, priority=1), other]),
            by_question={seed["question"]: {"tests/test_first.py": TEST},
                         other["question"]: {"tests/test_second.py": TEST}},
        )
        self.break_commit(legacy=True)
        result = parse(self.cli("run", "demo", "--auto-verify", "--json"))
        self.assertEqual(result["calls"], 0)
        self.assertEqual(set(result["integrated"]), {"T001", "T002"})
        self.assertEqual(self.git("rev-parse", "HEAD^"), result["integrated"]["T002"])
        for tid in result["integrated"]:
            self.assertTrue(self.show(tid)["packet"]["evidence"]["verification"])

    def test_legacy_commit_retry_is_bounded(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.break_commit(legacy=True)
        self.break_commit(legacy=True)
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integration_blocked'")), 2)
        self.cli("run", "demo", "--auto-verify")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertEqual(self.show()["state"], "inbox")

    def test_pausing_between_verification_and_landing_rechecks_after_resume(self):
        self.launch(write={"tests/test_extra.py": TEST})
        proc = self.start(
            "--auto-verify",
            inject="""
import sys
from research_manager import runner, verify
original = verify.verify_packet
def pause_after_checks(s, t):
    checks = original(s, t)
    runner.control(s, 'pause', t['campaign'])
    return checks
verify.verify_packet = pause_after_checks
""",
        )
        self.assertEqual(proc.wait(timeout=30), 0)
        self.assertEqual(self.show()["state"], "inbox")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.cli("resume", "demo")
        result = parse(self.cli("run", "demo", "--auto-verify", "--json"))
        self.assertEqual(list(result["integrated"]), ["T001"])
        self.assertEqual(self.show()["revision"], 3)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 2)

    def test_auto_verify_displays_progress_instead_of_requesting_manual_checks(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.env["GATE"] = str(self.tmp / "gate")
        proc = self.start(
            "--auto-verify",
            "--auto-revise",
            inject="""
import os, sys, time
from pathlib import Path
from research_manager import verify
original = verify.verify_packet
def wait_after_checks(s, t):
    checks = original(s, t)
    while not Path(os.environ["GATE"]).exists():
        time.sleep(0.03)
    return checks
verify.verify_packet = wait_after_checks
""",
        )
        self.until(lambda: self.db("SELECT 1 FROM tasks WHERE reason='verification complete'"))
        screen = self.cli("monitor", "demo", "--once")
        self.assertIn("Auto-verify active", screen)
        self.assertIn("Auto-revise active", screen)
        self.assertIn("0 inbox", screen)
        self.assertIn("0 in review", screen)
        self.assertIn("1 in local checks", screen)
        self.assertNotIn("./rmgr review T001", screen)
        inbox = self.cli("inbox")
        self.assertIn("auto-verify active", inbox)
        self.assertNotIn("./rmgr integrate", inbox)
        message = self.terminal("", "--campaign", "demo", code=3)
        self.assertIn("Auto-verify holds scheduler.lock", message)
        self.assertIn("./rmgr monitor demo --once", message)
        self.assertNotIn("Trust the code", message)
        self.assertIn("T001", self.cli("integrate", "--campaign", "demo", "--dry-run"))
        (self.tmp / "gate").touch()
        self.assertEqual(proc.wait(timeout=15), 0)
        self.assertNotIn("Auto-verify active", self.cli("monitor", "demo", "--once"))
        self.assertEqual(self.show()["state"], "accepted")

    def test_terminal_one_command_for_batch(self):
        args = self.pair()
        text = self.terminal("yes\ny\n", *args)
        self.assertEqual(text.count("Trust the code"), 1)
        self.assertEqual(text.count("Approve 2 patches"), 1)
        self.assertIn("All checks passed", text)
        self.assertIn("Integrated T003, T004", text)
        self.assertNotIn("--trusted", text)
        self.assertNotIn("--confirm", text)
        self.assertEqual(self.git("rev-parse", "HEAD^"), self.head)
        self.assertEqual(len(self.db("SELECT * FROM decisions")), 2)

    def test_terminal_defaults_to_no_and_respects_read_only_options(self):
        self.launch(write={"tests/test_extra.py": TEST})
        for option in ("--dry-run", "--json"):
            self.assertNotIn("Trust the code", self.terminal("y\ny\n", "T001", option))
        for answer in ("", "\n", "not sure\n"):
            self.assertIn("No checks run", self.terminal(answer, "T001"))
        self.assertEqual(self.show()["revision"], 1)
        self.assertIn("No changes merged", self.terminal("y\nn\n", "T001"))
        self.assertEqual(self.show()["revision"], 2)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_terminal_rechecks_while_waiting_for_trust(self):
        self.launch(write={"tests/test_extra.py": TEST})
        setup = """import builtins, subprocess
def change(prompt):
    subprocess.run([sys.executable,'-m','research_manager','cancel','T001'],check=True)
    return 'yes'
builtins.input = change"""
        self.terminal("", "--campaign", "demo", setup=setup, code=3)
        self.assertEqual(self.show()["revision"], 1)
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_manager_edits_survive_verification_and_fast_forward(self):
        (self.repo / "research_manager").mkdir()
        launcher = self.repo / "rmgr"
        manager = self.repo / "research_manager/existing.py"
        new = self.repo / "research_manager/untracked.py"
        for path in (launcher, manager):
            path.write_text("# tracked\n")
        self.git("add", "rmgr", "research_manager")
        self.git("commit", "-qm", "manager baseline")
        self.launch(write={"tests/test_new.py": TEST})
        for path in (launcher, manager, new):
            path.write_text("# local work\n")
        before = self.git("status", "--porcelain", "--untracked-files=all")
        ready = self.check_batch("T001")
        confirm = ("integrate", "--confirm", ready["confirmation"])
        self.git("add", "rmgr")
        self.cli(*confirm, code=3)
        self.git("restore", "--staged", "rmgr")
        unrelated = self.repo / "unrelated.txt"
        unrelated.write_text("keep")
        self.cli(*confirm, code=3)
        unrelated.unlink()
        self.cli(*confirm)
        self.assertEqual(self.git("status", "--porcelain", "--untracked-files=all"), before)
        self.assertEqual(self.git("diff", "--name-only", "HEAD^", "HEAD"), "tests/test_new.py")
        for path in (launcher, manager, new):
            self.assertEqual(path.read_text(), "# local work\n")

    def test_combined_failure_lands_nothing(self):
        args = self.pair(TEST + '        self.assertFalse(Path("tests/test_rmgr_t001.py").exists())\n')
        trees = self.git("worktree", "list", "--porcelain")
        self.check_batch(*args, code=3)
        self.assertEqual(self.git("worktree", "list", "--porcelain"), trees)
        for tid in ("T003", "T004"):
            self.assertEqual(self.show(tid)["reason"], "verification complete")
        self.assertFalse(self.db("SELECT * FROM events WHERE kind='integration_ready'"))
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_conflict_is_private(self):
        self.launch(write={"tests/test_clash.py": TEST})
        self.launch(dict(self.patch, id="next"), write={"tests/test_clash.py": TEST + "# different\n"})
        self.check_batch("T001", "T002", code=3)
        self.assertEqual(self.git("status", "--porcelain"), "")
        self.assertEqual(self.show()["revision"], 1)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_cancel_promoted_premise_blocks_confirmation(self):
        args = self.pair()
        token = self.check_batch(*args)["confirmation"]
        self.cli("cancel", "T001")
        self.assertTrue(self.show("T003")["stale"])
        self.cli("integrate", "--confirm", token, code=3)
        self.assertFalse(self.db("SELECT * FROM decisions"))
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_existing_approval_and_target_guards(self):
        self.launch(write={"tests/test_extra.py": TEST})
        self.cli("decide", "T001", "accept", "--revision", "1", "--note", "Earlier approval")
        self.git("commit", "--allow-empty", "-qm", "advance")
        self.cli("integrate", "T001", code=3)
        ready = self.check_batch("T001", "--onto-head")
        command = ("integrate", "--confirm", ready["confirmation"])
        (self.repo / "README.md").write_text("unrelated edit")
        self.cli(*command, code=3)
        self.assertEqual((self.repo / "README.md").read_text(), "unrelated edit")
        (self.repo / "README.md").write_text("fixture\n")
        self.git("checkout", "-qb", "wrong-target")
        self.cli(*command, code=3)
        self.git("checkout", "-q", "-")
        self.git("commit", "--allow-empty", "-qm", "advance again")
        self.cli(*command, code=3)
        self.assertFalse((self.repo / "tests/test_extra.py").exists())
        ready = self.check_batch("T001", "--onto-head")
        # Repeating a confirmation after Git succeeded but the audit transaction did not.
        self.git("merge", "--ff-only", ready["commit"])
        self.cli("integrate", "--confirm", ready["confirmation"])
        self.assertEqual(self.show()["decisions"][0]["note"], "Earlier approval")
        self.assertEqual(self.show()["revision"], 1)
        self.assertEqual(len(self.db("SELECT * FROM events WHERE kind='integrated'")), 1)

    def test_auto_recheck_previous_coverage_failure_without_another_call(self):
        stronger = TEST + '        self.assertTrue(Path("README.md").is_file())\n'
        self.launch(dict(self.patch, limits={"calls": 2}), write={"tests/test_existing.py": stronger})
        # Run the pre-update policy in the fixture to produce a real failed
        # verification packet and integration_blocked event.
        proc = self.start(
            "--auto-verify",
            inject="""
import sys
from research_manager import policy, verify
verify.coverage_only = lambda *args: False
original = policy.next_packet
def legacy(s, t, data, reason, aid):
    data.pop('verification_policy')
    return original(s, t, data, reason, aid)
policy.next_packet = legacy
""",
        )
        self.assertEqual(proc.wait(timeout=30), 0)
        self.assertEqual(self.show()["reason"], "verification incomplete")
        self.assertIn("--auto-verify", self.cli("approve-all", "demo", "--reckless"))
        run = parse(self.cli("run", "demo", "--auto-verify", "--auto-revise", "--json"))
        self.assertEqual(run["calls"], 0)
        self.assertEqual(list(run["integrated"]), ["T001"])
        self.assertEqual(self.show()["revision"], 3)
        self.assertEqual((self.repo / "tests/test_existing.py").read_text(), stronger)

    def test_removing_or_skipping_cases_cannot_count_as_coverage(self):
        more = TEST + '        self.assertTrue(Path("README.md").is_file())\n'
        self.launch(
            write={"tests/test_existing.py": more.replace("test_observation", "test_other")}
        )
        self.cli("run", "demo", "--auto-verify", "--auto-revise")
        self.assertEqual(self.show()["reason"], "verification incomplete")
        self.assertFalse(self.show()["decisions"])
        self.launch(
            dict(self.patch, id="skip"),
            write={
                "tests/test_existing.py": more
                + '\n    @unittest.skip("later")\n    def test_skip(self): pass\n'
            },
        )
        self.cli("run", "skip", "--auto-verify")
        self.assertEqual(self.show("T002")["reason"], "verification incomplete")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_verification_repair_preserves_the_reviewed_patch_and_full_checks(self):
        self.launch(write={"tests/test_behavior.py": TEST, "new.py": "value = 1\n"})
        self.cli("run", "demo", "--auto-verify")
        old = self.show()
        self.assertEqual(old["reason"], "verification incomplete")
        self.assertIn("base-regression", self.cli("approve-all", "demo"))
        fixed = TEST + '        self.assertTrue(Path("new.py").is_file())\n'
        Path(self.env["FAKE"]).write_text(
            encode(
                {
                    "result": negative(),
                    "write": {"tests/test_behavior.py": fixed, "new.py": "value = 1\n"},
                }
            )
        )
        run = parse(self.cli("run", "demo", "--auto-verify", "--auto-revise", "--json"))
        self.assertEqual(run["revisions"], [{"id": "T001", "revision": 2}])
        self.assertEqual(run["by_purpose"], {"work": 1, "critic": 1})
        self.assertEqual(list(run["integrated"]), ["T001"])
        self.assertEqual(self.show()["decisions"][0]["packet_digest"], old["digest"])
        context = parse((self.state / "evidence/3/prompt").read_text().splitlines()[-1])
        self.assertIn("value = 1", context["previous_patch"])
        self.assertEqual(len(context["previous"]), 2)
        self.assertIn("unconditional assertion", context["history"][0]["note"])
        checks = self.show()["packet"]["evidence"]["verification"]
        self.assertEqual(checks["base-regression"]["exit"], 1)
        self.assertEqual(checks["candidate-regression"]["exit"], 0)

    def test_fresh_verification_failure_is_repaired_before_runner_drains(self):
        self.launch(
            dict(self.patch, limits={"calls": 4}),
            write={"tests/test_behavior.py": TEST, "new.py": "# change\n"},
        )
        run = parse(self.cli("run", "demo", "--auto-verify", "--auto-revise", "--json"))
        self.assertEqual(run["revisions"], [{"id": "T001", "revision": 2}])
        self.assertEqual(run["by_purpose"], {"work": 1, "critic": 1})
        self.assertFalse(run["integrated"])
        self.assertEqual(self.show()["reason"], "verification incomplete")
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_only_actionable_unattended_test_failures_are_returned(self):
        first = self.patch["seeds"][0]
        second = dict(first, key="b", question="Break a focused test")
        third = dict(first, key="c", question="Defer a broken patch")
        self.launch(
            dict(self.patch, seeds=[first, second, third]),
            by_question={
                first["question"]: {"new.py": "# missing a test\n"},
                second["question"]: {"tests/test_bad.py": TEST + "        self.fail()\n"},
                third["question"]: {"new.py": "# deferred\n"},
            },
        )
        self.cli("run", "demo", "--auto-verify")
        self.cli("decide", "T003", "defer", "--revision", "2", "--note", "Wait")
        result = parse(self.cli("approve-all", "demo", "--reckless", "--merge", "--json"))
        self.assertEqual(
            {tid: entry["reason"] for tid, entry in result["revisions"].items()},
            {"T001": "missing regression", "T002": "candidate tests"},
        )
        self.assertEqual(self.show("T003")["state"], "inbox")
        self.assertFalse(result["reviews"] or result["merged"])
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)

    def test_proof_policy_distinguishes_prose_from_holes(self):
        folder = self.repo / "agda"
        folder.mkdir()
        (folder / "All.agda").write_text("import Healing\n")
        source = "{-# OPTIONS --safe --without-K #-}\nmodule Healing where\n"
        path = folder / "Healing.agda"
        for suffix, expected in (
            ("  -- Can we prove this?\n", "pass"),
            ("  proof = tt  -- What about the converse?\n", "pass"),
            ("  proof = ?  -- Missing proof\n", "fail"),
            ("  -- --safe\n  proof = ?\n", "fail"),
            ("  postulate forbidden : Set\n", "fail"),
            ("  {-# TERMINATING #-}\n", "fail"),
        ):
            path.write_text(source + suffix)
            self.assertEqual(
                verify.proof_policy(self.repo, ["agda/Healing.agda"])["status"], expected
            )
        (folder / "All.agda").write_text("-- import Healing\n")
        path.write_text(source)
        self.assertEqual(verify.proof_policy(self.repo, ["agda/Healing.agda"])["status"], "fail")

    def test_implementation_still_needs_a_failing_assertion(self):
        self.launch(write={"tests/test_behavior.py": TEST, "new.py": "# change\n"})
        self.check_batch("T001", code=3)
        self.assertIn("verification incomplete", self.cli("inbox"))
        checks = self.show()["packet"]["evidence"]["verification"]
        self.assertEqual(checks["base-regression"]["status"], "fail")
        self.assertEqual(checks["candidate-regression"]["status"], "pass")
        batch = parse(self.cli("approve-all", "demo", "--merge", "--reckless", "--json"))
        self.assertEqual(batch["skipped"], {"T001": "failed verification"})
        self.assertEqual(self.git("rev-parse", "HEAD"), self.head)
        self.assertFalse(self.db("SELECT * FROM decisions"))

    def test_fix_with_a_focused_regression(self):
        (self.repo / "old.py").write_text("value = 0\n")
        self.git("add", "old.py")
        self.git("commit", "-qm", "original behavior")
        test = TEST + "        from old import value\n        self.assertEqual(value, 1)\n"
        self.launch(write={"tests/test_behavior.py": test, "old.py": "value = 1\n"})
        result = self.check_batch("T001")
        self.assertEqual(result["checks"]["T001"]["base-regression"]["exit"], 1)
        self.assertEqual(result["checks"]["T001"]["candidate-regression"]["exit"], 0)
        self.cli("integrate", "--confirm", result["confirmation"])
        self.assertEqual((self.repo / "old.py").read_text(), "value = 1\n")

    def test_critic_and_diff_guards(self):
        self.launch(write={"tests/test_a.py": TEST}, critic={"unresolved": ["Wrong expectation"]})
        self.assertEqual(self.preview("--campaign", "demo")["tasks"], [])
        self.cli("integrate", "T001", code=3)
        self.launch(
            dict(self.patch, id="next"),
            write={"tests/test_b.py": TEST},
            critic={"qualifications": ["Fixture only"]},
        )
        preview = self.preview("T002")
        self.assertEqual(preview["tasks"][0]["qualifications"], ["Fixture only"])
        aid = self.show("T002")["attempts"][0]["id"]
        (self.state / "evidence" / str(aid) / "candidate.diff").write_text("altered")
        self.cli("integrate", "T002", "--trusted", preview["preview"], code=3)
        self.assertFalse(self.db("SELECT * FROM decisions"))

    def test_artifacts_and_explicit_authority(self):
        seed = dict(self.demo["seeds"][0], role="experiment")
        self.launch(
            dict(self.demo, seeds=[seed]),
            result=dict(negative(), artifacts=["input.txt"]),
            write={".rmgr-scratch/input.txt": "reproduction notes"},
        )
        self.cli("promote", "T001", "--as", "implementation", code=2)
        self.cli("promote", "T001", "--as", "regression-test", "--path", "new.py", code=2)
        self.cli(
            "promote",
            "T001",
            "--as",
            "implementation",
            "--behavior",
            "Save the result",
            "--path",
            "research_manager",
            code=2,
        )
        self.cli("promote", "T001", "--as", "regression-test")
        self.cli("run", "promote-T001")
        self.assertIn("reproduction notes", (self.state / "evidence/3/prompt").read_text())
        self.assertFalse((self.state / "trees/3/.rmgr-scratch").exists())
        self.cli("promote", "T002", "--as", "regression-test", code=3)
        self.cli(
            "promote",
            "T001",
            "--id",
            "fix",
            "--as",
            "implementation",
            "--behavior",
            "Save the result",
            "--path",
            "new.py",
            "--path",
            "tests/test_fix.py",
        )
        self.assertEqual(parse(self.show("T003")["scope"]), ["new.py", "tests/test_fix.py"])
        (self.state / "evidence/1/artifacts/input.txt").write_text("different content")
        self.cli("run", "fix")
        self.assertEqual(self.show("T003")["reason"], "quarantine")
