"""Fixed verification profiles. Only explicit operator trust permits code execution."""

import re
import shutil
import time
import uuid
from itertools import zip_longest
from pathlib import Path

from . import evidence, policy, process
from .store import Conflict, atomic, encode, git, lock, parse

PY = ["python3", "-m", "casaubon"]
COMMANDS = {
    "replay": PY + ["run", "all", "--quiet"],
    "verdicts": PY + ["run", "all"],
    "tests": ["make", "test"],
    "generator": PY + ["check"],
    "proof": ["make", "verify"],
    "regenerate": PY + ["generate"],
    "patterns": PY + ["explore"],
}
GENERATED = {"agda/Councils.agda", "agda/Sessions.agda"}


def pending(t, receipt, a):
    if a["purpose"] != "work":
        return {}
    # A finite search on an unchanged tree needs independent replay. Reading
    # source or generated files does not create a candidate to regression-test.
    paths = receipt.get("changed", [])
    if not (
        policy.unchanged_investigation(t, receipt)
        and policy.bounded_computation(receipt.get("result", {}))
    ):
        paths = paths + parse(t["inputs"])
    profiles = {}

    def need(name):
        profiles[name] = {
            "status": "skipped",
            "reason": "requires trusted execution",
            "argv": COMMANDS.get(name, []),
        }

    if receipt.get("changed") or any(p.startswith(("sources/", "casaubon/")) for p in paths):
        for name in ("replay", "verdicts", "tests"):
            need(name)
    if receipt.get("changed"):
        need("regression")
    if any(
        p.startswith(("sources/", "agda/", "casaubon/certify", "casaubon/corpus", "casaubon/registry"))
        for p in paths
    ):
        for name in ("generator", "proof", "regenerate", "reachability"):
            need(name)
        if not shutil.which("agda"):
            profiles["proof"].update(status="unavailable", reason="missing Agda")
    if any("patterns" in p.lower() or "explore" in p or "Comparisons" in p for p in paths):
        need("patterns")
    return profiles


def save(s, aid, checks):
    for name, check in checks.items():
        s.sql(
            "INSERT OR REPLACE INTO checks VALUES(?,?,?,?,?,?)",
            aid,
            name,
            encode(check.get("argv", [])),
            check["status"],
            encode(check),
            check.get("elapsed"),
        )


def verdict_changes(before, after):
    def rows(data):
        return [
            v for v in data.splitlines() if re.search(r"\b(SUPPORTED|OPEN|OPPOSED|BOTH|AMBIGUOUS)\b", v)
        ]

    base, new = rows(before), rows(after)
    return [
        {"index": i + 1, "before": x, "after": y}
        for i, (x, y) in enumerate(zip_longest(base, new))
        if x != y
    ]


def proof_policy(tree, paths):
    modules = {
        p.stem: evidence.safe_read(tree, "agda/" + p.name).decode()
        for p in (tree / "agda").glob("*.agda")
    }
    reached = {"All"}
    while True:
        more = {
            m
            for name in reached
            for m in re.findall(r"(?m)^\s*(?:open\s+)?import\s+(\w+)", modules.get(name, ""))
        } - reached
        if not more:
            break
        reached.update(more)
    for path in paths:
        if not path.endswith(".agda"):
            continue
        name = Path(path).stem
        source = modules.get(name, "")
        if (
            name not in reached
            or "--safe" not in source
            or "--without-K" not in source
            or re.search(r"\bpostulate\b|\{!!|\?|--allow-unsolved|TERMINATING|NO_POSITIVITY", source)
        ):
            return {"status": "fail", "reason": "unreachable, unsafe or incomplete proof " + path}
    return {"status": "pass"}


def checkout_delta(tree, oid):
    # Include ignored outputs, except for compiler caches in the disposable copy.
    changed = git(tree, "status", "--porcelain", "--untracked-files=all", "--ignored").splitlines()
    return [
        entry
        for entry in changed
        if not (entry.startswith(("!! ", "?? ")) and entry.endswith((".pyc", ".agdai")))
    ] + (["HEAD moved"] if git(tree, "rev-parse", "HEAD") != oid else [])


def run_check(tree, folder, argv, stop):
    from .adapter import probe

    if not shutil.which(argv[0]):
        return {"status": "unavailable", "reason": "missing " + argv[0], "argv": argv}
    folder.mkdir(parents=True)
    atomic(folder / "stdin", "")
    version = probe(argv[0], "--version").splitlines()
    result = process.capture(argv, tree, folder, folder / "stdin", stop)
    result.update(
        argv=argv,
        cwd=str(tree),
        version=version[0] if version else "unknown",
        stdout=str(folder / "stdout"),
        stderr=str(folder / "stderr"),
        status="fail" if result["exit"] or result["reason"] else "pass",
    )
    return result


