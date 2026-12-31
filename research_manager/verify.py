"""Fixed verification profiles. Only explicit operator trust permits code execution."""

import ast
import re
import shlex
import shutil
import sys
import time
import uuid
from contextlib import contextmanager
from itertools import zip_longest
from pathlib import Path

from . import evidence, policy, process, prose, semantics
from .store import Conflict, atomic, encode, git, lock, parse

SUPPORTED = sys.version_info >= (3, 10)
PY = [sys.executable, "-m", "casaubon"]
MAKE_PYTHON = "PYTHON=" + shlex.quote(sys.executable)
COMMANDS = {
    "semantics": semantics.COMMAND,
    "replay": PY + ["run", "all", "--quiet"],
    "verdicts": PY + ["run", "all"],
    "tests": ["make", "test", MAKE_PYTHON],
    "generator": PY + ["check"],
    "proof": ["make", "verify", MAKE_PYTHON],
    "regenerate": PY + ["generate"],
    "patterns": PY + ["explore"],
}
GENERATED = {"agda/Councils.agda", "agda/Sessions.agda"}
TEST_FILE = re.compile(r"tests/test_\w+\.py")


def pending(t, receipt, a):
    if a["purpose"] != "work":
        return {}
    # A computation on an unchanged tree needs independent replay. Reading
    # source or generated files does not create a candidate to regression-test.
    paths = receipt.get("changed", [])
    tests_only = paths and all(TEST_FILE.fullmatch(p) for p in paths)
    if not tests_only and not (
        policy.unchanged_investigation(t, receipt)
        and policy.computational_result(receipt.get("result", {}))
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
        need(prose.profile(t, receipt["changed"]) or "regression")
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
        # Ignore prose after a standalone -- token. Keep OPTIONS flags such
        # as --safe and conservatively retain lines with a preceding quote.
        p.stem: re.sub(
            r'(?m)^([^"\n]*?)(?<!\S)--[ \t].*$',
            r"\1",
            evidence.safe_read(tree, "agda/" + p.name).decode(),
        )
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
            or re.search(
                r"\bpostulate\b|\{!!|\?|--allow-unsolved|TERMINATING|NO_POSITIVITY", source
            )
        ):
            return {"status": "fail", "reason": "unreachable, unsafe or incomplete proof " + path}
    return {"status": "pass"}


def test_inventory(source):
    """Track named cases and explicit assertions without importing candidate code."""
    tree = ast.parse(source)
    cases = set()
    assertions = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef):
            for method in node.body:
                if isinstance(
                    method, (ast.FunctionDef, ast.AsyncFunctionDef)
                ) and method.name.startswith("test"):
                    cases.add((node.name, method.name))
        if isinstance(node, ast.Assert) or (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr.startswith("assert")
        ):
            assertions += 1
    return cases, assertions


def coverage_only(root, base_oid, candidate_oid, paths, tests):
    if len(tests) != len(paths):
        return False
    existing = evidence.tracked(root, base_oid)
    for path in tests:
        if path not in existing:
            continue
        try:
            old, before = test_inventory(git(root, "show", base_oid + ":" + path, raw=True))
            new, after = test_inventory(git(root, "show", candidate_oid + ":" + path, raw=True))
        except (SyntaxError, ValueError, RecursionError):
            return False
        # Refactoring assertions into a helper is common. Require a net gain
        # in each edited file and keep every original named test.
        if not old or not old <= new or after <= before:
            return False
    return True


