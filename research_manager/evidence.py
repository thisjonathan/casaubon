"""Freeze regular-file edits without trusting the worker's index or filenames."""

import hashlib
import os
import re
import stat
from pathlib import Path

from .policy import relative, scope
from .process import BUNDLE
from .store import Conflict, atomic, git, parse, sha

SCRATCH = ".rmgr-scratch"


def safe_read(root, path, limit=BUNDLE):
    """Pin every component with openat. Never follow links or open a device for reading."""
    parts = relative(path).split("/")
    flags = os.O_RDONLY | os.O_NOFOLLOW
    fd = os.open(root, flags | os.O_DIRECTORY)
    try:
        for name in parts[:-1]:
            child = os.open(name, flags | os.O_DIRECTORY, dir_fd=fd)
            os.close(fd)
            fd = child
        before = os.stat(parts[-1], dir_fd=fd, follow_symlinks=False)
        if not stat.S_ISREG(before.st_mode) or before.st_nlink != 1 or before.st_size > limit:
            raise Conflict("unsafe file or artifact limit")
        with os.fdopen(os.open(parts[-1], flags | os.O_NONBLOCK, dir_fd=fd), "rb") as f:
            current = os.fstat(f.fileno())
            if not os.path.samestat(before, current) or current.st_nlink != 1:
                raise Conflict("replaced evidence")
            data = f.read(limit + 1)
            after = os.fstat(f.fileno())
            if len(data) > limit or before.st_ctime_ns != after.st_ctime_ns or after.st_nlink != 1:
                raise Conflict("unstable evidence")
            return data
    finally:
        os.close(fd)


def identity(s, a):
    tree = Path(a["worktree"])
    if tree != s.state / "trees" / str(a["id"]) or tree.resolve() != tree:
        raise Conflict("wrong worktree path")
    metadata = Path(git(tree, "rev-parse", "--absolute-git-dir")).resolve()
    if (
        metadata.parent != s.common / "worktrees"
        or Path((metadata / "gitdir").read_text().strip()).resolve() != tree / ".git"
        or git(tree, "rev-parse", "HEAD") != a["base_oid"]
        or git(tree, "branch", "--show-current")
    ):
        raise Conflict("worktree identity or HEAD changed")
    return str(metadata)


def tracked(root, oid):
    entries = {}
    for item in git(root, "ls-tree", "-rz", oid, raw=True).split(b"\0"):
        if not item:
            continue
        meta, path = item.decode().split("\t", 1)
        mode, _, blob = meta.split()
        if path.split("/")[0].casefold() == SCRATCH:
            raise Conflict("reserved scratch directory present in pinned tree")
        if mode not in ("100644", "100755"):
            raise Conflict("symlink or submodule in tree")
        entries[relative(path)] = (mode, blob)
    return entries


def inventory(tree):
    def error(exc):
        raise exc

    for folder, dirs, files in os.walk(tree, onerror=error):
        for name in dirs:
            if name.lower() == ".git" or (Path(folder) / name).is_symlink():
                raise Conflict("nested repository or symlink")
        for name in files:
            path = (Path(folder) / name).relative_to(tree).as_posix()
            if path != ".git":
                yield relative(path)


def bytecode(path):
    """PEP 3147/488 caches only. No broad exclusion for ignored paths or .pyc files."""
    return re.search(r"(?:^|/)__pycache__/[^/]+\.[\w-]+(?:\.opt-\w+)?\.pyc\Z", path) is not None


def changes(tree, oid, allow_scratch=False, *, caches=None):
    originals = tracked(tree, oid)
    changed = {}
    budget = BUNDLE
    for path in inventory(tree):
        raw = safe_read(tree, path)
        mode = "100755" if (tree / path).stat().st_mode & 0o100 else "100644"
        # Validate file type, links and size before discarding a disposable cache.
        # Always compare tracked files, including files with cache-shaped names.
        if path not in originals and mode == "100644" and bytecode(path):
            if caches is not None:
                caches.add(path)
            continue
        if allow_scratch and path.startswith(SCRATCH + "/"):
            continue
        digest = hashlib.new(
            "sha1" if len(oid) == 40 else "sha256", f"blob {len(raw)}\0".encode() + raw
        ).hexdigest()
        original = originals.pop(path, None)
        if original != (mode, digest):
            budget -= len(raw)
            if budget < 0 or b"\0" in raw or (original and original[0] != mode):
                raise Conflict("binary, mode change or size limit")
            raw.decode()
            changed[path] = (mode, raw)
    for name in originals:
        changed[name] = None
    return changed


