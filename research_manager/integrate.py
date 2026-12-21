"""Inspect frozen patches, test a private combined tree, then explicitly fast-forward."""

import fcntl
import re
import sys
import tempfile
import time
import uuid
from pathlib import Path

from . import casebook, evidence, policy, promote, prose, verify
from .store import Conflict, encode, git, lock, parse, sha

RECKLESS_AUTHOR = "rmgr approve-all --reckless"
# Older runners suppressed Git's stderr, including the missing-identity diagnostic.
LEGACY_COMMIT_FAILURE = "git commit-tree failed. Check checkout, revision and permissions."
IDENTITY_FAILURE = (
    "Git cannot resolve the commit identity. Check git var GIT_AUTHOR_IDENT and "
    "git var GIT_COMMITTER_IDENT, configure user.name and user.email, then restart --auto-verify."
)


def require_identity(root):
    """Use the same Git environment as the integration commit, without creating an object."""
    try:
        for name in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
            git(root, "var", name)
    except Conflict as exc:
        raise Conflict(IDENTITY_FAILURE) from exc


def fingerprint(value):
    return sha(encode(value).encode())[:20]


def snapshot(t):
    return {
        key: t[key]
        for key in (
            "id",
            "campaign",
            "state",
            "revision",
            "digest",
            "base_oid",
            "candidate_oid",
            "scope",
            "stale",
        )
    }


def reckless_approval(s, t):
    return t["state"] == "accepted" and bool(
        s.rows(
            """SELECT 1 FROM decisions WHERE task=? AND revision=? AND packet_digest=?
           AND action='accept' AND author=?""",
            t["id"],
            t["revision"],
            t["digest"],
            RECKLESS_AUTHOR,
        )
    )


def bulk_blocker(data):
    work = data.get("author") or {}
    if not work.get("result") or work.get("reason"):
        return "no completed author receipt"
    critic = (data.get("critic") or {}).get("result", {})
    if critic.get("verdict") in ("refuted", "challenge") or critic.get("unresolved"):
        return "substantive critic objection"
    for checks in (work.get("checks", {}), data.get("verification", {})):
        if any(check["status"] == "fail" for check in checks.values()):
            return "failed verification"
    return None


def eligibility(s, t, *, reckless=False):
    if t["role"] != "implement" or not t["candidate_oid"]:
        return "no implementation candidate"
    if t["stale"] or t["state"] not in ("inbox", "accepted"):
        return "stale" if t["stale"] else t["state"]
    if s.rows("SELECT 1 FROM events WHERE kind='integrated' AND task=?", t["id"]):
        return "already integrated"
    data = policy.checked_packet(t)["evidence"]
    if reckless:
        if not reckless_approval(s, t):
            return "requires explicit bulk approval of this revision"
        return bulk_blocker(data)
    critic = (data.get("critic") or {}).get("result", {})
    if critic.get("verdict") != "pass" or critic.get("unresolved", True):
        return "critic did not pass or has unresolved objections"
    if critic.get("reproduction_status") != "reproduced" or len(critic["observed"]) < len(
        parse(t["acceptance"])
    ):
        return "independent assessment incomplete"
    work = data.get("author", {})
    if (
        work.get("result", {}).get("outcome") in (None, "partial", "blocked")
        or work["result"]["question_for_owner"]
    ):
        return "author needs review"
    return None


def untouched_review(s, tid):
    rows = s.rows(
        """SELECT seq,kind FROM events WHERE task=?
           AND kind IN ('inbox', 'decision', 'integration_blocked')
           ORDER BY seq DESC LIMIT 1""",
        tid,
    )
    if rows and rows[0]["kind"] == "inbox":
        return rows[0]["seq"]


def verification_events(s, task):
    """A failed commit creation can precede the normal pair of verification packets."""
    events = s.rows(
        """SELECT seq,kind,payload FROM events WHERE task=?
           AND kind IN ('inbox','decision','integration_blocked') ORDER BY seq DESC LIMIT 4""",
        task["id"],
    )
    if [e["kind"] for e in events] == [
        "integration_blocked", "inbox", "integration_blocked", "inbox"
    ]:
        previous = parse(events[3]["payload"])
        if (
            parse(events[2]["payload"]).get("reason") in (LEGACY_COMMIT_FAILURE, IDENTITY_FAILURE)
            and previous.get("reason") == "verification required"
            and previous.get("revision") == task["revision"] - 1
        ):
            return [events[0], events[1], events[3]]
    return events[:3]


