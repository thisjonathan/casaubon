"""One launch per fenced nonce. Receipt publication survives scheduler death."""

import contextlib
import os
import shutil
import sys
import time
from pathlib import Path

from . import adapter as codex
from . import browser, evidence, policy, process, protocol, prose, reading
from .store import PACKAGE, Conflict, Store, atomic, encode, git, lock, parse, sha


def premise(packet):
    """Pass on only the accepted part of an automatically scoped packet."""
    data = packet["evidence"]
    kind = data.get("accepted_kind")
    if not kind:
        return packet
    result = data["author"]["result"]
    return {
        **packet,
        "evidence": {
            "outcome": result["outcome"],
            "accepted_claims": [claim for claim in result["claims"] if claim["kind"] == kind],
            "limitations": result["limitations"],
            "reproduction": result["reproduction"],
            "qualifications": data["critic"]["result"]["qualifications"],
        },
    }


def prior(s, dependency, campaign):
    if dependency["campaign"] == campaign:
        return premise(parse(dependency["packet"]))
    packet = policy.checked_packet(dependency)
    if (
        dependency["digest"] != dependency["evidence_hash"]
        or dependency["stale"]
        or dependency["state"] != "accepted"
    ):
        raise Conflict("withdrawn promotion source")
    context = premise(packet)
    work = packet["evidence"]["author"]
    excerpts = {}
    remaining = 64 * 1024
    for name in work["result"]["artifacts"]:
        key = "artifacts/" + name
        data = evidence.safe_read(s.folder(work["id"]), key)
        if [len(data), sha(data)] != work["files"][key]:
            raise Conflict("promotion artifact changed")
        size = min(remaining, len(data))
        excerpts[name] = {
            "text": process.redact(data)[:size].decode(errors="replace"),
            "truncated": size < len(data),
            "sha256": sha(data),
        }
        remaining -= size
    return dict(context, artifact_excerpts=excerpts)


