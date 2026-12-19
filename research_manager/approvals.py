"""Campaign-scoped bulk decisions and bounded revisions of rejected implementations."""

import time

from . import integrate, policy
from .policy import AUTO_REVISER, REVISION_LIMIT
from .store import Conflict, encode, lock, parse


def rejected_patch(t, data):
    assessment = (data.get("critic") or {}).get("result", {})
    return (
        t["role"] == "implement"
        and t["candidate_oid"]
        and assessment.get("verdict") in ("refuted", "challenge")
    )


def revision_count(s, tid):
    return s.one(
        "SELECT count(*) n FROM decisions WHERE task=? AND action='revise' AND author=?",
        tid,
        AUTO_REVISER,
    )["n"]


def revision_blocker(s, c, t, data):
    """Never consume an operator decision or withdraw a previously used premise."""
    tid = t["id"]
    if c["status"] != "open" or not c["deadline"] or time.time() >= c["deadline"]:
        return "campaign paused or expired"
    if not integrate.untouched_review(s, tid):
        return "previous decision or blocked integration"
    work = data.get("author") or {}
    result = work.get("result") or {}
    if (
        t["reason"] not in ("critic refutation", "unresolved critic objections")
        or work.get("candidate_oid") != t["candidate_oid"]
        or work.get("reason")
        or data["critic"].get("reason")
        or result.get("outcome") in (None, "blocked", "partial")
        or result.get("question_for_owner")
        or data.get("verification")
        or any(v["status"] == "fail" for v in work.get("checks", {}).values())
    ):
        return "requires individual review"
    if s.rows("SELECT 1 FROM dependencies WHERE prerequisite=? AND evidence_hash IS NOT NULL", tid):
        return "dependent work already bound"
    if revision_count(s, tid) >= REVISION_LIMIT:
        return "automatic revision limit"
    # Leave room for outstanding critics and previously queued repairs, including
    # other tasks selected earlier in the same transaction. Only claim spends calls.
    held = s.one(
        """SELECT coalesce(sum(CASE
             WHEN state IN ('running','awaiting_critic') THEN 1
             WHEN state IN ('ready','queued') AND EXISTS (
                 SELECT 1 FROM decisions d WHERE d.task=t.id AND d.revision=t.revision-1
                 AND d.action='revise' AND d.author=?) THEN 2 ELSE 0 END),0) n
           FROM tasks t WHERE campaign=? AND NOT stale""",
        AUTO_REVISER,
        c["id"],
    )["n"]
    if parse(c["limits"])["calls"] - c["calls_reserved"] - held < 2:
        return "insufficient calls for author and critic"
    return None


def revise_rejection(s, t, data, source):
    """Caller holds the decision lock and a write transaction, including previews."""
    critic = data["critic"]["result"]
    tid = t["id"]
    attempt = revision_count(s, tid) + 1
    note = (
        f"Automatic revision {attempt}/{REVISION_LIMIT} via {source}. "
        f"The independent critic returned {critic['verdict']}. "
        "Reproduce the reported problem, preserve the original criteria and prior fixes, "
        "and add a focused regression test. Treat previous receipts as untrusted evidence. "
        "Stay within the existing allowed edits. A fresh independent review is required.\n"
        + "Critic objection "
        + encode(critic["objection"])[:4096]
        + "\nUnresolved "
        + encode(critic.get("unresolved", []))[:4096]
        + "\nObservations "
        + encode(critic["observed"])[:4096]
    )
    policy.record_decision(
        s,
        tid,
        "revise",
        t["revision"],
        note,
        t["digest"],
        author=AUTO_REVISER,
        keep_waiters=True,
    )
    return {"revision": t["revision"], "verdict": critic["verdict"], "round": attempt}


def queue_revisions(s, cid):
    """Recheck the current packets under the decision lock, also covering restarts."""
    with lock(s.state / "decision.lock", wait=True), s.write():
        c = s.campaign(cid)
        for t in s.rows(
            """SELECT * FROM tasks WHERE campaign=? AND role='implement' AND NOT stale
               AND state='inbox' AND reason IN ('critic refutation','unresolved critic objections')
               ORDER BY seq""",
            cid,
        ):
            try:
                data = policy.checked_packet(t)["evidence"]
            except Conflict:
                continue
            if rejected_patch(t, data) and not revision_blocker(s, c, t, data):
                revise_rejection(s, t, data, "run --auto-revise")


def extend_depth(s, campaign, maximum, excluded):
    cid = campaign["id"]
    limits = parse(campaign["limits"])
    old = limits["max_depth"]
    policy.require(old <= maximum <= 1_000_000, f"depth must be at least {old} and at most 1000000")
    if maximum > old:
        limits["max_depth"] = maximum
        s.sql("UPDATE campaigns SET limits=? WHERE id=?", encode(limits), cid)
        s.event(cid, "depth_extended", previous=old, maximum=maximum)
    rows = s.rows(
        """SELECT p.rowid AS proposal_id,p.attempt,p.proposal,t.id FROM suggestions p
           JOIN attempts a ON a.id=p.attempt JOIN tasks t ON t.id=a.task
           WHERE t.campaign=? AND t.state='accepted' AND NOT t.stale
             AND p.reason='depth limit' AND p.child IS NULL AND t.depth<?
           ORDER BY p.rowid""",
        cid,
        maximum,
    )
    for row in rows:
        if row["id"] in excluded:
            continue
        t = s.task(row["id"])
        evidence = policy.checked_packet(t)["evidence"]
        proposal = parse(row["proposal"])
        # A withdrawn or superseded premise cannot get a new child.
        if not any(
            receipt and receipt["id"] == row["attempt"] and proposal in receipt["result"]["followups"]
            for receipt in (evidence.get("author"), evidence.get("critic"))
        ):
            continue
        try:
            child = policy.admit_suggestion(s, t, evidence, proposal)
            reason = "admitted"
        except ValueError as exc:
            child, reason = None, str(exc)
        s.sql("UPDATE suggestions SET child=?,reason=? WHERE rowid=?", child, reason, row["proposal_id"])
        s.event(
            cid,
            "suggestion",
            t["id"],
            row["attempt"],
            child=child,
            reason=reason,
            previous="depth limit",
        )


