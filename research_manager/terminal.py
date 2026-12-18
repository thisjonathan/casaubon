"""Editor, event stream and optional tmux workspace."""

import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime
from pathlib import Path

from . import casebook, evidence, monitor, policy, process, run_summary, views
from .store import Conflict, atomic, git, lock, parse


def editor(override):
    arg = override if override is not None else os.getenv("VISUAL") or os.getenv("EDITOR")
    if arg is None:
        return [shutil.which("nvim") or shutil.which("vim") or "vim"]
    cmd = parse(arg) if arg.lstrip().startswith("[") else shlex.split(arg)
    policy.require(
        isinstance(cmd, list) and cmd and all(isinstance(x, str) and x for x in cmd),
        "invalid editor argv",
    )
    return cmd


def review(s, tid, override=None):
    t = s.task(tid)
    if t["state"] != "inbox" or t["stale"]:
        raise Conflict("no current decision packet")
    root = Path(tempfile.mkdtemp(dir=s.state, prefix="review-"))
    packet, diff, decision = root / "packet.md", root / "changes.diff", root / "decision.txt"
    atomic(packet, views.render(s, tid))
    delta = casebook.diff(s, t) if t["candidate_oid"] else ""
    atomic(diff, delta[:262144] + ("\n[truncated, use rmgr diff]" if len(delta) > 262144 else ""))
    for path in (packet, diff):
        path.chmod(0o400)
    data = parse(t["packet"])["evidence"].get("author", {}).get("result", {})
    qf = []
    for claim in data.get("claims", []):
        for ref in claim["evidence"]:
            match = re.fullmatch(r"([\w./-]+)#([1-9]\d{0,6})", ref)
            if match and not ref.startswith(evidence.SCRATCH):
                name = policy.relative(match[1])
                oid = t["candidate_oid"] or t["base_oid"]
                if int(match[2]) <= len(git(s.root, "show", oid + ":" + name).splitlines()):
                    qf.append(f"{name}:{match[2]}:{views.clip(claim['statement'])}")
    atomic(root / "quickfix", "\n".join(qf))
    fixed = f"Task {tid}\nRevision {t['revision']}\nDigest {t['digest']}\n"
    blank = fixed + "Action \nRationale\n"
    atomic(decision, blank)
    print(
        f"Review files in {root}\n./rmgr decide {tid} ACTION --revision {t['revision']} "
        f"--digest {t['digest']} --note TEXT",
        flush=True,
    )
    cmd = editor(override)
    if Path(cmd[0]).name in ("vim", "vi", "nvim", "vim.basic"):
        cmd += [
            "-u",
            "NONE",
            "-i",
            "NONE",
            "-n",
            "-R",
            "--cmd",
            "set nomodeline noexrc secure",
            "-o",
            "-c",
            "windo setlocal readonly nomodifiable",
            "-c",
            "1wincmd w",
            "-c",
            "setlocal noreadonly modifiable",
            "--",
        ]
    if subprocess.run([*cmd, decision, packet, diff], cwd=root, check=False).returncode:
        raise Conflict("editor failed. Queue unchanged")
    text = evidence.safe_read(root, "decision.txt", 32768).decode()
    if not text.strip() or text == blank:
        return "No decision"
    if not text.startswith(fixed):
        raise Conflict("immutable fields changed")
    match = re.fullmatch(r"Action[ \t]*([a-z]*)[ \t]*\nRationale\n(.*)", text[len(fixed) :], re.DOTALL)
    if not match:
        raise ValueError("invalid decision template")
    action, note = match[1], match[2].strip()
    if not action:
        return "No decision"
    policy.require(action in ("accept", "reject", "revise", "defer"), "invalid action")
    policy.string(note, 16000)
    print(f"Proposed {action} for {tid} r{t['revision']}\n{note}")
    print(
        shlex.join(
            [
                "./rmgr",
                "decide",
                tid,
                action,
                "--revision",
                str(t["revision"]),
                "--digest",
                t["digest"],
                "--note",
                note,
            ]
        )
    )
    try:
        if input("Type yes to record this decision > ") != "yes":
            return "No decision"
    except EOFError:
        return "No decision"
    policy.decide(s, tid, action, t["revision"], note, t["digest"])
    if action == "accept" and t["candidate_oid"]:
        warning = "HEAD differs from base. " if s.head != t["base_oid"] else ""
        return (
            warning
            + f"Preview ./rmgr integrate --campaign {t['campaign']} or manually git cherry-pick {t['candidate_oid']}"
        )
    return "Decision recorded"