def automatic_failure(s, t, data):
    """Classify a failed unattended check. Never retry an operator's verification,
    a deferral (including one during checks), or a combined-tree conflict.
    """
    if t["reason"] != "verification incomplete" or eligibility(s, t):
        return None
    events = verification_events(s, t)
    if [e["kind"] for e in events] != ["integration_blocked", "inbox", "inbox"]:
        return None
    blocked, current, previous = [parse(e["payload"]) for e in events]
    if (
        not blocked["reason"].startswith(t["id"] + " verification incomplete · ")
        or current["revision"] != t["revision"]
        or previous["reason"] != "verification required"
    ):
        return None
    checks = data.get("verification", {})
    failed = {name for name, check in checks.items() if check["status"] != "pass"}
    base = checks.get("base-regression", {})
    paths = data["author"]["changed"]
    if checks.get("base-tests", {}).get("status") != "pass" or s.rows(
        "SELECT 1 FROM dependencies WHERE prerequisite=? AND evidence_hash IS NOT NULL", t["id"]
    ):
        return None
    paper = prose.profile(t, paths)
    if paper and failed and failed <= {"candidate-" + paper, "candidate-tests"}:
        if "candidate-tests" not in failed or (
            checks["candidate-tests"].get("exit") in (1, 2) and not checks["candidate-tests"].get("reason")
        ):
            return "paper evidence"
    if (
        failed == {"regression", "base-regression", "candidate-regression"}
        and checks["regression"].get("reason") == "no focused regression test"
        and all(
            checks[k]["status"] == "skipped" for k in ("base-regression", "candidate-regression")
        )
        and any(p == "tests" or verify.TEST_FILE.fullmatch(p) for p in parse(t["scope"]))
    ):
        return "missing regression"
    tests_only = all(verify.TEST_FILE.fullmatch(p) for p in paths)
    if failed == {"base-regression"} and (
        base.get("exit") == 0 and base.get("reason") == "expected focused failure on base"
    ):
        if not tests_only:
            return "base-regression"
        if "verification_policy" not in data:
            return "recheck"
    if failed == {"candidate-reachability"} and "verification_policy" not in data:
        return "recheck"
    # The focused suite copies new tests onto the original product too.
    # A faulty coverage test can therefore fail identically on both trees.
    expected = {"candidate-tests", "candidate-regression"}
    if tests_only and "candidate-regression" in failed:
        expected.add("base-regression")
    if (
        failed
        and failed <= expected
        and all(checks[k].get("exit") in (1, 2) and not checks[k].get("reason") for k in failed)
    ):
        return "candidate tests"
    return None


def commit_retry(s, task):
    """One retry after a failure to create the commit, before any checks or decisions."""
    if task["reason"] != "verification required":
        return None
    recent = s.rows(
        """SELECT seq,kind,payload FROM events WHERE task=?
           AND kind IN ('inbox','decision','integration_blocked') ORDER BY seq DESC LIMIT 2""",
        task["id"],
    )
    if [row["kind"] for row in recent] != ["integration_blocked", "inbox"]:
        return None
    blocked, pending = (parse(row["payload"]) for row in recent)
    if (
        blocked.get("reason") in (LEGACY_COMMIT_FAILURE, IDENTITY_FAILURE)
        and pending.get("reason") == task["reason"]
        and pending.get("revision") == task["revision"]
    ):
        return recent[1]["seq"]


def verification_start(s, task):
    if task["reason"] == "verification required":
        return untouched_review(s, task["id"]) or commit_retry(s, task)
    if task["reason"] == "verification complete":
        # A pause between the checks and fast-forward consumes no review.
        # Any intervening decision (even a deferral) cancels this exception.
        recent = verification_events(s, task)
        if [event["kind"] for event in recent] == ["integration_blocked", "inbox", "inbox"]:
            blocked, checked, pending = (parse(event["payload"]) for event in recent)
            if (
                blocked.get("reason") == "campaign paused"
                and checked.get("reason") == "verification complete"
                and checked.get("revision") == task["revision"]
                and pending.get("reason") == "verification required"
                and pending.get("revision") == task["revision"] - 1
            ):
                return recent[-1]["seq"]
        return None
    data = policy.checked_packet(task)["evidence"]
    if automatic_failure(s, task, data) == "recheck":
        return s.one(
            "SELECT max(seq) AS seq FROM events WHERE task=? AND kind='inbox'", task["id"]
        )["seq"]


