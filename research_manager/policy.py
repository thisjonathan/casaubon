"""Validate untrusted definitions before allocating any tasks."""
import getpass
import re
import unicodedata

from .store import Conflict, encode, git, parse, sha, utc

DEFAULTS = dict(jobs=2, calls=12, wall_minutes=480, attempt_minutes=30, max_tasks=8,
                max_depth=2, max_children=2, retries=1)
ROLES = ("research", "experiment", "implement", "synthesize")


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= obj.keys() <= set(required) | set(optional),
            "missing or unexpected fields")


def string(s, maximum=4096):
    require(isinstance(s, str) and s.strip() and len(s) <= maximum and
            not re.search(r"[\x00-\x08\x0b-\x1f\x7f]", s), "invalid or empty text")
    return s


def identifier(s):
    require(re.fullmatch(r"[a-zA-Z][a-zA-Z0-9_-]*", string(s, 64)), "unsafe identifier")
    return s


def relative(s):
    require(all(p and p not in (".", "..") and p.lower() != ".git"
                for p in string(s, 512).split("/")) and not re.search(r"[\\\s]", s),
            "unsafe relative path")
    return s


def scope(paths):
    require(isinstance(paths, list) and 0 < len(paths) <= 32, "missing permitted paths")
    for path in paths:
        require(relative(path).casefold().split("/")[0] not in
                ("research_manager", "rmgr", ".codex", ".agents", "agents.md", "makefile", "scripts"),
                "protected path")
    return paths


def strings(values, minimum=0):
    require(isinstance(values, list) and minimum <= len(values) <= 32, "invalid list")
    return [string(v) for v in values]


def normalized(question):
    return " ".join(unicodedata.normalize("NFKC", question).casefold().split())


def validate_seeds(seeds, limits, authorized=False):
    require(isinstance(seeds, list) and len(seeds) <= limits["max_tasks"], "seed limit")
    edges = {}
    for seed in seeds:
        fields(seed, ("key", "question", "role", "accept"), ("priority", "inputs", "depends_on"))
        key = identifier(seed["key"])
        require(key not in edges, "duplicate seed")
        require(seed["role"] in ROLES and (authorized or seed["role"] != "implement"),
                "invalid or unauthorized role")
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


def validate(d):
    fields(d, ("id", "objective"), ("base", "limits", "autonomy", "seeds", "paths"))
    identifier(d["id"])
    string(d["objective"])
    base = string(d.get("base", "HEAD"), 256)
    require(not base.startswith("-") and "\n" not in base, "invalid base")
    fields(d.get("limits", {}), (), DEFAULTS)
    limits = {**DEFAULTS, **d.get("limits", {})}
    require(all(type(n) is int and 0 < n <= 1000000 for n in limits.values()), "invalid limit")
    mode = d.get("autonomy", "investigate")
    require(mode in ("investigate", "patch"), "invalid autonomy")
    if mode == "patch":
        scope(d.get("paths"))
    else:
        require("paths" not in d, "paths require patch mode")
    validate_seeds(d.get("seeds", []), limits, mode == "patch")
    return limits


def insert(s, c, seed, parent=None, paths=(), base=None):
    role = seed["role"]
    oid = base or c["base_oid"]
    key = encode([oid, role, normalized(seed["question"])])
    if s.rows("SELECT 1 FROM tasks WHERE campaign=? AND dedupe_key=?", c["id"], key):
        raise ValueError("duplicate question")
    seq = s.sql("""INSERT INTO tasks(campaign,seed,parent,depth,role,question,acceptance,
                   inputs,dedupe_key,priority,base_oid,scope,state)
                   VALUES (?,?,?,?,?,?,?,?,?,?,?,?,'queued')""",
                c["id"], seed.get("key"), parent and parent["id"], parent["depth"]+1 if parent else 0,
                role, seed["question"], encode(seed["accept"]), encode(seed.get("inputs", [])),
                key, seed.get("priority", 50), oid, encode(paths)).lastrowid
    tid = f"T{seq:03d}"
    s.sql("UPDATE tasks SET id=? WHERE seq=?", tid, seq)
    s.event(c["id"], "queued", tid)
    return tid


def seeds(s, c, items):
    paths = parse(c["definition"]).get("paths", [])
    ids = {seed["key"]: insert(s, c, seed, paths=paths if seed["role"] == "implement" else [])
           for seed in items}
    for seed in items:
        for key in seed.get("depends_on", []):
            s.sql("INSERT INTO dependencies VALUES(?,?,1,NULL)", ids[seed["key"]], ids[key])