def verify(s, tid, revision):
    with lock(s.state / "scheduler.lock"):
        t = s.task(tid)
        if t["state"] != "inbox" or t["revision"] != revision or t["stale"]:
            raise Conflict("stale or unavailable verification")
        info = parse(t["packet"])["evidence"]
        work = info.get("author", {})
        if not work.get("checks"):
            raise Conflict("no pending profile")
        aid = work["id"]
        root = s.state / "verification" / str(aid) / uuid.uuid4().hex
        logs = root / "checks"
        end = time.monotonic() + 1800

        def stop():
            if time.monotonic() >= end:
                return "deadline"
            if shutil.disk_usage(root).free < process.BUNDLE:
                return "low space"

        checks = {}
        verdicts = {}
        paths = work.get("changed", [])
        sides = {"base": t["base_oid"]}
        if t["candidate_oid"]:
            sides["candidate"] = t["candidate_oid"]
        for side, oid in sides.items():
            tree = root / side
            git(s.root, "worktree", "add", "--detach", str(tree), oid)
            for name in [*COMMANDS, "reachability"]:
                if name not in work["checks"]:
                    continue
                spec = work["checks"][name]
                key = side + "-" + name
                if name == "reachability":
                    checks[key] = proof_policy(tree, paths if side == "candidate" else [])
                    continue
                if name == "proof" and not shutil.which("agda"):
                    checks[key] = dict(spec, status="unavailable", reason="missing Agda")
                    continue
                argv = COMMANDS[name]
                if stop():
                    checks[key] = {"status": "skipped", "reason": stop(), "argv": argv}
                    continue
                result = run_check(tree, logs / key, argv, stop)
                checks[key] = result
                if name == "verdicts" and "stdout" in result:
                    verdicts[side] = Path(result["stdout"]).read_text(errors="replace")
                if name == "regenerate" and not all((tree / p).is_file() for p in GENERATED):
                    result.update(status="fail", reason="missing generated pair")
                dirty = checkout_delta(tree, oid)
                if dirty:
                    result.update(status="fail", reason="verification changed checkout", changes=dirty)
                    break
            git(s.root, "worktree", "remove", "--force", str(tree))
        if len(verdicts) == 2:
            delta = verdict_changes(verdicts["base"], verdicts["candidate"])
            if delta:
                checks["candidate-verdicts"].update(
                    status="fail", reason="changed verdicts", delta=delta
                )
        if "regression" in work["checks"]:
            tests = [
                p
                for p in paths
                if re.fullmatch(r"tests/test_\w+\.py", p)
                and p in evidence.tracked(s.root, t["candidate_oid"])
            ]
            if not tests:
                checks["regression"] = {"status": "fail", "reason": "no focused regression test"}
            else:
                argv = ["python3", "-m", "unittest", *tests]
                for side, oid in sides.items():
                    tree = root / ("regression-" + side)
                    git(s.root, "worktree", "add", "--detach", str(tree), oid)
                    for p in tests:
                        atomic(tree / p, git(s.root, "show", t["candidate_oid"] + ":" + p, raw=True))
                    key = side + "-regression"
                    before = checkout_delta(tree, oid)
                    result = run_check(tree, logs / key, argv, stop)
                    checks[key] = result
                    if side == "base":
                        reason = "expected focused failure on base"
                        observed = (
                            (logs / key / "stderr").read_text(errors="replace")
                            if "stderr" in result
                            else ""
                        )
                        expected = (
                            result.get("exit") == 1 and "FAIL:" in observed and "ERROR:" not in observed
                        )
                        result.update(status="pass" if expected else "fail", reason=reason)
                    if checkout_delta(tree, oid) != before or any(
                        evidence.safe_read(tree, p)
                        != git(s.root, "show", t["candidate_oid"] + ":" + p, raw=True)
                        for p in tests
                    ):
                        result.update(status="fail", reason="regression run changed checkout")
                    git(s.root, "worktree", "remove", "--force", str(tree))
        for name in work["checks"]:
            for side in sides:
                checks.setdefault(
                    side + "-" + name, {"status": "skipped", "reason": "prerequisite failed"}
                )
        for name, result in checks.items():
            if name.startswith("candidate-") and result["status"] == "fail":
                base = checks.get(name.replace("candidate-", "base-"), {})
                result["baseline"] = base.get("status", "unknown")
        info["verification"] = checks
        info["verification_files"] = evidence.manifest(logs) if logs.exists() else {}
        reason = (
            "verification complete"
            if all(r["status"] == "pass" for r in checks.values())
            else "verification incomplete"
        )
        with s.write():
            current = s.task(tid)
            if current["digest"] != t["digest"] or current["state"] != "inbox" or current["stale"]:
                raise Conflict("packet changed during checks")
            s.sql("UPDATE tasks SET revision=revision+1 WHERE id=?", tid)
            # Unstarted seeds have never consumed an earlier version of this premise.
            s.sql(
                """UPDATE dependencies SET required_revision=?
                  WHERE prerequisite=? AND evidence_hash IS NULL""",
                revision + 1,
                tid,
            )
            save(s, aid, {f"r{revision + 1}-{k}": v for k, v in checks.items()})
            policy.packet(s, s.task(tid), info, reason, aid)
        return checks
