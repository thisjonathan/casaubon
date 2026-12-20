"""Subprocess containment and bounded stream capture for local POSIX workers."""

import contextlib
import os
import re
import selectors
import shutil
import signal
import subprocess
import time

from .store import atomic, encode, parse

STREAM = 10 << 20
BUNDLE = 25 << 20
DISK = 2 << 30


def size(root, limit=DISK):
    total = 0
    folders = [root]
    while folders:
        try:
            with os.scandir(folders.pop()) as entries:
                for entry in entries:
                    try:
                        if entry.is_dir(follow_symlinks=False):
                            folders.append(entry.path)
                        else:
                            total += entry.stat(follow_symlinks=False).st_size
                            if total >= limit:
                                return total
                    except FileNotFoundError:
                        pass
        except FileNotFoundError:
            pass
    return total


class Storage:
    """Keep the free-space guard live even between expensive state scans."""

    def __init__(self, state, limits):
        self.state = state
        self.limit = limits["state_mib"] << 20 if "state_mib" in limits else DISK
        self.scan_at = 0
        self.used = 0

    def full(self):
        if shutil.disk_usage(self.state).free < BUNDLE:
            return True
        if time.monotonic() >= self.scan_at:
            self.used = size(self.state, self.limit)
            # A multi-day run retains thousands of trees. Avoid walking every
            # historical checkout at every heartbeat while there is ample room.
            if self.limit > DISK and self.limit - self.used > 10 * BUNDLE:
                self.scan_at = time.monotonic() + 15
        return self.used >= self.limit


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


def capture(argv, cwd, folder, prompt, stop, env=None, activity=None):
    start = time.monotonic()
    data = {"stdout": bytearray(), "stderr": bytearray()}
    records = 0
    last_output = None
    next_update = start
    published = dict.fromkeys(data, 0)
    pending = False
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
                # Publish complete, redacted lines at most once a second. A
                # partial JSON record (or split credential) stays in memory.
                # The final writes below remain authoritative.
                if pending and time.monotonic() >= next_update:
                    with contextlib.suppress(OSError):
                        for name, buf in data.items():
                            end = buf.rfind(b"\n", published[name]) + 1
                            if end > published[name]:
                                preview = redact(bytes(buf[:end]), preview=True)
                                if preview is not None:
                                    atomic(folder / name, preview)
                                    published[name] = end
                        if last_output is not None:
                            atomic(activity, encode({"records": records, "timestamp": last_output}))
                    next_update = time.monotonic() + 1
                    pending = False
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
                    if activity is not None:
                        pending = True
                        if key.data == "stdout":
                            records += chunk.count(b"\n")
                            last_output = time.time()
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


def redact(data, *, preview=False):
    for key, val in os.environ.items():
        if len(val) >= 6 and any(
            part in key.upper() for part in ("TOKEN", "SECRET", "PASSWORD", "API_KEY")
        ):
            secret = val.encode()
            # Withhold a preview that ends partway through a multiline secret.
            if (
                preview
                and b"\n" in secret
                and any(
                    data.endswith(secret[: i + 1]) for i, byte in enumerate(secret[:-1]) if byte == 10
                )
            ):
                return None
            data = data.replace(secret, b"[REDACTED]")
    return data


def _failure_reason(diagnostics):
    # Include structured codes such as insufficient_quota and rate_limit_exceeded.
    info = "\n".join(diagnostics).lower().replace("_", " ").replace("-", " ")
    for label, pattern in (
        ("quota", r"\b(?:quota|usage limit)\b"),
        ("auth", r"\b(?:auth|authentication|unauthenticated)\b"),
        ("login", r"\b(?:login|not logged in)\b"),
        ("rate limit", r"\b(?:rate limit|too many requests)\b"),
        ("unauthorized", r"\bunauthorized\b"),
    ):
        if re.search(pattern, info):
            return "provider " + label
    return "transient"


def outcome(folder, receipt):
    if receipt["reason"]:
        return
    stdout = (folder / "stdout").read_bytes()
    diagnostics = []
    failed = bool(receipt["exit"])
    completed = False
    try:
        for line in stdout.splitlines():
            event = parse(line)
            if not isinstance(event, dict):
                raise TypeError("bad event")
            kind = event.get("type")
            if kind in ("error", "turn.failed", "thread.failed", "response.failed"):
                # Never search command output or model prose for provider errors.
                error = event.get("error")
                fields = [event.get("message"), event.get("code")]
                if isinstance(error, dict):
                    fields.extend(error.get(k) for k in ("message", "code", "type"))
                else:
                    fields.append(error)
                diagnostics.extend(value for value in fields if isinstance(value, str))
                # Codex reports a retry as an error. Only a subsequent completion
                # can resolve it, and terminal failures remain sticky.
                message = event.get("message")
                if kind == "error" and isinstance(message, str) and re.match(
                    r"Reconnecting\.\.\. (?:\d+/\d+|waiting for network)\b", message
                ):
                    completed = False
                else:
                    failed = True
            elif kind == "turn.completed":
                completed = True
                receipt["usage"] = event.get("usage")
            if isinstance(event.get("model"), str):
                receipt["model"] = event["model"][:128]
    except (ValueError, TypeError):
        failed = True
    if failed or not completed:
        diagnostics.append((folder / "stderr").read_text(encoding="utf-8", errors="replace"))
        receipt["reason"] = _failure_reason(diagnostics)
    elif not (folder / "final").is_file():
        receipt["reason"] = "missing final"