def prompt(s, a, t, c, scratch, followup_paths=(), session=None):
    purpose = a["purpose"]
    info = {
        "role": purpose if purpose != "work" else t["role"],
        "question": t["question"],
        "criteria": parse(t["acceptance"]),
        "inputs": parse(t["inputs"]),
        "oid": a["base_oid"],
        "scratch_dir": str(scratch),
        "objective": parse(c["definition"])["objective"],
        "limits": parse(c["limits"]),
        "calls_remaining": parse(c["limits"])["calls"] - c["calls_reserved"],
        "deadline": a["deadline"],
        "allowed_edits": parse(t["scope"]) if purpose == "work" else [],
        "implementation_followup_paths": list(followup_paths),
    }
    if purpose in ("historian", "synthesis"):
        from . import synthesis

        return synthesis.prompt(s, a, info)
    if purpose == "critic":
        work = author(s, t)
        result = work["result"]
        info.update(
            reproduction=result["reproduction"], base=t["base_oid"], artifacts=result["artifacts"]
        )
        # The critic sees the frozen candidate, with no access to other worktrees.
        # Supply the exact change for reconstructing small baseline controls.
        if t["role"] == "implement" and t["candidate_oid"]:
            diff = evidence.safe_read(s.folder(work["id"]), "candidate.diff")
            if work.get("candidate_oid") != a["base_oid"] or sha(diff) != work["diff_hash"]:
                raise Conflict("critic candidate diff changed")
            if len(diff) <= 64 * 1024:
                info["candidate_diff"] = diff.decode()
        if result["outcome"] == "bounded_negative":
            info["bounds"] = result["limitations"]
            info["computation_scopes"] = [
                claim["scope"] for claim in result["claims"] if claim["kind"] == "computation"
            ]
    else:
        info["prior"] = [
            prior(s, r, t["campaign"])
            for r in s.rows(
                """SELECT tasks.*, d.evidence_hash FROM tasks
             JOIN dependencies d ON d.prerequisite=tasks.id WHERE d.task=?""",
                t["id"],
            )
        ]
        if t["parent"]:
            info["justification"] = s.rows("SELECT proposal FROM suggestions WHERE child=?", t["id"])
        info["history"] = s.rows(
            "SELECT note FROM decisions WHERE task=? ORDER BY revision", t["id"]
        )
        if t["revision"] > 1:
            info["previous"] = s.rows(
                """SELECT receipt FROM attempts WHERE task=? AND revision=?
                   AND state='done' ORDER BY id""",
                t["id"],
                t["revision"] - 1,
            )
            # Revisions start from the original base. Supply the prior patch as
            # bounded reference material to the author only, without applying it.
            prior_patch = s.rows(
                """SELECT p.body,d.packet_digest FROM packets p JOIN decisions d
                   ON d.task=p.task AND d.revision=p.revision
                   WHERE d.task=? AND d.revision=? AND d.action='revise' AND d.author=?""",
                t["id"],
                t["revision"] - 1,
                policy.AUTO_REVISER,
            )
            if prior_patch:
                row = prior_patch[0]
                if sha(row["body"].encode()) != row["packet_digest"]:
                    raise Conflict("previous revision packet changed")
                packet = parse(row["body"])["evidence"]
                work = packet.get("author", {})
                if packet.get("verification"):
                    # A verified packet has its own revision, without worker attempts.
                    info["previous"] = [
                        {"receipt": encode(packet[k])} for k in ("author", "critic") if packet.get(k)
                    ]
                if work.get("candidate_oid"):
                    diff = evidence.safe_read(s.folder(work["id"]), "candidate.diff")
                    if sha(diff) != work["diff_hash"]:
                        raise Conflict("previous revision diff changed")
                    if len(diff) <= 64 * 1024:
                        info["previous_patch"] = diff.decode()
    if a["ordinal"] > 1:
        info["repair"] = s.one(
            """SELECT reason FROM attempts WHERE task=? AND revision=?
            AND purpose=? AND ordinal=?""",
            t["id"],
            t["revision"],
            purpose,
            a["ordinal"] - 1,
        )
    guide = (PACKAGE / "guidance.md").read_text()
    editorial_pass = prose.profile(t, parse(t["scope"]))
    if editorial_pass:
        # The critic reads the candidate. Line numbers may have changed since
        # the editor started, so locate links afresh in each pinned checkout.
        page, = parse(t["scope"])
        pages = reading.pages(Path(a["worktree"]), a["base_oid"])
        info["section_links"] = reading.destinations(
            pages.get(page, ""), reading.incoming(pages).get(page, {})
        )
        # The same exception is visible to both writer and independent critic.
        info["objective"] += (
            "\nFor this dedicated editorial pass, the single-paper scope and editing criteria "
            "supersede general instructions to add a failing test or propose follow-ups. "
            "The manager checks preservation of evidence, replay and the existing test suite. "
            "Do not write tests or request more paths. Evaluate the writing as well as accuracy."
        )
        info["implementation_followup_paths"] = []
        if purpose == "work":
            info["objective"] += (
                " First read the opening and each destination in section_links as independent "
                "entries, then read the page in sequence. In your summary identify one direct "
                "entry and one later transition by their wording. Explain what a reader could "
                "know at each point and how the prose supplies the next connection. Keep the "
                "assessment out of the article."
            )
    if purpose == "replan":
        from . import replan

        info.update(replan.context(s, t))
        guide += replan.GUIDE
    if purpose == "editorial":
        from . import editorial

        info["changed_studies"] = editorial.assignment(s, t["id"])["changed"]
        guide += editorial.GUIDE
    if session:
        info["browser_results"] = str(session.output)
        guide += "\n" + browser.GUIDE
    brief = guide + "\n" + encode(info)
    if editorial_pass and purpose == "critic":
        # Save the exact brief for the audit. The critic gets a disposable copy
        # after seeing only the page assignment in the initial prompt.
        name = "editorial-review.txt"
        atomic(s.folder(a["id"]) / name, brief)
        atomic(scratch / name, brief)
        initial = {key: info[key] for key in ("role", "oid", "scratch_dir", "allowed_edits", "deadline")}
        initial.update(inputs=[page], section_links=info["section_links"], review_file=name)
        return prose.FIRST_READING + "\n" + encode(initial)
    return brief


