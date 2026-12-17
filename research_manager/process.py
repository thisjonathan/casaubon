"""Subprocess containment and bounded stream capture for local POSIX workers."""

import os
import selectors
import signal
import subprocess
import time
from pathlib import Path

from .store import atomic, parse

STREAM = 10 << 20
BUNDLE = 25 << 20
DISK = 2 << 30


def size(root, limit=DISK):
    total = 0
    for folder, dirs, files in os.walk(root):
        for name in files:
            try:
                total += (Path(folder) / name).lstat().st_size
            except FileNotFoundError:
                pass
            if total > limit:
                return total
    return total


def terminate(p):
    # Keep the session leader unreaped until the group has been signalled.
    try:
        os.killpg(p.pid, signal.SIGTERM)
        time.sleep(0.25)
        try:
            os.killpg(p.pid, signal.SIGKILL)
        except PermissionError:
            # Darwin can return EPERM when only the unreaped leader remains.
            if p.poll() is None:
                raise
    except ProcessLookupError:
        pass
    p.wait()


def capture(argv, cwd, folder, prompt, stop, env=None):
    start = time.monotonic()
    data = {"stdout": bytearray(), "stderr": bytearray()}
    reason = None
    with prompt.open("rb") as source, selectors.DefaultSelector() as sel:
        p = subprocess.Popen(
            argv,
            stdin=source,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            cwd=cwd,
            env=env,
            start_new_session=True,
            close_fds=True,
        )
        try:
            for key in data:
                sel.register(getattr(p, key), selectors.EVENT_READ, key)
            while True:
                reason = stop()
                if reason:
                    break
                if not sel.get_map():
                    try:
                        p.wait(0.05)
                        break
                    except subprocess.TimeoutExpired:
                        continue
                for key, _ in sel.select(0.05):
                    chunk = os.read(key.fd, 65536)
                    if not chunk:
                        sel.unregister(key.fileobj)
                        continue
                    buf = data[key.data]
                    space = STREAM - len(buf)
                    buf.extend(chunk[:space])
                    if len(chunk) > space:
                        reason = "output limit"
                        break
                if reason:
                    break
        finally:
            if p.returncode is None:
                terminate(p)
            p.stdout.close()
            p.stderr.close()
    for key, buf in data.items():
        atomic(folder / key, redact(bytes(buf)))
    return {"exit": p.returncode, "reason": reason, "elapsed": time.monotonic() - start}


def redact(data):
    for key, val in os.environ.items():
        if len(val) >= 6 and any(
            part in key.upper() for part in ("TOKEN", "SECRET", "PASSWORD", "API_KEY")
        ):
            data = data.replace(val.encode(), b"[REDACTED]")
    return data


def outcome(folder, receipt):
    if receipt["reason"]:
        return
    stdout = (folder / "stdout").read_bytes()
    stderr = (folder / "stderr").read_bytes()
    failed = bool(receipt["exit"])
    completed = False
    try:
        for line in stdout.splitlines():
            event = parse(line)
            if not isinstance(event, dict):
                raise TypeError("bad event")
            if event.get("type") in ("error", "turn.failed", "thread.failed", "response.failed"):
                failed = True
            if event.get("type") == "turn.completed":
                completed = True
                receipt["usage"] = event.get("usage")
            if isinstance(event.get("model"), str):
                receipt["model"] = event["model"][:128]
    except (ValueError, TypeError):
        failed = True
    if failed or not completed:
        info = (stderr + stdout).lower()
        receipt["reason"] = "transient"
        for label in ("quota", "auth", "login", "rate limit", "unauthorized"):
            if label.encode() in info:
                receipt["reason"] = "provider " + label
                break
    elif not (folder / "final").is_file():
        receipt["reason"] = "missing final"
