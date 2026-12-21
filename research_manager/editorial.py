"""Read-only comparisons of the campaign's verified case studies."""

import re

from . import evidence, integrate, policy
from .store import Conflict, git, parse

STUDY = re.compile(r"docs/studies/[0-9]{2}-[a-z0-9-]+\.md")

GUIDE = """
You are the editorial reviewer. Read every study in inputs at the pinned oid.
List the exact paths you actually read in reviewed. Compare across the collection,
giving particular attention to changed_studies. Return at most four substantive
findings, or [] if none. Each requires passages in at least two distinct inputs.
For each reference, copy an exact, distinctive substring from ONE line of raw
Markdown, including any markup, with no ellipses added. It must identify a unique
line in that study. Use the exact repository path. Do not supply line numbers.

Look for terminology that shifts meaning without explanation, interpretations
that appear to contradict each other under the same assumptions, or a specific
opportunity for synthesis that changes what a reader learns from the cases.
Where two studies report a sequence of results without explaining the connection,
use a synthesis finding to name the missing inference and show how the evidence
could motivate it. Cite the actual passages. A short sentence alone is no defect.
Distinguish witnesses, translations, editorial glosses, initial grants and finite
results. Check differences in speaker, scope, source and counterfactual assumptions
before alleging a contradiction. Preserve deliberate disagreements. Explain the
consequence for readers and recommend a precise clarification or cross-reference
in scholarly prose. Avoid style checklists and generic requests for more research.
Only report observations. Do not edit, settle historical questions, approve changes,
propose worker tasks or launch other agents.
"""


def studies(s, cid, oid, since):
    """Only exact article versions that a current verified patch actually changed."""
    candidates = {}
    for t in s.sql(
        """SELECT t.*,e.payload,e.seq AS landed FROM events e JOIN tasks t ON t.id=e.task
           WHERE e.campaign=? AND e.kind='integrated' AND t.campaign=e.campaign
           AND t.role='implement' AND t.state='accepted' AND NOT t.stale
           AND (t.scope LIKE '%"docs"%' OR t.scope LIKE '%"docs/studies%')
           ORDER BY e.seq DESC""",
        cid,
    ):
        # Stop before opening old packets or reading Git on an uneventful tick.
        if t["landed"] <= since and not candidates:
            return {}
        event = parse(t["payload"])
        if not integrate.current_verified_patch(t, event):
            continue
        try:
            author = policy.checked_packet(t)["evidence"]["author"]
        except Conflict:
            # A damaged packet cannot supply evidence for a comparison.
            continue
        for path in author["changed"]:
            if STUDY.fullmatch(path):
                candidates.setdefault(path, event["commit"])
    if len(candidates) < 2:
        return {}
    # Compare against the integrated tree, even when a later checkpoint touched
    # a study. Ask Git for all prior object IDs in a single process.
    tree = evidence.tracked(s.root, oid)
    specs = "".join(f"{commit}:{path}\n" for path, commit in candidates.items())
    blobs = git(s.root, "cat-file", "--batch-check=%(objectname)", data=specs.encode())
    return {
        path: blob
        for path, blob in zip(candidates, blobs.splitlines(), strict=True)
        if path in tree and tree[path][1] == blob
    }


def schedule(s, c, now, minutes):
    """The scheduler already reserved critic capacity and checked campaign limits."""
    if not minutes:
        return
    cid = c["id"]
    last = s.rows(
        """SELECT seq,payload FROM events WHERE campaign=? AND kind='editorial_round'
           ORDER BY seq DESC LIMIT 1""",
        cid,
    )
    previous = parse(last[0]["payload"]) if last else {}
    if last and now < previous["started"] + minutes * 60:
        return
    if s.rows("SELECT 1 FROM tasks WHERE campaign=? AND role='planner' AND state='running'", cid):
        return
    oid = integrate.campaign_tip(s, c)
    current = studies(s, cid, oid, last[0]["seq"] if last else 0)
    old = previous.get("studies", {})
    changed = sorted(path for path in current if current[path] != old.get(path))
    if len(current) < 2 or not changed:
        return
    task = {
        "role": "planner",
        "question": f"Compare verified case studies after {c['calls_reserved']} calls.",
        "inputs": sorted(current),
        "accept": ["Compare the arguments and ground each recommendation in distinct studies."],
    }
    tid = policy.insert(s, c, task)
    s.event(
        cid,
        "editorial_round",
        tid,
        started=now,
        minutes=minutes,
        base=oid,
        studies=current,
        changed=changed,
    )
    return s.task(tid)