def candidate_diff(s, base, oid):
    return git(
        s.root,
        "diff",
        "--no-ext-diff",
        "--no-textconv",
        "--binary",
        "--full-index",
        base,
        oid,
        "--",
        raw=True,
    )


def candidate(s, a, t, edits, folder):
    paths = scope(parse(t["scope"]))
    env = {
        "GIT_INDEX_FILE": str(folder / "index"),
        "GIT_AUTHOR_NAME": "Casaubon manager",
        "GIT_AUTHOR_EMAIL": "rmgr@localhost",
        "GIT_COMMITTER_NAME": "Casaubon manager",
        "GIT_COMMITTER_EMAIL": "rmgr@localhost",
    }
    base = a["base_oid"]
    git(s.root, "read-tree", base, env=env)
    for path, value in sorted(edits.items()):
        scope([path])
        if not any(path == prefix or path.startswith(prefix + "/") for prefix in paths):
            raise Conflict("edit outside authorized paths")
        if value is None:
            git(s.root, "update-index", "--force-remove", "--", path, env=env)
        else:
            mode, data = value
            blob = git(s.root, "hash-object", "-w", "--stdin", data=data)
            git(s.root, "update-index", "--add", "--cacheinfo", mode, blob, path, env=env)
    tree = git(s.root, "write-tree", env=env)
    oid = git(s.root, "commit-tree", tree, "-p", base, "-m", f"Candidate {t['id']}", env=env)
    diff = candidate_diff(s, base, oid)
    if len(diff) > BUNDLE:
        raise Conflict("diff too large")
    atomic(folder / "candidate.diff", diff)
    git(s.root, "update-ref", f"refs/rmgr/{t['campaign']}/{a['id']}", oid, "0" * len(oid))
    return {"candidate_oid": oid, "diff_hash": sha(diff), "changed": sorted(edits)}


def freeze(s, a, t, r, prior=None, *, recovering=False):
    folder = s.folder(a["id"])
    tree = Path(a["worktree"])
    experiment = t["role"] == "experiment"
    caches = set()
    edits = changes(tree, a["base_oid"], experiment, caches=caches)
    if recovering and (not caches or not edits):
        raise Conflict("expected a patch and disposable Python caches")
    if edits and (t["role"] != "implement" or a["purpose"] != "work" or "result" not in r):
        raise Conflict("unexpected edits")
    if "result" not in r:
        return
    result = r["result"]
    remaining = BUNDLE
    allowed = set()
    for name in result.get("artifacts", []):
        if not experiment:
            raise Conflict("scratch evidence requires experiment")
        path = SCRATCH + "/" + relative(name)
        data = safe_read(tree, path, remaining)
        remaining -= len(data)
        atomic(folder / "artifacts" / name, data)
        allowed.add(path)
    if prior:
        for name in prior["result"]["artifacts"]:
            path = SCRATCH + "/" + name
            if sha(safe_read(tree, path)) != prior["files"]["artifacts/" + name][1]:
                raise Conflict("modified reproduction input")
            allowed.add(path)
    scratch = {path for path in inventory(tree) if path.startswith(SCRATCH + "/")}
    if scratch - caches != allowed:
        raise Conflict("undeclared scratch files")
    files = set(tracked(tree, a["base_oid"]))
    for name, edit in edits.items():
        if edit is None:
            files.discard(name)
        else:
            files.add(name)
    for claim in result.get("claims", []):
        for ref in claim["evidence"]:
            path = relative(ref.split("#", 1)[0])
            if path not in files and path not in allowed:
                raise Conflict("evidence outside pinned inputs")
    if edits:
        r.update(candidate(s, a, t, edits, folder))


def manifest(folder):
    result = {}
    total = 0
    for path in inventory(folder):
        if path in ("attempt.lock", "index", "receipt") or path.startswith(".tmp-"):
            continue
        data = safe_read(folder, path)
        if path not in ("stdout", "stderr"):
            total += len(data)
        if total > BUNDLE:
            raise Conflict("bundle too large")
        result[path] = [len(data), sha(data)]
    return result
