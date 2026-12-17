"""One launch per fenced nonce. Receipt publication survives scheduler death."""
import os
from pathlib import Path
import shutil
import sys
import time

from . import process, protocol
from .store import Conflict, PACKAGE, Store, atomic, encode, git, lock, parse, sha


def prompt(s, a, t, c):
    purpose = a["purpose"]
    info = dict(role=purpose if purpose != "work" else t["role"], question=t["question"],
                criteria=parse(t["acceptance"]), inputs=parse(t["inputs"]), oid=a["base_oid"],
                objective=parse(c["definition"])["objective"], limits=parse(c["limits"]),
                calls_remaining=parse(c["limits"])["calls"]-c["calls_reserved"],
                deadline=a["deadline"], allowed_edits=parse(t["scope"]) if purpose == "work" else [])
    if purpose == "critic":
        result = author(s, t)["result"]
        info.update(reproduction=result["reproduction"], base=t["base_oid"],
                    artifacts=result["artifacts"])
    else:
        info["prior"] = [parse(r["packet"]) for r in s.rows("""SELECT packet FROM tasks
             JOIN dependencies d ON d.prerequisite=tasks.id WHERE d.task=?""", t["id"])]
        info["history"] = s.rows("SELECT note FROM decisions WHERE task=? ORDER BY revision", t["id"])
    return encode(info)


def author(s, t):
    return parse(s.one("""SELECT receipt FROM attempts WHERE task=? AND revision=?
        AND purpose='work' AND state='done' ORDER BY id DESC LIMIT 1""", t["id"], t["revision"])["receipt"])


def command(s, a, t, folder, adapter):
    purpose = a["purpose"]
    script = adapter["script"]
    key = t["seed"] or t["id"]
    step = script.get(key + "/" + purpose, script.get(purpose, {}))
    if isinstance(step, list):
        step = step[min(a["ordinal"], len(step))-1]
    atomic(folder / "step", encode({"kind":purpose, **step}))
    return [sys.executable, str(PACKAGE / "fake.py"), str(folder / "step"), str(folder / "final")]


def supervise(s, a, t, receipt):
    aid = a["id"]
    folder = s.folder(aid)
    tree = Path(a["worktree"])
    c = s.campaign(t["campaign"])
    adapter = parse(c["adapter"])
    end = time.monotonic() + a["deadline"] - time.time()
    last = 0

    def stop():
        nonlocal last
        now = time.monotonic()
        if now >= end or time.time() >= a["deadline"]:
            return "deadline"
        if now - last > .25:
            last = now
            row = s.one("SELECT state,run_nonce FROM attempts WHERE id=?", aid)
            if row["state"] == "cancelling" or row["run_nonce"] != a["run_nonce"]:
                return "cancelled"
            s.sql("UPDATE attempts SET heartbeat=? WHERE id=?", time.time(), aid)
            if process.size(s.state) > process.DISK or shutil.disk_usage(s.state).free < process.BUNDLE:
                return "disk limit"
        return None

    git(s.root, "worktree", "add", "--detach", str(tree), a["base_oid"])
    if git(tree, "rev-parse", "HEAD") != a["base_oid"]:
        raise Conflict("unexpected HEAD")
    atomic(folder / "prompt", prompt(s, a, t, c))
    argv = command(s, a, t, folder, adapter)
    receipt.update(argv=argv, usage=None, model=None)
    receipt["reason"] = stop()
    if not receipt["reason"]:
        receipt.update(process.capture(argv, tree, folder, folder / "prompt", stop))
        process.outcome(folder, receipt)
    if git(tree, "rev-parse", "HEAD") != a["base_oid"] or git(tree, "status", "--porcelain", "--ignored"):
        raise Conflict("quarantined unexpected changes")
    if receipt["reason"]:
        return
    path = folder / "final"
    if path.stat().st_size > process.BUNDLE:
        raise Conflict("artifact limit")
    try:
        result = parse(path.read_bytes())
        protocol.validate(a["purpose"], result)
    except ValueError as exc:
        receipt.update(reason="schema", diagnostic=str(exc)[:256])
        return
    receipt.update(result=result, result_hash=sha(path.read_bytes()))


def main(s, aid, nonce):
    folder = s.folder(aid)
    folder.mkdir(parents=True, exist_ok=True)
    with lock(folder / "attempt.lock"):
        with s.write():
            a = s.one("SELECT * FROM attempts WHERE id=?", aid)
            if a["run_nonce"] != nonce or a["state"] != "claimed":
                return
            t = s.task(a["task"])
            pid = os.getpid()
            s.sql("""UPDATE attempts SET state='running',pid=?,process_identity=?,heartbeat=?
                     WHERE id=?""", pid, f"{pid}/{nonce}", time.time(), aid)
            s.event(t["campaign"], "launched", t["id"], aid, purpose=a["purpose"])
        receipt = dict(id=aid, nonce=nonce, exit=None, reason=None)
        try:
            supervise(s, a, t, receipt)
        except (Conflict, OSError, ValueError, KeyError, IndexError) as exc:
            receipt.update(reason="quarantine", diagnostic=str(exc)[:256])
        receipt["files"] = {p.name: [p.stat().st_size, sha(p.read_bytes())] for p in folder.iterdir()
                            if p.name in ("prompt", "final", "stdout", "stderr", "step")
                            and p.is_file() and p.stat().st_size <= process.BUNDLE}
        atomic(folder / "receipt", encode(receipt))


if __name__ == "__main__":
    try:
        main(Store(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
    except Conflict:
        pass