def pending_verification(s, cid=None):
    """Include one fresh check for patches affected by a corrected verification rule."""
    rows = s.rows(
        """SELECT * FROM tasks t WHERE state='inbox' AND NOT stale AND role='implement'
           AND reason IN ('verification required','verification incomplete','verification complete')
           AND candidate_oid IS NOT NULL
           AND (? IS NULL OR campaign=?) ORDER BY seq""",
        cid,
        cid,
    )
    for task in rows:
        try:
            if verification_start(s, task) and not eligibility(s, task):
                yield task
        except Conflict:
            # A damaged packet needs individual review. Never group it or run its checks.
            continue


def active_auto_run(s):
    """For display only. A killed scheduler can leave a run without a stop event."""
    rows = s.rows(
        """SELECT seq,campaign,kind,payload FROM events
           WHERE kind IN ('run','stopped') ORDER BY seq DESC LIMIT 1"""
    )
    if not rows or rows[0]["kind"] != "run":
        return None
    run = rows[0]
    settings = parse(run["payload"])
    run["replan_minutes"] = settings.get("replan_minutes")
    run["editorial_minutes"] = settings.get("editorial_minutes")
    for key in ("synthesis_every", "historian_every"):
        run[key] = settings.get(key)
    run["auto_verify"] = bool(settings.get("auto_verify"))
    run["auto_revise"] = bool(settings.get("auto_revise"))
    run["avoid_overlap"] = bool(settings.get("avoid_overlap"))
    if not (run["auto_verify"] or run["auto_revise"]):
        return None
    if s.campaign(run["campaign"])["status"] != "open":
        return None
    try:
        with (s.state / "scheduler.lock").open("rb") as f:
            fcntl.flock(f, fcntl.LOCK_SH | fcntl.LOCK_NB)
    except BlockingIOError:
        return run
    except FileNotFoundError:
        pass
    return None


def verification_queue(s, cid=None):
    """Include the interval between individual and combined checks in the live view."""
    run = active_auto_run(s)
    pending = {t["id"]: t for t in pending_verification(s, cid)}
    if not run or cid not in (None, run["campaign"]):
        return {}, pending
    if not run["auto_verify"]:
        return run, pending
    for task in s.rows(
        """SELECT * FROM tasks WHERE campaign=? AND state='inbox' AND NOT stale
           AND role='implement' AND reason='verification complete'""",
        run["campaign"],
    ):
        if (untouched_review(s, task["id"]) or 0) > run["seq"]:
            pending[task["id"]] = task
    return run, pending


def check_scheduler(s):
    if run := active_auto_run(s):
        cid = run["campaign"]
        detail = (
            f"Auto-verify holds scheduler.lock for {cid}. Passing patches commit automatically."
            if run["auto_verify"]
            else f"Auto-revise holds scheduler.lock for {cid}. Eligible rejections return to the author."
        )
        raise Conflict(f"{detail} Follow progress with ./rmgr monitor {cid} --once")


def inspect_candidate(s, t):
    tid, base, oid = t["id"], t["base_oid"], t["candidate_oid"]
    data = policy.checked_packet(t)["evidence"]
    work = data["author"]
    diff = casebook.diff(s, t)
    if (
        work.get("candidate_oid") != oid
        or git(s.root, "rev-list", "-1", "--parents", oid).split() != [oid, base]
        or git(s.root, "rev-parse", "--verify", f"refs/rmgr/{t['campaign']}/{work['id']}") != oid
        or evidence.candidate_diff(s, base, oid) != diff.encode()
    ):
        raise Conflict(f"{tid} candidate or diff changed")
    before, after = evidence.tracked(s.root, base), evidence.tracked(s.root, oid)
    paths = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
    allowed = policy.scope(parse(t["scope"]))
    if (
        not paths
        or paths != work["changed"]
        or set(work["checks"]) != set(verify.pending(t, work, {"purpose": "work"}))
    ):
        raise Conflict(f"{tid} changed files or verification profiles disagree")
    for path in paths:
        policy.scope([path])
        if not policy.permits(allowed, path):
            raise Conflict(f"{tid} unauthorized path {path}")
    critic = (data.get("critic") or {}).get("result", {})
    return dict(
        **snapshot(t),
        paths=paths,
        diff=diff,
        finding=work["result"]["summary"],
        outcome=work["result"]["outcome"],
        criteria_basis=critic.get("criteria_basis", "unknown"),
        objection=critic.get("objection", "No independent assessment"),
        qualifications=critic.get("qualifications", []),
    )


