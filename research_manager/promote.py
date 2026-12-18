"""Turn accepted evidence into explicitly scoped, independently budgeted work."""

import re

from . import policy
from .store import Conflict, git, parse, sha


def select(s, ids, campaign, exclude):
    if bool(ids) == bool(campaign) or len(ids) != len(set(ids)):
        raise ValueError("choose distinct task IDs or --campaign NAME")
    if campaign:
        s.campaign(campaign)
        tasks = s.rows("SELECT * FROM tasks WHERE campaign=? ORDER BY seq", campaign)
        policy.require(set(exclude) <= {t["id"] for t in tasks}, "excluded task outside campaign")
        return [t for t in tasks if t["id"] not in exclude]
    policy.require(not exclude, "--exclude requires --campaign")
    return sorted((s.task(tid) for tid in ids), key=lambda row: row["seq"])


def promote(s, args):
    tests = args.kind == "regression-test"
    if tests:
        policy.require(not args.path and not args.behavior, "regression tests have fixed file scopes")
    else:
        policy.require(
            len(args.ids) == 1 and args.behavior and args.path,
            "implementation requires one task, --behavior and --path including a test",
        )
        policy.scope(args.path)
        policy.string(args.behavior)
        policy.require(
            any(p == "tests" or re.fullmatch(r"tests/test_\w+\.py", p) for p in args.path),
            "include an authorized focused test with --path tests/test_NAME.py",
        )
    sources = {}
    skipped = dict.fromkeys(args.exclude, "excluded")
    seeds = []
    for t in select(s, args.ids, args.campaign, args.exclude):
        tid = t["id"]
        if (
            t["state"] != "accepted"
            or t["stale"]
            or t["role"] not in policy.INVESTIGATIONS
            or t["candidate_oid"]
        ):
            skipped[tid] = "requires current accepted research or experiment"
            continue
        work = policy.checked_packet(t)["evidence"].get("author", {})
        result = work.get("result", {})
        if (
            not policy.unchanged_investigation(t, work)
            or result.get("outcome") not in ("supported", "refuted", "bounded_negative")
            or result.get("question_for_owner")
            or not result.get("claims")
        ):
            skipped[tid] = "incomplete research"
            continue
        if tests:
            path = f"tests/test_rmgr_{tid.lower()}.py"
            if git(s.root, "ls-tree", s.head, "--", path):
                skipped[tid] = f"{path} already exists"
                continue
            paths = [path]
            behavior = (
                f"Preserve the accepted observation in {path} with a small, deterministic offline "
                "unittest. Exercise a representative witness or boundary. The test must pass on "
                "the original code. Do not change product behavior or claim a general proof."
            )
        else:
            paths = args.path
            behavior = args.behavior
        sources[tid] = (t, paths)
        seeds.append(
            {
                "key": tid,
                "role": "implement",
                "inputs": parse(t["inputs"]),
                "question": f"From {tid} r{t['revision']} ({t['digest']}), {behavior}",
                "accept": [
                    behavior,
                    (
                        "Recheck the scoped observation on the pinned checkout and report any drift. "
                        "Include focused regression coverage."
                    ),
                ],
            }
        )
    if not seeds or (args.ids and skipped):
        raise Conflict("No promotion created. " + (str(skipped) if skipped else "No eligible tasks"))
    label = args.campaign or "-".join(sources)
    if len(label) > 54:
        label = sha(label.encode())[:16]
    cid = args.id or "promote-" + label
    definition = {
        "id": cid,
        "base": s.head,
        "autonomy": "patch",
        "objective": "Revalidate the supplied evidence on this commit. Respect the original bounds. "
        "Report a blocker if the observation no longer holds.",
        "paths": ["tests"] if tests else args.path,
        "seeds": seeds,
        "limits": {"wall_minutes": args.wall_minutes},
    }
    if args.calls is not None:
        definition["limits"]["calls"] = args.calls
    if args.max_tasks is not None:
        definition["limits"]["max_tasks"] = args.max_tasks
    limits = policy.validate(definition)
    if not args.dry_run:
        policy.add(s, definition, promotions=sources)
        limits = parse(s.campaign(cid)["limits"])
    return {
        "campaign": cid,
        "dry_run": args.dry_run,
        "base": s.head,
        "limits": limits,
        "sources": [
            {
                "id": tid,
                "revision": t["revision"],
                "digest": t["digest"],
                "base": t["base_oid"],
                "base_changed": t["base_oid"] != s.head,
                "paths": paths,
            }
            for tid, (t, paths) in sources.items()
        ],
        "skipped": skipped,
        "tasks": []
        if args.dry_run
        else s.rows("SELECT id,seed AS source,state FROM tasks WHERE campaign=? ORDER BY seq", cid),
        "run": f"./rmgr run {cid} --worker codex",
    }


def render(plan):
    limits = plan["limits"]
    action = "Preview" if plan["dry_run"] else "Patch campaign"
    lines = [
        f"{action} · {plan['campaign']} · {plan['base'][:12]}",
        f"{len(plan['sources'])} initial tasks · up to {limits['max_tasks']} tasks total",
        f"Budget · {limits['calls']} calls · {limits['wall_minutes']} minutes maximum",
    ]
    tasks = {row["source"]: row["id"] for row in plan["tasks"]}
    for source in plan["sources"]:
        tid = source["id"]
        pinned = f" · recheck from {source['base'][:12]}" if source["base_changed"] else ""
        child = f" → {tasks[tid]}" if tid in tasks else ""
        lines.append(f"{tid} r{source['revision']}{child} · {', '.join(source['paths'])}{pinned}")
    for tid, reason in plan["skipped"].items():
        lines.append(f"Skipped {tid} · {reason}")
    if plan["dry_run"]:
        lines.append("Remove --dry-run to create the campaign. No workers will start.")
    else:
        lines.append(f"Start workers · {plan['run']}")
    return "\n".join(lines)
