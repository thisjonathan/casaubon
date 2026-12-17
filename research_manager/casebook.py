"""Portable evidence and content verification."""

from pathlib import Path

from .evidence import SCRATCH, safe_read
from .store import Conflict, atomic, encode, git, parse, sha


def diff(s, t):
    if not t["candidate_oid"] or not t["packet"]:
        raise Conflict("no frozen candidate")
    work = parse(t["packet"])["evidence"]["author"]
    data = safe_read(s.folder(work["id"]), "candidate.diff")
    if sha(data) != work["diff_hash"]:
        raise Conflict("damaged diff")
    return data.decode()


def export(s, cid, target):
    c = s.campaign(cid)
    target = Path(target).resolve()
    if target.is_relative_to(s.root) or target.is_relative_to(s.state) or target.exists():
        raise Conflict("choose an unused export directory outside checkout and state")
    target.mkdir(parents=True, mode=0o700)
    files = {}

    def include(path, data, expected=None):
        digest = sha(data)
        if expected and digest != expected:
            raise Conflict("damaged evidence " + path)
        atomic(target / path, data)
        files[path] = digest

    include("definition.json", c["definition"].encode(), c["hash"])
    tasks = s.rows("SELECT * FROM tasks WHERE campaign=?", cid)
    for t in tasks:
        tid = t["id"]
        if t["packet"]:
            include(f"{tid}/packet.json", t["packet"].encode(), t["digest"])
        for item in s.rows("SELECT * FROM packets WHERE task=?", tid):
            include(f"{tid}/r{item['revision']}.json", item["body"].encode(), item["digest"])
            body = parse(item["body"])
            work = body["evidence"].get("author", {})
            oid = work.get("candidate_oid", body["base"])
            for claim in work.get("result", {}).get("claims", []):
                for ref in claim["evidence"]:
                    name = ref.split("#", 1)[0]
                    if not name.startswith(SCRATCH + "/"):
                        include(f"inputs/{oid}/{name}", git(s.root, "show", oid + ":" + name, raw=True))
        decisions = s.rows("SELECT * FROM decisions WHERE task=?", tid)
        include(f"{tid}/decisions.json", encode(decisions).encode())
        for a in s.rows("SELECT * FROM attempts WHERE task=?", tid):
            aid = a["id"]
            for row in s.rows("SELECT * FROM artifacts WHERE attempt=?", aid):
                name = row["relative_path"]
                if name in ("stdout", "stderr", "step"):
                    continue
                include(f"{tid}/{aid}/{name}", safe_read(s.folder(aid), name), row["sha256"])
            checks = s.rows("SELECT * FROM checks WHERE attempt=?", aid)
            include(f"{tid}/{aid}/checks.json", encode(checks).encode())
    events = s.rows("SELECT * FROM events WHERE campaign=? ORDER BY seq", cid)
    include("events.json", encode(events).encode())
    include("tasks.json", encode(tasks).encode())
    atomic(target / "manifest.json", encode({"campaign": cid, "base": c["base_oid"], "files": files}))
    return validate(target)


def validate(root):
    paths = parse((root / "manifest.json").read_bytes())["files"]
    for name, digest in paths.items():
        if sha(safe_read(root, name)) != digest:
            raise Conflict("invalid casebook hash " + name)
    return len(paths)
