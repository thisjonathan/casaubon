"""Campaign-scoped bulk decisions and bounded automatic corrections."""

import time

from . import evidence, integrate, policy
from .policy import AUTO_REVISER, REVISION_LIMIT
from .store import Conflict, encode, lock, parse


def citation_typo(s, t, receipt):
    """Retry only whitespace around a declared, frozen experiment artifact.

    Never repair a receipt in place or resolve a path supplied by a worker.
    """
    result = receipt.get("result", {})
    if (
        t["role"] != "experiment"
        or receipt.get("reason") != "quarantine"
        or receipt.get("diagnostic") != "unsafe relative path"
        or receipt.get("exit") != 0
        or not policy.unchanged_investigation(t, receipt)
        or result.get("outcome") in (None, "blocked")
        or result.get("question_for_owner")
        or not s.rows(
            """SELECT 1 FROM attempts WHERE id=? AND task=? AND revision=? AND purpose='work'
               AND state='failed' AND reason='quarantine' AND base_oid=? AND receipt=?""",
            receipt.get("id"),
            t["id"],
            t["revision"],
            t["base_oid"],
            encode(receipt),
        )
    ):
        return False
    allowed = {
        evidence.SCRATCH + "/" + name
        for name in result["artifacts"]
        if "artifacts/" + name in receipt["files"]
    }
    typo = False
    for claim in result["claims"]:
        for ref in claim["evidence"]:
            path = ref.split("#", 1)[0]
            try:
                policy.relative(path.strip())
            except ValueError:
                return False
            if path != path.strip():
                if path.strip() not in allowed:
                    return False
                typo = True
    return typo


def automatic_action(s, t, data):
    """Classify a frozen packet before any bulk override can consume it."""
    if t["reason"] == "quarantine":
        return "citation typo" if citation_typo(s, t, data) else None
    work = data.get("author") or {}
    result = work.get("result") or {}
    critic = data.get("critic") or {}
    assessment = critic.get("result", {})
    if (
        work.get("candidate_oid") != t["candidate_oid"]
        or work.get("reason")
        or critic.get("reason")
        or result.get("outcome") in (None, "blocked")
        or result.get("question_for_owner")
        or any(v["status"] == "fail" for v in work.get("checks", {}).values())
    ):
        return None
    if t["role"] == "implement" and t["candidate_oid"]:
        if result["outcome"] == "partial":
            return None
        if data.get("verification"):
            return integrate.automatic_failure(s, t, data)
        if t["reason"] in ("critic refutation", "unresolved critic objections") and (
            assessment.get("verdict") in ("refuted", "challenge")
        ):
            return assessment["verdict"]
    if not policy.unchanged_investigation(t, work) or data.get("verification"):
        return None
    if t["reason"] == "partial" and result["outcome"] == "partial" and not critic:
        return "partial"
    if (
        t["reason"] == "human assessment required"
        and assessment.get("criteria_basis") == "human_judgment"
        and not policy.review_reason(
            t,
            work,
            assessment,
            scope_mixed=True,
            implementation=bool(policy.followup_paths(s, t, work["id"])),
        )
    ):
        return "computation"


def revision_count(s, tid):
    return s.one(
        "SELECT count(*) n FROM decisions WHERE task=? AND action='revise' AND author=?",
        tid,
        AUTO_REVISER,
    )["n"]


def automatic_blocker(s, c, t, action):
    """Never consume an operator decision or withdraw a previously used premise."""
    tid = t["id"]
    if c["status"] != "open" or not c["deadline"] or time.time() >= c["deadline"]:
        return "campaign paused or expired"
    if action == "recheck":
        return "requires new local checks with --auto-verify"
    if t["reason"] != "verification incomplete" and not integrate.untouched_review(s, tid):
        return "previous decision or blocked integration"
    if s.rows("SELECT 1 FROM dependencies WHERE prerequisite=? AND evidence_hash IS NOT NULL", tid):
        return "dependent work already bound"
    if action == "computation":
        return None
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


