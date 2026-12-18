"""Offline regression for the two case 07 searches and their independent reviews."""

from unittest import TestCase

from fixture import Repo

from research_manager import policy, protocol, verify
from research_manager.fake import answer, negative
from research_manager.store import PACKAGE, encode, parse

FOLLOWUP = {
    "role": "experiment",
    "question": "Can an interleaved commitment affect the other speaker's solo verdict?",
    "accept": ["Compare both actor orders, controlling for global turn numbers."],
    "why": "Neither search varied commitments by both speakers in one sequence.",
}


def search(count, strategy):
    # The original authors included context of all three kinds and no proposals.
    result = negative()
    claim = result["claims"][0]
    finding = f"No cross-speaker leakage in {count} comparisons."
    return dict(
        result,
        summary=finding,
        claims=[
            dict(claim, kind="text", statement="Local mapping of 681 and 2014"),
            dict(claim, kind="interpretation", statement="Rival historical reading"),
            dict(claim, statement=finding, scope=f"{count} paired replays"),
            dict(claim, kind="proof", statement="Existing Agda grant lemma"),
        ],
        limitations=["Domain: two speakers and four probes", "Strategy: " + strategy, f"Stop: {count}"],
        reproduction=["Replay case 07 from an empty session in both speaker directions."],
        objection="The natural count alone could conceal leakage.",
    )


def assessment(result, proposals=()):
    # Both old critics put these four qualifications into the only available
    # list, unresolved. Global turn numbering was their strongest objection.
    return dict(
        answer("critic"),
        observed=["Recovered AMBIGUOUS, OPPOSED, OPEN, SUPPORTED.", result["summary"]],
        objection="A new turn shifts provenance while the verdict stays fixed.",
        reproduction="Independently enumerated both speaker directions and all four probes.",
        qualifications=[*result["limitations"], "Agda and external editions were outside this test."],
        followups=list(proposals),
    )


class Progression(Repo):
    def test_mixed_supported_and_refuted_reports_on_unchanged_sources(self):
        from research_manager.supervisor import premise

        seed = dict(self.demo["seeds"][0], inputs=["casaubon/dialogue.py", "agda/Councils.agda"])
        self.add(dict(self.demo, seeds=[seed, dict(seed, key="b", question="Counterexample?")]))
        report = search(240, "enumerate signed claims")
        script = {
            "a/work": {"result": dict(report, outcome="supported", followups=[FOLLOWUP])},
            "b/work": {"result": dict(report, outcome="refuted")},
            "work": {"kind": "negative"},
        }
        self.cli("run", "demo", *self.script(script))
        for tid in ("T001", "T002"):
            t = self.show(tid)
            self.assertEqual(t["state"], "accepted")
            self.assertEqual(t["packet"]["evidence"]["author"]["checks"], {})
            data = premise(t["packet"])["evidence"]
            self.assertEqual(data["accepted_claims"], [report["claims"][2]])
        self.assertEqual(self.show("T003")["state"], "accepted")

    def test_wills_live(self):
        self.add(parse((PACKAGE / "examples/morning.json").read_bytes()))  # reserve T001 and T002
        wills = parse((PACKAGE / "examples/wills.json").read_bytes())
        self.add(dict(wills, id="wills-live"))
        scope = search(360, "paired changes to readings, grants and commitments")
        oracle = search(7020, "all sequences of zero to three actor moves")
        interleaved = search(16, "alternate commitments in both speaker orders")
        script = {
            "scope/work": {"result": scope},
            "scope/critic": {"result": assessment(scope)},
            "oracle/work": {"result": oracle},
            "oracle/critic": {"result": assessment(oracle, [FOLLOWUP])},
            "T005/work": {"result": interleaved},
            "T005/critic": {"result": assessment(interleaved)},
        }
        self.cli("run", "wills-live", "--max-calls", "6", *self.script(script))
        self.cli("run", "wills-live")
        self.assertFalse(parse(self.cli("inbox", "--json"))["tasks"])
        for tid, result in (("T003", scope), ("T004", oracle)):
            task = self.show(tid)
            self.assertEqual(task["state"], "accepted")
            data = task["packet"]["evidence"]
            self.assertEqual(data["author"]["checks"], {})
            self.assertEqual(data["accepted_kind"], "computation")
            self.assertEqual(data["author"]["result"], result)
            self.assertEqual(data["critic"]["result"]["qualifications"][:3], result["limitations"])
            folder = self.state / "evidence" / str(data["critic"]["id"])
            prompt = parse((folder / "prompt").read_text().splitlines()[-1])
            self.assertEqual(prompt["bounds"], result["limitations"])
            self.assertNotIn(result["summary"], encode(prompt))
            display = self.cli("show", tid)
            self.assertIn("interpretation (context only)", display)
            self.assertIn("Critic qualifications", display)
            self.assertNotIn("accept / revise", display)

        parent, child = self.show("T004"), self.show("T005")
        self.assertEqual(parent["suggestions"][0]["purpose"], "critic")
        self.assertEqual(child["parent"], "T004")
        self.assertEqual(child["state"], "accepted")
        self.assertEqual(child["budget"]["spent"], 6)
        self.assertEqual([a["purpose"] for a in child["attempts"]], ["work", "critic"])
        self.assertFalse(self.db("SELECT * FROM decisions"))
        edge = self.db("SELECT * FROM dependencies WHERE task='T005'")[0]
        self.assertEqual(edge["required_revision"], parent["revision"])
        self.assertEqual(edge["evidence_hash"], parent["digest"])
        prompt = (self.state / "evidence" / str(child["attempts"][0]["id"]) / "prompt").read_text()
        prior = parse(prompt.splitlines()[-1])["prior"][0]["evidence"]
        self.assertEqual(prior["accepted_claims"], [oracle["claims"][2]])
        self.assertEqual(prior["limitations"], oracle["limitations"])
        self.assertEqual(prior["qualifications"], assessment(oracle)["qualifications"])
        self.assertNotIn("Rival historical reading", prompt)

    def test_disputed_results_do_not_spawn(self):
        a = self.demo["seeds"][0]
        self.add(dict(self.demo, seeds=[a, dict(a, key="b", question="Second?")]))
        review = dict(answer("critic"), followups=[FOLLOWUP])
        script = {
            "work": {"result": dict(negative(), followups=[FOLLOWUP])},
            "a/critic": {"result": dict(review, unresolved=["One actor direction was omitted."])},
            "b/critic": {
                "result": dict(review, verdict="refuted", reproduction_status="not_reproduced")
            },
        }
        self.cli("run", "demo", *self.script(script))
        inbox = parse(self.cli("inbox", "--json"))["tasks"]
        self.assertEqual(
            [t["reason"] for t in inbox], ["unresolved critic objections", "critic refutation"]
        )
        self.assertEqual(len(self.db("SELECT * FROM tasks")), 2)
        self.assertFalse(self.db("SELECT * FROM suggestions"))
        report = self.cli("report", "demo")
        self.assertIn("One actor direction was omitted.", report)
        self.assertIn("[T002]", report.split("## Refutations")[1].split("##")[0])