def live_progress(s, key):
    """Report supervisor liveness without writing synthetic events to the log."""
    now = time.time()
    for a in s.rows(
        """SELECT a.id,t.campaign,a.task,a.purpose,a.created,a.heartbeat
           FROM attempts a JOIN tasks t ON t.id=a.task
           WHERE (? IS NULL OR t.campaign=? OR a.task=?) AND a.state='running' ORDER BY a.id""",
        key,
        key,
        key,
    ):
        elapsed = max(0, int(now - datetime.fromisoformat(a["created"]).timestamp()))
        heartbeat = a["heartbeat"]
        age = "pending" if heartbeat is None else f"{max(0, int(now - heartbeat))}s ago"
        prefix = f"[{a['campaign']}] " if key is None else ""
        line = f"{prefix}{a['task']} {a['purpose']} · {elapsed}s elapsed · supervisor heartbeat {age}"
        output = monitor.worker_activity(s.state, a["id"], now)
        if output:
            line += f" · worker output {output['age']}s ago"
        yield line


def worker_summary(raw):
    try:
        event = parse(raw)
    except ValueError:
        return None
    item = event.get("item") if isinstance(event, dict) else None
    if not isinstance(item, dict):
        return None
    kind = item.get("type")
    if kind == "command_execution":
        if event.get("type") == "item.started":
            return "command", item.get("command")
        if event.get("type") == "item.completed":
            code = item.get("exit_code")
            return "exit", str(code) if code is not None else item.get("status")
    if kind == "agent_message":
        return "message", item.get("text")
    if kind == "file_change":
        return "files", item.get("status")
    return None


def worker_lines(s, aid, offsets, full, color):
    """Tail atomic snapshots by byte offset. The receipt triggers one last drain."""
    folder = s.folder(aid)
    for name in ("stdout", "stderr"):
        start = offsets.get(name, 0)
        try:
            if (folder / name).lstat().st_size <= start:
                continue
            data = evidence.safe_read(folder, name, process.STREAM)
        except (OSError, Conflict, ValueError):
            continue
        offsets[name] = len(data)
        for raw in data[start:].splitlines():
            tone = "failed" if name == "stderr" else "active"
            if full:
                label = name
                message = raw.decode(errors="replace")
                # Preserve the entire line without interpreting control sequences.
                message = "".join(c if c.isprintable() else repr(c)[1:-1] for c in message)
            else:
                summary = (
                    worker_summary(raw) if name == "stdout" else ("stderr", raw.decode(errors="replace"))
                )
                if not summary:
                    continue
                label, message = summary
                message = monitor.fit(message, 320)
            tag = monitor.paint(f"{offsets['label']} #{aid}  {label.upper()}", tone, color)
            yield f"  {tag}  {message}"


def log(s, key, follow, json_output, no_color=False, workers=False, full=False):
    cursor = 0
    next_progress = 0
    color = monitor.use_color(no_color)
    streams = {}
    history = True
    if key is not None and not s.rows("SELECT id FROM campaigns WHERE id=?", key):
        s.task(key)
    while True:
        width = shutil.get_terminal_size().columns - 1 if monitor.interactive() else 1000
        for row in monitor.events(s, key, cursor, raw=json_output):
            cursor = row["seq"]
            if json_output:
                row["payload"] = parse(row["payload"])
                print(json.dumps(row), flush=True)
                continue
            if workers or full:
                aid = row["attempt"]
                if row["kind"] == "launched":
                    prefix = f"[{row['campaign']}] " if key is None else ""
                    streams[aid] = {"label": prefix + row["task"]}
                elif row["kind"] == "receipt" and aid in streams:
                    for line in worker_lines(s, aid, streams.pop(aid), full, color):
                        print(line, flush=True)
            print(
                monitor.event_line(monitor.event_info(row), color, width, all_campaigns=key is None),
                flush=True,
            )
            if full:
                payload = json.dumps(parse(row["payload"]), separators=(",", ":"))
                print(f"  event {cursor} · attempt {row['attempt'] or '—'} · {payload}", flush=True)
            if not history and row["kind"] == "stopped":
                result = run_summary.build(s, row["campaign"], cursor)
                print(run_summary.render(result, color), flush=True)
        history = False
        for aid, offsets in streams.items():
            for line in worker_lines(s, aid, offsets, full, color):
                print(line, flush=True)
        if not follow:
            return
        if not json_output and time.monotonic() >= next_progress:
            for line in live_progress(s, key):
                print(monitor.paint(line, "active", color), flush=True)
            next_progress = time.monotonic() + 30
        time.sleep(0.5)


