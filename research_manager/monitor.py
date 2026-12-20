"""Terminal projections of campaign state and the recorded event stream."""

import os
import shutil
import sys
import time
import unicodedata
from collections import Counter
from datetime import datetime

from . import integrate, policy
from .evidence import safe_read
from .store import Conflict, parse

# Keep the detailed transitions in log. The dashboard shows milestones.
MILESTONES = (
    "run",
    "base_changed",
    "checkpoint",
    "enqueued",
    "planning_round",
    "editorial_round",
    "editorial_report",
    "synthesis_report",
    "historian_report",
    "launched",
    "accepted",
    "inbox",
    "suggestion",
    "decision",
    "promoted",
    "bytecode_recovered",
    "integration_ready",
    "integration_blocked",
    "integrated",
    "rejected",
    "invalidated",
    "failed",
    "cancelled",
    "interrupted",
    "paused",
    "resumed",
    "stopped",
)
COLORS = {
    "accepted": 32,
    "integrated": 32,
    "integration_ready": 33,
    "integration_blocked": 31,
    "promoted": 36,
    "resumed": 32,
    "suggestion": 36,
    "active": 36,
    "launched": 36,
    "running": 36,
    "run": 36,
    "critic": 35,
    "critiquing": 35,
    "awaiting_critic": 35,
    "inbox": 33,
    "paused": 33,
    "waiting": 33,
    "stopped": 33,
    "decision": 33,
    "rejected": 31,
    "failed": 31,
    "interrupted": 31,
    "invalidated": 31,
    "cancelled": 31,
}


def interactive():
    return sys.stdout.isatty() and os.environ.get("TERM") != "dumb"


def use_color(disabled=False):
    return interactive() and not disabled and "NO_COLOR" not in os.environ


def paint(text, kind, color):
    if not color:
        return text
    code = COLORS.get(kind, 1)
    return f"\033[{code}m{text}\033[0m"


def fit(text, width):
    """Keep untrusted text on one line and out of the terminal control stream."""
    text = " ".join(str(text).split())
    text = "".join(c for c in text if c.isprintable())
    return fit_line(text, width)


def duration(seconds):
    minutes, seconds = divmod(max(0, int(seconds)), 60)
    hours, minutes = divmod(minutes, 60)
    return (f"{hours}:" if hours else "") + f"{minutes:02}:{seconds:02}"


