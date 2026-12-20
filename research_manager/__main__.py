"""Terminal entry point."""

import argparse
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path

from . import (
    approvals,
    browser,
    casebook,
    editorial,
    integrate,
    monitor,
    policy,
    promote,
    run_summary,
    runner,
    smoke,
    synthesis,
    terminal,
    verify,
    views,
)
from .adapter import capabilities
from .store import Conflict, Store, git, parse, sha


def doctor(s):
    tests = sum(
        len(re.findall(r"(?m)^    def test_", p.read_text())) for p in s.root.glob("tests/test*.py")
    )
    sessions = s.root / "agda/Sessions.agda"
    answers = (
        len(re.findall(r"answer-\d+ : Status", sessions.read_text())) if sessions.exists() else None
    )
    return {
        "root": str(s.root),
        "head": s.head,
        "state": str(s.state),
        "python": sys.version.split()[0],
        "sqlite": sqlite3.sqlite_version,
        "git": git(s.root, "--version"),
        "worktree": bool(git(s.root, "worktree", "list")),
        "cases": len(list(s.root.glob("sources/[0-9][0-9]-*/case.json"))),
        "optional": {k: shutil.which(k) for k in ["tmux", "agda", "make", "vim", "nvim"]},
        "editor": shutil.which(terminal.editor(None)[0]),
        "recorded_answers": answers,
        "baseline_test_methods": tests,
        "python_supported": verify.SUPPORTED,
        "codex": capabilities(),
        "casaubon": "present" if (s.root / "casaubon/__main__.py").exists() else "replay unavailable",
    }