def assignment(s, tid):
    return parse(
        s.one("SELECT payload FROM events WHERE task=? AND kind='editorial_round'", tid)["payload"]
    )


def reference(s, studies, lines, ref):
    path, quote = ref["path"], ref["quote"]
    policy.require(path in studies, "unassigned study")
    if path not in lines:
        raw = git(s.root, "cat-file", "blob", studies[path], raw=True)
        lines[path] = raw.decode().split("\n")
    matches = [i for i, line in enumerate(lines[path], 1) if quote in line]
    policy.require(len(matches) == 1, "quotation missing or ambiguous")
    return dict(ref, line=matches[0])


def record(s, c, a, result):
    """Check the original reading list, even if another worker has since landed."""
    tid, aid = a["task"], a["id"]
    offer = assignment(s, tid)
    assigned = offer["studies"]
    complete = offer["base"] == a["base_oid"] and sorted(result["reviewed"]) == sorted(assigned)
    findings, excluded, lines = [], [], {}
    for number, item in enumerate(result["findings"], 1):
        try:
            policy.require(complete, "incomplete reading list")
            refs = [reference(s, assigned, lines, ref) for ref in item["references"]]
            policy.require(len({r["path"] for r in refs}) >= 2, "requires distinct studies")
            findings.append(dict(item, references=refs))
        except ValueError as exc:
            excluded.append({"finding": number, "reason": str(exc)})
    s.event(
        c["id"],
        "editorial_report",
        tid,
        aid,
        complete=complete,
        findings=findings,
        excluded=excluded,
    )
    reason = f"editorial review recorded · {len(findings)} findings · {len(excluded)} excluded"
    if not complete:
        reason = "editorial review incomplete"
    s.transition(tid, "accepted", reason, aid)


def reports(s, cid, history=False):
    s.campaign(cid)
    rows = s.rows(
        """SELECT e.task,e.utc,e.payload,t.state,r.payload AS result
           FROM events e JOIN tasks t ON t.id=e.task
           LEFT JOIN events r ON r.task=e.task AND r.kind='editorial_report'
           WHERE e.campaign=? AND e.kind='editorial_round' ORDER BY e.seq DESC LIMIT ?""",
        cid,
        -1 if history else 1,
    )
    return [
        dict(
            task=r["task"],
            utc=r["utc"],
            state=r["state"],
            **parse(r["payload"]),
            report=parse(r["result"]) if r["result"] else None,
        )
        for r in rows
    ]


def render(rows):
    if not rows:
        return "No editorial reviews scheduled yet."
    lines = []
    for row in rows:
        report = row["report"]
        lines.append(
            f"{row['task']} · {row['utc']} · {len(row['studies'])} studies · {row['base']}"
        )
        if report is None:
            lines.append(f"Review {row['state']}")
            continue
        if not report["complete"]:
            lines.append("Incomplete review · reading list mismatch")
        lines.append(f"{len(report['findings'])} findings · {len(report['excluded'])} excluded")
        for item in report["findings"]:
            lines.append(f"  {item['kind']} · {item['observation']}")
            for ref in item["references"]:
                lines.append(f"    {ref['path']}:{ref['line']}  “{ref['quote']}”")
            lines.append(f"  Recommendation · {item['recommendation']}")
        for item in report["excluded"]:
            lines.append(f"  Excluded finding {item['finding']} · {item['reason']}")
    return integrate.display("\n".join(lines))