def event_info(row):
    """Summarize an event without printing raw payloads, notes or worker streams."""
    p = parse(row["payload"])
    kind = row["kind"]
    detail = p.get("reason") or ""
    if kind == "run":
        limits = p["limits"]
        detail = f"{limits['jobs']} jobs · {limits['calls']} calls"
        if p.get("auto_revise"):
            detail += " · auto-revise"
        if p.get("avoid_overlap"):
            detail += " · disjoint edits"
        if p.get("fast_n_loose"):
            detail += " · fast-n-loose · " + p["fast_n_loose"]["branch"]
        if p.get("auto_verify"):
            detail += " · auto-verify · " + p["auto_verify"]["branch"]
        if p.get("rolling_head"):
            detail += " · rolling HEAD"
        if p.get("implementation_followups"):
            detail += " · implementation follow-ups"
        if p.get("browser"):
            detail += " · offline browser"
    elif kind == "enqueued":
        detail = f"{p['name']} · {len(p['tasks'])} tasks · {p['jobs']} jobs"
    elif kind == "planning_round":
        detail = f"planner · {len(p['eligible'])} verified tasks available"
    elif kind in ("synthesis_report", "historian_report"):
        detail = f"{p['count']} verified integrations · ./rmgr {kind.split('_')[0]} {row['campaign']}"
    elif kind == "editorial_round":
        detail = f"editorial review · {len(p['studies'])} studies · {len(p['changed'])} changed"
    elif kind == "editorial_report":
        detail = f"editorial review · {len(p['findings'])} findings · {len(p['excluded'])} excluded"
        if not p["complete"]:
            detail += " · incomplete"
    elif kind in ("base_changed", "checkpoint"):
        detail = f"{p['previous'][:12]} → {(p.get('base') or p['commit'])[:12]}"
    elif kind == "followup_scope":
        detail = "implementation follow-ups · " + ", ".join(p["paths"])
    elif kind == "launched":
        role = p["purpose"] if p["purpose"] in ("critic", "editorial", "synthesis", "historian") else row["role"]
        detail = f"{role} · {row['question']}"
    elif kind == "suggestion" and p.get("child"):
        detail = f"→ {p['child']} · follow-up admitted"
    elif kind == "decision":
        detail = f"{p['action']} · revision {p['revision']}"
        if p.get("author") == policy.AUTO_REVISER:
            detail = f"auto-revise · revision {p['revision']} returned for correction"
    elif kind == "promoted":
        detail = f"from {p['source']} r{p['revision']} · {', '.join(p['paths'])}"
    elif kind == "bytecode_recovered":
        detail = f"r{p['revision']} · {p['author']['candidate_oid'][:12]} · awaiting critic"
    elif kind == "integration_ready":
        next_step = "auto-verify" if "auto_since" in p else "awaiting approval"
        detail = f"{len(p['tasks'])} verified · {p['branch']} · {p['commit'][:12]} · {next_step}"
    elif kind == "integrated":
        detail = f"r{p['revision']} · {p['commit'][:12]}"
        if p.get("mode") == "fast-n-loose":
            detail += " · fast-n-loose"
        elif p.get("mode") == "auto-verified":
            detail += " · auto-verified"
        elif p.get("mode") == "reckless":
            detail += " · reckless bulk approval"
    elif kind == "depth_extended":
        detail = f"{p['previous']} → {p['maximum']}"
    elif kind == "receipt" and not detail:
        usage = p.get("usage")
        detail = "completed"
        if isinstance(usage, dict):
            tokens = usage.get("total_tokens")
            if tokens is None and all(
                type(usage.get(k)) is int for k in ("input_tokens", "output_tokens")
            ):
                tokens = usage["input_tokens"] + usage["output_tokens"]
            if type(tokens) is int:
                detail += f" · {tokens:,} tokens"
    elif kind == "invalidated":
        detail = f"stale premise {p['premise']}"
    elif kind == "imported":
        detail = p["base"][:10]
    elif not detail and kind in ("queued", "running", "critiquing"):
        detail = row["question"]
    return {
        "utc": row["utc"],
        "campaign": row["campaign"],
        "task": row["task"],
        "kind": kind,
        "message": fit(detail, 512),
    }


def event_line(event, color, width, compact=False, all_campaigns=False):
    date = datetime.fromisoformat(event["utc"]).astimezone()
    stamp = date.strftime("%H:%M:%S" if compact else "%Y-%m-%d %H:%M:%S %Z")
    kind = event["kind"]
    message = event["message"]
    tone = "critic" if kind == "launched" and message.startswith("critic ·") else kind
    label = kind.replace("_", " ").upper()
    if all_campaigns:
        stamp += f"  [{event['campaign']}]"
    text = f"{stamp}  {event['task'] or '—':<5}  {label:<12}  {message}".rstrip()
    return paint(fit_line(text, width), tone, color)


def fit_line(text, width):
    # Preserve alignment of trusted columns. Only the final field can be long.
    if len(text) <= width and text.isascii():
        return text
    used = 0
    for i, c in enumerate(text):
        used += 2 if unicodedata.east_asian_width(c) in "WF" else 1
        if used > width:
            return text[: max(0, i - 1)] + "…"
    return text


