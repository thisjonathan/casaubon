"""Reconstruct a finished invocation from durable events and revision-bound packets."""

import shutil
import textwrap
from collections import Counter
from datetime import datetime

from . import monitor, policy
from .store import Conflict, parse


def build(s, cid, stop_seq=None):
    campaign = s.campaign(cid)
    stops = s.rows(
        """SELECT seq,utc,payload FROM events WHERE campaign=? AND kind='stopped'
           AND (? IS NULL OR seq=?) ORDER BY seq DESC LIMIT 1""",
        cid,
        stop_seq,
        stop_seq,
    )
    if not stops:
        raise Conflict(f"No completed run for {cid}. View current activity with ./rmgr monitor {cid}")
    stop = stops[0]
    start = s.one(
        """SELECT seq,utc,payload FROM events WHERE campaign=? AND kind='run' AND seq<?
           ORDER BY seq DESC LIMIT 1""",
        cid,
        stop["seq"],
    )
    elapsed = datetime.fromisoformat(stop["utc"]) - datetime.fromisoformat(start["utc"])
    control = s.rows(
        """SELECT kind FROM events WHERE campaign=? AND seq<? AND kind IN ('paused','resumed')
           ORDER BY seq DESC LIMIT 1""",
        cid,
        stop["seq"],
    )
    calls = Counter()
    spent = retries = 0
    tasks = {}
    children = []
    integrated = {}
    blocked = {}
    revisions = []
    declined = Counter()
    # The latest task rows may have changed since this stop. Replay transitions,
    # including earlier runs for outstanding work and cumulative reservations.
    for row in s.sql(
        """SELECT e.seq,e.task,e.kind,e.payload,a.purpose,a.ordinal,t.role
           FROM events e JOIN tasks t ON t.id=e.task LEFT JOIN attempts a ON a.id=e.attempt
           WHERE e.campaign=? AND e.seq<=? ORDER BY e.seq""",
        cid,
        stop["seq"],
    ):
        tid, kind = row["task"], row["kind"]
        current = row["seq"] > start["seq"]
        if current and kind == "decision":
            decision = parse(row["payload"])
            if decision["action"] == "revise" and decision.get("author") == policy.AUTO_REVISER:
                revisions.append({"id": tid, "revision": decision["revision"]})
                blocked.pop(tid, None)
        if current and kind == "integrated":
            integrated[tid] = parse(row["payload"])["commit"]
        if current and kind == "integration_blocked":
            blocked[tid] = parse(row["payload"])["reason"]
        if kind in ("running", "critiquing") and row["purpose"]:
            spent += 1
            if current:
                calls[row["purpose"]] += 1
                retries += row["ordinal"] > 1
        if kind == "suggestion" and current:
            proposal = parse(row["payload"])
            if proposal["child"]:
                children.append(proposal["child"])
            else:
                declined[proposal["reason"]] += 1
        if kind in (
            "queued",
            "ready",
            "awaiting_critic",
            "accepted",
            "inbox",
            "failed",
            "rejected",
            "cancelled",
            "invalidated",
        ):
            if tid in tasks and tasks[tid]["state"] == "stale":
                continue
            payload = parse(row["payload"])
            tasks[tid] = {
                "id": tid,
                "role": row["role"],
                "state": "stale" if kind == "invalidated" else kind,
                "revision": payload.get("revision", 1),
                "reason": payload.get("reason"),
                "this_run": current,
            }

    for task in tasks.values():
        if not task["this_run"] or task["state"] != "accepted" or task["role"] == "planner":
            continue
        packet = s.one(
            "SELECT body FROM packets WHERE task=? AND revision=?", task["id"], task["revision"]
        )
        evidence = parse(packet["body"])["evidence"]
        author = evidence["author"]["result"]
        critic = (evidence.get("critic") or {}).get("result", {})
        task.update(
            outcome=author["outcome"],
            finding=author["summary"],
            critic=critic.get("verdict"),
            accepted_kind=evidence.get("accepted_kind"),
        )

    settings = parse(start["payload"])
    return {
        "campaign": cid,
        "worker": parse(campaign["adapter"])["worker"],
        "paused": bool(control and control[0]["kind"] == "paused"),
        "started": start["utc"],
        "stopped": stop["utc"],
        "stop_reason": parse(stop["payload"])["reason"],
        "elapsed_seconds": max(0, int(elapsed.total_seconds())),
        "calls": sum(calls.values()),
        "by_purpose": dict(calls),
        "retries": retries,
        "campaign_calls": spent,
        "call_limit": settings["limits"]["calls"],
        "task_count": sum(t["role"] != "planner" for t in tasks.values()),
        "task_limit": settings["limits"]["max_tasks"],
        "fast_n_loose": settings.get("fast_n_loose"),
        "auto_verify": settings.get("auto_verify"),
        "auto_revise": settings.get("auto_revise", False),
        "avoid_overlap": settings.get("avoid_overlap", False),
        "editorial_minutes": settings.get("editorial_minutes"),
        "historian_every": settings.get("historian_every"),
        "synthesis_every": settings.get("synthesis_every"),
        "revisions": revisions,
        "rolling_head": settings.get("rolling_head", False),
        "implementation_followups": settings.get("implementation_followups", False),
        "browser": settings.get("browser"),
        "integrated": integrated,
        "integration_blocked": blocked,
        "followups": children,
        "declined": dict(declined),
        "tasks": list(tasks.values()),
    }