def correction(action, data):
    if action == "partial":
        result = data["author"]["result"]
        return (
            "Finish the incomplete investigation. Target the missing cases first, recheck "
            "prior observations and submit self-contained evidence covering the full scope.\n"
            + "Previous summary "
            + encode(result["summary"])[:4096]
            + "\nLimitations "
            + encode(result["limitations"])[:4096]
        )
    if action == "citation typo":
        return (
            "The previous experiment was quarantined for whitespace in an evidence path. "
            "Start over with fresh evidence. Cite .rmgr-scratch/name without surrounding "
            "whitespace and declare name in artifacts. Do not reuse quarantined results."
        )
    if action == "paper evidence":
        issues = [v.get("reason") or k for k, v in data["verification"].items()
                  if v["status"] != "pass"]
        return ("Revise the article only. Restore the original headings, quoted blocks, "
                "tables, examples, equations and links. Check the existing tests for "
                "required evidence and re-read the revised paragraphs. Failures " + encode(issues))
    if action in ("base-regression", "missing regression"):
        return (
            "There was no failing regression assertion on the base. Add an unconditional assertion "
            "that fails on the original behavior and passes on the candidate. An import error, "
            "a skipped test or a conditional check for the new feature is insufficient."
        )
    if action == "candidate tests":
        return (
            "The candidate failed the local test suite. Reproduce and fix the failing tests "
            "without removing coverage. Failed checks "
            + encode(
                [name for name, check in data["verification"].items() if check["status"] == "fail"]
            )
        )
    critic = data["critic"]["result"]
    return (
        f"The independent critic returned {critic['verdict']}. Reproduce the reported problem "
        "and check the revised reading against the original evidence. For behavior changes "
        "add a focused regression test.\n"
        + "Critic objection "
        + encode(critic["objection"])[:4096]
        + "\nUnresolved "
        + encode(critic.get("unresolved", []))[:4096]
        + "\nObservations "
        + encode(critic["observed"])[:4096]
    )


def apply_action(s, t, data, action, source):
    """Caller holds the decision lock and a write transaction, including previews."""
    tid = t["id"]
    if action == "computation":
        note = f"Accepted reproduced computations only via {source}. Interpretations remain open."
        scoped = dict(data, accepted_kind="computation", previous_digest=t["digest"])
        updated = policy.next_packet(s, t, scoped, note, data["critic"]["id"])
        policy.record_decision(
            s,
            tid,
            "accept",
            updated["revision"],
            note,
            updated["digest"],
            author="rmgr computation",
        )
        return {
            "revision": updated["revision"],
            "reason": note,
            "patch": False,
            "accepted_kind": "computation",
        }
    attempt = revision_count(s, tid) + 1
    note = (
        f"Automatic revision {attempt}/{REVISION_LIMIT} via {source}. "
        "Preserve the original criteria and prior fixes. Treat previous receipts as untrusted evidence. "
        "Stay within the existing allowed edits. A fresh independent review is required.\n"
        + correction(action, data)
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
    key = "verdict" if action in ("refuted", "challenge") else "reason"
    return {"revision": t["revision"], key: action, "round": attempt}


def queue_revisions(s, cid):
    """Recheck the current packets under the decision lock, also covering restarts."""
    with lock(s.state / "decision.lock", wait=True), s.write():
        c = s.campaign(cid)
        for t in s.rows(
            """SELECT * FROM tasks WHERE campaign=? AND NOT stale AND state='inbox'
               AND reason IN ('critic refutation','unresolved critic objections','verification incomplete',
                              'partial','quarantine','human assessment required')
               ORDER BY seq""",
            cid,
        ):
            try:
                data = policy.checked_packet(t)["evidence"]
            except Conflict:
                continue
            action = automatic_action(s, t, data)
            if action and not automatic_blocker(s, c, t, action):
                apply_action(s, t, data, action, "run --auto-revise")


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
            action = automatic_action(s, t, evidence)
            if action:
                reason = automatic_blocker(s, c, t, action)
                if reason:
                    skipped[tid] = reason
                else:
                    target = reviews if action == "computation" else revisions
                    target[tid] = apply_action(s, t, evidence, action, "approve-all --reckless")
                continue
            reason = integrate.bulk_blocker(evidence)
            result = (evidence.get("author") or {}).get("result", {})
            if t["role"] in policy.INVESTIGATIONS and (
                result.get("outcome") in ("blocked", "partial")
                or result.get("question_for_owner")
                or t["reason"] == "human assessment required"
                or (evidence.get("critic") or {}).get("result", {}).get("criteria_basis")
                == "human_judgment"
            ):
                reason = "requires individual review"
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
        reason = item.get("reason") or f"critic {item['verdict']}"
        lines.append(
            f"{action} {tid} r{item['revision']} · {reason} · "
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
