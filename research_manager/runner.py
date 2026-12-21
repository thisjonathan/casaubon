"""Foreground scheduler. Only the lock owner claims and reconciles attempts."""

import contextlib
import re
import subprocess
import sys
import time
import uuid

from . import adapter as codex
from . import (
    approvals,
    browser,
    editorial,
    evidence,
    integrate,
    policy,
    process,
    protocol,
    replan,
    synthesis,
    verify,
)
from .store import Conflict, encode, git, lock, parse, sha, utc
from .supervisor import author, discard_scratch

ACTIVE = "('claimed','running','checking','cancelling')"


def active(s):
    return s.rows(f"SELECT * FROM attempts WHERE state IN {ACTIVE} ORDER BY id")


def ready(s, cid):
    base = s.one("SELECT base_oid FROM campaigns WHERE id=?", cid)["base_oid"]
    for t in s.rows("SELECT * FROM tasks WHERE campaign=? AND state='queued' AND NOT stale", cid):
        # Advisory retries wait for their own scheduler. A generic planner
        # would have a different prompt and permission to propose tasks.
        if t["role"] == "planner" and s.rows(
            "SELECT 1 FROM attempts WHERE task=? AND purpose IN ('historian','synthesis')", t["id"]
        ):
            continue
        deps = s.rows(
            """SELECT d.*,t.campaign,t.state,t.revision,t.digest,t.stale,t.candidate_oid,t.base_oid
             FROM dependencies d JOIN tasks t ON t.id=d.prerequisite WHERE d.task=?""",
            t["id"],
        )
        blocked = next(
            (
                d
                for d in deps
                if d["state"] != "accepted"
                or d["stale"]
                or d["required_revision"] != d["revision"]
                or d["evidence_hash"] not in (None, d["digest"])
            ),
            None,
        )
        if blocked:
            reason = f"requires {blocked['prerequisite']} ({blocked['state']})"
            if reason != t["reason"]:
                s.transition(t["id"], "queued", reason)
            continue
        # A promotion imports evidence across campaigns, keeping the new checkout pinned.
        oids = {d["candidate_oid"] or d["base_oid"] for d in deps if d["campaign"] == cid} - {base}
        if len(oids) > 1:
            policy.packet(s, t, {}, "ambiguous base commits", None)
            continue
        if oids:
            oid = oids.pop()
            key = encode([oid, t["role"], policy.normalized(t["question"])])
            if s.rows(
                "SELECT 1 FROM tasks WHERE campaign=? AND dedupe_key=? AND id!=?", cid, key, t["id"]
            ):
                s.transition(t["id"], "failed", "duplicate pinned inputs")
                continue
            s.sql("UPDATE tasks SET base_oid=?,dedupe_key=? WHERE id=?", oid, key, t["id"])
        for d in deps:
            s.sql(
                "UPDATE dependencies SET evidence_hash=? WHERE task=? AND prerequisite=?",
                d["digest"],
                t["id"],
                d["prerequisite"],
            )
        s.transition(t["id"], "ready")


