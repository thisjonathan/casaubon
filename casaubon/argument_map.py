"""Write a self-contained HTML argument map for a signed formula."""
import argparse
from collections import defaultdict
from html import escape
import os
from pathlib import Path
from secrets import token_hex

from . import catalog
from .corpus import DOCS, RULES
from .dialogue import documents, flip, status, typed
from .provenance import build_graph
from .sensitivity import _selection
from .supports import _omissions


_DEFAULT = 64
_MAX = 256

_STYLE = """
* {box-sizing:border-box}
body {margin:auto; max-width:82rem; padding:clamp(.75rem,3vw,3rem);
      background:#f6f4ee; color:#202f39; font:1rem/1.5 system-ui,sans-serif;
      overflow-wrap:anywhere}
h1,h2,p {margin:.45rem 0}
h1,h2 {font-family:Georgia,serif; line-height:1.2}
h1 {font-size:clamp(1.55rem,4vw,2.5rem)}
header {max-width:72ch}
nav {display:flex; flex-wrap:wrap; gap:.6rem; margin:1rem 0}
a,section {color:var(--ink); background:white; border-top:.35rem solid}
a {padding:.4rem .8rem; font-weight:bold}
.query {--ink:#075e5b; --tint:#e3f3ef}
.opposite {--ink:#843c24; --tint:#fbece3}
main {display:grid; gap:1rem; align-items:start}
@media(min-width:56rem) {main {grid-template-columns:repeat(2,minmax(0,1fr))}}
section {min-width:0; padding:clamp(.6rem,1.5vw,1.3rem); border-radius:.35rem}
.tree {color:#202f39}
.claim {background:var(--tint); padding:.45rem; color:var(--ink)}
.branch {margin:.6rem 0; padding-left:.75rem; border-left:2px solid #a3b1b6}
summary {cursor:pointer; padding:.35rem 0; font-weight:650; color:var(--ink)}
summary:hover {text-decoration:underline}
:focus-visible {outline:3px solid #174bc3; outline-offset:2px}
small {font-size:.9rem; color:#465560}
.blocked {border-left-style:dashed}
.warn {color:#853009; font-weight:bold}
aside {padding:.6rem; background:#f6f4ee; margin:.6rem 0}
aside ul {margin:.25rem 0 .6rem; padding-left:1.25rem}
q {font:1.15rem/1.5 Georgia,serif}
@media(max-width:30rem) {.branch {padding-left:.45rem}}
"""


def _surviving_graph(graph, withheld, without_rules):
    # Withdrawal cannot enable a new step. build_graph visits premises first,
    # so a permitted rule survives exactly when every premise has a ground.
    surviving = {}
    for claim, steps in graph.items():
        remaining = [step for step in steps
                     if (step.get("document"), claim) not in withheld
                     and step.get("rule") not in without_rules
                     and all(p in surviving for p in step.get("premises", ()))]
        if remaining:
            surviving[claim] = remaining
    return surviving


def _source(literal, step, passages, withheld):
    code = step["document"]
    doc = DOCS[code]
    parts = [f'<details><summary>Direct grant · {escape(code)} · {escape(step["locator"])}'
             f' · {escape(literal)}</summary><p><b>Signed grant</b> · {escape(literal)}</p>'
             f'<p>{escape(doc.title)}</p><small>Mapping · sources/{escape(doc.case)}'
             f'/case.json<br>{escape(step["url"])}</small>']
    for p in passages:
        parts.append(f'<aside><b>Transcription · {escape(p.id)} · {escape(p.language)}</b>'
                     f'<p><q lang="{escape(p.language)}">{escape(p.excerpt)}</q></p>'
                     f'<p><b>Local gloss</b> · {escape(p.gloss)}</p>'
                     f'<p><b>Editorial reading</b> · {escape(p.reading)}</p>'
                     f'<p><b>Current ground</b> · {escape(literal)}</p>')
        others = [grant for grant in p.grants if grant != literal]
        if others:
            parts.append('<b>Other editorial mappings from this excerpt</b><ul>')
            for grant in others:
                label = "Withheld · " if (code, grant) in withheld else ""
                parts.append(f'<li>{label}{escape(grant)}</li>')
            parts.append('</ul>')
        parts.append(f'<small>{escape(p.work)} · {escape(p.locator)} · {escape(p.edition)}'
                     f'<br>{escape(p.url)}</small></aside>')
    if not passages:
        parts.append('<p>No linked catalog excerpt.</p>')
    return "".join(parts) + "</details>"