def parser():
    p = argparse.ArgumentParser(prog="rmgr")
    p.add_argument("--state-root")
    commands = p.add_subparsers(dest="op", required=True)
    named = (
        "approve-all",
        "enqueue",
        "editorial",
        "synthesis",
        "historian",
        "run",
        "show",
        "decide",
        "pause",
        "resume",
        "retry",
        "cancel",
        "verify",
        "export",
        "diff",
        "plan",
        "review",
        "log",
        "report",
        "desk",
        "dashboard",
        "monitor",
        "summary",
    )
    for op in (
        *named,
        "init",
        "doctor",
        "campaign",
        "inbox",
        "status",
        "recover",
        "smoke",
        "browser",
        "clean",
        "promote",
        "integrate",
    ):
        cmd = commands.add_parser(
            op, allow_abbrev=op not in ("run", "enqueue", "integrate", "approve-all", "browser")
        )
        output = cmd.add_mutually_exclusive_group() if op == "log" else cmd
        output.add_argument("--json", action="store_true")
        if op == "log":
            target = cmd.add_mutually_exclusive_group(required=True)
            target.add_argument("id", nargs="?", help="Campaign or task ID")
            target.add_argument("--all", action="store_true", help="All campaigns in this repository")
            output.add_argument(
                "--workers", action="store_true", help="Include worker commands and messages"
            )
            output.add_argument(
                "--full",
                action="store_true",
                help="Include complete event payloads and captured worker stdout/stderr",
            )
        elif op in named:
            cmd.add_argument("id")
        elif op == "inbox":
            cmd.add_argument("id", nargs="?", help="Show just this campaign's reviews")
        if op in ("editorial", "synthesis", "historian"):
            cmd.description = f"Read the latest {op} review for this campaign."
            cmd.add_argument("--history", action="store_true", help="Include all earlier reviews")
        if op == "enqueue":
            cmd.description = "Preview a named batch of scoped implementation tasks for a patch campaign."
            cmd.add_argument("file", type=Path, help="JSON batch with name, seeds and optional criteria")
            cmd.add_argument("--jobs", type=int, help="Set worker slots without changing the call limit")
            cmd.add_argument("--apply", action="store_true", help="Commit the batch and slot change once")
        if op == "approve-all":
            cmd.description = "Preview bulk inbox decisions for one campaign. No workers will start."
            mode = cmd.add_mutually_exclusive_group()
            mode.add_argument("--dry-run", action="store_true", help="Preview only (default)")
            mode.add_argument(
                "--reckless",
                action="store_true",
                help="Apply bulk approvals without verification, scope mixed findings to computations "
                "and requeue eligible corrections",
            )
            cmd.add_argument(
                "--merge",
                action="store_true",
                help="Also land bulk-approved patches on the checked-out branch, bypassing missing assessments",
            )
            cmd.add_argument(
                "--extend-depth",
                type=int,
                metavar="N",
                help="Raise the depth limit to N and reconsider depth-limited proposals",
            )
            cmd.add_argument(
                "--exclude",
                action="append",
                default=[],
                metavar="TASK",
                help="Leave a task out (repeatable)",
            )
        if op in ("promote", "integrate"):
            cmd.add_argument("ids", nargs="*", metavar="TASK", help="One or more task IDs")
            cmd.add_argument("--campaign", help="Select eligible tasks in a campaign")
            cmd.add_argument(
                "--exclude",
                action="append",
                default=[],
                metavar="TASK",
                help="Leave a task out of --campaign (repeatable)",
            )
        if op == "promote":
            cmd.add_argument(
                "--as", dest="kind", choices=["regression-test", "implementation"], required=True
            )
            cmd.add_argument("--id", help="New patch campaign name")
            cmd.add_argument("--wall-minutes", type=int, default=policy.DEFAULTS["wall_minutes"])
            cmd.add_argument(
                "--calls",
                type=int,
                help="Override the automatic call budget (one pair per started half hour, up to 96 calls)",
            )
            cmd.add_argument("--max-tasks", type=int, help="Cap initial tasks and follow-ups combined")
            cmd.add_argument("--behavior")
            cmd.add_argument("--path", action="append")
            cmd.add_argument("--dry-run", action="store_true")
        if op == "integrate":
            cmd.description = (
                "In a terminal, review the selection, authorize all checks once, "
                "then approve one local commit. Redirected output and --json default to preview."
            )
            mode = cmd.add_mutually_exclusive_group()
            mode.add_argument(
                "--dry-run", action="store_true", help="Show the patches without prompting or checking"
            )
            mode.add_argument(
                "--fast-n-loose",
                action="store_true",
                help="Land eligible patches individually without local tests or confirmation",
            )
            mode.add_argument(
                "--trusted",
                metavar="PREVIEW",
                help="Test this reviewed selection in disposable checkouts",
            )
            mode.add_argument(
                "--confirm",
                metavar="BATCH",
                help="Approve and land a verified batch on its target branch",
            )
            cmd.add_argument(
                "--onto-head",
                action="store_true",
                help="Recheck patches from an ancestor against the current HEAD",
            )
            cmd.add_argument("--note", help="Record an approval note with --confirm")
        if op == "plan":
            cmd.add_argument("--dry-run", action="store_true", required=True)
        if op == "review":
            cmd.add_argument("--editor")
        if op == "log":
            cmd.add_argument("--follow", action="store_true")
        if op in ("monitor", "dashboard", "log", "run", "summary"):
            cmd.add_argument("--no-color", action="store_true")
        if op in ("monitor", "dashboard"):
            cmd.add_argument("--once", action="store_true", help="Print a single snapshot and exit")
        if op == "desk":
            cmd.add_argument("--detach", action="store_true")
        if op == "clean":
            cmd.add_argument("ids", type=int, nargs="*")
            cmd.add_argument("--dry-run", action="store_true")
            cmd.add_argument("--confirm", action="store_true")
        if op == "recover":
            cmd.add_argument(
                "--bytecode",
                metavar="TASK",
                help="Recheck a patch quarantined by old Python cache handling",
            )
        if op == "verify":
            cmd.add_argument("--trusted", required=True, action="store_true")
            cmd.add_argument("--revision", required=True, type=int)
        if op == "smoke":
            cmd.add_argument("--live", required=True, action="store_true")
        if op == "export":
            cmd.add_argument("dir", type=Path)
        if op == "browser":
            cmd.description = "Run an offline keyboard and layout check without starting any agents."
            cmd.add_argument("html", nargs="?", type=Path, help="Self-contained HTML document")
            cmd.add_argument("--plan", type=Path, help="JSON viewport and keyboard steps")
            cmd.add_argument("--output", type=Path, help="New directory for the report and screenshots")
            cmd.add_argument("--check", action="store_true", help="Test browser availability only")
        if op == "run":
            for kind in ("synthesis", "historian"):
                cmd.add_argument("--" + kind + "-every", type=int, metavar="N",
                                 help=f"Read-only {kind} review every N verified integrations (1–100)")
            cmd.add_argument(
                "--editorial-minutes", type=int,
                help="Compare changed verified studies at this interval with --rolling-head and --auto-verify",
            )
            cmd.add_argument(
                "--avoid-overlap", action="store_true",
                help="Keep concurrent implementation scopes disjoint through independent review",
            )
            cmd.add_argument(
                "--replan-minutes", type=int,
                help="Periodically spend one existing call to plan scoped work after verified integrations",
            )
            cmd.add_argument(
                "--auto-revise",
                action="store_true",
                help="Retry eligible patch and investigation failures with fresh review, at most "
                "twice per task within budget. Accept reproduced computations from mixed findings",
            )
            cmd.add_argument(
                "--browser",
                action="store_true",
                help="Allow independent offline browser tests on this run",
            )
            cmd.add_argument(
                "--rolling-head",
                action="store_true",
                help="Start fresh work on the latest integration from this campaign, keeping pinned dependencies",
            )
            cmd.add_argument(
                "--implementation-followups",
                action="store_true",
                help="Let accepted work propose new patches inside the existing patch campaign's paths",
            )
            landing = cmd.add_mutually_exclusive_group()
            landing.add_argument(
                "--auto-verify",
                action="store_true",
                help="Trust pending and new critic-passed patches for local execution outside "
                "the sandbox and integrate each that passes verification on the campaign branch",
            )
            landing.add_argument(
                "--fast-n-loose",
                action="store_true",
                help="Land each new critic-passed patch on this branch without local tests or confirmation",
            )
            cmd.add_argument("--worker", choices=["fake", "codex"])
            cmd.add_argument("--max-calls", type=int, help="Tighten the cumulative campaign call cap")
            cmd.add_argument("--jobs", type=int)
            cmd.add_argument(
                "--until",
                help="Shorten the deadline (e.g. +2h) and size the automatic budget on first run",
            )
            cmd.add_argument("--script", type=Path)
        if op == "resume":
            cmd.add_argument(
                "--checkpoint", metavar="FULL_COMMIT_ID",
                help="Trust one explicitly reviewed local commit on top of a paused campaign",
            )
        if op == "retry":
            cmd.add_argument("--reason", required=True)
        if op == "pause":
            cmd.add_argument(
                "--wait", action="store_true",
                help="Wait for the repository scheduler lock after pausing dispatch",
            )
        if op == "campaign":
            cmd.add_argument(
                "action", choices=["add", "show"], help="Import a file or print the original JSON"
            )
            cmd.add_argument(
                "target", metavar="FILE_OR_ID", help="Definition file for add, campaign ID for show"
            )
        if op == "decide":
            cmd.add_argument("action", choices=["accept", "reject", "revise", "defer"])
            cmd.add_argument("--revision", required=True, type=int)
            cmd.add_argument("--note", required=True)
            cmd.add_argument("--digest")
            cmd.add_argument("--path", action="append")
            cmd.add_argument("--behavior")
    return p