def add(s, d):
    limits = validate(d)
    cid = d["id"]
    digest = sha(encode(d).encode())
    oid = git(s.root, "rev-parse", "--verify", "--end-of-options", d.get("base", "HEAD")+"^{commit}")
    status = git(s.root, "status", "--porcelain")
    branch = git(s.root, "branch", "--show-current")
    with s.write():
        existing = s.rows("SELECT hash FROM campaigns WHERE id=?", cid)
        if existing:
            if existing[0]["hash"] != digest:
                raise Conflict("conflicting campaign ID")
            return cid
        s.sql("""INSERT INTO campaigns(id,definition,hash,base_oid,branch,original_status,policy,
                 limits,created) VALUES(?,?,?,?,?,?,?,?,?)""", cid, encode(d), digest, oid, branch,
              status, d.get("autonomy", "investigate"), encode(limits), utc())
        s.event(cid, "imported", base=oid, dirty=bool(status))
        seeds(s, s.campaign(cid), d.get("seeds", []))
    return cid


def packet(s, t, data, reason, aid, state="inbox"):
    body = encode(dict(task=t["id"], revision=t["revision"], question=t["question"],
                       base=t["base_oid"], evidence=data, reason=reason))
    s.sql("UPDATE tasks SET packet=?,digest=? WHERE id=?", body, sha(body.encode()), t["id"])
    s.transition(t["id"], state, reason, aid)


def decide(s, tid, action, revision, note, digest=None):
    string(note, 16000)
    with s.write():
        t = s.task(tid)
        if (t["state"] != "inbox" or t["stale"] or t["revision"] != revision or
                (digest is not None and digest != t["digest"])):
            raise Conflict("stale decision")
        s.event(t["campaign"], "decision", tid, action=action, revision=revision,
                digest=t["digest"], note=note, author=getpass.getuser())
        if action == "defer":
            return
        s.sql("INSERT INTO decisions VALUES(?,?,?,?,?,?,?)", tid, revision, t["digest"],
              action, getpass.getuser(), note, utc())
        if action == "revise":
            s.sql("UPDATE tasks SET revision=revision+1,packet=NULL,digest=NULL WHERE id=?", tid)
            s.transition(tid, "queued", note)
        else:
            s.transition(tid, {"accept":"accepted", "reject":"rejected"}[action], note)


def prerequisite(s, t, parent):
    s.sql("INSERT INTO dependencies VALUES(?,?,?,?)", t, parent["id"],
          parent["revision"], parent["digest"])


def admit(s, t, proposal, paths=()):
    cid = t["campaign"]
    c = s.campaign(cid)
    limits = parse(c["limits"])
    require(t["state"] == "accepted" and not t["stale"], "unaccepted premise")
    require(proposal["role"] in ("research", "experiment") or
            (proposal["role"] == "implement" and paths), "requires authority")
    require(c["calls_reserved"] < limits["calls"], "call limit")
    require(t["depth"] < limits["max_depth"], "depth limit")
    require(s.one("SELECT COUNT(*) n FROM tasks WHERE parent=?", t["id"])["n"] <
            limits["max_children"], "fan-out limit")
    require(s.one("SELECT COUNT(*) n FROM tasks WHERE campaign=? AND role!='planner'", cid)["n"]
            < limits["max_tasks"], "task limit")
    child = insert(s, c, dict(proposal, priority=t["priority"]-1), t, paths,
                   t["candidate_oid"] or t["base_oid"])
    prerequisite(s, child, t)
    return child


def suggestions(s, t, aid, items):
    for proposal in items:
        try:
            child = admit(s, t, proposal)
            why = "admitted"
        except ValueError as exc:
            child, why = None, str(exc)
        s.sql("INSERT INTO suggestions VALUES(?,?,?,?)", aid, encode(proposal), why, child)
        s.event(t["campaign"], "suggestion", t["id"], aid, child=child, reason=why)


def evaluate(s, t, aid, work, critic=None):
    r = work["result"]
    data = dict(author=work, critic=critic)
    reason = "local to stated scope"
    if r["outcome"] in ("blocked", "partial") or r["question_for_owner"]:
        reason = r["question_for_owner"] or r["outcome"]
    elif not critic:
        s.transition(t["id"], "awaiting_critic", aid=aid)
        return
    elif critic["result"]["verdict"] != "pass" or critic["result"]["unresolved"]:
        reason = "critic objections"
    elif t["role"] not in ("research", "experiment") or any(
            x["kind"] != "computation" for x in r["claims"]):
        reason = "human assessment required"
    elif not r["claims"] or not r["reproduction"]:
        reason = "insufficient evidence"
    elif any(p["role"] not in ("research", "experiment") for p in r["followups"]):
        reason = "request for authority"
    auto = reason == "local to stated scope"
    packet(s, t, data, reason, aid, "accepted" if auto else "inbox")
    if auto:
        suggestions(s, s.task(t["id"]), work["id"], r["followups"])