def roll_base(s, c, t):
    """Choose a committed campaign snapshot once, just before the first reservation."""
    tid = t["id"]
    if s.rows("SELECT 1 FROM attempts WHERE task=? LIMIT 1", tid):
        return t
    landed = s.rows(
        """SELECT task,payload FROM events WHERE campaign=? AND kind IN ('integrated','checkpoint')
           ORDER BY seq DESC""",
        c["id"],
    )
    if not landed:
        return t
    latest = parse(landed[0]["payload"])
    oid = latest["commit"]
    if oid == t["base_oid"]:
        return t
    for item in policy.lineage(s, t):
        # Explicit dependencies (including promotions) bind the original experiment.
        if item["explicit"] and (item["id"] == tid or t["role"] != "implement"):
            return t
        if not item["candidate_oid"]:
            continue
        # Investigations reproduce their exact patch. Implementations may extend
        # the combined tree only once the prerequisite was actually integrated.
        if t["role"] != "implement":
            return t
        parent = next((parse(row["payload"]) for row in landed if row["task"] == item["id"]), None)
        if (
            not parent
            or parent["candidate"] != item["candidate_oid"]
            or parent["digest"] != item["digest"]
            or parent["revision"] != item["revision"]
            or git(s.root, "merge-base", parent["commit"], oid) != parent["commit"]
        ):
            return t
    # Never adopt an unrelated checkout, even across a scheduler restart.
    branch = latest.get("branch", c["branch"])
    if git(s.root, "branch", "--show-current") != branch or git(s.root, "rev-parse", "HEAD") != oid:
        pause(s, c["id"], "rolling head changed outside the campaign")
        return None
    if parse(c["adapter"])["worker"] == "codex" and git(
        s.root, "ls-tree", oid, "--", ".codex", ".agents"
    ):
        pause(s, c["id"], "project agent configuration requires isolation review")
        return None
    key = encode([oid, t["role"], policy.normalized(t["question"])])
    if s.rows("SELECT 1 FROM tasks WHERE campaign=? AND dedupe_key=? AND id!=?", c["id"], key, tid):
        s.transition(tid, "failed", "duplicate rolled inputs")
        return None
    s.sql("UPDATE tasks SET base_oid=?,dedupe_key=? WHERE id=?", oid, key, tid)
    s.event(c["id"], "base_changed", tid, previous=t["base_oid"], base=oid)
    return s.task(tid)


def spaced_tasks(s, cid):
    """Read optional first-dispatch targets from immutable operator batches."""
    targets = {}
    for row in s.rows("SELECT payload FROM events WHERE campaign=? AND kind='enqueued'", cid):
        batch = parse(row["payload"])
        for key, calls in batch.get("release_calls", {}).items():
            targets[batch["tasks"][key]] = calls
    return targets


def next_ready(s, cid, now, avoid_overlap):
    """Prefer due critics. Skip busy file scopes without blocking unrelated authors."""
    occupied = []
    if avoid_overlap:
        for row in s.rows(
            """SELECT scope FROM tasks WHERE campaign=? AND role='implement'
               AND state IN ('running','awaiting_critic','critiquing','checking')""",
            cid,
        ):
            occupied.extend(parse(row["scope"]))
    targets = spaced_tasks(s, cid)
    spent = s.one("SELECT calls_reserved FROM campaigns WHERE id=?", cid)["calls_reserved"]
    fallback = None
    for task in s.sql(
        """SELECT id,role,state,scope FROM tasks WHERE campaign=? AND NOT stale AND
           state IN ('ready','awaiting_critic') AND (retry_at IS NULL OR retry_at<=?)
           ORDER BY state='awaiting_critic' DESC,priority DESC,seq""",
        cid,
        now,
    ):
        if occupied and task["state"] == "ready" and task["role"] == "implement":
            paths = parse(task["scope"])
            if any(policy.permits(occupied, p) for p in paths) or any(
                policy.permits(paths, p) for p in occupied
            ):
                continue
        tid = task["id"]
        if (
            task["state"] == "ready" and spent < targets.get(tid, 0)
            and not s.rows("SELECT 1 FROM attempts WHERE task=? LIMIT 1", tid)
        ):
            fallback = fallback or tid
            continue
        return s.task(tid)
    # A small batch should still drain if there is no intervening work.
    if fallback and not active(s):
        return s.task(fallback)


