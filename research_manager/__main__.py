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

from . import casebook, policy, runner, smoke, verify
from .adapter import capabilities, probe
from .store import Conflict, Store, git, parse


def doctor(s):
    return dict(root=str(s.root), head=s.head, state=str(s.state), python=sys.version.split()[0],
                sqlite=sqlite3.sqlite_version, git=git(s.root, "--version"),
                worktree=bool(git(s.root, "worktree", "list")),
                cases=len(list(s.root.glob("sources/[0-9][0-9]-*/case.json"))),
                optional={k: shutil.which(k) for k in ["tmux", "agda", "make", "vim", "nvim"]},
                codex=capabilities(),
                casaubon="present" if (s.root / "casaubon/__main__.py").exists() else "replay unavailable")


def parser():
    p = argparse.ArgumentParser(prog="rmgr")
    p.add_argument("--state-root")
    commands = p.add_subparsers(dest="op", required=True)
    for op in ("init", "doctor", "campaign", "run", "show", "inbox", "status", "decide", "pause", "resume", "retry", "cancel", "recover", "verify", "export", "diff", "smoke"):
        cmd = commands.add_parser(op)
        cmd.add_argument("--json", action="store_true")
        if op in ("run", "show", "decide", "pause", "resume", "retry", "cancel", "verify", "export", "diff"):
            cmd.add_argument("id")
        if op == "verify":
            cmd.add_argument("--trusted", required=True, action="store_true")
            cmd.add_argument("--revision", required=True, type=int)
        if op == "smoke":
            cmd.add_argument("--live", required=True, action="store_true")
        if op == "export":
            cmd.add_argument("dir", type=Path)
        if op == "run":
            cmd.add_argument("--worker", choices=["fake", "codex"])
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
            cmd.add_argument("--path", action="append")
            cmd.add_argument("--behavior")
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
    if a.op == "export":
        return casebook.export(s, a.id, a.dir)
    if a.op == "smoke":
        return smoke.smoke(s)
    if a.op == "verify":
        return verify.verify(s, a.id, a.revision)
    if a.op == "diff":
        t = s.task(a.id)
        return f"Revision {t['revision']} {t['digest']}\n" + casebook.diff(s,t)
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
        policy.decide(s, a.id, a.action, a.revision, a.note, a.digest, a.path, a.behavior)
        t = s.task(a.id)
        if a.action == "accept" and t["candidate_oid"]:
            warning = "Warning, HEAD differs from base. " if s.head != t["base_oid"] else ""
            return f"{warning}Manual integration only. git cherry-pick {t['candidate_oid']}"
        return t["state"]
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
