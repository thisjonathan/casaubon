"""Campaign-scoped bulk decisions. Preview uses the real admission rules under rollback."""

from . import integrate, policy
from .store import Conflict, encode, lock, parse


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
    reviews, skipped, patches = {}, {}, []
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
            reason = integrate.bulk_blocker(evidence)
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
        lines.append("No changes. Add --reckless to accept without individual review.")
    else:
        lines.append("No workers started.")
    return "\n".join(lines)