def claim(
    s, cid, now, *, rolling_head=False, implementation_followups=False, allow_browser=False,
    replan_minutes=None, editorial_minutes=None, avoid_overlap=False,
    synthesis_every=None, historian_every=None, auto_revise=False,
):
    with s.write():
        c = s.campaign(cid)
        limits = parse(c["limits"])
        ready(s, cid)
        n = len(active(s))
        if c["status"] != "open" or n >= limits["jobs"] or now >= c["deadline"]:
            return
        remaining = limits["calls"] - c["calls_reserved"]
        if remaining <= 0:
            return
        task = next_ready(s, cid, now, avoid_overlap)
        if task and task["state"] == "awaiting_critic":
            t, purpose = task, "critic"
        else:
            reviews = s.one(
                """SELECT count(*) n FROM tasks WHERE campaign=? AND role!='planner'
                   AND state IN ('awaiting_critic','running')""", cid
            )["n"]
            if remaining <= reviews:
                return
            purpose, planned = synthesis.schedule(
                s, c, synthesis_every, historian_every, auto_revise=auto_revise
            )
            if not planned:
                planned = editorial.schedule(s, c, now, editorial_minutes)
                purpose = "editorial"
            if not planned:
                planned = replan.schedule(
                    s, c, now, replan_minutes, remaining - reviews, not task and not n
                )
                purpose = "replan"
            if planned:
                t = planned
            elif task:
                t = task
                purpose = "planner" if t["role"] == "planner" else "work"
            else:
                return
        if rolling_head and purpose != "critic":
            try:
                t = roll_base(s, c, t)
            except Conflict as exc:
                pause(s, cid, f"cannot confirm rolling HEAD: {exc}")
                t = None
            if t is None:
                if purpose in ("replan", "editorial", "synthesis", "historian"):
                    s.transition(planned["id"], "cancelled", "rolling head unavailable")
                return
        tid = t["id"]
        ordinal = (
            1
            + s.one(
                "SELECT count(*) n FROM attempts WHERE task=? AND revision=? AND purpose=?",
                tid,
                t["revision"],
                purpose,
            )["n"]
        )
        nonce = uuid.uuid4().hex
        deadline = min(c["deadline"], now + 60 * limits["attempt_minutes"])
        oid = (t["candidate_oid"] if purpose == "critic" else None) or t["base_oid"]
        aid = s.sql(
            """INSERT INTO attempts(task,revision,purpose,ordinal,state,run_nonce,
                       base_oid,deadline,created) VALUES(?,?,?,?,'claimed',?,?,?,?)""",
            tid,
            t["revision"],
            purpose,
            ordinal,
            nonce,
            oid,
            deadline,
            utc(),
        ).lastrowid
        tree = s.state / "trees" / str(aid)
        if allow_browser and purpose in ("work", "critic"):
            s.event(cid, "browser_enabled", tid, aid)
        if implementation_followups and purpose == "work":
            paths = policy.implementation_scope(s, c, t)
            if paths:
                s.event(cid, "followup_scope", tid, aid, paths=paths)
        s.sql("UPDATE attempts SET worktree=? WHERE id=?", str(tree), aid)
        s.sql("UPDATE campaigns SET calls_reserved=calls_reserved+1 WHERE id=?", cid)
        s.transition(tid, "critiquing" if purpose == "critic" else "running", aid=aid)
        return aid, nonce