def events(s, key, cursor=None, raw=False):
    where = "e.seq>?"
    params = (cursor,)
    if key is not None:
        where += " AND (e.campaign=? OR e.task=?)"
        params += (key, key)
    order = "e.seq"
    if cursor is None:
        where = "e.campaign=? AND e.kind IN (" + ",".join("?" for _ in MILESTONES) + ")"
        params = (key, *MILESTONES)
        order = "e.seq DESC LIMIT 12"
    query = (
        "SELECT e.* FROM events e"
        if raw
        else ("SELECT e.*,t.role,t.question FROM events e LEFT JOIN tasks t ON t.id=e.task")
    )
    return s.rows(f"{query} WHERE {where} ORDER BY {order}", *params)


def worker_activity(state, attempt, now):
    """This optional counter exists only during stream capture."""
    try:
        record = parse(safe_read(state / "activity", str(attempt), 128))
        if type(record["records"]) is int:
            return {
                "records": record["records"],
                "age": max(0, int(now - record["timestamp"])),
            }
    except (OSError, Conflict, ValueError, KeyError, TypeError, OverflowError):
        pass
    return None


def snapshot(s, cid):
    now = time.time()
    c = s.campaign(cid)
    limits = parse(c["limits"])
    changes = s.rows(
        """SELECT task,kind,payload FROM events WHERE campaign=?
           AND kind IN ('integrated','integration_blocked','inbox') ORDER BY seq""",
        cid,
    )
    landed, blocked = {}, {}
    revisions = {
        row["task"]: row["n"]
        for row in s.rows(
            """SELECT d.task,count(*) n FROM decisions d JOIN tasks t ON t.id=d.task
               WHERE t.campaign=? AND d.action='revise' AND d.author=? GROUP BY d.task""",
            cid,
            policy.AUTO_REVISER,
        )
    }
    for row in changes:
        tid = row["task"]
        if row["kind"] == "integrated":
            landed[tid] = parse(row["payload"])["commit"]
        elif row["kind"] == "integration_blocked":
            blocked[tid] = parse(row["payload"])["reason"]
        else:
            blocked.pop(tid, None)  # A new revision supersedes the previous merge attempt.
    tasks = s.rows(
        """SELECT t.id,t.state,t.role,t.parent,t.question,t.reason,t.stale,t.retry_at,
                  a.id AS attempt,a.purpose,a.state AS phase,a.created,a.deadline,a.heartbeat
           FROM tasks t LEFT JOIN attempts a ON a.task=t.id
             AND a.state IN ('claimed','running','checking','cancelling')
           WHERE t.campaign=?
           ORDER BY t.state='awaiting_critic' DESC, t.priority DESC, t.seq""",
        cid,
    )
    active, attention, queue = [], [], []
    counts = Counter()
    implementations = Counter()
    for t in tasks:
        status = "stale" if t["stale"] else t["state"]
        counts[status] += 1
        if t["role"] == "implement":
            implementations[status] += 1
        task = {
            "id": t["id"],
            "role": t["role"],
            "parent": t["parent"],
            "state": status,
            "question": fit(t["question"], 256),
            "reason": fit(t["reason"] or "", 160),
        }
        if t["attempt"]:
            started = datetime.fromisoformat(t["created"]).timestamp()
            heartbeat = t["heartbeat"]
            active.append(
                dict(
                    task,
                    attempt=t["attempt"],
                    purpose=t["purpose"],
                    phase=t["phase"],
                    output=worker_activity(s.state, t["attempt"], now),
                    elapsed=max(0, int(now - started)),
                    heartbeat_age=None if heartbeat is None else max(0, int(now - heartbeat)),
                    remaining=max(0, int(min(t["deadline"], c["deadline"]) - now)),
                )
            )
        elif status in ("inbox", "failed"):
            if (
                revisions.get(t["id"], 0) >= policy.REVISION_LIMIT
                and t["reason"] in (
                    "critic refutation", "unresolved critic objections", "verification incomplete",
                    "quarantine", "partial",
                )
            ):
                task["reason"] += " · automatic revision limit reached"
            if status == "inbox" and t["id"] in blocked and t["id"] not in landed:
                task["integration_blocked"] = fit(blocked[t["id"]], 256)
            attention.append(task)
        elif status in ("ready", "awaiting_critic", "queued"):
            if t["retry_at"] and t["retry_at"] > now:
                task["reason"] = f"retry in {duration(t['retry_at'] - now)}"
            queue.append(task)
    run, pending = integrate.verification_queue(s, cid)
    return {
        "campaign": cid,
        "worker": parse(c["adapter"])["worker"] if c["adapter"] else "unselected",
        "status": c["status"],
        "stop": c["stop_reason"],
        "now": now,
        "deadline": c["deadline"],
        "calls": c["calls_reserved"],
        "call_limit": limits["calls"],
        "jobs": limits["jobs"],
        "counts": dict(counts),
        "implementations": dict(implementations),
        "integrated": landed,
        "task_limit": limits["max_tasks"],
        "task_count": sum(t["role"] != "planner" for t in tasks),
        "patch_campaign": c["policy"] == "patch",
        "active": active,
        "attention": attention,
        "auto_verify": run.get("auto_verify", False),
        "auto_revise": run.get("auto_revise", False),
        "avoid_overlap": run.get("avoid_overlap", False),
        "replan_minutes": run.get("replan_minutes"),
        "editorial_minutes": run.get("editorial_minutes"),
        "synthesis_every": run.get("synthesis_every"),
        "historian_every": run.get("historian_every"),
        "automatic_revisions": revisions,
        "pending_verification": list(pending),
        "queue": queue,
        "events": [event_info(row) for row in events(s, cid)],
    }