def desk(s, cid, detach):
    s.campaign(cid)
    name = "rmgr-" + s.key[:12] + "-" + cid
    tmux = ["tmux"]
    if os.getenv("RMGR_TMUX_SOCKET"):
        tmux += ["-S", os.environ["RMGR_TMUX_SOCKET"]]

    def call(*argv):
        p = subprocess.run([*tmux, *argv], capture_output=True, text=True, check=False)
        if p.returncode:
            raise Conflict("tmux failed " + argv[0])
        return p.stdout.strip()

    with lock(s.state / "desk.lock"):
        exists = (
            subprocess.run(
                [*tmux, "has-session", "-t", "=" + name], capture_output=True, check=False
            ).returncode
            == 0
        )
        if not exists:
            session = call(
                "new-session",
                "-d",
                "-P",
                "-F",
                "#{session_id}",
                "-s",
                name,
                "-n",
                "runner",
                "-c",
                str(s.root),
            )
            if not re.fullmatch(r"\$\d+", session):
                raise Conflict("tmux could not create a session. Check socket permissions.")
            call("set-option", "-t", session, "@rmgr", s.key)
            cmd = [sys.executable, "-m", "research_manager", "--state-root", str(s.state.parent)]
            for title, args in [
                ("status", ["dashboard", cid]),
                ("review", []),
                ("logs", ["log", cid, "--follow"]),
            ]:
                call(
                    "new-window",
                    "-d",
                    "-t",
                    session + ":",
                    "-n",
                    title,
                    "-c",
                    str(s.root),
                    *([*cmd, *args] if args else []),
                )
        else:
            sessions = call("list-sessions", "-F", "#{session_id} #{session_name} #{@rmgr}")
            if not any(row.split(" ", 1)[-1] == name + " " + s.key for row in sessions.splitlines()):
                raise Conflict("refusing unrelated tmux session")
    if not detach:
        action = "switch-client" if os.getenv("TMUX") else "attach-session"
        if subprocess.run([*tmux, action, "-t", "=" + name], check=False).returncode:
            raise Conflict("cannot attach tmux")
    return name


def clean(s, ids, dry, confirm):
    policy.require(
        (dry and not confirm) or (confirm and ids and not dry),
        "use --dry-run or explicit numeric attempt IDs with --confirm",
    )
    with lock(s.state / "scheduler.lock"):
        eligible = []
        for a in s.rows("""SELECT * FROM attempts WHERE state IN ('done','failed')
                           AND COALESCE(reason,'') NOT IN ('orphan','quarantine')"""):
            if ids and a["id"] not in ids:
                continue
            tree = Path(a["worktree"])
            if not tree.is_dir():
                continue
            try:
                evidence.identity(s, a)
                if git(tree, "status", "--porcelain", "--ignored") or evidence.changes(
                    tree, a["base_oid"]
                ):
                    continue
            except (Conflict, OSError, ValueError):
                continue
            eligible.append(a["id"])
        if not dry:
            if set(ids) != set(eligible):
                raise Conflict("missing, dirty, quarantined or active worktree")
            for aid in eligible:
                git(s.root, "worktree", "remove", str(s.state / "trees" / str(aid)))
                with s.write():
                    t = s.task(s.one("SELECT task FROM attempts WHERE id=?", aid)["task"])
                    s.event(t["campaign"], "cleaned", t["id"], aid)
        return eligible