def imported(s, a, r):
    aid, tid = a["id"], a["task"]
    t = s.task(tid)
    cid = t["campaign"]
    c = s.campaign(cid)
    reason = r.get("reason")
    if a["state"] == "cancelling" or t["stale"]:
        reason = "cancelled"
    s.sql(
        """UPDATE attempts SET state=?,exit=?,reason=?,result_hash=?,receipt=?,candidate_oid=?
             WHERE id=?""",
        "failed" if reason else "done",
        r.get("exit"),
        reason,
        r.get("result_hash"),
        encode(r),
        r.get("candidate_oid"),
        aid,
    )
    s.event(cid, "receipt", tid, aid, reason=reason, usage=r.get("usage"))
    for name, (length, digest) in r.get("files", {}).items():
        s.sql("INSERT INTO artifacts VALUES(?,?,?,?,?)", aid, name, name, length, digest)
    if reason:
        retries = parse(c["limits"])["retries"]
        retry = a["ordinal"] <= retries and t["role"] != "planner"
        if reason == "schema":
            retry &= a["ordinal"] == 1
        if reason == "cancelled":
            s.transition(tid, "cancelled", reason, aid)
        elif reason in ("quarantine", "orphan"):
            policy.packet(s, t, r, reason, aid)
        elif (
            reason.startswith("provider")
            or reason == "disk limit"
            or (reason == "transient" and not retry)
        ):
            pause(s, cid, reason)
            s.transition(tid, "failed", reason, aid)
        elif retry and reason in ("transient", "schema", "missing final", "launch gap"):
            s.sql(
                "UPDATE tasks SET retry_at=? WHERE id=?",
                time.time() + min(60, 2 ** min(a["ordinal"] - 1, 6)),
                tid,
            )
            s.transition(tid, "awaiting_critic" if a["purpose"] == "critic" else "ready", reason, aid)
        else:
            s.transition(tid, "failed", reason, aid)
        return
    if r.get("candidate_oid"):
        s.sql("UPDATE tasks SET candidate_oid=? WHERE id=?", r["candidate_oid"], tid)
        t = s.task(tid)
    verify.save(s, aid, r.get("checks", {}))
    s.transition(tid, "checking", aid=aid)
    if a["purpose"] in ("synthesis", "historian"):
        synthesis.record(s, c, a, r["result"])
    elif a["purpose"] == "editorial":
        editorial.record(s, c, a, r["result"])
    elif a["purpose"] == "replan":
        replan.admit(s, c, a, r["result"])
    elif a["purpose"] == "planner":
        s.sql("SAVEPOINT proposals")
        try:
            items = r["result"]["seeds"]
            policy.validate_seeds(items, parse(c["limits"]))
            policy.seeds(s, c, items)
        except ValueError as exc:
            s.sql("ROLLBACK TO proposals")
            s.transition(tid, "failed", str(exc), aid)
        else:
            s.transition(tid, "accepted", "validated plan", aid)
        s.sql("RELEASE proposals")
    elif a["purpose"] == "critic":
        policy.evaluate(s, t, aid, author(s, t), r)
    else:
        policy.evaluate(s, t, aid, r)


def validate_receipt(folder, a, r):
    if r["id"] != a["id"] or r["nonce"] != a["run_nonce"]:
        raise ValueError("receipt mismatch")
    if not r["reason"]:
        raw = evidence.safe_read(folder, "final")
        if sha(raw) != r["result_hash"] or parse(raw) != r["result"]:
            raise ValueError("final result mismatch")
    for name, (length, digest) in r["files"].items():
        data = evidence.safe_read(folder, name)
        if length != len(data) or sha(data) != digest:
            raise ValueError("corrupt evidence")