def checkout_delta(tree, oid):
    # Include ignored outputs, except for compiler caches in the disposable copy.
    changed = git(tree, "status", "--porcelain", "--untracked-files=all", "--ignored").splitlines()
    return [
        entry
        for entry in changed
        if not (
            entry.startswith(("!! ", "?? "))
            and (evidence.bytecode(entry[3:]) or entry.endswith(".agdai"))
        )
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


@contextmanager
def checkout(s, tree, oid):
    git(s.root, "worktree", "add", "--detach", str(tree), oid)
    try:
        yield
    finally:
        git(s.root, "worktree", "remove", "--force", str(tree))


def run_profiles(s, root, base_oid, candidate_oid, paths, profiles):
    if not SUPPORTED:
        raise Conflict("verification requires Python 3.10+. Use ./rmgr with RMGR_PYTHON=python3.12")
    logs = root / "checks"
    end = time.monotonic() + 1800

    def stop():
        if time.monotonic() >= end:
            return "deadline"
        if shutil.disk_usage(root).free < process.BUNDLE:
            return "low space"

    checks = {}
    verdicts = {}
    snapshots = {}
    original_papers = {}
    # Apply even to older receipts and to the combined integration tree.
    if candidate_oid and semantics.affected(paths):
        profiles = {**profiles, "semantics": {"argv": semantics.COMMAND}}
    sides = {"base": base_oid}
    if candidate_oid:
        sides["candidate"] = candidate_oid
    for side, oid in sides.items():
        tree = root / side
        with checkout(s, tree, oid):
            for name in profiles:
                if name.startswith(prose.PREFIX):
                    path = name.removeprefix(prose.PREFIX)
                    supported = prose.PAPER.fullmatch(path) or prose.GUIDE.fullmatch(path)
                    if not supported or path not in paths or not candidate_oid:
                        raise Conflict("invalid paper verification request")
                    checks[side + "-" + name] = prose.check(tree, path, original_papers)
            for name in [*COMMANDS, "reachability"]:
                if name not in profiles:
                    continue
                spec = profiles[name]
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
                if name == "semantics" and result["status"] == "pass":
                    try:
                        snapshots[side] = parse(Path(result["stdout"]).read_bytes())
                    except (OSError, ValueError):
                        result.update(status="fail", reason="invalid semantic inventory")
                if name == "verdicts" and "stdout" in result:
                    verdicts[side] = Path(result["stdout"]).read_text(errors="replace")
                if name == "regenerate" and not all((tree / p).is_file() for p in GENERATED):
                    result.update(status="fail", reason="missing generated pair")
                dirty = checkout_delta(tree, oid)
                if dirty:
                    result.update(status="fail", reason="verification changed checkout", changes=dirty)
                    break
    if len(snapshots) == 2:
        result = checks["candidate-semantics"]
        try:
            changes = semantics.delta(snapshots["base"], snapshots["candidate"])
        except ValueError as exc:
            result.update(status="fail", reason=str(exc))
        else:
            if changes:
                result.update(status="fail", reason="changed language or consequences", delta=changes)
    if len(verdicts) == 2:
        delta = verdict_changes(verdicts["base"], verdicts["candidate"])
        if delta:
            checks["candidate-verdicts"].update(status="fail", reason="changed verdicts", delta=delta)
    if "regression" in profiles:
        files = evidence.tracked(s.root, candidate_oid)
        tests = [p for p in paths if TEST_FILE.fullmatch(p) and p in files]
        if not tests:
            checks["regression"] = {"status": "fail", "reason": "no focused regression test"}
        else:
            coverage = coverage_only(s.root, base_oid, candidate_oid, paths, tests)
            argv = [sys.executable, "-m", "unittest", *tests]
            for side, oid in sides.items():
                tree = root / ("regression-" + side)
                with checkout(s, tree, oid):
                    for p in tests:
                        atomic(tree / p, git(s.root, "show", candidate_oid + ":" + p, raw=True))
                    key = side + "-regression"
                    before = checkout_delta(tree, oid)
                    result = run_check(tree, logs / key, argv, stop)
                    checks[key] = result
                    observed = (
                        Path(result["stderr"]).read_text(errors="replace") if "stderr" in result else ""
                    )
                    if side == "base" and not coverage:
                        expected = (
                            result.get("exit") == 1
                            and not result.get("reason")
                            and "FAIL:" in observed
                            and "ERROR:" not in observed
                        )
                        result.update(
                            status="pass" if expected else "fail",
                            reason="expected focused failure on base",
                        )
                    elif result["status"] == "pass" and (
                        not re.search(r"Ran [1-9]\d* tests? in ", observed)
                        or "skipped=" in observed
                        or "expected failures=" in observed
                    ):
                        result.update(status="fail", reason="missing or skipped focused tests")
                    if checkout_delta(tree, oid) != before or any(
                        evidence.safe_read(tree, p)
                        != git(s.root, "show", candidate_oid + ":" + p, raw=True)
                        for p in tests
                    ):
                        result.update(status="fail", reason="regression run changed checkout")
    for name in profiles:
        for side in sides:
            checks.setdefault(side + "-" + name, {"status": "skipped", "reason": "prerequisite failed"})
    for name, result in checks.items():
        if name.startswith("candidate-") and result["status"] == "fail":
            base = checks.get(name.replace("candidate-", "base-"), {})
            result["baseline"] = base.get("status", "unknown")
    return checks


def verify(s, tid, revision):
    with lock(s.state / "scheduler.lock"):
        t = s.task(tid)
        if t["state"] != "inbox" or t["revision"] != revision or t["stale"]:
            raise Conflict("stale or unavailable verification")
        return verify_packet(s, t)


def verify_packet(s, t):
    """Record the results as a new inbox revision under the scheduler lock."""
    tid, revision = t["id"], t["revision"]
    info = policy.checked_packet(t)["evidence"]
    work = info.get("author", {})
    if not work.get("checks"):
        raise Conflict("no pending profile")
    aid = work["id"]
    root = s.state / "verification" / str(aid) / uuid.uuid4().hex
    logs = root / "checks"
    checks = run_profiles(
        s, root, t["base_oid"], t["candidate_oid"], work.get("changed", []), work["checks"]
    )
    info["verification"] = checks
    info["verification_policy"] = 2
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
        save(s, aid, {f"r{revision + 1}-{k}": v for k, v in checks.items()})
        policy.next_packet(s, t, info, reason, aid)
    return checks
