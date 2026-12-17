"""Single-slot offline runner."""
import subprocess
import sys
import uuid

from .policy import packet
from .store import PACKAGE, atomic, encode, git, lock, parse, sha, utc


def run(s, cid):
    with lock(s.state / "scheduler.lock"):
        with s.write():
            c = s.campaign(cid)
            tasks = s.rows("""SELECT * FROM tasks WHERE campaign=? AND state='queued'
                              AND NOT EXISTS (SELECT 1 FROM dependencies WHERE task=tasks.id)
                              ORDER BY priority DESC,seq""", cid)
            if not tasks or c["calls_reserved"] >= parse(c["limits"])["calls"]:
                return "waiting or exhausted"
            t = tasks[0]
            tid = t["id"]
            s.transition(tid, "ready")
            aid = s.sql("""INSERT INTO attempts(task,revision,purpose,ordinal,state,run_nonce,
                         base_oid,created) VALUES(?,?,'work',1,'running',?,?,?)""", tid,
                        t["revision"], uuid.uuid4().hex, t["base_oid"], utc()).lastrowid
            tree = s.state / "trees" / str(aid)
            s.sql("UPDATE attempts SET worktree=? WHERE id=?", str(tree), aid)
            s.sql("UPDATE campaigns SET calls_reserved=calls_reserved+1 WHERE id=?", cid)
            s.transition(tid, "running", aid=aid)
        git(s.root, "worktree", "add", "--detach", str(tree), t["base_oid"])
        folder = s.folder(aid)
        prompt = encode(t)
        atomic(folder / "prompt", prompt)
        subprocess.run([sys.executable, PACKAGE / "fake.py", folder / "final"],
                       cwd=tree, input=prompt.encode(), check=True, capture_output=True)
        raw = (folder / "final").read_bytes()
        with s.write():
            s.sql("UPDATE attempts SET state='done',result_hash=? WHERE id=?", sha(raw), aid)
            packet(s, t, parse(raw), "partial evidence", aid)
        return "waiting for review"