def recover_bytecode(s, tid):
    """Recheck a legacy quarantine under the scheduler lock, retaining the original packet."""
    with lock(s.state / "decision.lock"):
        t = s.task(tid)
        if (
            t["state"] != "inbox"
            or t["reason"] != "quarantine"
            or t["role"] != "implement"
            or t["stale"]
            or t["candidate_oid"]
        ):
            raise Conflict("requires an active quarantined implementation packet")
        r = policy.checked_packet(t)["evidence"]
        if (
            r.get("diagnostic") != "binary, mode change or size limit"
            or r.get("exit") != 0
            or r.get("reason") != "quarantine"
            or not r.get("result")
            or r.get("candidate_oid")
        ):
            raise Conflict("not a bytecode quarantine")
        aid = r["id"]
        a = s.one(
            """SELECT * FROM attempts WHERE id=? AND task=? AND revision=? AND purpose='work'
                   AND state='failed' AND reason='quarantine' AND base_oid=?""",
            aid,
            tid,
            t["revision"],
            t["base_oid"],
        )
        folder = s.folder(aid)
        with lock(folder / "attempt.lock"):
            if parse(a["receipt"]) != r or parse(evidence.safe_read(folder, "receipt")) != r:
                raise Conflict("quarantined evidence changed")
            r["reason"] = None
            validate_receipt(folder, a, r)
            protocol.validate("work", r["result"])
            if r["result"]["outcome"] in ("blocked", "partial") or r["result"]["question_for_owner"]:
                raise Conflict("implementation requires review")
            evidence.identity(s, a)
            evidence.freeze(s, a, t, r, recovering=True)
            r["checks"] = verify.pending(t, r, a)
            diff = evidence.safe_read(folder, "candidate.diff")
            r["files"]["candidate.diff"] = [len(diff), r["diff_hash"]]
            revision = t["revision"] + 1
            with s.write():
                s.sql(
                    "INSERT INTO artifacts VALUES(?,?,?,?,?)",
                    aid,
                    "candidate.diff",
                    "candidate.diff",
                    len(diff),
                    r["diff_hash"],
                )
                verify.save(s, aid, r["checks"])
                s.sql(
                    """UPDATE tasks SET revision=?,candidate_oid=?,packet=NULL,digest=NULL,retry_at=NULL
                         WHERE id=?""",
                    revision,
                    r["candidate_oid"],
                    tid,
                )
                s.sql(
                    "UPDATE dependencies SET required_revision=? WHERE prerequisite=? AND evidence_hash IS NULL",
                    revision,
                    tid,
                )
                s.event(t["campaign"], "bytecode_recovered", tid, aid, revision=revision, author=r)
                s.transition(tid, "awaiting_critic", "recovered from Python cache quarantine", aid)
    return {
        "task": tid,
        "revision": revision,
        "candidate": r["candidate_oid"],
        "changed": r["changed"],
        "state": "awaiting_critic",
    }


def reconcile(s, children):
    completed = []
    for a in active(s):
        aid = a["id"]
        if aid in children:
            if children[aid].poll() is None:
                continue
            children.pop(aid)
        folder = s.folder(aid)
        folder.mkdir(exist_ok=True, parents=True)
        try:
            guard = contextlib.ExitStack()
            guard.enter_context(lock(folder / "attempt.lock"))
        except Conflict:
            continue  # A live supervisor owns this attempt, regardless of heartbeat.
        with guard:
            a = s.one("SELECT * FROM attempts WHERE id=?", aid)
            if a["state"] not in ("claimed", "running", "cancelling", "checking"):
                continue
            path = folder / "receipt"
            if path.exists():
                try:
                    r = parse(path.read_bytes())
                    validate_receipt(folder, a, r)
                except (Conflict, OSError, ValueError, KeyError, TypeError):
                    r = {"reason": "quarantine"}
            else:
                r = {"reason": "launch gap" if a["state"] == "claimed" else "orphan"}
                # Holding the attempt lock proves no supervisor is still using this directory.
                try:
                    discard_scratch(s, aid)
                except (Conflict, OSError) as exc:
                    r.update(reason="quarantine", diagnostic=str(exc)[:256])
            with s.write():
                current = s.one("SELECT * FROM attempts WHERE id=?", aid)
                if not path.exists():
                    s.sql("UPDATE attempts SET run_nonce=? WHERE id=?", uuid.uuid4().hex, aid)
                    s.transition(a["task"], "interrupted", r["reason"], aid)
                imported(s, current, r)
                completed.append(a["task"])
    return completed


def pause(s, cid, reason):
    s.campaign(cid)
    s.sql(
        "UPDATE campaigns SET status=?,stop_reason=? WHERE id=?",
        "paused" if reason else "open",
        reason,
        cid,
    )
    s.event(cid, "paused" if reason else "resumed", reason=reason)