class Gates(TestCase):
    def setUp(self):
        self.task = {"role": "research", "acceptance": '["Replay"]', "inputs": '["sources/07-wills"]'}
        self.work = {"result": search(360, "paired changes")}
        self.review = assessment(self.work["result"])

    def test_critic_contract_and_decisions(self):
        for change, reason in [
            ({}, None),
            ({"verdict": "challenge"}, "unresolved critic objections"),
            ({"verdict": "inconclusive"}, "inconclusive critique"),
            ({"reproduction_status": "not_attempted"}, "independent reproduction required"),
            ({"reproduction_status": "not_reproduced"}, "independent reproduction required"),
            ({"criteria_basis": "human_judgment"}, "human assessment required"),
        ]:
            with self.subTest(change=change):
                review = dict(self.review, **change)
                protocol.validate("critic", review)
                self.assertEqual(policy.review_reason(self.task, self.work, review), reason)
        for change in [
            {"verdict": "maybe"},
            {"reproduction_status": "likely"},
            {"objection": ""},
            {"followups": [dict(FOLLOWUP, role="implement")]},
        ]:
            with self.assertRaises(ValueError):
                protocol.validate("critic", dict(self.review, **change))

    def test_legacy_ambiguity_needs_explicit_assessment(self):
        old = {k: self.review[k] for k in ("verdict", "observed", "objection", "reproduction")}
        old["unresolved"] = self.review["qualifications"]
        self.assertEqual(policy.review_reason(self.task, self.work, old), "unresolved critic objections")
        old["unresolved"] = []
        self.assertEqual(
            policy.review_reason(self.task, self.work, old), "independent reproduction required"
        )
        self.assertIsNone(policy.review_reason(self.task, self.work, self.review))

    def test_reproduced_refutation_of_a_hypothesis_can_pass(self):
        work = {"result": dict(negative(), outcome="refuted")}
        self.assertIsNone(policy.review_reason(self.task, work, answer("critic")))

    def test_required_checks_and_authority_still_block(self):
        for status in ("skipped", "unavailable", "fail"):
            work = dict(self.work, checks={"proof": {"status": status}})
            self.assertEqual(policy.review_reason(self.task, work, self.review), "verification required")
        patch = dict(self.task, role="implement")
        changed = dict(self.work, changed=["casaubon/dialogue.py"])
        self.assertIn("regression", verify.pending(patch, changed, {"purpose": "work"}))
        self.assertEqual(policy.review_reason(patch, changed, self.review), "human assessment required")
        self.assertEqual(
            policy.review_reason(self.task, changed, self.review), "human assessment required"
        )
        more = dict(self.task, acceptance='["One","Two","Three"]')
        self.assertEqual(
            policy.review_reason(more, self.work, self.review), "criterion coverage requires review"
        )
        r = self.work["result"]
        for change in [
            {"claims": [r["claims"][1]]},
            {"claims": [r["claims"][0], r["claims"][1]]},
            {"reproduction": []},
            {"followups": [dict(FOLLOWUP, role="implement")]},
        ]:
            self.assertIsNotNone(
                policy.review_reason(self.task, {"result": dict(r, **change)}, self.review)
            )
