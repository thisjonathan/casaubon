"""Read models for plain terminals, Markdown packets and portable JSON."""

import time
from datetime import datetime

from . import integrate, policy, verify
from .store import atomic, git, parse


def local(utc):
    return datetime.fromisoformat(utc).astimezone().strftime("%Y-%m-%d %H:%M:%S %Z") if utc else "-"


def clip(value, n=180):
    return " ".join(str(value or "—").replace("\x1b", "").split())[:n]


def summary(s, cid):
    c = s.campaign(cid)
    last = s.one("SELECT utc FROM events WHERE campaign=? ORDER BY seq DESC LIMIT 1", cid)["utc"]
    elapsed = 0
    if c["started"]:
        boundary = s.one(
            "SELECT kind,utc FROM events WHERE campaign=? AND kind IN ('run','stopped') ORDER BY seq DESC LIMIT 1",
            cid,
        )
        end = (
            datetime.fromisoformat(boundary["utc"]).timestamp()
            if boundary["kind"] == "stopped"
            else time.time()
        )
        elapsed = max(0, int(end - c["started"]))
    usage = [
        parse(row["payload"]).get("usage")
        for row in s.rows(
            "SELECT payload FROM events WHERE campaign=? AND kind='receipt' ORDER BY seq", cid
        )
    ]
    return {
        "id": cid,
        "token_usage_by_receipt": usage,
        "base": c["base_oid"],
        "branch": c["branch"],
        "dirty_at_import": bool(c["original_status"]),
        "worker": parse(c["adapter"])["worker"] if c["adapter"] else "unselected",
        "status": c["status"],
        "stop": c["stop_reason"],
        "last_activity": last,
        "elapsed_seconds": elapsed,
        "spent": c["calls_reserved"],
        "remaining": parse(c["limits"])["calls"] - c["calls_reserved"],
        "deadline": c["deadline"],
        "resume": (f"./rmgr resume {cid} && " if c["status"] == "paused" else "") + f"./rmgr run {cid}",
    }


def details(s, t):
    data = parse(t["packet"])["evidence"] if t.get("packet") else {}
    work = data.get("author", {})
    r = work.get("result", {})
    critic = (data.get("critic") or {}).get("result", {})
    checks = data.get("verification", work.get("checks", {}))
    blocks = s.one(
        """WITH RECURSIVE affected(id) AS (
         SELECT task FROM dependencies WHERE prerequisite=? UNION
         SELECT d.task FROM dependencies d JOIN affected a ON a.id=d.prerequisite)
         SELECT count(*) AS n FROM affected""",
        t["id"],
    )["n"]
    pending = [k for k, v in checks.items() if v["status"] != "pass"]
    reason = t["reason"] or ""
    if t["state"] == "accepted":
        advice = "Only the scoped computations are accepted." if data.get("accepted_kind") else ""
    elif critic.get("verdict") == "refuted":
        advice = "Inspect the counterexample before using this finding."
    elif critic.get("unresolved") or critic.get("verdict") == "challenge":
        advice = "Resolve the outstanding issues or request a narrower investigation."
    elif (
        t["candidate_oid"]
        and critic.get("verdict") == "pass"
        and critic.get("reproduction_status") == "reproduced"
    ):
        onto = " --onto-head" if s.head != t["base_oid"] else ""
        advice = f"Review patches together with ./rmgr integrate --campaign {t['campaign']}{onto}"
    elif pending:
        advice = (
            f"Inspect checks. If trusted, ./rmgr verify {t['id']} --revision {t['revision']} --trusted"
        )
    elif reason in ("quarantine", "orphan"):
        advice = "Inspect the worktree and reconcile before revising."
    elif critic.get("verdict") == "pass":
        advice = "Review the stated scope and decide whether to keep the evidence."
    else:
        advice = "Resolve the objection or request a narrower investigation."
    if t["state"] == "inbox" and reason == "verification incomplete" and pending:
        failed = next((k for k in pending if checks[k]["status"] == "fail"), pending[0])
        check = checks[failed]
        detail = check.get("reason") or check["status"]
        log = f" · {check['stderr']}" if check.get("stderr") else ""
        advice = (
            f"Inspect {failed} · {detail}{log}\n"
            f"After resolving the failure, retry this trusted patch with "
            f"`./rmgr verify {t['id']} --revision {t['revision']} --trusted`\n" + advice
        )
    return {
        "id": t["id"],
        "campaign": t["campaign"],
        "question": t["question"],
        "state": t["state"],
        "revision": t["revision"],
        "reason": reason,
        "stale": t["stale"],
        "digest": t["digest"],
        "finding": r.get("summary"),
        "outcome": r.get("outcome"),
        "accepted_kind": data.get("accepted_kind"),
        "blocks": blocks,
        "objection": critic.get("objection") or r.get("objection"),
        "critic": critic.get("verdict"),
        "reproduction_status": critic.get("reproduction_status"),
        "qualifications": critic.get("qualifications", []),
        "unresolved": critic.get("unresolved", []),
        "checks": {k: v["status"] for k, v in checks.items()},
        "pending": pending,
        "choices": ["accept", "revise", "reject", "defer"] if t["state"] == "inbox" else [],
        "recommendation": advice,
        "review": "./rmgr review " + t["id"],
    }


