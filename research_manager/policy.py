"""Validate untrusted definitions before allocating any tasks."""

import getpass
import re
import time
import unicodedata

from .store import Conflict, encode, git, lock, parse, sha, utc

DEFAULTS = {
    "jobs": 2,
    "wall_minutes": 480,
    "attempt_minutes": 30,
    "max_children": 2,
    "retries": 1,
}
PAIR_SECONDS = 30 * 60
MAX_AUTO_PAIRS = 48
AUTO_REVISER = "rmgr --auto-revise"
REVISION_LIMIT = 2
INVESTIGATIONS = ("research", "experiment")
ROLES = (*INVESTIGATIONS, "implement", "synthesize")


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, required, optional=()):
    require(
        isinstance(obj, dict) and set(required) <= obj.keys() <= set(required) | set(optional),
        "missing or unexpected fields",
    )


def string(s, maximum=4096):
    require(
        isinstance(s, str)
        and s.strip()
        and len(s) <= maximum
        and not re.search(r"[\x00-\x08\x0b-\x1f\x7f]", s),
        "invalid or empty text",
    )
    return s


def identifier(s):
    require(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", string(s, 64)), "unsafe identifier")
    return s


def relative(s):
    require(
        all(p and p not in (".", "..") and p.lower() != ".git" for p in string(s, 512).split("/"))
        and not re.search(r"[\\\s]", s),
        "unsafe relative path",
    )
    return s


def scope(paths):
    require(isinstance(paths, list) and 0 < len(paths) <= 32, "missing permitted paths")
    for path in paths:
        protected = {".gitmodules", ".gitattributes", ".gitignore", ".codex", ".agents", "agents.md"}
        require(not protected.intersection(relative(path).casefold().split("/")), "protected policy")
        require(
            relative(path).casefold().split("/")[0]
            not in ("research_manager", "rmgr", ".codex", ".agents", "agents.md", "makefile", "scripts"),
            "protected path",
        )
    return paths


def permits(paths, path):
    return any(path == prefix or path.startswith(prefix + "/") for prefix in paths)


def strings(values, minimum=0):
    require(isinstance(values, list) and minimum <= len(values) <= 32, "invalid list")
    return [string(v) for v in values]


def normalized(question):
    return " ".join(unicodedata.normalize("NFKC", question).casefold().split())


def validate_seeds(seeds, limits, campaign_paths=()):
    require(isinstance(seeds, list) and len(seeds) <= limits["max_tasks"], "seed limit")
    edges = {}
    for seed in seeds:
        fields(seed, ("key", "question", "role", "accept"),
               ("priority", "inputs", "depends_on", "paths", "followup_paths"))
        key = identifier(seed["key"])
        require(key not in edges, "duplicate seed")
        require(
            seed["role"] in ROLES and (campaign_paths or seed["role"] != "implement"),
            "invalid or unauthorized role",
        )
        for field, roles in (("paths", ("implement",)), ("followup_paths", INVESTIGATIONS)):
            if field not in seed:
                continue
            require(seed["role"] in roles, f"seed {field} require {' or '.join(roles)} role")
            for path in scope(seed[field]):
                require(permits(campaign_paths, path), f"seed {key} exceeds campaign paths")
        string(seed["question"])
        strings(seed["accept"], 1)
        for path in strings(seed.get("inputs", [])):
            relative(path)
        priority = seed.get("priority", 50)
        require(type(priority) is int and 1 <= priority <= 100, "invalid priority")
        deps = strings(seed.get("depends_on", []))
        require(len(set(deps)) == len(deps), "duplicate dependency")
        edges[key] = set(deps)
    done = set()
    while len(done) < len(edges):
        new = {k for k, deps in edges.items() if deps <= done} - done
        require(new, "missing prerequisite or cycle")
        done.update(new)


def campaign_limits(d, seconds=None):
    supplied = d.get("limits", {})
    fields(supplied, (), (*DEFAULTS, "calls", "max_tasks", "max_depth", "state_mib"))
    limits = {**DEFAULTS, **supplied}
    require(all(type(n) is int and 0 < n <= 1000000 for n in limits.values()), "invalid limit")
    require(limits.get("state_mib", 1) <= 32768, "state_mib exceeds 32 GiB")
    seeds = d.get("seeds", [])
    require(isinstance(seeds, list) and len(seeds) <= 1000000, "seed limit")

    # Each investigation needs an author and a critic. Planning costs one separate call.
    wall = limits["wall_minutes"] * 60
    if seconds is not None:
        wall = min(wall, seconds)
    pairs = min(MAX_AUTO_PAIRS, max(len(seeds), (wall + PAIR_SECONDS - 1) // PAIR_SECONDS))
    limits.setdefault("calls", 2 * pairs + int(not seeds))
    # One generation per four hours, with the original two-generation floor.
    limits.setdefault("max_depth", max(2, min(8, 1 + (wall - 1) // (4 * 3600))))
    # Keep room for the original eight tasks, including plans with several seeds.
    limits.setdefault("max_tasks", max(8, len(seeds), min(MAX_AUTO_PAIRS, limits["calls"] // 2)))
    return limits


def validate(d):
    fields(d, ("id", "objective"), ("base", "limits", "autonomy", "seeds", "paths"))
    identifier(d["id"])
    string(d["objective"])
    base = string(d.get("base", "HEAD"), 256)
    require(not base.startswith("-") and "\n" not in base, "invalid base")
    limits = campaign_limits(d)
    mode = d.get("autonomy", "investigate")
    require(mode in ("investigate", "patch"), "invalid autonomy")
    if mode == "patch":
        scope(d.get("paths"))
    else:
        require("paths" not in d, "paths require patch mode")
    validate_seeds(d.get("seeds", []), limits, d.get("paths", ()))
    return limits


def insert(s, c, seed, parent=None, paths=(), base=None):
    role = seed["role"]
    oid = base or c["base_oid"]
    key = encode([oid, role, normalized(seed["question"])])
    if s.rows("SELECT 1 FROM tasks WHERE campaign=? AND dedupe_key=?", c["id"], key):
        raise ValueError("duplicate question")
    seq = s.sql(
        """INSERT INTO tasks(campaign,seed,parent,depth,role,question,acceptance,
                   inputs,dedupe_key,priority,base_oid,scope,state)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,'queued')""",
        c["id"],
        seed.get("key"),
        parent and parent["id"],
        parent["depth"] + 1 if parent else 0,
        role,
        seed["question"],
        encode(seed["accept"]),
        encode(seed.get("inputs", [])),
        key,
        seed.get("priority", 50),
        oid,
        encode(paths),
    ).lastrowid
    tid = f"T{seq:03d}"
    s.sql("UPDATE tasks SET id=? WHERE seq=?", tid, seq)
    s.event(c["id"], "queued", tid)
    return tid


def seeds(s, c, items, promotions=None):
    paths = parse(c["definition"]).get("paths", [])
    ids = {
        seed["key"]: insert(
            s, c, seed, paths=seed.get("paths", paths) if seed["role"] == "implement" else []
        )
        for seed in items
    }
    for seed in items:
        for key in seed.get("depends_on", []):
            s.sql("INSERT INTO dependencies VALUES(?,?,1,NULL)", ids[seed["key"]], ids[key])
        if promotions:
            source, allowed = promotions[seed["key"]]
            if s.task(source["id"]) != source:
                raise Conflict("promotion source changed")
            tid = ids[seed["key"]]
            s.sql("UPDATE tasks SET scope=? WHERE id=?", encode(allowed), tid)
            prerequisite(s, tid, source)
            s.event(
                c["id"],
                "promoted",
                tid,
                source=source["id"],
                revision=source["revision"],
                digest=source["digest"],
                base=source["base_oid"],
                paths=allowed,
            )
    return ids


def enqueue(s, cid, batch, *, jobs=None, apply=False):
    """Append operator assignments without replacing the definition or restarting the clock."""
    fields(batch, ("name", "seeds"), ("criteria", "spacing_calls"))
    name = identifier(batch["name"])
    common = strings(batch.get("criteria", []))
    spacing = batch.get("spacing_calls", 0)
    require(type(spacing) is int and 0 <= spacing <= 1_000_000, "invalid call spacing")
    require(jobs is None or type(jobs) is int and 1 <= jobs <= 1_000_000, "invalid jobs")
    digest = sha(encode([batch, jobs]).encode())
    with lock(s.state / "decision.lock", wait=True), s.write():
        c = s.campaign(cid)
        require(c["policy"] == "patch", "enqueue requires a patch campaign")
        if sha(c["definition"].encode()) != c["hash"]:
            raise Conflict("damaged campaign definition")
        for row in s.rows("SELECT payload FROM events WHERE campaign=? AND kind='enqueued'", cid):
            prior = parse(row["payload"])
            if prior["name"] == name:
                if prior["digest"] != digest:
                    raise Conflict("batch name already used with different content or jobs")
                return dict(prior, status="already applied")
        limits = parse(c["limits"])
        require(not c["deadline"] or time.time() < c["deadline"], "campaign expired")
        require(c["calls_reserved"] < limits["calls"], "call limit")
        items = batch["seeds"]
        validate_seeds(items, limits, parse(c["definition"])["paths"])
        require(items, "empty batch")
        existing = s.rows("SELECT seed,question,role FROM tasks WHERE campaign=?", cid)
        count = sum(t["role"] != "planner" for t in existing)
        require(count + len(items) <= limits["max_tasks"], "task limit")
        keys = {t["seed"] for t in existing}
        questions = {normalized(t["question"]) for t in existing if t["role"] == "implement"}
        for item in items:
            require(
                item["role"] == "implement" and item.get("paths"), "explicit patch paths required"
            )
            require(item["key"] not in keys, "duplicate seed")
            key = normalized(item["question"])
            require(key not in questions, "duplicate question")
            questions.add(key)
        assignments = [dict(item, accept=item["accept"] + common) for item in items]
        for item in assignments:
            strings(item["accept"], 1)
        result = {
            "campaign": cid,
            "name": name,
            "digest": digest,
            "previous_jobs": limits["jobs"],
            "jobs": jobs or limits["jobs"],
            "calls_remaining": limits["calls"] - c["calls_reserved"],
            "deadline": c["deadline"],
            "keys": [item["key"] for item in items],
        }
        if spacing:
            result["release_calls"] = {
                item["key"]: c["calls_reserved"] + i * spacing for i, item in enumerate(items)
            }
        if not apply:
            return dict(result, status="preview", assignments=assignments)
        result["tasks"] = seeds(s, c, assignments)
        if jobs is not None:
            limits["jobs"] = jobs
            s.sql("UPDATE campaigns SET limits=? WHERE id=?", encode(limits), cid)
        s.event(cid, "enqueued", **result)
        return dict(result, status="applied")


def add(s, d, *, promotions=None):
    limits = validate(d)
    cid = d["id"]
    digest = sha(encode(d).encode())
    if s.rows("SELECT 1 FROM campaigns WHERE id=? AND hash=?", cid, digest):
        return cid
    oid = git(s.root, "rev-parse", "--verify", "--end-of-options", d.get("base", "HEAD") + "^{commit}")
    status = git(s.root, "status", "--porcelain")
    branch = git(s.root, "branch", "--show-current")
    with s.write():
        existing = s.rows("SELECT hash FROM campaigns WHERE id=?", cid)
        if existing:
            if existing[0]["hash"] != digest:
                raise Conflict("conflicting campaign ID")
            return cid
        s.sql(
            """INSERT INTO campaigns(id,definition,hash,base_oid,branch,original_status,policy,
                 limits,created) VALUES(?,?,?,?,?,?,?,?,?)""",
            cid,
            encode(d),
            digest,
            oid,
            branch,
            status,
            d.get("autonomy", "investigate"),
            encode(limits),
            utc(),
        )
        s.event(cid, "imported", base=oid, dirty=bool(status))
        seeds(s, s.campaign(cid), d.get("seeds", []), promotions)
    return cid


def checked_packet(t):
    if not t["packet"] or sha(t["packet"].encode()) != t["digest"]:
        raise Conflict(f"{t['id']} missing or damaged packet")
    packet = parse(t["packet"])
    if (packet["task"], packet["revision"], packet["base"]) != (t["id"], t["revision"], t["base_oid"]):
        raise Conflict(f"{t['id']} packet does not match the task")
    return packet


def packet(s, t, data, reason, aid, state="inbox"):
    body = encode(
        {
            "task": t["id"],
            "revision": t["revision"],
            "question": t["question"],
            "base": t["base_oid"],
            "evidence": data,
            "reason": reason,
        }
    )
    digest = sha(body.encode())
    s.sql("INSERT INTO packets VALUES(?,?,?,?,?)", t["id"], t["revision"], digest, body, utc())
    s.sql("UPDATE tasks SET packet=?,digest=? WHERE id=?", body, digest, t["id"])
    s.transition(t["id"], state, reason, aid)


def next_packet(s, t, data, reason, aid):
    """Preserve the previous packet and advance only unbound waiters."""
    tid = t["id"]
    s.sql("UPDATE tasks SET revision=revision+1 WHERE id=?", tid)
    s.sql(
        """UPDATE dependencies SET required_revision=?
           WHERE prerequisite=? AND evidence_hash IS NULL""",
        t["revision"] + 1,
        tid,
    )
    packet(s, s.task(tid), data, reason, aid)
    return s.task(tid)


def decide(s, tid, action, revision, note, digest=None, paths=None, behavior=None):
    with lock(s.state / "decision.lock"), s.write():
        record_decision(s, tid, action, revision, note, digest, paths, behavior)


def record_decision(
    s,
    tid,
    action,
    revision,
    note,
    digest,
    paths=None,
    behavior=None,
    *,
    author=None,
    keep_waiters=False,
):
    """Caller holds the decision lock and a write transaction."""
    string(note, 16000)
    author = author or getpass.getuser()
    t = s.task(tid)
    if (
        t["state"] != "inbox"
        or t["stale"]
        or t["revision"] != revision
        or (digest is not None and digest != t["digest"])
    ):
        raise Conflict("stale decision")
    if action == "accept" and "author" not in parse(t["packet"])["evidence"]:
        raise Conflict("unresolved infrastructure issue. Reject or revise after inspection")
    if paths or behavior:
        require(
            action == "accept" and paths and behavior, "accept with paths and intended behavior"
        )
        scope(paths)
        string(behavior)
    s.event(
        t["campaign"],
        "decision",
        tid,
        action=action,
        revision=revision,
        digest=t["digest"],
        note=note,
        author=author,
        paths=paths,
        behavior=behavior,
    )
    if action == "defer":
        return
    s.sql(
        "INSERT INTO decisions VALUES(?,?,?,?,?,?,?)",
        tid,
        revision,
        t["digest"],
        action,
        author,
        note,
        utc(),
    )
    if action == "revise":
        if keep_waiters:
            # An unstarted seed is waiting for its first accepted premise. A
            # revision may never silently rebind work that consumed evidence.
            if s.rows(
                "SELECT 1 FROM dependencies WHERE prerequisite=? AND evidence_hash IS NOT NULL", tid
            ):
                raise Conflict("dependent work already bound")
            s.sql(
                "UPDATE dependencies SET required_revision=? WHERE prerequisite=?",
                revision + 1,
                tid,
            )
        else:
            invalidate(s, tid)
        s.sql(
            "UPDATE tasks SET revision=revision+1,packet=NULL,digest=NULL,candidate_oid=NULL,retry_at=NULL WHERE id=?",
            tid,
        )
        s.transition(tid, "queued", note)
    else:
        s.transition(tid, {"accept": "accepted", "reject": "rejected"}[action], note)
        if action == "accept":
            evidence = parse(t["packet"])["evidence"]
            if paths:
                admit(
                    s,
                    s.task(tid),
                    {
                        "role": "implement",
                        "question": behavior,
                        "accept": [behavior, "Add focused regression coverage"],
                    },
                    paths,
                )
            suggestions(s, s.task(tid), evidence)
        else:
            for row in s.rows("SELECT task FROM dependencies WHERE prerequisite=?", tid):
                child = s.task(row["task"])
                s.transition(child["id"], child["state"], f"requires {tid} (rejected)")


def prerequisite(s, t, parent):
    s.sql(
        "INSERT INTO dependencies VALUES(?,?,?,?)", t, parent["id"], parent["revision"], parent["digest"]
    )


def lineage(s, t):
    """The task and its same-campaign prerequisites, including intermediate investigations."""
    return s.rows(
        """WITH RECURSIVE chain(id) AS (
               SELECT ? UNION
               SELECT d.prerequisite FROM chain JOIN dependencies d ON d.task=chain.id
               JOIN tasks p ON p.id=d.prerequisite WHERE p.campaign=?
           )
           SELECT t.id,t.seed,t.role,t.scope,t.candidate_oid,t.revision,t.digest,
             EXISTS(SELECT 1 FROM dependencies d WHERE d.task=t.id
                    AND d.prerequisite IS NOT t.parent) AS explicit
           FROM chain JOIN tasks t ON t.id=chain.id""",
        t["id"],
        t["campaign"],
    )


def seed_grants(definition):
    return {
        seed["key"]: seed["followup_paths"]
        for seed in definition.get("seeds", [])
        if "followup_paths" in seed
    }


def implementation_scope(s, c, t):
    """Intersect campaign authority with every narrower grant on the dependency chain."""
    if c["policy"] != "patch" or t["role"] not in (*INVESTIGATIONS, "implement"):
        return []
    definition = parse(c["definition"])
    paths = scope(definition["paths"])
    grants = seed_grants(definition)
    for item in lineage(s, t):
        narrower = (
            parse(item["scope"]) if item["role"] == "implement" else grants.get(item["seed"])
        )
        if narrower is not None:
            paths = [
                p for p in dict.fromkeys(paths + narrower) if permits(paths, p) and permits(narrower, p)
            ]
    return scope(paths) if 0 < len(paths) <= 32 else []


def followup_paths(s, t, aid):
    # Only the scheduler can record this grant. An unrelated run cannot authorize old proposals.
    rows = s.rows(
        """SELECT payload FROM events WHERE kind='followup_scope'
           AND campaign=? AND task=? AND attempt=?""",
        t["campaign"],
        t["id"],
        aid,
    )
    return parse(rows[0]["payload"])["paths"] if rows else []


def admit(s, t, proposal, paths=()):
    cid = t["campaign"]
    c = s.campaign(cid)
    limits = parse(c["limits"])
    require(t["state"] == "accepted" and not t["stale"], "unaccepted premise")
    require(
        proposal["role"] in INVESTIGATIONS or (proposal["role"] == "implement" and paths),
        "requires authority",
    )
    require(c["calls_reserved"] < limits["calls"], "call limit")
    require(t["depth"] < limits["max_depth"], "depth limit")
    require(
        s.one("SELECT COUNT(*) n FROM tasks WHERE parent=?", t["id"])["n"] < limits["max_children"],
        "fan-out limit",
    )
    require(
        s.one("SELECT COUNT(*) n FROM tasks WHERE campaign=? AND role!='planner'", cid)["n"]
        < limits["max_tasks"],
        "task limit",
    )
    child = insert(
        s,
        c,
        dict(proposal, inputs=parse(t["inputs"]), priority=max(1, t["priority"] - 1)),
        t,
        paths,
        t["candidate_oid"] or t["base_oid"],
    )
    prerequisite(s, child, t)
    return child


def admit_suggestion(s, t, evidence, proposal):
    edits = ()
    if proposal["role"] == "implement":
        edits = followup_paths(s, t, evidence["author"]["id"])
        require(edits, "requires authority")
        assessment = (evidence.get("critic") or {}).get("result", {})
        require(
            assessment.get("verdict") == "pass"
            and not assessment.get("unresolved", True)
            and assessment.get("reproduction_status") == "reproduced"
            and len(assessment.get("observed", [])) >= len(parse(t["acceptance"])),
            "independent assessment incomplete",
        )
    return admit(s, t, proposal, edits)


def suggestions(s, t, evidence):
    pending = [
        (receipt["id"], proposal)
        for receipt in (evidence.get("author"), evidence.get("critic"))
        if receipt
        for proposal in receipt["result"].get("followups", [])
    ]
    # Give an actionable patch a slot before experiments consume the parent's
    # fan-out. Stable ordering preserves author priority within each group.
    if any(p["role"] == "implement" for _, p in pending) and followup_paths(
        s, t, evidence["author"]["id"]
    ):
        pending.sort(key=lambda item: item[1]["role"] != "implement")
    for aid, proposal in pending:
        try:
            child = admit_suggestion(s, t, evidence, proposal)
            why = "admitted"
        except ValueError as exc:
            child, why = None, str(exc)
        s.sql("INSERT INTO suggestions VALUES(?,?,?,?)", aid, encode(proposal), why, child)
        s.event(t["campaign"], "suggestion", t["id"], aid, child=child, reason=why)


def unchanged_investigation(t, work):
    return t.get("role") in INVESTIGATIONS and not (
        work.get("changed") or work.get("candidate_oid") or t.get("candidate_oid")
    )


def computational_result(result):
    """Only the computational part of a mixed report can become an automatic premise."""
    return result.get("outcome") in ("supported", "refuted", "bounded_negative") and any(
        claim["kind"] == "computation" for claim in result.get("claims", [])
    )


def review_reason(t, work, assessment, *, implementation=False, scope_mixed=False):
    """Return the blocking reason, or None for a verified computational result."""
    r = work["result"]
    if assessment["verdict"] == "refuted":
        return "critic refutation"
    if assessment["verdict"] == "challenge" or assessment["unresolved"]:
        return "unresolved critic objections"
    if assessment["verdict"] != "pass":
        return "inconclusive critique"
    if assessment.get("reproduction_status") != "reproduced":
        return "independent reproduction required"
    if any(v["status"] != "pass" for v in work.get("checks", {}).values()):
        return "verification required"
    mixed = (
        scope_mixed
        and assessment.get("criteria_basis") == "human_judgment"
        and any(claim["kind"] != "computation" for claim in r["claims"])
    )
    if not unchanged_investigation(t, work) or (
        assessment.get("criteria_basis") != "computation" and not mixed
    ):
        return "human assessment required"
    if not r["claims"] or not r["reproduction"]:
        return "insufficient evidence"
    if not computational_result(r):
        return "human assessment required"
    if len(assessment["observed"]) < len(parse(t["acceptance"])):
        return "criterion coverage requires review"
    allowed = (*INVESTIGATIONS, "implement") if implementation else INVESTIGATIONS
    if any(p["role"] not in allowed for p in r["followups"]):
        return "request for authority"
    return None


def evaluate(s, t, aid, work, critic=None):
    r = work["result"]
    data = {"author": work, "critic": critic}
    auto = False
    if r["outcome"] in ("blocked", "partial") or r["question_for_owner"]:
        reason = r["question_for_owner"] or r["outcome"]
    elif not critic:
        s.transition(t["id"], "awaiting_critic", aid=aid)
        return
    else:
        reason = review_reason(
            t, work, critic["result"], implementation=bool(followup_paths(s, t, work["id"]))
        )
        if reason is None:
            auto = True
            data["accepted_kind"] = "computation"
            reason = "computation only, local to stated scope"
    if critic and any(x["kind"] == "interpretation" for x in r["claims"]):
        data["comparison"] = {
            "author": r["claims"],
            "independent": critic["result"]["observed"],
            "decision": "Compare rival readings and record consequences",
        }
    packet(s, t, data, reason, aid, "accepted" if auto else "inbox")
    if auto:
        suggestions(s, s.task(t["id"]), data)


def invalidate(s, tid):
    downstream = s.rows(
        """WITH RECURSIVE affected(id) AS (
        SELECT task FROM dependencies WHERE prerequisite=? UNION
        SELECT d.task FROM dependencies d JOIN affected a ON a.id=d.prerequisite)
        SELECT * FROM tasks WHERE id IN affected""",
        tid,
    )
    for row in downstream:
        child = row["id"]
        s.sql("UPDATE tasks SET stale=1 WHERE id=?", child)
        s.sql(
            """UPDATE attempts SET state='cancelling' WHERE task=?
                 AND state IN ('claimed','running','checking')""",
            child,
        )
        s.transition(child, row["state"], "stale premise " + tid)
        s.event(row["campaign"], "invalidated", child, premise=tid)