def _panel(side, title, root, graph, passages, limit, withheld, without_rules):
    # Charge each occurrence before descending. Never enumerate combinations
    # of premise proofs. A failed reservation distinguishes cutoff from exact fit.
    used = 0
    truncated = False

    def reserve():
        nonlocal used, truncated
        if used == limit:
            truncated = True
            return False
        used += 1
        return True

    def claim(literal):
        verdict = status(graph, literal).upper()
        parts = [f'<p class="claim"><b>{verdict} · {escape(literal)}</b></p>']
        if literal not in graph:
            parts.append(f'<p>Missing · {escape(literal)}</p>')
        choices = graph.get(literal, ())
        for index, step in enumerate(choices, 1):
            if not reserve():
                break
            parts.append(f'<div class="branch"><small>Ground {index} of {len(choices)}</small>')
            if "document" in step:
                excerpts = passages.get((step["document"], literal), ())
                parts.append(_source(literal, step, excerpts, withheld))
            elif "local" in step:
                parts.append(f'<p><b>Hypothetical local grant</b> · {escape(literal)}'
                             f'<br>Origin · {escape(step["local"])}</p>')
            else:
                parts.append(inference(step["rule"], False))
            parts.append('</div>')
            if truncated:
                break
        # A blocked rule is diagnostic even when another route succeeds.
        if not truncated:
            for name, rule in RULES.items():
                if name in without_rules or rule.conclusion != literal:
                    continue
                if all(p in graph for p in rule.premises):
                    continue
                if not reserve():
                    break
                parts.append(f'<div class="branch blocked">{inference(name, True)}</div>')
                if truncated:
                    break
        return "".join(parts)

    def inference(name, blocked):
        rule = RULES[name]
        label = "Blocked rule" if blocked else "Rule"
        parts = [f'<details open><summary>{label} · {escape(name)}</summary>'
                 f'<p>{escape(rule.reason)}</p><small>Required premises · {len(rule.premises)}</small>']
        for premise in rule.premises:
            if not reserve():
                break
            parts.append(claim(premise))
            if truncated:
                break
        return "".join(parts) + "</details>"

    reserve()
    tree = claim(root)
    warning = '<p class="warn">TRUNCATED · Further branches omitted.</p>' if truncated else ''
    return (f'<section id="{side}" class="{side}" tabindex="-1" aria-labelledby="{side}-title">'
            f'<h2 id="{side}-title">{title}</h2><small>{used} of {limit} nodes used</small>'
            f'{warning}<div class="tree">{tree}</div></section>')


def render(query, docs=(), local=None, *, limit=_DEFAULT, omissions=(), without_rules=()):
    """Render a pooled query with 1–256 nodes per sign.

    Each (document, signed grant) tuple in omissions withholds that direct
    grant alone. Pass registered names in without_rules to withhold those
    inferences throughout the pool. Local grants and other sources remain available.
    """
    if type(limit) is not int or not 1 <= limit <= _MAX:
        raise ValueError(f"Use an integer limit from 1 to {_MAX}.")
    query = typed(query)
    docs = tuple(dict.fromkeys(docs))
    graph = build_graph(docs, local)
    omissions = _omissions(omissions, docs)
    withheld = set(omissions)
    without_rules = set(_selection(without_rules, RULES, "rule"))
    if withheld or without_rules:
        graph = _surviving_graph(graph, withheld, without_rules)
    passages = defaultdict(list)
    for passage in catalog.load():
        if passage.document in docs:
            for literal in passage.grants:
                passages[passage.document, literal].append(passage)
    heading = f"{status(graph, query).upper()} · {escape(query)}"
    pool = escape(", ".join(docs) or "none")
    assumptions = escape(", ".join(local or {}) or "none")
    trial = "".join(f"<br>Withheld direct grant · {escape(code)} · {escape(grant)}"
                    for code, grant in omissions)
    trial += "".join(f"<br>Withheld rule · {escape(name)}" for name in sorted(without_rules))
    if trial:
        trial = "<br><b>Hypothetical reading</b>" + trial
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Argument map · {heading}</title><style>{_STYLE}</style></head>
<body><header><b>CASAUBON / ARGUMENT MAP</b>
<h1>{heading}</h1>
<p>Pooled documents · {pool}<br>Hypothetical local grants · {assumptions}{trial}</p>
<p>Choose any ground. Each rule needs every premise. Dashed branches show blocked rules.
OPEN means neither sign follows in this fragment. ! marks signed denial.</p>
<small>Tab to a source or rule. Enter or Space toggles details.</small></header>
<nav aria-label="Jump to grounds"><a class="query" href="#query">Query</a>
<a class="opposite" href="#opposite">Opposite</a></nav>
<main>{_panel("query", "Query", query, graph, passages, limit, withheld, without_rules)}
{_panel("opposite", "Opposite", flip(query), graph, passages, limit, withheld, without_rules)}</main>
</body></html>"""


def _write_page(destination, page):
    # Keep the parent path intact so the OS follows symlinks before "..".
    sibling = destination.parent / f".map-{token_hex(8)}.tmp"
    fd = os.open(sibling, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        with os.fdopen(fd, "wb") as temporary:
            temporary.write(page.encode("utf-8"))
        sibling.replace(destination)
    except BaseException:
        sibling.unlink(missing_ok=True)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("docs", nargs="+", metavar="DOC", help="document keys, seven or none")
    parser.add_argument("query", help="signed formula")
    parser.add_argument("--local", action="append", default=[], help="hypothetical signed grant")
    parser.add_argument("--omit", action="append", nargs=2, default=[],
                        metavar=("DOCUMENT", "SIGNED_GRANT"),
                        help="withhold a selected document's direct grant (repeatable)")
    parser.add_argument("--without-rule", action="append", default=[], metavar="NAME",
                        help="withhold a registered inference throughout the pool (repeatable)")
    parser.add_argument("--limit", type=int, default=_DEFAULT,
                        help=f"nodes per sign, 1–{_MAX} (default {_DEFAULT})")
    # Keep the old --o abbreviation unambiguous alongside --omit.
    parser.add_argument("--output", "--o", type=Path, required=True, help="HTML file to replace")
    args = parser.parse_args(argv)
    try:
        docs = documents(" ".join(args.docs))
    except ValueError as error:
        # The shared parser suggests a flag specific to the dialogue CLI.
        message = str(error).removesuffix(" See --sources.")
        parser.error(f"{message} Run python3.12 -B -m casaubon list")
    try:
        local = {typed(p): "command line" for p in args.local}
        page = render(args.query, docs, local, limit=args.limit, omissions=map(tuple, args.omit),
                      without_rules=args.without_rule)
        _write_page(args.output, page)
    except OSError as error:
        parser.error(f"{args.output}: {error}")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
