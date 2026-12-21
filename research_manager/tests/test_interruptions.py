"""Regression tests for suspended workers and interrupted advisory reviews."""

import os
import time
import unittest
from unittest.mock import patch

from fixture import Repo
from research_manager import policy, protocol, runner, supervisor, synthesis
from research_manager.store import Store


class ClockTests(unittest.TestCase):
    def clock(self, attempt=4600, campaign=10000):
        with patch.object(supervisor.time, "monotonic", return_value=50), \
                patch.object(supervisor.time, "time", return_value=1000):
            return supervisor.AttemptClock(attempt, campaign, 60)

    def test_sleep_preserves_only_unspent_runtime(self):
        clock = self.clock()
        # 70 seconds of execution and an hour asleep.
        self.assertFalse(clock.expired(120, 4670))
        self.assertEqual(clock.heartbeat(120, 4670, 10000), 8200)
        self.assertFalse(clock.expired(3649, 8199))
        self.assertTrue(clock.expired(3650, 8200))

    def test_absolute_end_and_shortening_survive_wake(self):
        clock = self.clock(campaign=4800)
        self.assertTrue(clock.expired(120, 4800))
        self.assertEqual(clock.heartbeat(120, 4670, 4700), 4700)
        self.assertTrue(clock.expired(150, 4700))

    def test_launch_delay_and_clock_rollback_do_not_refill_runtime(self):
        self.assertTrue(self.clock(attempt=4590).expired(3640, 800))
        self.assertTrue(self.clock(attempt=5000).expired(3650, 800))


class SynthesisReferences(unittest.TestCase):
    def test_five_four_digit_ids_fit_without_clipping(self):
        tasks = "T1581, T1582, T1564, T1626, T1602"
        schema = protocol.SCHEMAS["synthesis"]["properties"]["results"]
        protocol.check(schema, [dict(task=tasks, finding="test", limitation="local")])

    def test_each_citation_is_checked_and_can_be_retained_separately(self):
        data = {"changes": [{"task": "T003"}],
                "previous": [{"report": {"results": [{"task": "T001, T002"}]}}]}
        valid = {"results": [{"task": "T002, T003"}]}
        self.assertTrue(synthesis.verified_references(data, valid))
        for group in ("T001, T004", "T001,", "T002, T002", "T001-T003", "T003 and T001"):
            self.assertFalse(synthesis.verified_references(data, {"results": [{"task": group}]}))
        valid["results"].append({"task": "T003"})
        self.assertFalse(synthesis.verified_references(data, valid))