def preview(s, args):
    skipped, pending = dict.fromkeys(args.exclude, "excluded"), []
    for t in promote.select(s, args.ids, args.campaign, args.exclude):
        reason = eligibility(s, t)
        if reason:
            skipped[t["id"]] = reason
        else:
            pending.append(inspect_candidate(s, t))
    if args.ids and skipped:
        raise Conflict("Ineligible selection " + encode(skipped))
    branch = git(s.root, "branch", "--show-current")
    batch = {"branch": branch, "head": s.head, "tasks": [], "skipped": skipped}
    included = {s.head}
    while pending:
        for item in pending:
            base = item["base_oid"]
            if base in included or (args.onto_head and git(s.root, "merge-base", base, s.head) == base):
                batch["tasks"].append(item)
                included.add(item["candidate_oid"])
                pending.remove(item)
                break
        else:
            raise Conflict(
                f"{pending[0]['id']} needs base {pending[0]['base_oid']}. "
                "Include its parent or inspect the difference and preview with --onto-head."
            )
    if batch["tasks"]:
        selection = "--campaign " + args.campaign if args.campaign else " ".join(args.ids)
        selection += "".join(" --exclude " + tid for tid in args.exclude)
        if args.onto_head:
            selection += " --onto-head"
        batch["preview"] = fingerprint(batch)
        batch["next"] = f"./rmgr integrate {selection} --trusted {batch['preview']}"
    else:
        batch["message"] = (
            "No eligible patches. Accepted findings can be promoted to implementation work."
        )
    return batch


def target(s, plan, *, automatic=False):
    if not plan["branch"] or git(s.root, "branch", "--show-current") != plan["branch"]:
        raise Conflict("check out the target branch before integrating")
    # The manager and launcher are outside every candidate's permitted scope.
    # Automatic commits use an isolated index. An unrelated staged manager
    # addition or modification survives the fast-forward in the user's index.
    allowed = {" M ", "?? "}
    if automatic:
        allowed.update(("A  ", "AM ", "M  ", "MM "))
    status = git(s.root, "status", "--porcelain", "-z", "--untracked-files=all")
    for entry in status.split("\0"):
        if not entry:
            continue
        path = entry[3:]
        if entry[:3] in allowed and (path == "rmgr" or path.startswith("research_manager/")):
            continue
        raise Conflict(
            f"Integration blocked by {entry!r}. Commit or stash changes outside the manager and clear staged changes."
        )
    metadata = Path(git(s.root, "rev-parse", "--absolute-git-dir"))
    if any(
        (metadata / p).exists()
        for p in (
            "MERGE_HEAD",
            "CHERRY_PICK_HEAD",
            "REVERT_HEAD",
            "rebase-apply",
            "rebase-merge",
            "sequencer",
            "BISECT_LOG",
        )
    ):
        raise Conflict("finish the current Git operation before integrating")
    return git(s.root, "rev-parse", "HEAD")


def combine(s, batch):
    """Apply just the reviewed bytes to a disposable index. No sequencer or conflict state."""
    with tempfile.TemporaryDirectory(dir=s.state) as folder:
        env = {"GIT_INDEX_FILE": str(Path(folder) / "index")}
        git(s.root, "read-tree", batch["head"], env=env)
        for item in batch["tasks"]:
            try:
                git(
                    s.root,
                    "apply",
                    "--cached",
                    "--whitespace=nowarn",
                    "-",
                    env=env,
                    data=item["diff"].encode(),
                )
            except Conflict as exc:
                raise Conflict(
                    f"Patch conflict at {item['id']} ({', '.join(item['paths'])}). "
                    "Inspect the diff or select a compatible subset."
                ) from exc
        tree = git(s.root, "write-tree", env=env)
    if tree == git(s.root, "rev-parse", batch["head"] + "^{tree}"):
        raise Conflict("combined patch has no effect")
    allowed = {path for item in batch["tasks"] for path in item["paths"]}
    changed = git(s.root, "diff", "--no-renames", "--name-only", "-z", batch["head"], tree, "--")
    if set(changed.split("\0")) - {""} - allowed:
        raise Conflict("combined patch changes files outside the reviewed paths")
    ids = ", ".join(t["id"] for t in batch["tasks"])
    details = "\n".join(f"{t['campaign']} {t['id']} {t['candidate_oid']}" for t in batch["tasks"])
    subject = f"Integrate {ids}"
    if len(batch["tasks"]) == 1:
        path = min(allowed, key=lambda p: (p.startswith("tests/"), p.startswith("docs/"), p))
        subject += " · " + path
    try:
        return git(s.root, "commit-tree", tree, "-p", batch["head"], "-m", f"{subject}\n\n{details}")
    except Conflict:
        # A laptop can change hostnames during a run, invalidating Git's inferred email.
        require_identity(s.root)
        raise