def author(s, t):
    rows = s.rows(
        """SELECT receipt FROM attempts WHERE task=? AND revision=?
        AND purpose='work' AND state='done' ORDER BY id DESC LIMIT 1""",
        t["id"],
        t["revision"],
    )
    if rows:
        return parse(rows[0]["receipt"])
    # Re-freezing an existing attempt costs no call. Keep the failed attempt intact.
    row = s.one(
        "SELECT payload FROM events WHERE task=? AND kind='bytecode_recovered' ORDER BY seq DESC LIMIT 1",
        t["id"],
    )
    saved = parse(row["payload"])
    if saved["revision"] != t["revision"] or saved["author"]["candidate_oid"] != t["candidate_oid"]:
        raise Conflict("stale recovered work")
    return saved["author"]


def command(s, a, t, folder, adapter, scratch, session=None):
    purpose = a["purpose"]
    if adapter["worker"] == "codex":
        return codex.argv(
            adapter,
            Path(a["worktree"]),
            purpose,
            purpose == "work" and t["role"] == "implement",
            folder / "final",
            scratch=scratch,
            artifacts=purpose == "work" and t["role"] == "experiment",
            browser=session is not None,
        )
    script = adapter["script"]
    key = t["seed"] or t["id"]
    step = script.get(key + "/" + purpose, script.get(purpose, {}))
    if isinstance(step, list):
        step = step[min(a["ordinal"], len(step)) - 1]
    atomic(folder / "step", encode({"kind": purpose, **step}))
    return [sys.executable, str(PACKAGE / "fake.py"), str(folder / "step"), str(folder / "final")]


def scratch_path(s, aid):
    root = s.state / "scratch"
    if root.resolve() != root or type(aid) is not int or aid < 1:
        raise Conflict("unsafe scratch directory")
    return root / str(aid)


def discard_scratch(s, aid):
    path = scratch_path(s, aid)
    if path.is_symlink():
        raise Conflict("scratch directory replaced")
    if path.exists():
        shutil.rmtree(path)


@contextlib.contextmanager
def private_scratch(s, aid):
    path = scratch_path(s, aid)
    path.mkdir(mode=0o700, parents=True)
    try:
        yield path
    finally:
        discard_scratch(s, aid)


class AttemptClock:
    """Charge the worker's monotonic runtime, bounded by the absolute campaign end."""

    def __init__(self, deadline, campaign_end, minutes):
        now, wall = time.monotonic(), time.time()
        # Charge time already spent between reservation and supervisor startup.
        self.end = now + min(deadline - wall, minutes * 60)
        self.campaign_end = campaign_end
        self.deadline = deadline

    def expired(self, now, wall):
        return now >= self.end or wall >= self.campaign_end

    def heartbeat(self, now, wall, campaign_end):
        self.campaign_end = min(self.campaign_end, campaign_end)
        # On macOS monotonic time stops during system sleep. Keep the displayed
        # deadline accurate on wake, without resetting the running-time limit.
        self.deadline = min(self.campaign_end, wall + self.end - now)
        return self.deadline