def execute(s, a):
    if a.op in ("run", "verify"):
        integrate.check_scheduler(s)
    if a.op == "init":
        return str(s.state)
    if a.op == "doctor":
        return doctor(s)
    if a.op == "campaign":
        if a.action == "show":
            c = s.campaign(a.target)
            if sha(c["definition"].encode()) != c["hash"]:
                raise Conflict("damaged campaign definition")
            return parse(c["definition"])
        cid = policy.add(s, parse(Path(a.target).read_bytes()))
        c = s.campaign(cid)
        return {
            "campaign": cid,
            "base": c["base_oid"],
            "limits": parse(c["limits"]),
            "uncommitted_excluded": bool(c["original_status"]),
        }
    if a.op == "enqueue":
        return policy.enqueue(s, a.id, parse(a.file.read_bytes()), jobs=a.jobs, apply=a.apply)
    if a.op in ("synthesis", "historian"):
        rows = synthesis.reports(s, a.id, a.op, a.history)
        return rows if a.json else synthesis.render(rows)
    if a.op == "editorial":
        rows = editorial.reports(s, a.id, a.history)
        return rows if a.json else editorial.render(rows)
    if a.op == "plan":
        return views.plan(s, a.id)
    if a.op == "approve-all":
        result = approvals.batch(s, a)
        return result if a.json else approvals.render(result)
    if a.op == "promote":
        result = promote.promote(s, a)
        return result if a.json else promote.render(result)
    if a.op == "integrate":
        result = integrate.integrate(s, a)
        return result if a.json else integrate.render(result)
    if a.op == "report":
        data, text = views.report(s, a.id)
        return data if a.json else text
    if a.op == "clean":
        return terminal.clean(s, a.ids, a.dry_run, a.confirm)
    if a.op == "desk":
        return terminal.desk(s, a.id, a.detach)
    if a.op in ("monitor", "dashboard"):
        if a.json:
            return monitor.snapshot(s, a.id)
        return monitor.watch(s, a.id, a.once, a.no_color)
    if a.op == "review":
        return terminal.review(s, a.id, a.editor)
    if a.op == "log":
        return terminal.log(s, a.id, a.follow, a.json, a.no_color, a.workers, a.full)
    if a.op == "export":
        return casebook.export(s, a.id, a.dir)
    if a.op == "smoke":
        return smoke.smoke(s)
    if a.op == "verify":
        return verify.verify(s, a.id, a.revision)
    if a.op == "diff":
        t = s.task(a.id)
        return f"Revision {t['revision']} {t['digest']}\n" + casebook.diff(s, t)
    if a.op in ("run", "summary"):
        stop = runner.run(s, a) if a.op == "run" else None
        data = run_summary.build(s, a.id, stop)
        return data if a.json else run_summary.render(data, monitor.use_color(a.no_color))
    if a.op in ("pause", "resume", "cancel", "retry"):
        if a.op == "resume" and a.checkpoint:
            cid = runner.resume_checkpoint(s, a.id, a.checkpoint)
        else:
            cid = runner.control(s, a.op, a.id, getattr(a, "reason", None))
        if a.op == "pause":
            if not a.wait:
                return f"Paused {cid}. Active jobs can finish. Wait for runner exit before verification."
            from .store import lock

            # Never wait while holding the decision lock or a database transaction.
            print(f"Paused {cid}. Waiting for the scheduler lock…", file=sys.stderr, flush=True)
            with lock(s.state / "scheduler.lock", wait=True):
                if s.campaign(cid)["status"] != "paused":
                    raise Conflict(f"{cid} resumed while waiting")
            return f"Paused {cid}. Scheduler lock released."
        return f"{a.op} recorded. Runner command ./rmgr run {cid}"
    if a.op == "recover":
        from .store import lock

        with lock(s.state / "scheduler.lock"):
            if a.bytecode:
                return runner.recover_bytecode(s, a.bytecode)
            runner.reconcile(s, {})
            integrate.recover_fast(s)
        return runner.active(s)
    if a.op == "show":
        return views.show(s, a.id) if a.json else views.render(s, a.id)
    if a.op == "decide":
        policy.decide(s, a.id, a.action, a.revision, a.note, a.digest, a.path, a.behavior)
        t = s.task(a.id)
        if a.action == "accept" and t["candidate_oid"]:
            warning = "Warning, HEAD differs from base. " if s.head != t["base_oid"] else ""
            return f"{warning}Preview ./rmgr integrate --campaign {t['campaign']} or manually git cherry-pick {t['candidate_oid']}"
        return t["state"]
    data = views.overview(s, cid=a.id if a.op == "inbox" else None, inbox=a.op == "inbox")
    if a.op == "inbox" and not a.json:
        return views.inbox_text(s, data)
    return data if a.json else views.status(data)


def main():
    os.umask(0o077)
    a = parser().parse_args()
    try:
        if a.op == "browser":
            result = browser.standalone(a)
            print(json.dumps(result, indent=2))
            return 0 if result["status"] == "pass" else 1
        s = Store(a.state_root, a.op in ("init", "doctor"))
        try:
            value = execute(s, a)
            if value is not None:
                print(value if isinstance(value, str) and not a.json else json.dumps(value, indent=2))
        finally:
            s.db.close()
    except KeyboardInterrupt:
        return 130 if a.op == "pause" and a.wait else 0
    except BrokenPipeError:
        # A reader such as head intentionally stopped consuming a feed.
        with open(os.devnull, "w") as sink:
            os.dup2(sink.fileno(), sys.stdout.fileno())
        return 0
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