def require_pass(label, checks):
    failed = [
        f"{name} ({r.get('reason') or r['status']})"
        for name, r in checks.items()
        if r["status"] != "pass"
    ]
    if not checks or failed:
        logs = next(
            (r["stderr"] for r in checks.values() if r["status"] != "pass" and "stderr" in r), None
        )
        raise Conflict(
            f"{label} verification incomplete · {', '.join(failed)}" + (f" · {logs}" if logs else "")
        )


def current(s, item, *, reckless=False):
    t = s.task(item["id"])
    if snapshot(t) != snapshot(item) or eligibility(s, t, reckless=reckless):
        raise Conflict(f"{item['id']} changed. Preview again.")
    return t


def prepare(s, batch, token):
    if batch.get("preview") != token or target(s, batch) != batch["head"]:
        raise Conflict("selection or target changed. Preview again.")
    plan, key = verify_batch(s, batch)
    return {
        **plan,
        "confirmation": key,
        "next": f"./rmgr integrate --confirm {key}",
        "diff": evidence.candidate_diff(s, plan["head"], plan["commit"]).decode(),
        "skipped": batch["skipped"],
    }


def verify_batch(s, batch, *, auto_since=None):
    """Run the same fixed profiles for explicitly trusted batches and unattended checks."""
    oid = combine(s, batch)
    root = s.state / "integration" / uuid.uuid4().hex
    plan = {"head": batch["head"], "branch": batch["branch"], "commit": oid, "tasks": [], "checks": {}}
    if auto_since is not None:
        plan["auto_since"] = auto_since
    profiles = {}
    paths = set()
    for item in batch["tasks"]:
        t = current(s, item)
        tid = t["id"]
        print(f"Checking {tid} · {t['candidate_oid'][:12]}", file=sys.stderr, flush=True)
        work = policy.checked_packet(t)["evidence"]["author"]
        profiles.update(work["checks"])
        paths.update(item["paths"])
        if t["state"] == "inbox":
            checks = verify.verify_packet(s, t)
            t = s.task(tid)
            if (
                t["state"] != "inbox"
                or t["stale"]
                or t["revision"] != item["revision"] + 1
                or policy.checked_packet(t)["evidence"].get("verification") != checks
            ):
                raise Conflict(f"{tid} changed during verification")
        else:
            # Retain the exact packet and decision that authorized any existing children.
            checks = verify.run_profiles(
                s, root / tid, t["base_oid"], t["candidate_oid"], item["paths"], work["checks"]
            )
        require_pass(tid, checks)
        plan["checks"][tid] = checks
        plan["tasks"].append(snapshot(t))
    if len(plan["tasks"]) > 1 or plan["tasks"][0]["base_oid"] != plan["head"]:
        print(f"Checking combined commit · {oid[:12]}", file=sys.stderr, flush=True)
        checks = verify.run_profiles(s, root / "combined", plan["head"], oid, sorted(paths), profiles)
        require_pass("combined", checks)
        plan["checks"]["combined"] = checks
    elif git(s.root, "rev-parse", oid + "^{tree}") != git(
        s.root, "rev-parse", plan["tasks"][0]["candidate_oid"] + "^{tree}"
    ):
        raise Conflict("prepared tree differs from candidate")
    if target(s, plan) != plan["head"]:
        raise Conflict("HEAD changed during verification")
    with s.write():
        for item in plan["tasks"]:
            current(s, item)
        seq = s.event(plan["tasks"][0]["campaign"], "integration_ready", **plan)
    return plan, f"{seq}-{fingerprint(plan)}"