def render(data, color=False, width=100, height=40):
    """Fit the current work and operator actions above the recent event feed."""
    lines = []

    def line(text, tone=None):
        clipped = fit_line(text, width)
        lines.append(paint(clipped, tone, color) if tone else clipped)

    def section(title):
        line("")
        line(title, "heading")

    now = data["now"]
    active = data["active"]
    stop = data["stop"]
    state = stop or ("active" if active else data["status"])
    stamp = time.strftime("%H:%M:%S", time.localtime(now))
    line(
        f"{data['campaign']}  /  {data['worker']}    {state.upper()}    {stamp}",
        "stopped" if stop else state,
    )
    left = data["call_limit"] - data["calls"]
    budget = (
        f"Jobs {len(active)}/{data['jobs']}    Calls {data['calls']}/{data['call_limit']} · {left} left"
    )
    if data["deadline"] and not stop:
        budget += "    Deadline in " + duration(data["deadline"] - now)
    line(budget)
    pending = set(data.get("pending_verification", ()))
    auto = data.get("auto_verify")
    counts = data["counts"]
    in_checks = len(pending) if auto else 0
    if auto:
        counts = dict(counts, inbox=max(0, counts.get("inbox", 0) - in_checks))
    line(
        "    ".join(
            f"{counts.get(k, 0)} {k.replace('_', ' ')}"
            for k in ("accepted", "ready", "awaiting_critic", "inbox", "failed", "stale")
        )
    )
    if data["patch_campaign"]:
        impl = data["implementations"]
        queued = sum(impl.get(k, 0) for k in ("ready", "queued"))
        working = sum(impl.get(k, 0) for k in ("running", "awaiting_critic", "critiquing"))
        review = max(0, impl.get("inbox", 0) - in_checks)
        commits = len(set(data["integrated"].values()))
        line(
            f"Commits {commits} · Patches {working} active, {queued} queued, {review} in review"
            f" · Tasks {data['task_count']}/{data['task_limit']}"
        )
    if auto:
        line(
            f"Auto-verify active · {in_checks} in local checks or queued · passing patches commit automatically",
            "active",
        )
    if data.get("auto_revise"):
        total = sum(data["automatic_revisions"].values())
        line(
            f"Auto-revise active · corrections requested {total} · limit {policy.REVISION_LIMIT} per task",
            "active",
        )
    if data.get("replan_minutes"):
        line(f"Planner active · every {data['replan_minutes']} min after new integrations", "active")
    for kind in ("synthesis", "historian"):
        every = data.get(kind + "_every")
        if every:
            line(f"{kind.title()} · every {every} verified integrations · ./rmgr {kind} "
                 f"{data['campaign']}", "active")
    if data.get("editorial_minutes"):
        line(f"Editorial review · every {data['editorial_minutes']} min after study changes"
             f" · ./rmgr editorial {data['campaign']}", "active")
    if data.get("avoid_overlap"):
        line("Concurrent edits use disjoint file scopes through critique", "active")
    if left == 0 and (active or data["queue"]):
        line("Call limit reached · no further dispatch", "stopped")
    elif (
        not stop
        and counts.get("ready")
        and left <= counts.get("running", 0) + counts.get("awaiting_critic", 0)
    ):
        line("New work waits · remaining calls held for critiques", "waiting")
    if stop and not active:
        line(f"Last run · ./rmgr summary {data['campaign']}", "heading")

    if active:
        section("ACTIVE JOBS")
        for job in active:
            critic = job["purpose"] == "critic"
            role = "critic / " + job["role"] if critic else job["role"]
            if job["purpose"] in ("editorial", "synthesis", "historian"):
                role = job["purpose"]
            age = job["heartbeat_age"]
            pulse = "pending" if age is None else f"{age}s ago"
            phase = "" if job["phase"] == "running" else " · " + job["phase"]
            tone = "critic" if critic else "running"
            if age is not None and age >= 10:
                tone = "waiting"
                pulse += " (delayed)"
            line(
                f"{job['id']}  {role.upper():<19}  {duration(job['elapsed'])} elapsed"
                f" · heartbeat {pulse} · {duration(job['remaining'])} left{phase}",
                tone,
            )
            parent = f"from {job['parent']} · " if job["parent"] else ""
            line("      " + parent + job["question"])
            output = job["output"]
            if output:
                line(
                    f"      Worker output · {output['records']} lines · last received {output['age']}s ago"
                )

    attention = [t for t in data["attention"] if t["id"] not in pending]
    if pending and not auto:
        line(f"{len(pending)} awaiting local checks and approval · ./rmgr inbox", "heading")
    for title, items in (("NEEDS ATTENTION", attention), ("QUEUE", data["queue"])):
        if not items:
            continue
        section(f"{title}  {len(items)}")
        for task in items[:3]:
            status = task["state"]
            tid = task["id"]
            label = status.upper().replace("_", " ")
            if status in ("inbox", "failed"):
                action = "review" if status == "inbox" else "show"
                label += f" · ./rmgr {action} {tid}"
            elif task["parent"]:
                label += " ← " + task["parent"]
            detail = task.get("integration_blocked") or task["reason"] or task["question"]
            line(f"{tid}  {label} · {detail}", status)
        if len(items) > 3:
            line(f"      + {len(items) - 3} more · ./rmgr status")

    if data["events"] and len(lines) + 2 < height:
        section("RECENT ACTIVITY  /  newest first")
        for event in data["events"]:
            if (
                auto
                and event["kind"] == "inbox"
                and event["message"] in ("verification required", "verification complete")
            ):
                continue
            lines.append(event_line(event, color, width, compact=True))
    return "\n".join(lines[:height])


def watch(s, cid, once=False, no_color=False):
    live = interactive() and not once
    color = use_color(no_color)
    if live:
        print("\033[?1049h\033[?25l", end="", flush=True)
    try:
        while True:
            columns, rows = shutil.get_terminal_size((100, 30))
            data = snapshot(s, cid)
            page = render(data, color, max(1, columns - 1), max(1, rows - 2) if live else 1000)
            if not live:
                print(page)
                return
            footer = fit_line("Ctrl+C closes monitor · refresh 2s · ./rmgr show TASK", columns - 1)
            print(
                "\033[H" + page.replace("\n", "\033[K\n") + "\033[K\n\033[J" + footer, end="", flush=True
            )
            time.sleep(2)
    finally:
        if live:
            print("\033[?25h\033[?1049l", end="", flush=True)