class ReviewRetry(Repo):
    def interrupted(self, purpose):
        self.add(dict(self.demo, limits={"calls": 4, "retries": 1}))
        prior = os.getcwd()
        try:
            os.chdir(self.repo)
            s = Store(self.state.parent)
        finally:
            os.chdir(prior)
        self.addCleanup(s.db.close)
        self.db("UPDATE campaigns SET started=?,deadline=?,calls_reserved=1",
                time.time(), time.time() + 7200)
        self.db("UPDATE tasks SET state='cancelled'")
        with s.write():
            tid = policy.insert(s, s.campaign("demo"), dict(
                role="planner", question="What survives?", accept=["Read only."]))
            s.event("demo", purpose + "_round", tid, base=self.head, count=40, through=1,
                    changes=[dict(task="T1600"), dict(task="T1602")], previous=[],
                    passage=dict(excerpt="unum"))
            s.sql("""INSERT INTO attempts(task,revision,purpose,ordinal,state,run_nonce,
                     base_oid,reason,created) VALUES(?,1,?,1,'failed','fixture',?,'deadline','then')""",
                  tid, purpose, self.head)
            s.transition(tid, "failed", "deadline")
        return s, tid

    def check_retry(self, purpose):
        s, tid = self.interrupted(purpose)
        self.cli("retry", tid, "--reason", "sleep")
        self.assertIsNone(runner.claim(s, "demo", time.time()))
        self.assertEqual(s.campaign("demo")["calls_reserved"], 1)
        self.assertEqual(s.task(tid)["state"], "queued")
        aid, _ = runner.claim(s, "demo", time.time(), rolling_head=True,
                              **{purpose + "_every": 40})
        a = s.one("SELECT * FROM attempts WHERE id=?", aid)
        self.assertEqual((a["task"], a["purpose"], a["base_oid"], a["ordinal"]),
                         (tid, purpose, self.head, 2))
        self.assertEqual(s.campaign("demo")["calls_reserved"], 2)
        with s.write():
            runner.imported(s, a, {"reason": "deadline"})
        self.cli("retry", tid, "--reason", "exhausted", code=3)

    def failed_citation(self, kind):
        s, tid = self.interrupted(kind)
        a = s.one("SELECT * FROM attempts WHERE task=?", tid)
        bad = {"results": [{"task": "T160"}]} if kind == "synthesis" else {"quotation": "duo"}
        with s.write():
            runner.imported(s, a, {"result": bad})
        self.assertEqual(s.task(tid)["reason"], "unverified review reference")
        return s, tid, bad

    def test_only_one_automatic_attempt_for_rejected_synthesis(self):
        s, tid, bad = self.failed_citation("synthesis")
        opts = dict(rolling_head=True, synthesis_every=40)
        self.assertIsNone(runner.claim(s, "demo", time.time(), **opts))
        self.assertIsNone(runner.claim(s, "demo", time.time(), auto_revise=True))
        aid, _ = runner.claim(s, "demo", time.time(), **opts, auto_revise=True)
        a = s.one("SELECT * FROM attempts WHERE id=?", aid)
        self.assertEqual((a["task"], a["purpose"], a["base_oid"], a["ordinal"]),
                         (tid, "synthesis", self.head, 2))
        self.assertEqual(s.campaign("demo")["calls_reserved"], 2)
        with s.write():
            runner.imported(s, a, {"result": bad})
        self.assertIsNone(runner.claim(s, "demo", time.time(), **opts, auto_revise=True))
        self.assertEqual(s.task(tid)["state"], "failed")
        self.assertFalse(s.rows("SELECT 1 FROM events WHERE kind='synthesis_report'"))

    def test_corrected_synthesis_is_checked_against_the_frozen_round(self):
        s, tid, _ = self.failed_citation("synthesis")
        opts = dict(rolling_head=True, synthesis_every=40, auto_revise=True)
        self.db("UPDATE campaigns SET calls_reserved=4")
        self.assertIsNone(runner.claim(s, "demo", time.time(), **opts))
        self.db("UPDATE campaigns SET calls_reserved=1")
        aid, _ = runner.claim(s, "demo", time.time(), **opts)
        a = s.one("SELECT * FROM attempts WHERE id=?", aid)
        good = {"results": [{"task": "T1600, T1602"}]}
        with s.write():
            runner.imported(s, a, {"result": good})
        self.assertEqual(s.task(tid)["state"], "accepted")
        rows = synthesis.reports(s, "demo", "synthesis", history=True)
        self.assertEqual([row["report"] for row in rows], [good])
        self.assertEqual(len(s.rows("SELECT 1 FROM attempts WHERE task=?", tid)), 2)

    def test_invalid_quotation_stays_failed(self):
        s, tid, _ = self.failed_citation("historian")
        self.assertIsNone(runner.claim(s, "demo", time.time(), auto_revise=True,
                                       historian_every=20, synthesis_every=40))
        self.assertEqual(s.task(tid)["state"], "failed")

    def test_historian_stays_a_historian(self):
        self.check_retry("historian")

    def test_synthesis_keeps_original_assignment(self):
        self.check_retry("synthesis")

    def test_non_advisory_planner_stays_blocked(self):
        _, tid = self.interrupted("replan")
        self.cli("retry", tid, "--reason", "not a read-only report", code=3)

    def test_no_retry_of_invalid_report(self):
        _, tid = self.interrupted("synthesis")
        self.db("UPDATE attempts SET reason='schema'")
        self.cli("retry", tid, "--reason", "invalid", code=3)
