"""Explicit single read-only connectivity check. No queue, critique or acceptance."""
import time
import uuid

from . import adapter, process, protocol
from .store import Conflict, atomic, git, lock, parse


def smoke(s):
    with lock(s.state / "scheduler.lock"):
        cap = adapter.preflight(s, {"base_oid":s.head})
        folder = s.state / "smoke" / uuid.uuid4().hex
        tree = folder / "tree"
        git(s.root, "worktree", "add", "--detach", str(tree), s.head)
        atomic(folder / "prompt", "Connectivity test only. Do not run tools. Return a partial result.")
        end = time.monotonic() + 60
        cmd = adapter.argv(cap, tree, "work", False, folder / "final")
        receipt = process.capture(cmd, tree, folder, folder / "prompt",
                                  lambda: "deadline" if time.monotonic() >= end else None)
        process.outcome(folder, receipt)
        if receipt["reason"]:
            raise Conflict("connectivity failed " + receipt["reason"])
        protocol.validate("work", parse((folder / "final").read_bytes()))
        git(s.root, "worktree", "remove", str(tree))
        return "Connectivity only. One read-only call, no critique or acceptance."