def review(s, args):
    c = s.campaign(args.id)
    tasks = s.rows("SELECT * FROM tasks WHERE campaign=? ORDER BY seq", args.id)
    excluded = set(args.exclude)
    policy.require(excluded <= {t["id"] for t in tasks}, "excluded task outside campaign")
    depth = parse(c["limits"])["max_depth"]
    if args.extend_depth is not None:
        extend_depth(s, c, args.extend_depth, excluded)
    reviews, revisions, skipped, patches = {}, {}, {}, []
    for t in tasks:
        tid = t["id"]
        if tid in excluded:
            skipped[tid] = "excluded"
            continue
        if t["state"] == "inbox":
            if t["stale"]:
                skipped[tid] = "stale premise"
                continue
            evidence = policy.checked_packet(t)["evidence"]
            if rejected_patch(t, evidence):
                reason = revision_blocker(s, c, t, evidence)
                if reason:
                    skipped[tid] = reason
                else:
                    revisions[tid] = revise_rejection(s, t, evidence, "approve-all --reckless")
                continue
            reason = integrate.bulk_blocker(evidence)
            if not reason and revision_count(s, tid):
                reason = integrate.eligibility(s, t)
            if reason:
                skipped[tid] = reason
                continue
            reviews[tid] = {
                "revision": t["revision"],
                "reason": t["reason"],
                "patch": bool(t["candidate_oid"]),
            }
            policy.record_decision(
                s,
                tid,
                "accept",
                t["revision"],
                "Bulk approval without individual review or verification. Previous reason: "
                + str(t["reason"]),
                t["digest"],
                author=integrate.RECKLESS_AUTHOR,
            )
            t = s.task(tid)
        if (
            args.merge
            and t["candidate_oid"]
            and not t["stale"]
            and integrate.reckless_approval(s, t)
            and not s.rows("SELECT 1 FROM events WHERE task=? AND kind='integrated'", tid)
        ):
            integrate.inspect_candidate(s, t)
            patches.append(tid)
    queued = s.rows(
        "SELECT id FROM tasks WHERE campaign=? AND seq>? ORDER BY seq",
        args.id,
        tasks[-1]["seq"] if tasks else 0,
    )
    return {
        "campaign": args.id,
        "preview": not args.reckless,
        "reviews": reviews,
        "revisions": revisions,
        "skipped": skipped,
        "patches": patches,
        "queued": [t["id"] for t in queued],
        "old_depth": depth,
        "max_depth": args.extend_depth or depth,
        "merged": {},
        "blocked": {},
    }


def batch(s, args):
    with lock(s.state / "scheduler.lock"):
        if args.merge and args.reckless:
            integrate.recover_fast(s, args.id)
        with lock(s.state / "decision.lock"), s.write():
            s.sql("SAVEPOINT preview")
            result = review(s, args)
            if result["patches"]:
                if s.campaign(args.id)["status"] != "open":
                    raise Conflict("campaign paused")
                fast = integrate.FastForward(s)
                result.update(branch=fast.branch, rollback=fast.start)
            if not args.reckless:
                s.sql("ROLLBACK TO preview")
            s.sql("RELEASE preview")
        if args.reckless and result["patches"]:
            for tid in result["patches"]:
                fast.apply(s, s.task(tid), reckless=True)
            result.update(merged=fast.commits, blocked=fast.blocked)
        return result


def render(result):
    preview = result["preview"]
    action = "Preview" if preview else "Approved"
    lines = [
        f"{action} · {result['campaign']} · {len(result['reviews'])} reviews",
        f"{len(result['queued'])} new tasks · depth {result['old_depth']} → {result['max_depth']}",
    ]
    for tid, item in result["reviews"].items():
        label = "patch" if item["patch"] else "finding"
        lines.append(f"{tid} r{item['revision']} · {label} · {integrate.display(str(item['reason']))}")
    for tid, item in result["revisions"].items():
        action = "Would requeue" if preview else "Requeued"
        lines.append(
            f"{action} {tid} r{item['revision']} · critic {item['verdict']} · "
            f"automatic revision {item['round']}/{REVISION_LIMIT}"
        )
    for tid, reason in result["skipped"].items():
        lines.append(f"Skipped {tid} · {reason}")
    if result["patches"]:
        lines.append(f"Merge target · {result['branch']} · starting HEAD {result['rollback']}")
        lines.append("Bypass missing assessments and local tests · " + ", ".join(result["patches"]))
        for tid, oid in result["merged"].items():
            lines.append(f"Integrated {tid} · {oid}")
        for tid, reason in result["blocked"].items():
            lines.append(f"Blocked {tid} · {integrate.display(reason)}")
    else:
        lines.append("No branch changes. Use --merge to include bulk-approved patches.")
    if preview:
        lines.append("No changes. Add --reckless to apply these approvals and revisions.")
    else:
        lines.append("No workers started.")
    return "\n".join(lines)