def confirm(s, key, note):
    if not re.fullmatch(r"[1-9]\d{0,18}-[0-9a-f]{20}", key):
        raise ValueError("use the confirmation ID printed after successful verification")
    seq, digest = key.split("-")
    plan = parse(
        s.one("SELECT payload FROM events WHERE seq=? AND kind='integration_ready'", seq)["payload"]
    )
    if digest != fingerprint(plan):
        raise Conflict("integration confirmation mismatch")
    note = policy.string(note if note is not None else "Approved verified batch " + key, 16000)
    return land(s, plan, key, note)


def land(s, plan, key, note, *, automatic=False, audit_only=False):
    """Serialize the branch update and approval, keeping Git outside SQLite transactions."""
    oid = plan["commit"]
    reckless = automatic and plan.get("reckless", False)
    verified = automatic and "auto_since" in plan
    mode, author = "verified", None
    if automatic:
        if verified:
            mode, author = "auto-verified", "rmgr --auto-verify"
        else:
            mode, author = "reckless" if reckless else "fast-n-loose", "rmgr --fast-n-loose"
    result = {
        "commit": oid,
        "branch": plan["branch"],
        "integrated": [item["id"] for item in plan["tasks"]],
    }
    with lock(s.state / "decision.lock"):
        if any(
            parse(r["payload"])["batch"] == key
            for r in s.rows(
                "SELECT payload FROM events WHERE task=? AND kind='integrated'", result["integrated"][0]
            )
        ):
            return dict(result, already_integrated=True)
        for item in plan["tasks"]:
            inspect_candidate(s, current(s, item, reckless=reckless))
        head = target(s, plan, automatic=automatic and not verified)
        if head == plan["head"] and not audit_only:
            if automatic:
                t = plan["tasks"][0]
                campaign = s.campaign(t["campaign"])
                if campaign["status"] != "open":
                    raise Conflict("campaign paused")
                if verified:
                    if time.time() >= campaign["deadline"]:
                        raise Conflict("deadline reached during verification")
                    if s.rows(
                        "SELECT 1 FROM events WHERE task=? AND kind='decision' AND seq>?",
                        t["id"],
                        plan["auto_since"],
                    ):
                        raise Conflict("operator decision during verification")
                s.event(t["campaign"], "fast_pending", t["id"], plan=plan, batch=key, note=note)
            git(s.root, "merge", "--ff-only", "--no-autostash", "--no-overwrite-ignore", oid)
        elif head != oid:
            raise Conflict("HEAD moved since verification. Preview again.")
        # A repeat after interruption between fast-forward and SQLite commit finishes the audit trail.
        if git(s.root, "rev-parse", "HEAD") != oid:
            raise Conflict("unexpected HEAD after fast-forward")
        with s.write():
            for item in plan["tasks"]:
                t = current(s, item, reckless=reckless)
                if t["state"] == "inbox":
                    policy.record_decision(
                        s,
                        t["id"],
                        "accept",
                        t["revision"],
                        note,
                        t["digest"],
                        author=author,
                    )
                s.event(
                    t["campaign"],
                    "integrated",
                    t["id"],
                    batch=key,
                    branch=plan["branch"],
                    commit=oid,
                    revision=t["revision"],
                    digest=t["digest"],
                    candidate=t["candidate_oid"],
                    mode=mode,
                    note=note,
                )
    return result


def recover_fast(s, campaign=None):
    """Finish only the audit transaction for a commit already at HEAD after interruption."""
    for row in s.rows("""SELECT payload FROM events e WHERE kind='fast_pending'
                         AND NOT EXISTS (SELECT 1 FROM events i WHERE i.task=e.task
                                         AND i.kind='integrated' AND i.seq>e.seq)"""):
        pending = parse(row["payload"])
        plan = pending["plan"]
        if campaign is not None and plan["tasks"][0]["campaign"] != campaign:
            continue
        if plan["commit"] == git(s.root, "rev-parse", "HEAD"):
            land(s, plan, pending["batch"], pending["note"], automatic=True, audit_only=True)
            return


