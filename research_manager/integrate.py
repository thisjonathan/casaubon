"""Inspect frozen patches, test a private combined tree, then explicitly fast-forward."""

import re
import sys
import tempfile
import uuid
from pathlib import Path

from . import casebook, evidence, policy, promote, verify
from .store import Conflict, encode, git, lock, parse, sha


def fingerprint(value):
    return sha(encode(value).encode())[:20]


def snapshot(t):
    return {
        key: t[key]
        for key in (
            "id",
            "campaign",
            "state",
            "revision",
            "digest",
            "base_oid",
            "candidate_oid",
            "scope",
            "stale",
        )
    }


def eligibility(s, t):
    if t["role"] != "implement" or not t["candidate_oid"]:
        return "no implementation candidate"
    if t["stale"] or t["state"] not in ("inbox", "accepted"):
        return "stale" if t["stale"] else t["state"]
    if s.rows("SELECT 1 FROM events WHERE kind='integrated' AND task=?", t["id"]):
        return "already integrated"
    data = policy.checked_packet(t)["evidence"]
    critic = (data.get("critic") or {}).get("result", {})
    if critic.get("verdict") != "pass" or critic.get("unresolved", True):
        return "critic did not pass or has unresolved objections"
    if critic.get("reproduction_status") != "reproduced" or len(critic["observed"]) < len(
        parse(t["acceptance"])
    ):
        return "independent assessment incomplete"
    work = data.get("author", {})
    if (
        work.get("result", {}).get("outcome") in (None, "partial", "blocked")
        or work["result"]["question_for_owner"]
    ):
        return "author needs review"
    return None


def inspect_candidate(s, t):
    tid, base, oid = t["id"], t["base_oid"], t["candidate_oid"]
    data = policy.checked_packet(t)["evidence"]
    work = data["author"]
    diff = casebook.diff(s, t)
    if (
        work.get("candidate_oid") != oid
        or git(s.root, "rev-list", "-1", "--parents", oid).split() != [oid, base]
        or git(s.root, "rev-parse", "--verify", f"refs/rmgr/{t['campaign']}/{work['id']}") != oid
        or evidence.candidate_diff(s, base, oid) != diff.encode()
    ):
        raise Conflict(f"{tid} candidate or diff changed")
    before, after = evidence.tracked(s.root, base), evidence.tracked(s.root, oid)
    paths = sorted(p for p in before.keys() | after.keys() if before.get(p) != after.get(p))
    allowed = policy.scope(parse(t["scope"]))
    if (
        not paths
        or paths != work["changed"]
        or set(work["checks"]) != set(verify.pending(t, work, {"purpose": "work"}))
    ):
        raise Conflict(f"{tid} changed files or verification profiles disagree")
    for path in paths:
        policy.scope([path])
        if not any(path == prefix or path.startswith(prefix + "/") for prefix in allowed):
            raise Conflict(f"{tid} unauthorized path {path}")
    critic = data["critic"]["result"]
    return dict(
        **snapshot(t),
        paths=paths,
        diff=diff,
        finding=work["result"]["summary"],
        outcome=work["result"]["outcome"],
        criteria_basis=critic.get("criteria_basis", "unknown"),
        objection=critic["objection"],
        qualifications=critic["qualifications"],
    )


def preview(s, args):
    skipped, pending = dict.fromkeys(args.exclude, "excluded"), []
    for t in promote.select(s, args.ids, args.campaign, args.exclude):
        reason = eligibility(s, t)
        if reason:
            skipped[t["id"]] = reason
        else:
            pending.append(inspect_candidate(s, t))
    if args.ids and skipped:
        raise Conflict("Ineligible selection " + encode(skipped))
    branch = git(s.root, "branch", "--show-current")
    batch = {"branch": branch, "head": s.head, "tasks": [], "skipped": skipped}
    included = {s.head}
    while pending:
        for item in pending:
            base = item["base_oid"]
            if base in included or (args.onto_head and git(s.root, "merge-base", base, s.head) == base):
                batch["tasks"].append(item)
                included.add(item["candidate_oid"])
                pending.remove(item)
                break
        else:
            raise Conflict(
                f"{pending[0]['id']} needs base {pending[0]['base_oid']}. "
                "Include its parent or inspect the difference and preview with --onto-head."
            )
    if batch["tasks"]:
        selection = "--campaign " + args.campaign if args.campaign else " ".join(args.ids)
        selection += "".join(" --exclude " + tid for tid in args.exclude)
        if args.onto_head:
            selection += " --onto-head"
        batch["preview"] = fingerprint(batch)
        batch["next"] = f"./rmgr integrate {selection} --trusted {batch['preview']}"
    else:
        batch["message"] = (
            "No eligible patches. Accepted findings can be promoted to implementation work."
        )
    return batch