def render(data, color=False):
    cid = data["campaign"]
    reason = data["stop_reason"]
    breakdown = " · ".join(f"{kind} {n}" for kind, n in sorted(data["by_purpose"].items()))
    if data["retries"]:
        breakdown += f" · retries {data['retries']}"
    elapsed = monitor.duration(data["elapsed_seconds"])
    lines = [
        monitor.paint(
            f"Run summary · {cid} / {data['worker']} · {elapsed} elapsed · {reason}",
            "accepted" if reason == "drained" else "stopped",
            color,
        ),
        f"Calls this run {data['calls']}"
        + (f" ({breakdown})" if breakdown else "")
        + f" · campaign {data['campaign_calls']}/{data['call_limit']}"
        + f" · tasks {data['task_count']}/{data['task_limit']}",
    ]
    tasks = data["tasks"]
    if data.get("browser"):
        lines.append(f"Offline browser · {data['browser']['browser']}")
    if data.get("rolling_head"):
        lines.append("Rolling HEAD · fresh work follows campaign integrations")
    if data.get("avoid_overlap"):
        lines.append("Concurrent implementations used disjoint edit scopes")
    for kind in ("historian", "synthesis"):
        if data.get(kind + "_every"):
            lines.append(f"{kind.title()} · {data['by_purpose'].get(kind, 0)} calls"
                         f" · ./rmgr {kind} {cid} --history")
    if data.get("editorial_minutes"):
        lines.append(f"Editorial reviews · {data['by_purpose'].get('editorial', 0)} calls"
                     f" · ./rmgr editorial {cid} --history")
    if data.get("implementation_followups"):
        lines.append("Implementation follow-ups enabled within existing patch permissions")
    if data.get("auto_revise"):
        revised = data["revisions"]
        ids = ", ".join(f"{item['id']} r{item['revision']}" for item in revised)
        lines.append(
            f"Auto-revise · {len(revised)} sent back for correction" + (f" · {ids}" if ids else "")
        )
    if fast := data.get("fast_n_loose"):
        lines.append(
            f"Fast-n-loose · {fast['branch']} · local checks bypassed · starting HEAD {fast['rollback']}"
        )
    if checked := data.get("auto_verify"):
        lines.append(f"Auto-verify · {checked['branch']} · starting HEAD {checked['rollback']}")
    if fast or checked:
        for tid, commit in data["integrated"].items():
            lines.append(f"Integrated {tid} · {commit}")
        for tid, why in data["integration_blocked"].items():
            lines.append(f"Blocked {tid} · {monitor.fit(why, 160)}")
    findings = [t for t in tasks if "finding" in t]
    counts = Counter(t["state"] for t in tasks)
    lines.append(
        f"New findings accepted {len(findings)} · {counts['inbox']} in inbox · {counts['failed']} failed"
    )
    if data["followups"] or data["declined"]:
        skipped = " · ".join(f"{n} declined ({why})" for why, n in data["declined"].items())
        lines.append(
            f"Follow-ups · {len(data['followups'])} admitted" + (f" · {skipped}" if skipped else "")
        )
    if any(t["role"] == "implement" and t["state"] == "inbox" for t in tasks):
        lines.append(f"Preview patches together · ./rmgr integrate --campaign {cid}")
    if any(t["role"] in ("research", "experiment") and t["state"] == "accepted" for t in tasks):
        lines.append(
            f"Preview regression tests · ./rmgr promote --campaign {cid} --as regression-test --dry-run"
        )

    attention = [t for t in tasks if t["state"] in ("inbox", "failed")]
    for t in attention[:5]:
        action = "review" if t["state"] == "inbox" else "show"
        lines.append(
            monitor.paint(
                f"./rmgr {action} {t['id']} · {monitor.fit(t['reason'] or t['state'], 120)}",
                t["state"],
                color,
            )
        )
    if len(attention) > 5:
        lines.append(f"+ {len(attention) - 5} more needing attention")

    width = max(40, min(100, shutil.get_terminal_size((100, 24)).columns - 1))
    for t in findings[:6]:
        label = f"{t['id']} · {t['outcome'].replace('_', ' ')}"
        if t["critic"]:
            label += f" · critic {t['critic']}"
        if t["accepted_kind"]:
            label += f" · {t['accepted_kind']} only"
        lines.extend(
            [
                "",
                monitor.paint(label, "accepted", color),
                textwrap.fill(
                    monitor.fit(t["finding"], 320), width, initial_indent="  ", subsequent_indent="  "
                ),
            ]
        )
    if len(findings) > 6:
        lines.append(f"+ {len(findings) - 6} more accepted findings")
    lines.append("")
    for state in ("awaiting_critic", "ready", "queued", "stale", "cancelled", "rejected"):
        ids = [t["id"] for t in tasks if t["state"] == state]
        if ids:
            label = state.replace("_", " ").capitalize()
            lines.append(f"{label} ({len(ids)}) · " + monitor.fit(", ".join(ids), 96))
    if reason in ("waiting", "drained") and data["task_count"] >= data["task_limit"]:
        remaining = data["call_limit"] - data["campaign_calls"]
        lines.append(
            f"Task limit reached · {remaining} call{'s' if remaining != 1 else ''} left. "
            "New tasks require a new campaign."
        )
        if counts["inbox"]:
            lines.append("Revising an inbox task reuses its slot and spends fresh calls.")
    if reason == "call limit":
        lines.append(
            f"All {data['call_limit']} campaign calls used. Further work requires a new campaign."
        )
    elif reason == "deadline":
        lines.append("Campaign deadline reached. Further work requires a new campaign.")
    elif reason == "waiting":
        lines.append(
            "No dispatchable work. Resolve inbox items or blocked dependencies before restarting."
        )
        lines.append(f"Preview bulk decisions · ./rmgr approve-all {cid}")
    elif reason != "drained":
        resume = f"./rmgr resume {cid} && " if data["paused"] else ""
        lines.append(f"After resolving the stop · {resume}./rmgr run {cid}")
    lines.append(f"Revisit · ./rmgr summary {cid}    Full report · ./rmgr report {cid}")
    return "\n".join(lines)