def timeline(s, cid=None, inbox=False):
    query = "SELECT * FROM tasks WHERE 1"
    if cid:
        query += " AND campaign=?"
    if inbox:
        query += " AND state='inbox' AND NOT stale"
    tasks = [details(s, t) for t in s.rows(query + " ORDER BY seq", *([cid] if cid else []))]
    if inbox:
        tasks.sort(key=lambda t: -t["blocks"])
    return tasks


def overview(s, cid=None, inbox=False):
    campaigns = [cid] if cid else [c["id"] for c in s.rows("SELECT id FROM campaigns")]
    return {"campaigns": [summary(s, key) for key in campaigns], "tasks": timeline(s, cid, inbox)}


def inbox_text(s, data):
    """Keep exceptions visible when a campaign generates many reviewable patches."""
    run, pending = integrate.verification_queue(s)
    groups = {}
    other = []
    for item in data["tasks"]:
        task = pending.get(item["id"])
        if task and task["digest"] == item["digest"]:
            groups.setdefault(item["campaign"], []).append(task)
        else:
            last = s.rows(
                """SELECT kind,payload FROM events WHERE task=?
                   AND kind IN ('inbox','integration_blocked') ORDER BY seq DESC LIMIT 1""",
                item["id"],
            )
            if last and last[0]["kind"] == "integration_blocked":
                item = dict(item, reason=parse(last[0]["payload"])["reason"])
            other.append(item)
    lines = [status(dict(data, tasks=other))]
    for cid, tasks in groups.items():
        ids = ", ".join(t["id"] for t in tasks)
        if cid == run.get("campaign") and run["auto_verify"]:
            lines.append(f"{cid} · auto-verify active · {len(tasks)} in local checks or queued · {ids}")
            continue
        onto = " --onto-head" if any(t["base_oid"] != s.head for t in tasks) else ""
        lines.append(f"{cid} · {len(tasks)} awaiting local checks and approval · {ids}")
        selection = " ".join(t["id"] for t in tasks)
        lines.append(f"  ./rmgr integrate {selection}{onto} --dry-run")
    return "\n".join(lines)


def header(c):
    return (
        f"{c['id']} · {c['worker']} · {c['status']} · {c['stop'] or 'no stop recorded'} · "
        f"{c['spent']} calls spent, {c['remaining']} left · {c['elapsed_seconds']}s elapsed · "
        f"last activity {local(c['last_activity'])}"
    )


def status(data):
    lines = [header(c) for c in data["campaigns"]]
    for t in data["tasks"]:
        flag = "STALE " if t["stale"] else ""
        lines.append(
            f"{t['id']} r{t['revision']} {t['campaign']} {flag}{t['state']} "
            f"{clip(t['question'], 90)} · {clip(t['reason'], 90)}"
        )
        if t["state"] == "inbox":
            lines.append(f"  {t['review']} · {t['blocks']} downstream")
    return "\n".join(lines) or "No campaigns"


