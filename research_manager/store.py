"""Repository identity, durable state, and short write transactions."""

import contextlib
import datetime
import fcntl
import hashlib
import json
import os
import sqlite3
import subprocess
import tempfile
import time
from pathlib import Path

PACKAGE = Path(__file__).resolve().parent


class Conflict(Exception):
    """A prerequisite or state conflict. Safe to display."""


def utc():
    return datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="milliseconds")


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def parse(data):
    def unique(items):
        obj = dict(items)
        if len(obj) != len(items):
            raise ValueError("duplicate JSON key")
        return obj

    def invalid(token):
        raise ValueError("invalid JSON number")

    try:
        value = json.loads(data, object_pairs_hook=unique, parse_constant=invalid)
        encode(value).encode()
        return value
    except RecursionError as exc:
        raise ValueError("JSON nesting too deep") from exc


def sha(data):
    return hashlib.sha256(data).hexdigest()


def atomic(path, data):
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, prefix=".tmp-", delete=False) as f:
        f.write(data if isinstance(data, bytes) else data.encode())
        f.flush()
        os.fsync(f.fileno())
    os.replace(f.name, path)
    fd = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def git(path, *args, raw=False, env=None, data=None):
    base = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    base.update(
        GIT_OPTIONAL_LOCKS="0",
        GIT_TERMINAL_PROMPT="0",
        GIT_LITERAL_PATHSPECS="1",
        GIT_NO_REPLACE_OBJECTS="1",
    )
    p = subprocess.run(
        ["git", "-c", "core.hooksPath=/dev/null", "-c", "core.fsmonitor=false", "-C", str(path), *args],
        env={**base, **(env or {})},
        input=data,
        capture_output=True,
        timeout=60,
        check=False,
    )
    if p.returncode:
        raise Conflict(f"git {args[0]} failed. Check checkout, revision and permissions.")
    return p.stdout if raw else p.stdout.decode().rstrip("\n")


@contextlib.contextmanager
def lock(path, *, wait=False):
    with path.open("a+b") as f:
        try:
            fcntl.flock(f, fcntl.LOCK_EX if wait else fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as exc:
            if path.name == "scheduler.lock":
                raise Conflict(
                    "busy scheduler.lock · wait for the runner or verification to finish. "
                    "To stop dispatch and wait, use ./rmgr pause CAMPAIGN --wait. "
                    "Leave the lock file in place."
                ) from exc
            raise Conflict(f"busy {path.name}") from exc
        yield


class Store:
    def __init__(self, state_root=None, init=False):
        self.root = Path(git(".", "rev-parse", "--show-toplevel")).resolve()
        self.head = git(self.root, "rev-parse", "--verify", "HEAD^{commit}")
        self.common = Path(
            git(self.root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        ).resolve()
        self.key = sha(os.fsencode(self.common))[:24]
        home = Path(os.environ.get("XDG_STATE_HOME") or Path.home() / ".local/state")
        base = state_root or os.getenv("RMGR_STATE_ROOT") or home / "casaubon-rmgr"
        self.state = (Path(base).expanduser() / self.key).resolve()
        trees = git(self.root, "worktree", "list", "--porcelain", "-z").split("\0")
        for item in trees:
            if item.startswith("worktree ") and self.state.is_relative_to(Path(item[9:]).resolve()):
                raise Conflict("state must be outside worktrees")
        path = self.state / "state.db"
        if not init and not path.is_file():
            raise Conflict("run ./rmgr init first")
        self.state.mkdir(mode=0o700, parents=True, exist_ok=True)
        if self.state.stat().st_uid != os.getuid() or self.state.stat().st_mode & 0o077:
            raise Conflict("private state directory required (0700)")
        self.db = sqlite3.connect(path, isolation_level=None, timeout=10)
        self.db.row_factory = sqlite3.Row
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.execute("PRAGMA journal_mode=WAL")
        self.db.execute("PRAGMA synchronous=FULL")
        scripts = sorted((PACKAGE / "migrations").glob("*.sql"))
        version = self.db.execute("PRAGMA user_version").fetchone()[0]
        if version > len(scripts):
            raise Conflict("newer database version")
        if version < len(scripts):
            with lock(self.state / "migration.lock"):
                version = self.db.execute("PRAGMA user_version").fetchone()[0]
                if version == len(scripts):
                    return
                if version:
                    with contextlib.closing(
                        sqlite3.connect(self.state / f"backup-{time.time_ns()}.db")
                    ) as backup:
                        self.db.backup(backup)
                for number, script in enumerate(scripts[version:], version + 1):
                    self.db.executescript(
                        f"BEGIN IMMEDIATE;\n{script.read_text()}\nPRAGMA user_version={number}; COMMIT;"
                    )

    def sql(self, query, *args):
        return self.db.execute(query, args)

    def rows(self, query, *args):
        return [dict(r) for r in self.sql(query, *args)]

    def one(self, query, *args):
        row = self.sql(query, *args).fetchone()
        if row is None:
            raise Conflict("unknown ID or stale state")
        return dict(row)

    def campaign(self, cid):
        return self.one("SELECT * FROM campaigns WHERE id=?", cid)

    def task(self, tid):
        return self.one("SELECT * FROM tasks WHERE id=?", tid)

    @contextlib.contextmanager
    def write(self):
        self.sql("BEGIN IMMEDIATE")
        try:
            yield
            self.sql("COMMIT")
        except BaseException:
            self.db.rollback()
            raise

    def event(self, cid, kind, tid=None, aid=None, **info):
        return self.sql(
            "INSERT INTO events(campaign,task,attempt,kind,utc,payload) VALUES(?,?,?,?,?,?)",
            cid,
            tid,
            aid,
            kind,
            utc(),
            encode(info),
        ).lastrowid

    def transition(self, tid, state, reason=None, aid=None):
        self.sql("UPDATE tasks SET state=?, reason=? WHERE id=?", state, reason, tid)
        t = self.task(tid)
        self.event(t["campaign"], state, tid, aid, reason=reason, revision=t["revision"])

    def folder(self, aid):
        return self.state / "evidence" / str(aid)