def current_verified_patch(task, event):
    """A verified integration for the exact task revision and candidate."""
    return (
        event.get("mode") in ("verified", "auto-verified")
        and event["digest"] == task["digest"]
        and event["revision"] == task["revision"]
        and event["candidate"] == task["candidate_oid"]
    )


def campaign_tip(s, c):
    rows = s.rows(
        """SELECT payload FROM events WHERE campaign=? AND kind IN ('integrated','checkpoint')
           ORDER BY seq DESC LIMIT 1""", c["id"],
    )
    return parse(rows[0]["payload"])["commit"] if rows else c["base_oid"]


class FastForward:
    """One explicit invocation, one target branch, one rollback point."""

    def __init__(self, s, *, verify_campaign=None):
        self.verify_campaign = verify_campaign
        self.branch = git(s.root, "branch", "--show-current")
        self.head = target(s, {"branch": self.branch}, automatic=not verify_campaign)
        if self.head != s.head:
            raise Conflict("HEAD changed before starting automatic integration")
        if verify_campaign:
            c = s.campaign(verify_campaign)
            policy.require(c["policy"] == "patch", "--auto-verify requires a patch campaign")
            expected = campaign_tip(s, c)
            if self.branch != c["branch"] or self.head != expected:
                raise Conflict(
                    "--auto-verify requires the campaign branch at its last integrated commit or initial base"
                )
        self.start = self.head
        self.commits = {}
        self.blocked = {}

    def apply(self, s, t, *, reckless=False):
        tid = t["id"]
        if (
            t["role"] != "implement"
            or not t["candidate_oid"]
            or t["state"] not in ("accepted", "inbox")
        ):
            return
        if self.verify_campaign:
            if reckless or t["campaign"] != self.verify_campaign:
                return
            since = verification_start(s, t)
            c = s.campaign(self.verify_campaign)
            if (
                not since
                or t["state"] != "inbox"
                or c["status"] != "open"
                or time.time() >= c["deadline"]
            ):
                return
        try:
            reason = eligibility(s, t, reckless=reckless)
            if reason:
                raise Conflict(reason)
            checks = policy.checked_packet(t)["evidence"].get("verification", {})
            rechecking = self.verify_campaign and t["reason"] == "verification incomplete"
            if not (reckless or rechecking) and any(
                check["status"] != "pass" for check in checks.values()
            ):
                raise Conflict("previous verification incomplete. Retry the verified workflow.")
            item = inspect_candidate(s, t)
            base = item["base_oid"]
            if base != self.head and git(s.root, "merge-base", base, self.head) != base:
                # A dependency pins the original candidate, even after a squash or cherry-pick.
                parents = s.rows(
                    """SELECT e.payload FROM dependencies d JOIN events e ON e.task=d.prerequisite
                                    WHERE d.task=? AND e.kind='integrated'""",
                    tid,
                )
                integrated = (parse(row["payload"]) for row in parents)
                if not any(
                    p["candidate"] == base
                    and git(s.root, "merge-base", p["commit"], self.head) == p["commit"]
                    for p in integrated
                ):
                    raise Conflict("candidate has no integrated base on the target branch")
            plan = {"branch": self.branch, "head": self.head, "tasks": [snapshot(t)]}
            if reckless:
                plan["reckless"] = True
            if target(s, plan, automatic=not self.verify_campaign) != self.head:
                raise Conflict("HEAD moved outside automatic integration")
            if self.verify_campaign:
                plan, key = verify_batch(s, dict(plan, tasks=[item]), auto_since=since)
                note = "Automatic integration via --auto-verify after independent review and local checks."
            else:
                plan["commit"] = combine(s, dict(plan, tasks=[item]))
                key = "fast-" + fingerprint(plan)
                note = "Automatic integration via --fast-n-loose. Local verification bypassed."
            if reckless:
                note = (
                    "Explicit bulk approval and merge. Independent assessment and local tests bypassed."
                )
            land(s, plan, key, note, automatic=True)
            self.head = self.commits[tid] = plan["commit"]
        except (Conflict, OSError, ValueError) as exc:
            self.blocked[tid] = str(exc)
            s.event(t["campaign"], "integration_blocked", tid, reason=str(exc))


def ask(prompt):
    try:
        return input(prompt + " [y/N] ").strip().casefold() in ("y", "yes")
    except EOFError:
        return False