def resume_checkpoint(s, cid, oid):
    """Trust one explicitly named operator commit without modifying any task or budget."""
    with lock(s.state / "scheduler.lock"), lock(s.state / "decision.lock"), s.write():
        c = s.campaign(cid)
        if c["status"] != "paused" or c["stop_reason"] != "operator pause" or active(s):
            raise Conflict("checkpoint requires an operator pause and no active jobs")
        previous = integrate.campaign_tip(s, c)
        if not c["started"] or c["policy"] != "patch" or c["deadline"] <= time.time():
            raise Conflict("checkpoint requires a started, unexpired patch campaign")
        if oid != s.head or integrate.target(s, {"branch": c["branch"]}) != oid:
            raise Conflict("checkpoint requires the full current commit ID on the campaign branch")
        if git(s.root, "show", "-s", "--format=%P", oid) != previous:
            raise Conflict("checkpoint must be a single commit on the last campaign tip")
        if git(s.root, "status", "--porcelain") or git(s.root, "ls-tree", oid, "--", ".codex", ".agents"):
            raise Conflict("checkpoint needs a clean checkout without project agent configuration")
        s.event(cid, "checkpoint", previous=previous, commit=oid, branch=c["branch"])
        pause(s, cid, None)
        return cid


def control(s, op, key, reason=None):
    with lock(s.state / "decision.lock"), s.write():
        if op in ("pause", "resume"):
            pause(s, key, "operator pause" if op == "pause" else None)
            return key
        t = s.task(key)
        cid = t["campaign"]
        if op == "retry":
            policy.string(reason)
            if t["state"] != "failed" or t["stale"]:
                raise Conflict("cannot retry")
            last = s.one("SELECT * FROM attempts WHERE task=? ORDER BY id DESC LIMIT 1", key)
            if (
                last["ordinal"] > parse(s.campaign(cid)["limits"])["retries"]
                or (t["role"] == "planner" and not synthesis.can_retry(s, t, last))
            ):
                raise Conflict("retries exhausted")
            state = {"critic": "awaiting_critic", "synthesis": "queued", "historian": "queued"}
            s.transition(key, state.get(last["purpose"], "ready"), reason)
        else:
            if t["state"] in ("rejected", "cancelled", "cancelling"):
                raise Conflict("cannot cancel")
            policy.invalidate(s, key)
            n = s.sql(f"UPDATE attempts SET state='cancelling' WHERE task=? AND state IN {ACTIVE}", key)
            s.transition(key, "cancelling" if n.rowcount else "cancelled", "operator cancellation")
        return cid