def target(s, plan):
    if not plan["branch"] or git(s.root, "branch", "--show-current") != plan["branch"]:
        raise Conflict("check out the target branch before integrating")
    if git(s.root, "status", "--porcelain", "--untracked-files=all"):
        raise Conflict("integration requires a clean checkout, including untracked files")
    metadata = Path(git(s.root, "rev-parse", "--absolute-git-dir"))
    if any(
        (metadata / p).exists()
        for p in (
            "MERGE_HEAD",
            "CHERRY_PICK_HEAD",
            "REVERT_HEAD",
            "rebase-apply",
            "rebase-merge",
            "sequencer",
            "BISECT_LOG",
        )
    ):
        raise Conflict("finish the current Git operation before integrating")
    return git(s.root, "rev-parse", "HEAD")


def combine(s, batch):
    """Apply just the reviewed bytes to a disposable index. No sequencer or conflict state."""
    with tempfile.TemporaryDirectory(dir=s.state) as folder:
        env = {"GIT_INDEX_FILE": str(Path(folder) / "index")}
        git(s.root, "read-tree", batch["head"], env=env)
        for item in batch["tasks"]:
            try:
                git(
                    s.root,
                    "apply",
                    "--cached",
                    "--whitespace=nowarn",
                    "-",
                    env=env,
                    data=item["diff"].encode(),
                )
            except Conflict as exc:
                raise Conflict(
                    f"Patch conflict at {item['id']} ({', '.join(item['paths'])}). "
                    "Inspect the diff or select a compatible subset."
                ) from exc
        tree = git(s.root, "write-tree", env=env)
    if tree == git(s.root, "rev-parse", batch["head"] + "^{tree}"):
        raise Conflict("combined patch has no effect")
    ids = ", ".join(t["id"] for t in batch["tasks"])
    details = "\n".join(f"{t['campaign']} {t['id']} {t['candidate_oid']}" for t in batch["tasks"])
    return git(s.root, "commit-tree", tree, "-p", batch["head"], "-m", f"Integrate {ids}\n\n{details}")


def require_pass(label, checks):
    failed = [
        f"{name} ({r.get('reason') or r['status']})"
        for name, r in checks.items()
        if r["status"] != "pass"
    ]
    if not checks or failed:
        logs = next(
            (r["stderr"] for r in checks.values() if r["status"] != "pass" and "stderr" in r), None
        )
        raise Conflict(
            f"{label} verification incomplete · {', '.join(failed)}" + (f" · {logs}" if logs else "")
        )


def current(s, item):
    t = s.task(item["id"])
    if snapshot(t) != snapshot(item) or eligibility(s, t):
        raise Conflict(f"{item['id']} changed. Preview again.")
    return t


def prepare(s, batch, token):
    if batch.get("preview") != token or target(s, batch) != batch["head"]:
        raise Conflict("selection or target changed. Preview again.")
    oid = combine(s, batch)
    root = s.state / "integration" / uuid.uuid4().hex
    plan = {"head": batch["head"], "branch": batch["branch"], "commit": oid, "tasks": [], "checks": {}}
    profiles = {}
    paths = set()
    for item in batch["tasks"]:
        t = current(s, item)
        tid = t["id"]
        print(f"Checking {tid} · {t['candidate_oid'][:12]}", file=sys.stderr, flush=True)
        work = policy.checked_packet(t)["evidence"]["author"]
        profiles.update(work["checks"])
        paths.update(item["paths"])
        if t["state"] == "inbox":
            checks = verify.verify_packet(s, t)
            t = s.task(tid)
            if (
                t["state"] != "inbox"
                or t["stale"]
                or t["revision"] != item["revision"] + 1
                or policy.checked_packet(t)["evidence"].get("verification") != checks
            ):
                raise Conflict(f"{tid} changed during verification")
        else:
            # Retain the exact packet and decision that authorized any existing children.
            checks = verify.run_profiles(
                s, root / tid, t["base_oid"], t["candidate_oid"], item["paths"], work["checks"]
            )
        require_pass(tid, checks)
        plan["checks"][tid] = checks
        plan["tasks"].append(snapshot(t))
    if len(plan["tasks"]) > 1 or plan["tasks"][0]["base_oid"] != plan["head"]:
        print(f"Checking combined commit · {oid[:12]}", file=sys.stderr, flush=True)
        checks = verify.run_profiles(s, root / "combined", plan["head"], oid, sorted(paths), profiles)
        require_pass("combined", checks)
        plan["checks"]["combined"] = checks
    elif git(s.root, "rev-parse", oid + "^{tree}") != git(
        s.root, "rev-parse", plan["tasks"][0]["candidate_oid"] + "^{tree}"
    ):
        raise Conflict("prepared tree differs from candidate")
    if target(s, plan) != plan["head"]:
        raise Conflict("HEAD changed during verification")
    with s.write():
        for item in plan["tasks"]:
            current(s, item)
        seq = s.event(plan["tasks"][0]["campaign"], "integration_ready", **plan)
    key = f"{seq}-{fingerprint(plan)}"
    return {
        **plan,
        "confirmation": key,
        "next": f"./rmgr integrate --confirm {key}",
        "diff": evidence.candidate_diff(s, plan["head"], oid).decode(),
        "skipped": batch["skipped"],
    }


