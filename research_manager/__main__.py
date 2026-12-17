"""Terminal entry point."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys

from . import policy, runner
from .store import Conflict, Store, git, parse


def probe(*argv):
    try:
        result = subprocess.run(argv, timeout=6, capture_output=True, text=True)
        if not result.returncode:
            return result.stdout + result.stderr
    except (OSError, subprocess.TimeoutExpired):
        pass
    return ""


def doctor(s):
    version = re.search(r"codex-cli [\d.]+", probe("codex", "--version"))
    help_text = probe("codex", "exec", "--help")
    flags = ["--sandbox", "--output-schema", "--output-last-message", "--json", "--ignore-user-config"]
    return dict(root=str(s.root), head=s.head, state=str(s.state), python=sys.version.split()[0],
                sqlite=sqlite3.sqlite_version, git=git(s.root, "--version"),
                worktree=bool(git(s.root, "worktree", "list")),
                cases=len(list(s.root.glob("sources/[0-9][0-9]-*/case.json"))),
                optional={k: shutil.which(k) for k in ["tmux", "agda", "make", "vim", "nvim"]},
                codex=version[0] if version else None, missing_flags=[k for k in flags if k not in help_text],
                auth="configured" if probe("codex", "login", "status") else "unknown or missing",
                casaubon="present" if (s.root / "casaubon/__main__.py").exists() else "replay unavailable")


def parser():
    p = argparse.ArgumentParser(prog="rmgr")
    p.add_argument("--state-root")
    commands = p.add_subparsers(dest="op", required=True)
    for op in ("init", "doctor", "campaign", "run", "show", "inbox", "status", "decide", "pause", "resume", "retry", "cancel", "recover"):
        cmd = commands.add_parser(op)
        cmd.add_argument("--json", action="store_true")
        if op in ("run", "show", "decide", "pause", "resume", "retry", "cancel"):
            cmd.add_argument("id")
        if op == "run":
            cmd.add_argument("--max-calls", type=int)
            cmd.add_argument("--jobs", type=int)
            cmd.add_argument("--until")
            cmd.add_argument("--script", type=Path)
        if op == "retry":
            cmd.add_argument("--reason", required=True)
        if op == "campaign":
            cmd.add_argument("add", choices=["add"])
            cmd.add_argument("file", type=Path)
        if op == "decide":
            cmd.add_argument("action", choices=["accept", "reject", "revise", "defer"])
            cmd.add_argument("--revision", required=True, type=int)
            cmd.add_argument("--note", required=True)
            cmd.add_argument("--digest")
    return p


def execute(s, a):
    if a.op == "init":
        return str(s.state)
    if a.op == "doctor":
        return doctor(s)
    if a.op == "campaign":
        cid = policy.add(s, parse(a.file.read_bytes()))
        c = s.campaign(cid)
        return dict(campaign=cid, base=c["base_oid"], uncommitted_excluded=bool(c["original_status"]))
    if a.op == "run":
        return runner.run(s, a)
    if a.op in ("pause", "resume", "cancel", "retry"):
        cid = runner.control(s, a.op, a.id, getattr(a, "reason", None))
        return f"{a.op} recorded. Runner command ./rmgr run {cid}"
    if a.op == "recover":
        from .store import lock
        with lock(s.state / "scheduler.lock"):
            runner.reconcile(s, {})
        return runner.active(s)
    if a.op == "show":
        t = s.task(a.id)
        if t["packet"]:
            t["packet"] = parse(t["packet"])
        return t
    if a.op == "decide":
        policy.decide(s, a.id, a.action, a.revision, a.note, a.digest)
        return s.task(a.id)["state"]
    sql = "SELECT id,campaign,state,revision,question,reason FROM tasks"
    return s.rows(sql + (" WHERE state='inbox'" if a.op == "inbox" else ""))


def main():
    os.umask(0o077)
    a = parser().parse_args()
    try:
        s = Store(a.state_root, a.op in ("init", "doctor"))
        try:
            value = execute(s, a)
            print(value if isinstance(value, str) and not a.json else json.dumps(value, indent=2))
        finally:
            s.db.close()
    except (ValueError, IsADirectoryError) as exc:
        print(exc, file=sys.stderr)
        return 2
    except (Conflict, FileNotFoundError, PermissionError, subprocess.TimeoutExpired) as exc:
        print(exc, file=sys.stderr)
        return 3
    except (OSError, sqlite3.Error, subprocess.SubprocessError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