def configure(s, cid, args, now, fast=None):
    original = s.campaign(cid)
    for kind in ("synthesis", "historian"):
        every = getattr(args, kind + "_every", None)
        if every is not None:
            policy.require(1 <= every <= 100 and args.rolling_head and args.auto_verify,
                           f"--{kind}-every needs 1 to 100 integrations, --rolling-head and --auto-verify")
    editorial_interval = getattr(args, "editorial_minutes", None)
    if editorial_interval is not None:
        policy.require(
            editorial_interval > 0 and args.rolling_head and args.auto_verify,
            "--editorial-minutes needs positive minutes, --rolling-head and --auto-verify",
        )
    interval = getattr(args, "replan_minutes", None)
    if interval is not None:
        policy.require(interval > 0 and args.rolling_head and args.implementation_followups
                       and args.auto_verify,
                       "--replan-minutes needs positive minutes, --rolling-head, "
                       "--implementation-followups and --auto-verify")
    if getattr(args, "implementation_followups", False):
        policy.require(
            original["policy"] == "patch", "--implementation-followups requires a patch campaign"
        )
    requested = getattr(args, "worker", None)
    existing = parse(original["adapter"]) if original["adapter"] else {}
    requested = requested or existing.get("worker", "fake")
    if requested == "codex":
        policy.require(not args.script, "cannot combine script and Codex")
        adapter = encode(codex.preflight(s, original))
    elif args.script:
        script = parse(args.script.read_bytes())
        policy.require(isinstance(script, dict), "invalid script")
        adapter = encode({"worker": "fake", "script": script})
    else:
        adapter = encode(existing or {"worker": "fake", "script": {}})
    if existing and (existing["worker"] != requested or original["adapter"] != adapter):
        raise Conflict("worker is pinned")
    browser_info = browser.check() if getattr(args, "browser", False) else None
    with s.write():
        c = s.campaign(cid)
        limits = parse(c["limits"])
        end = c["deadline"] or now + 60 * limits["wall_minutes"]
        if args.until:
            m = re.fullmatch(r"\+([1-9][0-9]{0,6})([hms])", args.until)
            policy.require(m, "use +8h, +30m or +10s")
            seconds = int(m[1]) * {"h": 3600, "m": 60, "s": 1}[m[2]]
            end = min(end, now + seconds)
            if c["started"] is None:
                # Size automatic limits once. A restart never replenishes the budget.
                initial = policy.campaign_limits(parse(c["definition"]), seconds)
                limits["max_depth"] = min(limits["max_depth"], initial["max_depth"])
                if args.max_calls is None:
                    for name in ("calls", "max_tasks"):
                        limits[name] = min(limits[name], initial[name])
        for name, value in (("calls", args.max_calls), ("jobs", args.jobs)):
            if value is not None:
                policy.require(value > 0, "positive limit required")
                limits[name] = min(limits[name], value)
        policy.require(limits["calls"] >= c["calls_reserved"], "already spent more calls")
        if not s.rows("SELECT id FROM tasks WHERE campaign=?", cid):
            policy.insert(
                s,
                c,
                {
                    "role": "planner",
                    "question": parse(c["definition"])["objective"],
                    "accept": ["Propose a bounded plan"],
                },
            )
        s.sql(
            """UPDATE campaigns SET started=COALESCE(started,?),deadline=?,limits=?,adapter=?,
                 stop_reason=NULL WHERE id=?""",
            now,
            end,
            encode(limits),
            adapter,
            cid,
        )
        if c["status"] == "paused":
            s.sql("UPDATE campaigns SET stop_reason=? WHERE id=?", c["stop_reason"], cid)
        target = {"branch": fast.branch, "rollback": fast.start} if fast else None
        s.event(
            cid,
            "run",
            limits=limits,
            deadline=end,
            replan_minutes=interval,
            editorial_minutes=editorial_interval,
            synthesis_every=getattr(args, "synthesis_every", None),
            historian_every=getattr(args, "historian_every", None),
            rolling_head=getattr(args, "rolling_head", False),
            implementation_followups=getattr(args, "implementation_followups", False),
            browser=browser_info,
            fast_n_loose=target if getattr(args, "fast_n_loose", False) else None,
            auto_verify=target if getattr(args, "auto_verify", False) else None,
            auto_revise=getattr(args, "auto_revise", False),
            avoid_overlap=getattr(args, "avoid_overlap", False),
        )
        return end