def show(s, tid):
    t = s.task(tid)
    t["integration"] = integration(s, tid)
    if t["packet"]:
        t["packet"] = parse(t["packet"])
    t["attempts"] = s.rows(
        """SELECT id,state,worktree,purpose,reason,deadline,exit,heartbeat,base_oid,
                        result_hash,candidate_oid FROM attempts WHERE task=? ORDER BY id""",
        tid,
    )
    for a in t["attempts"]:
        a["evidence"] = str(s.folder(a["id"]))
        a["browser_reports"] = [
            str(s.folder(a["id"]) / row["relative_path"])
            for row in s.rows(
                "SELECT relative_path FROM artifacts WHERE attempt=? AND relative_path GLOB 'browser/*/report.json' ORDER BY relative_path",
                a["id"],
            )
        ]
    t["decisions"] = s.rows("SELECT * FROM decisions WHERE task=?", tid)
    t["budget"] = summary(s, t["campaign"])
    t["suggestions"] = s.rows(
        """SELECT proposal,s.reason,child,a.purpose FROM suggestions s
           JOIN attempts a ON a.id=s.attempt WHERE a.task=?""",
        tid,
    )
    return t


def integration(s, tid):
    events = s.rows(
        "SELECT payload FROM events WHERE task=? AND kind='integrated' ORDER BY seq DESC LIMIT 1", tid
    )
    return parse(events[0]["payload"]) if events else None


def render(s, tid):
    t = s.task(tid)
    view = details(s, t)
    if not t["packet"]:
        lines = [status({"tasks": [view], "campaigns": [summary(s, t["campaign"])]})]
        for attempt in s.rows("SELECT id,purpose,state FROM attempts WHERE task=?", tid):
            lines.append(f"{attempt['purpose']} {attempt['state']} · {s.folder(attempt['id'])}")
        return "\n".join(lines)
    packet = parse(t["packet"])
    evidence = packet["evidence"]
    work = evidence.get("author", {})
    r = work.get("result", {})
    claims = r.get("claims", [])
    kind = view["accepted_kind"]
    first = next((claim for claim in claims if not kind or claim["kind"] == kind), {})
    decision = clip(packet["reason"])
    landed = integration(s, tid)
    if landed:
        decision += f" · integrated in {landed['commit']}"
        if landed.get("mode") == "fast-n-loose":
            decision += " · fast-n-loose, local checks bypassed"
    if view["choices"]:
        decision += " · " + " / ".join(view["choices"])
    checks = " · ".join(f"{k} {v}" for k, v in view["checks"].items()) or "no profile"
    lines = [
        f"# {tid} · r{t['revision']} · {t['state']} " + ("STALE" if t["stale"] else ""),
        clip(t["question"]),
        "",
        f"**Author summary** {clip(r.get('summary') or evidence.get('diagnostic'))}",
        f"**Scope** {clip(first.get('scope'))}",
        f"**Witness** {clip(first.get('statement'))} {clip(first.get('evidence'))}",
        f"**Independent assessment** {view['critic'] or 'pending'} · {clip(view['reproduction_status'])}",
        f"**Strongest objection** {clip(view['objection'])}",
        f"**Verification** {clip(checks, 360)}",
        f"**Changed files** {clip(', '.join(work.get('changed', [])))}",
        f"**Decision** {decision}",
        view["recommendation"],
        "",
        f"Digest `{t['digest']}`",
        f"Base `{t['base_oid']}`",
        f"Candidate `{t['candidate_oid'] or 'none'}`",
        f"Inspect all evidence with `./rmgr show {tid} --json`",
        "",
        "## Evidence",
    ]
    for claim in claims:
        label = claim["kind"]
        if kind and kind != label:
            label += " (context only)"
        lines.append(f"- {label} · {clip(claim['statement'], 600)} · {clip(claim['evidence'])}")
    for label in ("limitations", "reproduction", "followups"):
        lines.extend(f"- {label} · {clip(v, 500)}" for v in r.get(label, []))
    critic = (evidence.get("critic") or {}).get("result", {})
    for label in ("observed", "qualifications", "unresolved", "followups"):
        lines.extend(f"- Critic {label} · {clip(line, 600)}" for line in critic.get(label, []))
    for a in s.rows("SELECT id,purpose FROM attempts WHERE task=?", tid):
        lines.append(f"- {a['purpose']} files in `{s.folder(a['id'])}`")
    return "\n".join(lines)[:32768]