def confirm(s, key, note):
    if not re.fullmatch(r"[1-9]\d{0,18}-[0-9a-f]{20}", key):
        raise ValueError("use the confirmation ID printed after successful verification")
    seq, digest = key.split("-")
    plan = parse(
        s.one("SELECT payload FROM events WHERE seq=? AND kind='integration_ready'", seq)["payload"]
    )
    if digest != fingerprint(plan):
        raise Conflict("integration confirmation mismatch")
    oid = plan["commit"]
    note = policy.string(note if note is not None else "Approved verified batch " + key, 16000)
    result = {
        "commit": oid,
        "branch": plan["branch"],
        "integrated": [item["id"] for item in plan["tasks"]],
    }
    with lock(s.state / "decision.lock"):
        if any(
            parse(r["payload"])["batch"] == key
            for r in s.rows(
                "SELECT payload FROM events WHERE task=? AND kind='integrated'", result["integrated"][0]
            )
        ):
            return dict(result, already_integrated=True)
        for item in plan["tasks"]:
            inspect_candidate(s, current(s, item))
        head = target(s, plan)
        if head == plan["head"]:
            git(s.root, "merge", "--ff-only", "--no-autostash", "--no-overwrite-ignore", oid)
        elif head != oid:
            raise Conflict("HEAD moved since verification. Preview again.")
        # A repeat after interruption between fast-forward and SQLite commit finishes the audit trail.
        if git(s.root, "rev-parse", "HEAD") != oid:
            raise Conflict("unexpected HEAD after fast-forward")
        with s.write():
            for item in plan["tasks"]:
                t = current(s, item)
                if t["state"] == "inbox":
                    policy.record_decision(s, t["id"], "accept", t["revision"], note, t["digest"])
                s.event(
                    t["campaign"],
                    "integrated",
                    t["id"],
                    batch=key,
                    commit=oid,
                    revision=t["revision"],
                    digest=t["digest"],
                    candidate=t["candidate_oid"],
                    note=note,
                )
    return result


def integrate(s, args):
    if args.confirm is not None:
        if args.ids or args.campaign or args.onto_head or args.exclude:
            raise ValueError("confirmation already identifies the verified tasks and branch")
        with lock(s.state / "scheduler.lock"):
            return confirm(s, args.confirm, args.note)
    if args.note is not None:
        raise ValueError("--note requires --confirm")
    batch = preview(s, args)
    if args.trusted is None:
        return batch
    with lock(s.state / "scheduler.lock"):
        return prepare(s, batch, args.trusted)


def display(text):
    """Keep terminal controls and hidden direction changes visible in untrusted content."""
    return "".join(c if c.isprintable() or c in "\n\t" else ascii(c)[1:-1] for c in text)


def render(batch):
    if "integrated" in batch:
        action = "Already integrated" if batch.get("already_integrated") else "Integrated"
        return f"{action} {', '.join(batch['integrated'])} on {batch['branch']} · {batch['commit']}"
    lines = [f"Target · {batch['branch'] or 'detached'} · {batch['head']}"]
    for tid, reason in batch["skipped"].items():
        lines.append(f"Skipped {tid} · {reason}")
    if not batch["tasks"]:
        return "\n".join([*lines, batch["message"]])
    for t in batch["tasks"]:
        lines.append(f"{t['id']} r{t['revision']} · {t['state']} · {t['candidate_oid']}")
        if "diff" in t:
            lines.extend(
                [
                    f"{t['outcome']} · {display(t['finding'])}",
                    f"Critic pass · {t['criteria_basis']} · strongest objection · {display(t['objection'])}",
                    *("Qualification · " + display(q) for q in t["qualifications"]),
                    display(t["diff"]),
                ]
            )
    if "confirmation" in batch:
        lines.extend(
            [
                display(batch["diff"]),
                f"All checks passed · {batch['commit']}",
                f"Approve {len(batch['tasks'])} verified patches and fast-forward {batch['branch']} by one commit",
            ]
        )
    else:
        lines.append("Inspect the patches before authorizing local code execution")
    lines.append(batch["next"])
    return "\n".join(lines)