def run(s, args):
    cid = args.id
    children = {}
    with lock(s.state / "scheduler.lock"):
        fast = None
        verify_run = getattr(args, "auto_verify", False)
        if verify_run or getattr(args, "fast_n_loose", False):
            integrate.recover_fast(s, cid if verify_run else None)
            integrate.require_identity(s.root)
            fast = integrate.FastForward(s, verify_campaign=cid if verify_run else None)
            mode = (
                "Auto-verify · local code execution and integration"
                if verify_run
                else "Fast-n-loose · local checks bypassed"
            )
            print(
                f"{mode} · {fast.branch} · starting HEAD {fast.start}",
                file=sys.stderr,
                flush=True,
            )
        end = configure(s, cid, args, time.time(), fast)
        storage = process.Storage(s.state, parse(s.campaign(cid)["limits"]))
        mono = time.monotonic() + end - time.time()
        backlog, rechecks = [], []
        if verify_run:
            for task in integrate.pending_verification(s, cid):
                if task["reason"] == "verification incomplete" or integrate.commit_retry(s, task):
                    rechecks.append(task)
                else:
                    backlog.append(task["id"])
            # Follow the same priority and tie-break order as fresh assignments.
            rechecks = [t["id"] for t in sorted(rechecks, key=lambda t: (-t["priority"], t["seq"]))]
        revise = getattr(args, "auto_revise", False)
        first = True
        while True:
            completed = reconcile(s, children)
            review = revise and (first or bool(completed))
            # Resolve existing critiques at startup before the (possibly long)
            # verification backlog. Revisit new local failures below as usual.
            if review and (first or not verify_run) and time.monotonic() < mono:
                approvals.queue_revisions(s, cid)
            if fast:
                for tid in dict.fromkeys(backlog + completed):
                    t = s.task(tid)
                    if t["campaign"] == cid and t["state"] == "inbox":
                        fast.apply(s, t)
                        if tid in fast.commits:
                            print(f"Integrated {tid} · {fast.commits[tid]}", file=sys.stderr, flush=True)
                        elif tid in fast.blocked:
                            print(f"Blocked {tid} · {fast.blocked[tid]}", file=sys.stderr, flush=True)
                backlog.clear()
            # A local check can itself create a repairable inbox packet. Process
            # it before deciding whether the queue has drained.
            if review and verify_run and time.monotonic() < mono:
                approvals.queue_revisions(s, cid)
            first = False
            c = s.one("SELECT status,stop_reason,calls_reserved,limits FROM campaigns WHERE id=?", cid)
            limits = parse(c["limits"])
            if c["status"] == "paused":
                reason = c["stop_reason"] or "paused"
            elif time.time() >= end or time.monotonic() >= mono:
                reason = "deadline"
            elif not rechecks and c["calls_reserved"] >= limits["calls"]:
                reason = "call limit"
            elif storage.full():
                reason = "disk limit"
            elif not rechecks and len(active(s)) >= limits["jobs"]:
                # Avoid opening a write transaction and loading a large campaign
                # definition on every tick while all slots are already occupied.
                time.sleep(0.08)
                continue
            else:
                job = claim(
                    s,
                    cid,
                    time.time(),
                    rolling_head=args.rolling_head,
                    implementation_followups=args.implementation_followups,
                    allow_browser=getattr(args, "browser", False),
                    replan_minutes=getattr(args, "replan_minutes", None),
                    editorial_minutes=getattr(args, "editorial_minutes", None),
                    synthesis_every=getattr(args, "synthesis_every", None),
                    historian_every=getattr(args, "historian_every", None),
                    avoid_overlap=getattr(args, "avoid_overlap", False),
                    auto_revise=revise,
                )
                if job:
                    aid, nonce = job
                    children[aid] = subprocess.Popen(
                        [
                            sys.executable,
                            "-m",
                            "research_manager.supervisor",
                            str(s.state.parent),
                            str(aid),
                            nonce,
                        ],
                        start_new_session=True,
                        stdin=subprocess.DEVNULL,
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )
                    continue
                # Fill worker slots first. Recheck old packets one at a time,
                # reconciling finished jobs between local checks. No call needed.
                if rechecks:
                    backlog.append(rechecks.pop(0))
                    continue
                if s.rows(
                    "SELECT 1 FROM tasks WHERE campaign=? AND state IN ('ready','awaiting_critic') AND NOT stale LIMIT 1",
                    cid,
                ):
                    time.sleep(0.08)
                    continue
                reason = (
                    "waiting"
                    if s.rows(
                        """SELECT id FROM tasks WHERE campaign=?
                           AND state IN ('queued','inbox','failed')""",
                        cid,
                    )
                    else "drained"
                )
            if not active(s):
                with s.write():
                    s.sql("UPDATE campaigns SET stop_reason=? WHERE id=?", reason, cid)
                    return s.event(cid, "stopped", reason=reason)
            time.sleep(0.08)