def review_batch(s, args, batch):
    """Keep both approvals bound to the displayed contents. Never hold locks while asking."""
    print(render(batch, commands=False))
    if target(s, batch) != batch["head"]:
        raise Conflict("HEAD moved. Review the selection again.")
    count = len(batch["tasks"])
    label = "1 patch" if count == 1 else f"{count} patches"
    if not ask(f"Trust the code in {label} and run checks locally outside the sandbox?"):
        return {"cancelled": "No checks run. No changes merged."}
    with lock(s.state / "scheduler.lock"):
        ready = prepare(s, preview(s, args), batch["preview"])
    print(render(ready, commands=False))
    if not ask(f"Approve {label} and land one local commit on {ready['branch']}?"):
        return {"cancelled": "Checks passed. No changes merged. To land later, run " + ready["next"]}
    with lock(s.state / "scheduler.lock"):
        return confirm(s, ready["confirmation"], None)


def integrate(s, args):
    interactive = not args.dry_run and not args.json and sys.stdin.isatty() and sys.stdout.isatty()
    if interactive or args.fast_n_loose or args.confirm is not None or args.trusted is not None:
        check_scheduler(s)
    if args.fast_n_loose:
        if args.note is not None:
            raise ValueError("--note requires --confirm")
        with lock(s.state / "scheduler.lock"):
            recover_fast(s)
            batch = preview(s, args)
            if not batch["tasks"]:
                return batch
            fast = FastForward(s)
            for item in batch["tasks"]:
                fast.apply(s, current(s, item))
            return {
                "mode": "fast-n-loose",
                "branch": fast.branch,
                "rollback": fast.start,
                "commits": fast.commits,
                "blocked": fast.blocked,
                "skipped": batch["skipped"],
            }
    if args.confirm is not None:
        if args.ids or args.campaign or args.onto_head or args.exclude:
            raise ValueError("confirmation already identifies the verified tasks and branch")
        with lock(s.state / "scheduler.lock"):
            return confirm(s, args.confirm, args.note)
    if args.note is not None:
        raise ValueError("--note requires --confirm")
    batch = preview(s, args)
    if args.trusted is None:
        if batch["tasks"] and interactive:
            return review_batch(s, args, batch)
        return batch
    with lock(s.state / "scheduler.lock"):
        return prepare(s, batch, args.trusted)


def display(text):
    """Keep terminal controls and hidden direction changes visible in untrusted content."""
    return "".join(c if c.isprintable() or c in "\n\t" else ascii(c)[1:-1] for c in text)


def render(batch, *, commands=True):
    if "cancelled" in batch:
        return batch["cancelled"]
    if batch.get("mode") == "fast-n-loose":
        lines = [
            f"Fast-n-loose · {batch['branch']} · local checks bypassed · starting HEAD {batch['rollback']}"
        ]
        for field, label in (("commits", "Integrated"), ("blocked", "Blocked"), ("skipped", "Skipped")):
            lines.extend(f"{label} {tid} · {display(detail)}" for tid, detail in batch[field].items())
        return "\n".join(lines)
    if "integrated" in batch:
        action = "Already integrated" if batch.get("already_integrated") else "Integrated"
        return f"{action} {', '.join(batch['integrated'])} on {batch['branch']} · {batch['commit']}"
    lines = [f"Target · {batch['branch'] or 'detached'} · {batch['head']}"]
    for tid, reason in batch["skipped"].items():
        lines.append(f"Skipped {tid} · {reason}")
    if not batch["tasks"]:
        return "\n".join([*lines, batch["message"]])
    for t in batch["tasks"]:
        lines.append(f"{t['id']} r{t['revision']} · {t['state']} · {t['candidate_oid']}")
        if "diff" in t:
            lines.extend(
                [
                    f"{t['outcome']} · {display(t['finding'])}",
                    f"Critic pass · {t['criteria_basis']} · strongest objection · {display(t['objection'])}",
                    *("Qualification · " + display(q) for q in t["qualifications"]),
                    display(t["diff"]),
                ]
            )
    if "confirmation" in batch:
        lines.extend([display(batch["diff"]), f"All checks passed · {batch['commit']}"])
    if commands:
        if "confirmation" in batch:
            lines.append(
                f"Approve the verified selection and fast-forward {batch['branch']} by one commit"
            )
        else:
            lines.append("Inspect the patches before authorizing local code execution")
        lines.append(batch["next"])
    return "\n".join(lines)