def supervise(s, a, t, receipt):
    aid = a["id"]
    folder = s.folder(aid)
    tree = Path(a["worktree"])
    c = s.campaign(t["campaign"])
    adapter = parse(c["adapter"])
    limits = parse(c["limits"])
    storage = process.Storage(s.state, limits)
    clock = AttemptClock(a["deadline"], c["deadline"], limits["attempt_minutes"])
    last = 0
    session = None

    def stop():
        nonlocal last
        now, wall = time.monotonic(), time.time()
        if clock.expired(now, wall):
            return "deadline"
        if now - last > 0.25:
            last = now
            row = s.one("SELECT state,run_nonce FROM attempts WHERE id=?", aid)
            if row["state"] == "cancelling" or row["run_nonce"] != a["run_nonce"]:
                return "cancelled"
            end = s.one("SELECT deadline FROM campaigns WHERE id=?", t["campaign"])["deadline"]
            deadline = clock.heartbeat(now, wall, end)
            if wall >= deadline:
                return "deadline"
            s.sql("UPDATE attempts SET heartbeat=?,deadline=? WHERE id=?", wall, deadline, aid)
            if storage.full():
                return "disk limit"
            if session:
                session.poll()
        return None

    git(s.root, "worktree", "add", "--detach", str(tree), a["base_oid"])
    identity = evidence.identity(s, a)
    if evidence.changes(tree, a["base_oid"]):
        raise Conflict("dirty initial checkout")
    prior = author(s, t) if a["purpose"] == "critic" else None
    if a["purpose"] == "work" and t["role"] == "experiment":
        (tree / evidence.SCRATCH).mkdir(mode=0o700)
    if prior:
        for name in prior["result"]["artifacts"]:
            data = evidence.safe_read(s.folder(prior["id"]), "artifacts/" + name)
            if sha(data) != prior["files"]["artifacts/" + name][1]:
                raise Conflict("reproduction evidence changed")
            atomic(tree / evidence.SCRATCH / name, data)
    receipt.update(worker=adapter["worker"], version=adapter.get("version", "fixture"))
    paths = policy.followup_paths(s, t, (prior or a)["id"])
    with private_scratch(s, aid) as scratch:
        if s.rows(
            "SELECT 1 FROM events WHERE kind='browser_enabled' AND attempt=? AND task=?", aid, t["id"]
        ):
            session = browser.Session(scratch, folder / "browser")
            receipt["browser"] = session.results
        atomic(folder / "prompt", prompt(s, a, t, c, scratch, paths, session))
        argv = command(s, a, t, folder, adapter, scratch, session)
        receipt.update(argv=argv, usage=None, model=None)
        receipt["reason"] = stop()
        if not receipt["reason"]:
            activity = s.state / "activity" / str(aid)
            try:
                receipt.update(
                    process.capture(argv, tree, folder, folder / "prompt", stop, activity=activity)
                )
            finally:
                if session:
                    session.close()
                with contextlib.suppress(OSError):
                    activity.unlink()
            process.outcome(folder, receipt)
    if evidence.identity(s, a) != identity:
        raise Conflict("worktree replaced")
    if receipt["reason"]:
        evidence.freeze(s, a, t, receipt, prior)
        return
    data = evidence.safe_read(folder, "final")
    if process.redact(data) != data:
        raise Conflict("potential secret in final output")
    try:
        result = parse(data)
        protocol.validate(a["purpose"], result, implementation=bool(paths))
    except ValueError as exc:
        evidence.freeze(s, a, t, receipt, prior)
        receipt.update(reason="schema", diagnostic=str(exc)[:256])
        return
    receipt.update(result=result, result_hash=sha(data))
    evidence.freeze(s, a, t, receipt, prior)
    from .verify import pending

    receipt["checks"] = pending(t, receipt, a)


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
            s.sql(
                """UPDATE attempts SET state='running',pid=?,process_identity=?,heartbeat=?
                     WHERE id=?""",
                pid,
                f"{pid}/{nonce}",
                time.time(),
                aid,
            )
            s.event(t["campaign"], "launched", t["id"], aid, purpose=a["purpose"])
        receipt = {"id": aid, "nonce": nonce, "exit": None, "reason": None}
        try:
            supervise(s, a, t, receipt)
        except (Conflict, OSError, ValueError, KeyError, IndexError) as exc:
            receipt.update(reason="quarantine", diagnostic=str(exc)[:256])
        try:
            receipt["files"] = evidence.manifest(folder)
        except (Conflict, OSError, ValueError):
            receipt.update(files={}, reason="quarantine", diagnostic="unsafe evidence bundle")
        atomic(folder / "receipt", encode(receipt))


if __name__ == "__main__":
    try:
        main(Store(sys.argv[1]), int(sys.argv[2]), sys.argv[3])
    except Conflict:
        pass