def report(s, cid):
    data = overview(s, cid)
    c = data["campaigns"][0]
    lines = [f"# {cid} morning review", "", "## Decisions", ""]
    tasks = data["tasks"]
    for t in sorted(tasks, key=lambda item: -item["blocks"]):
        if t["state"] != "inbox" or t["stale"]:
            continue
        lines.extend(
            [
                f"### {t['id']} · {clip(t['question'])}",
                f"Strongest objection — {clip(t['objection'])}",
                *(f"Unresolved — {clip(issue)}" for issue in t["unresolved"]),
                f"Decision — {clip(t['reason'])}. Accept, revise, reject or defer.",
                t["recommendation"],
                f"Postponement holds {t['blocks']} downstream tasks.",
                f"`{t['review']}`",
                "",
            ]
        )
    for title, include in (
        ("Accepted findings", lambda t: t["state"] == "accepted" and not t["stale"]),
        ("Refutations", lambda t: t["outcome"] == "refuted" or t["critic"] == "refuted"),
        ("Bounded searches", lambda t: t["outcome"] == "bounded_negative"),
        ("Unfinished checks", lambda t: t["pending"]),
        (
            "Outstanding work",
            lambda t: t["state"] not in ("accepted", "rejected", "cancelled") or t["stale"],
        ),
    ):
        lines.append("## " + title)
        for t in filter(include, tasks):
            link = t["id"] + ".md"
            atomic(s.state / "reports" / cid / link, render(s, t["id"]))
            lines.append(
                f"- [{t['id']}]({link}) {'STALE' if t['stale'] else t['state']} · "
                f"{clip(t['finding'] or t['question'])} · {clip(t['reason'])} " + ", ".join(t["pending"])
            )
        lines.append("")
    lines.extend([header(c), f"Base `{c['base']}`"])
    if c["stop"] in ("call limit", "deadline"):
        lines.append(f"Budget exhausted. Review the run with `./rmgr summary {cid}`.")
    else:
        lines.append(f"Resume with `{c['resume']}`")
    digest = "\n".join(lines)
    path = s.state / "reports" / cid / "README.md"
    atomic(path, digest)
    data["path"] = str(path)
    return data, digest + "\n\n" + str(path)


def plan(s, cid):
    c = s.campaign(cid)
    grants = policy.seed_grants(parse(c["definition"]))
    tasks = s.rows("SELECT * FROM tasks WHERE campaign=? ORDER BY priority DESC,seq", cid)
    baseline = set(git(s.root, "ls-tree", "-r", "--name-only", c["base_oid"]).splitlines())
    dag = []
    for t in tasks:
        deps = s.rows(
            """SELECT prerequisite,state FROM dependencies JOIN tasks
                         ON tasks.id=prerequisite WHERE task=?""",
            t["id"],
        )
        inputs = parse(t["inputs"])
        missing = [p for p in inputs if not any(f == p or f.startswith(p + "/") for f in baseline)]
        profiles = verify.pending(t, {"changed": parse(t["scope"])}, {"purpose": "work"})
        dag.append(
            {
                "id": t["id"],
                "seed": t["seed"],
                "allowed_edits": parse(t["scope"]),
                **({"followup_paths": grants[t["seed"]]} if t["seed"] in grants else {}),
                "role": t["role"],
                "priority": t["priority"],
                "question": t["question"],
                "prerequisites": deps,
                "missing_inputs": missing,
                "verification": profiles,
            }
        )
    return {
        "campaign": summary(s, cid),
        "limits": parse(c["limits"]),
        "policy": c["policy"],
        "dag": dag,
        "planner": not tasks,
        "admission": "Accepted dependencies, critiques first, unique scoped research within limits",
        "worker": "fake by default. Explicit --worker codex on first run enables provider calls",
    }
