"""Operator batches and concurrent edits in an isolated campaign."""

import os

from test_evidence import StubRepo

from research_manager import policy, runner
from research_manager.store import PACKAGE, Store, encode, parse


def assignment(key, path):
    return {
        "key": key,
        "role": "implement",
        "paths": [path],
        "priority": 95,
        "question": f"Investigate {key}",
        "accept": ["Check the result"],
    }


class Enqueue(StubRepo):
    def test_spaced_launches_keep_review_priority_and_can_drain(self):
        self.add(dict(self.patch, limits={"jobs": 4}))
        data = {
            "name": "research",
            "seeds": [assignment("first", "new.py"), assignment("second", "old.py")],
            "spacing_calls": 3,
        }
        for invalid in (-1, True, 1.5):
            self.batch(dict(data, spacing_calls=invalid), "--apply", code=2)
        self.assertEqual(self.batch(data)["release_calls"], {"first": 0, "second": 3})
        result = self.batch(data, "--apply")
        self.db("UPDATE campaigns SET deadline=1000")
        saved = os.getcwd()
        try:
            os.chdir(self.repo)
            s = Store(self.state.parent)
            self.addCleanup(s.db.close)
            self.assertEqual(runner.spaced_tasks(s, "demo"), {"T002": 0, "T003": 3})
            self.assertEqual(result["tasks"]["second"], "T003")
            runner.claim(s, "demo", 10)
            self.assertEqual(runner.next_ready(s, "demo", 11, False)["id"], "T001")
            runner.claim(s, "demo", 11)
            self.assertIsNone(runner.next_ready(s, "demo", 12, False))
            s.sql("UPDATE attempts SET state='done'")
            s.transition("T002", "awaiting_critic")
            self.assertEqual(runner.next_ready(s, "demo", 12, False)["id"], "T002")
            s.transition("T002", "accepted")
            s.transition("T001", "accepted")
            self.assertEqual(runner.next_ready(s, "demo", 12, False)["id"], "T003")
            s.transition("T001", "ready")
            s.sql("UPDATE campaigns SET calls_reserved=3")
            self.assertEqual(runner.next_ready(s, "demo", 13, False)["id"], "T003")
        finally:
            os.chdir(saved)

    def batch(self, data, *args, code=0):
        path = self.tmp / "batch.json"
        path.write_text(encode(data))
        result = self.cli("enqueue", "demo", str(path), *args, code=code)
        return parse(result) if not code else result

    def test_preview_and_atomic_replay_preserve_clock_calls_and_original_grants(self):
        self.launch(write={"old.py": "one = 1\n"})
        before = self.db("SELECT * FROM campaigns")[0]
        events = self.db("SELECT * FROM events")
        data = {
            "name": "papers",
            "criteria": ["Keep the examples offline"],
            "seeds": [
                assignment("first", "new.py"),
                dict(assignment("second", "tests/test_case.py"), depends_on=["first"]),
            ],
        }
        args = ("--jobs", "4")
        preview = self.batch(data, *args)
        self.assertEqual(preview["status"], "preview")
        self.assertEqual(self.db("SELECT * FROM events"), events)
        self.assertEqual(self.db("SELECT * FROM campaigns"), [before])
        self.assertEqual(len(self.db("SELECT * FROM tasks")), 1)
        result = self.batch(data, *args, "--apply")
        self.assertEqual(result["tasks"], {"first": "T002", "second": "T003"})
        self.assertEqual(parse(self.show("T002")["acceptance"])[-1], data["criteria"][0])
        self.assertEqual(
            self.db("SELECT prerequisite FROM dependencies"), [{"prerequisite": "T002"}]
        )
        after = self.db("SELECT * FROM campaigns")[0]
        self.assertEqual(after, dict(before, limits=encode(dict(parse(before["limits"]), jobs=4))))
        self.assertEqual(self.batch(data, *args, "--apply")["status"], "already applied")
        self.batch(data, "--jobs", "3", "--apply", code=3)
        self.assertEqual(parse(self.db("SELECT limits FROM campaigns")[0]["limits"])["jobs"], 4)
        self.assertEqual(len(self.db("SELECT * FROM tasks")), 3)
        self.assertEqual(len(self.db("SELECT * FROM attempts")), 2)
        self.assertIn("papers", self.cli("log", "demo"))

    def test_reject_invalid_batches_without_partial_writes(self):
        self.add(dict(self.patch, limits={"max_tasks": 3}))
        one = assignment("one", "new.py")
        two = assignment("two", "old.py")
        for bad in (
            dict(two, paths=["README.md"]),
            dict(two, key="a"),
            dict(two, paths=[]),
            dict(two, question="  INVESTIGATE    ONE "),
            dict(two, depends_on=["unknown"]),
            dict(two, role="experiment"),
            dict(two, paths=["research_manager/runner.py"]),
        ):
            with self.subTest(bad=bad):
                self.batch({"name": "bad", "seeds": [one, bad]}, "--jobs", "4", "--apply", code=2)
        self.batch(
            {"name": "bad", "seeds": [one, two, assignment("third", "tests")]}, "--apply", code=2
        )
        self.batch({"name": "zero", "seeds": [one]}, "--apply", "--jobs", "0", code=2)
        self.assertEqual(len(self.db("SELECT * FROM tasks")), 1)
        self.assertEqual(parse(self.db("SELECT limits FROM campaigns")[0]["limits"])["jobs"], 2)
        self.assertFalse(self.db("SELECT * FROM events WHERE kind='enqueued'"))

    def test_parallel_claims_skip_parent_and_child_scopes_without_starving_critics(self):
        seeds = [
            assignment("one", "tests/sub/a.py"),
            assignment("parent", "tests"),
            assignment("same", "tests/sub/a.py"),
            assignment("sibling", "tests/sub/b.py"),
            assignment("other", "old.py"),
        ]
        self.add(dict(self.patch, limits={"jobs": 4}, seeds=seeds))
        self.db("UPDATE campaigns SET deadline=1000")
        saved = os.getcwd()
        try:
            os.chdir(self.repo)
            s = Store(self.state.parent)
            self.addCleanup(s.db.close)
            for _ in range(3):
                self.assertIsNotNone(runner.claim(s, "demo", 10, avoid_overlap=True))
            self.assertEqual(
                [r["task"] for r in s.rows("SELECT task FROM attempts ORDER BY id")],
                ["T001", "T004", "T005"],
            )
            self.assertIsNone(runner.claim(s, "demo", 10, avoid_overlap=True))
            s.sql("UPDATE attempts SET state='done' WHERE task='T001'")
            s.transition("T001", "awaiting_critic")
            aid, _ = runner.claim(s, "demo", 11, avoid_overlap=True)
            self.assertEqual(
                s.one("SELECT task,purpose FROM attempts WHERE id=?", aid),
                {"task": "T001", "purpose": "critic"},
            )
            self.assertIsNone(runner.claim(s, "demo", 11, avoid_overlap=True))
            s.sql("UPDATE attempts SET state='done'")
            s.sql("UPDATE tasks SET state='accepted' WHERE state IN ('critiquing','running')")
            self.assertIsNotNone(runner.claim(s, "demo", 12, avoid_overlap=True))
            self.assertEqual(s.task("T002")["state"], "running")
            self.assertIsNone(runner.claim(s, "demo", 12, avoid_overlap=True))
            self.assertIsNotNone(runner.claim(s, "demo", 12))
        finally:
            os.chdir(saved)

    def test_case_study_assignments_are_distinct_and_scoped(self):
        items = []
        for name in ("research-writing", "code-organization"):
            data = parse((PACKAGE / "examples" / (name + ".json")).read_bytes())
            items.extend(data["seeds"])
        policy.validate_seeds(items, {"max_tasks": 64}, ["casaubon", "docs", "tests", "README.md"])
        paths = []
        for item in items:
            for path in item["inputs"]:
                self.assertTrue((PACKAGE.parent / path).exists(), path)
            self.assertEqual(item["role"], "implement")
            self.assertTrue(any(p.startswith("tests/test_") for p in item["paths"]))
            paths.extend(item["paths"])
        self.assertEqual(len(paths), len(set(paths)))
        for path in (PACKAGE.parent / "docs/studies").glob("*.md"):
            self.assertIn(str(path.relative_to(PACKAGE.parent)), paths)

    def test_running_a_batch_records_the_mode_and_names_the_edited_file(self):
        self.launch(write={"old.py": "before = 1\n"})
        task = assignment("extra", "new.py")
        self.batch({"name": "extra", "seeds": [task]}, "--apply", "--jobs", "4")
        from research_manager.fake import negative

        (self.tmp / "response").write_text(
            encode({"write": {"new.py": "after = 2\n"}, "result": negative()})
        )
        run = parse(self.cli("run", "demo", "--avoid-overlap", "--fast-n-loose", "--json"))
        self.assertTrue(run["avoid_overlap"])
        self.assertEqual(run["calls"], 2)
        self.assertEqual(self.git("log", "-1", "--format=%s"), "Integrate T002 · new.py")
        self.assertIn("disjoint edit scopes", self.cli("summary", "demo"))
