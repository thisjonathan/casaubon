"""Write a self-contained, step-by-step replay of a recorded dialogue."""
from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import dataclass, field
from html import escape
from itertools import pairwise
import os
from pathlib import Path
import re

from .dialogue import Proof, Session, Speaker, close, flip
from .registry import DOCS, get_case


@dataclass
class Answer:
    sample: tuple
    proofs: tuple[Proof, ...]


@dataclass
class Step:
    line: int
    text: str
    reply: list[str]
    answers: list[Answer]
    shared: tuple[str, ...]
    voices: dict[str, Speaker]
    depth: int


@dataclass
class _Recorder(Session):
    answers: list[Answer] = field(default_factory=list)

    def judge(self, people, p, *, detail=True):
        # Capture local origins while this judgment's grants are still active.
        # A later clash on this very line may already have different grants.
        reply = super().judge(people, p, detail=detail)
        known = close(*self.context(people))
        proofs = tuple(known[q] for q in (p, flip(p)) if q in known)
        self.answers.append(Answer(self.samples[-1], proofs))
        return reply


def trace(lines, label="session"):
    session = _Recorder(label=label)
    steps = []
    for text in lines:
        session.answers = []
        try:
            reply = session.turn(text)
        except ValueError as error:
            raise ValueError(f"{label}:{session.line} {error}") from error
        steps.append(Step(session.line, text, reply, session.answers, session.books,
                          deepcopy(session.voices), len(session.stack)))
    if session.stack:
        raise ValueError(f"{label} has unclosed suppositions")
    return steps


def _pre(lines):
    return "<pre>" + escape("\n".join(lines)) + "</pre>"


def _disclosure(label, content, printing):
    if printing:
        return f"<h3>{label}</h3>{content}"
    return f"<details><summary>{label}</summary>{content}</details>"


_TURN_NOTE = "<p>Premises marked with a turn number are hypothetical.</p>"


_TRIAL_NOTE = ("<p>Trial claims are hypothetical even at depth zero. "
               "Speaker names do not establish historical attribution.</p>")


def _uses_turn(lines):
    # Session.turn supplies the requested rule only as flattened Proof.lines().
    return any(re.fullmatch(r"[A-Za-z][A-Za-z0-9]*, turn [0-9]+", line.partition("  ←  ")[2])
               for line in lines)


def _response(step, *, printing=False):
    if not step.reply:
        return '<p class="note">Comment</p>' if step.text.strip() else '<p>Blank line</p>'
    first = step.reply[0]
    if not step.answers:
        tag, _, message = first.partition("  ")
        if tag in {"REPORTED", "AMBIGUOUS", "ILL-TYPED", "BLOCKED"}:
            return f'<p class="notice"><b>{escape(tag)}</b> {escape(message)}</p>'
        return f"<p>{escape(first)}</p>"

    parts = []
    # The requested rule can use different premises from closure's first proof.
    requested = step.reply[1:-1] if first.startswith("APPLIES ") else []
    uses_turn = not printing and (
        _uses_turn(requested) or any(_uses_turn(proof.lines())
                                     for answer in step.answers for proof in answer.proofs)
    )
    if uses_turn:
        parts.append(_TURN_NOTE)
    if requested:
        parts.append(_disclosure(f"{escape(first)} · requested rule",
                                 _pre(requested), printing))
    committing = first.startswith("BEFORE COMMITMENT ")
    for index, answer in enumerate(step.answers):
        _, _, claim, verdict, _ = answer.sample
        if committing:
            phase = "NEW CLASH AFTER COMMITMENT" if index else "BEFORE COMMITMENT"
            parts.append(f'<h3>{phase}</h3>')
        parts.append(f'<p class="result"><strong>{escape(verdict.upper())}</strong> '
                     f'<code>{escape(claim)}</code></p>')
        for proof in answer.proofs:
            label = "As asked" if proof.claim == claim else "Opposite"
            parts.append(f'<h4>{label}</h4>' + _pre(proof.lines()))
        if not answer.proofs:
            parts.append("<p>Neither sign follows in this fragment.</p>")
        if committing and not index:
            parts.append(f"<p>Hypothetical local commitment · <code>{escape(claim)}</code></p>")
    # A new commitment is hypothetical even when its prior judgment is OPEN.
    if not printing and (committing or uses_turn):
        parts.append(_TRIAL_NOTE)
    return "".join(parts)


def _books(books, *, printing=False, excerpts=False):
    if not books:
        return "none"
    links = {}
    if excerpts:
        from .supports import _excerpt_index
        links = _excerpt_index(books)
    rows = []
    for key in books:
        doc = DOCS[key]
        grants = []
        for claim, anchor in doc.claims.items():
            refs = "".join(
                f'<br/><small>Catalog · {escape(ref["id"])} ({escape(ref["language"])})'
                f' · {escape(ref["locator"])}</small>'
                for ref in links.get((key, claim), ())
            )
            grants.append(f"<li><code>{escape(claim)}</code> · {escape(anchor)}{refs}</li>")
        rows.append(_disclosure(f"{escape(key)} · {escape(doc.title)}",
                                f"<p>Direct signed grants</p><ul>{''.join(grants)}</ul>", printing))
    return "".join(rows)


def _change(label, before, after):
    return f"<li>{escape(label)} · {escape(before or 'none')} → {escape(after or 'none')}</li>"


def _evidence(shared, voice):
    return close(shared + voice.books, voice.claims)


def _local_changes(old, new):
    before, after = old or Speaker(), new or Speaker()
    changes = []
    if old is None:
        changes.append("<li>Speaker declared</li>")
    if before.books != after.books:
        changes.append(_change("Supplementary documents", ", ".join(before.books),
                               ", ".join(after.books)))
    for label, prior, current in (("Reading", before.lexicon, after.lexicon),
                                  ("Commitment", before.claims, after.claims)):
        for key in prior | current:
            if prior.get(key) != current.get(key):
                changes.append(_change(f"{label} {key}", prior.get(key), current.get(key)))

    return changes


def _changes(old_shared, shared, old, new):
    before, after = old or Speaker(), new or Speaker()
    changes = _local_changes(old, new)
    # Compare whole first proofs. Even when the last rule is unchanged,
    # a premise may now come from a different document or turn.
    proofs = []
    # At entry and exit isolate the local contribution against the
    # shared documents in force while the speaker exists.
    if old is None:
        old_shared = shared
    if new is None:
        shared = old_shared
    if old_shared != shared or before.books != after.books or before.claims != after.claims:
        left = _evidence(old_shared, before)
        right = _evidence(shared, after)
        for claim in left | right:
            if left.get(claim) == right.get(claim):
                continue
            if claim in left:
                label = "Before" if claim in right else "Before only"
                proofs.append(f"<b>{label}</b>" + _pre(left[claim].lines()))
            if claim in right:
                label = "After" if claim in left else "After only"
                proofs.append(f"<b>{label}</b>" + _pre(right[claim].lines()))
    if not changes and not proofs:
        return '<p class="quiet">No local changes.</p>'
    rows = "<ul>" + "".join(changes) + "</ul>" if changes else ""
    # A withdrawn premise may survive only in the comparison.
    if before.claims != after.claims or (proofs and (before.claims or after.claims)):
        rows += _TURN_NOTE
    if proofs:
        rows += ("<details><summary>Evidence changed · first proofs</summary>"
                 + "".join(proofs) + "</details>")
    return '<div class="changes"><b>Changes on this line</b>' + rows + "</div>"


def _claims_label(voice):
    return "Local claims (hypothetical)" if voice.claims else "Local claims"


def _state(step, previous):
    # A standalone article may have no predecessor to compare with.
    compare = previous is not None or step.line == 1
    old_shared = previous.shared if previous else ()
    old_voices = previous.voices if previous else {}
    rows = ["<h3>Shared documents</h3>"]
    if compare and old_shared != step.shared:
        rows.append("<ul>" + _change("Shared", ", ".join(old_shared),
                                     ", ".join(step.shared)) + "</ul>")
    rows.append(_books(step.shared))
    if not step.voices:
        rows.append("<p>No speakers in scope.</p>")
    for name, speaker in step.voices.items():
        readings = ", ".join(f"{k} = {v}" for k, v in speaker.lexicon.items())
        claims = "".join(f"<li><code>{escape(p)}</code> · {escape(who)}</li>"
                         for p, who in speaker.claims.items())
        local = f"<ul>{claims}</ul>" if claims else "none"
        changes = _changes(old_shared, step.shared, old_voices.get(name), speaker) if compare else ""
        rows.append(f'<section><h3>Speaker <span class="speaker-id">{escape(name)}</span></h3>'
                    f'{changes}<b>Supplementary documents</b> {_books(speaker.books)}'
                    f'<p><b>Readings</b> {escape(readings) or "none"}</p>'
                    f'<b>{_claims_label(speaker)}</b> {local}</section>')
    for name, speaker in old_voices.items():
        if name not in step.voices:
            rows.append(f'<div class="departed"><h3>Speaker {escape(name)} left scope</h3>'
                        + _changes(old_shared, step.shared, speaker, None) + "</div>")
    return "".join(rows)


def article(step, previous=None):
    return f"""<article id="line-{step.line}">
<div class="move">
<div class="meta">Line {step.line} · Scope depth {step.depth}</div>
<h2><code>{escape(step.text) or "—"}</code></h2>
{_response(step)}
</div>
<aside><div class="meta">After this line</div>{_state(step, previous)}</aside>
</article>"""


_STYLE = """
* {box-sizing:border-box}
body {margin:auto; max-width:68rem; padding:clamp(.8rem,3vw,2rem);
      background:#f6f4ee; color:#192e37; font:1rem/1.5 system-ui,sans-serif;
      overflow-wrap:anywhere}
h1 {font:normal clamp(1.55rem,4vw,2.35rem)/1.15 Georgia,serif; margin:.4em 0 .75em}
h2 {font-size:1.18rem; margin:.6em 0; white-space:pre-wrap}
.meta,h3,h4 {font:bold .8rem/1.5 system-ui,sans-serif; letter-spacing:.07em;
             text-transform:uppercase; color:#236358}
.speaker-id {text-transform:none}
.departed h3 {text-transform:none}
h3,h4,p {margin:.8rem 0 .35rem}
nav {display:flex; align-items:center; gap:.6rem; flex-wrap:wrap; margin-bottom:1rem}
button,select {font:inherit; font-weight:600; color:white; background:#155950;
               border:1px solid #155950; border-radius:.4rem; padding:.55em .85em;
               min-height:44px; cursor:pointer}
button[aria-disabled=true] {background:#e2e7e4; color:#495955; border-color:#c3ccc7}
nav label {display:flex; align-items:center; gap:.5rem; max-width:100%}
select {min-width:0; color:#192e37; background:white}
nav a {color:#155950; padding:.55rem .25rem}
:focus-visible {outline:3px solid #a64112; outline-offset:3px}
article {display:grid; grid-template-columns:3fr 2fr; background:white;
         border:1px solid #d4dcd7; border-radius:.6rem; margin-bottom:1rem}
.move,aside {min-width:0; padding:clamp(1rem,2.6vw,1.6rem)}
aside {background:#e8efeb; font-size:.94rem; border-radius:.6rem}
section,.departed {border-top:1px solid #becfc8; margin-top:1rem}
.changes {background:white; padding:.75rem; border-radius:.4rem; margin:.5rem 0 .9rem}
.quiet {color:#425760; margin:.3rem 0 .8rem}
summary {cursor:pointer; padding:.4rem 0; color:#174f50}
ul {padding-left:1.25rem; margin:.4rem 0}
code,pre {font-family:ui-monospace,monospace}
pre {white-space:pre-wrap; font-size:.91rem; background:#f4f6f6;
     border-left:3px solid #52897c; padding:.75rem; margin:.3rem 0 1rem}
strong,.notice b {display:inline-block; background:#155950; color:white;
                  font-size:.85rem; padding:.2rem .55rem; border-radius:.3rem}
.notice b {background:#853e17}
footer {font-size:.91rem; color:#425760}
[hidden] {display:none}
@media(max-width:44rem) {
  article {grid-template-columns:100%}
  nav {gap:.45rem; font-size:.93rem}
  button,select {padding:.45rem}
}
"""

_SCRIPT = """
const pages = document.querySelectorAll('article');
const jump = document.getElementById('jump');
const prev = document.getElementById('previous');
const next = document.getElementById('next');
const speaker = document.getElementById('speaker');
const link = document.getElementById('permalink');
function inspect() {
  const page = pages[jump.selectedIndex];
  for (const section of page.querySelectorAll('section')) {
    section.hidden = !!speaker.value &&
      section.querySelector('.speaker-id').textContent !== speaker.value;
  }
  for (const row of page.querySelectorAll('.departed')) row.hidden = !!speaker.value;
}
speaker.onchange = inspect;
function show(i, update = true) {
  if (i < 0 || i >= pages.length) return;
  pages.forEach((page, index) => page.hidden = index !== i);
  jump.selectedIndex = i;
  prev.setAttribute('aria-disabled', i === 0);
  next.setAttribute('aria-disabled', i === pages.length - 1);
  const selected = speaker.value;
  speaker.replaceChildren(new Option('All speakers', ''));
  for (const name of pages[i].querySelectorAll('.speaker-id')) {
    speaker.add(new Option(name.textContent, name.textContent));
  }
  speaker.value = selected;
  if (speaker.selectedIndex < 0) speaker.selectedIndex = 0;
  inspect();
  const fragment = '#' + pages[i].id;
  link.setAttribute('href', fragment);
  if (update && location.hash !== fragment) history.replaceState(null, '', fragment);
}
prev.onclick = () => show(jump.selectedIndex - 1);
next.onclick = () => show(jump.selectedIndex + 1);
jump.onchange = () => show(jump.selectedIndex);
// Some native menus scroll the page or open a popup on these keys.
function navigate(event) {
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  const menu = event.currentTarget;
  const i = menu.selectedIndex;
  const targets = {ArrowDown: i + 1, ArrowUp: i - 1, Home: 0, End: menu.length - 1};
  if (Object.hasOwn(targets, event.key)) {
    event.preventDefault();
    const target = targets[event.key];
    if (target < 0 || target >= menu.length) return;
    menu.selectedIndex = target;
    menu.onchange();
  }
}
jump.onkeydown = speaker.onkeydown = navigate;
function fromHash() {
  const index = Array.from(pages).findIndex(page => '#' + page.id === location.hash);
  show(Math.max(0, index), false);
  // Let native fragment navigation finish before restoring keyboard access.
  if (index >= 0) requestAnimationFrame(() => jump.focus());
}
if (pages.length) {
  document.querySelector('nav').hidden = false;
  fromHash();
  window.addEventListener('hashchange', fromHash);
}
"""


def render(name, question, steps):
    options = "".join(f"<option>{s.line}</option>" for s in steps)
    pages = "\n".join(article(s, steps[i - 1] if i else None) for i, s in enumerate(steps))
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(name)} · {escape(question)}</title><style>{_STYLE}</style></head>
<body><header><div class="meta">Casaubon · {escape(name)}</div>
<h1>{escape(question)}</h1></header>
<nav hidden aria-label="Transcript">
<button id="previous">Previous</button>
<button id="next">Next</button>
<label>Line <select id="jump">{options}</select> of {len(steps)}</label>
<label>Speaker <select id="speaker"></select></label>
<a id="permalink" href="#line-1">Link to line</a>
</nav>
<main aria-live="polite">{pages or "<p>Empty transcript.</p>"}</main>
<footer>Each proof starts with its conclusion. Indented lines give its premises.
A leading ! marks a signed denial. OPEN applies only to these grants and rules.
An &amp; pools speakers for one question.</footer>
<script>{_SCRIPT}</script></body></html>
"""


_PRINT_STYLE = """
body {max-width:50rem; background:white}
a {color:#155950; display:inline-block; padding:.6rem 0}
article,section {display:block; border:0; border-top:1px solid #87a099;
                 border-radius:0; margin:1rem 0; padding-top:.8rem}
h2,h3,h4,p {margin:.35em 0}
article h2 {font-size:1.05rem}
h3 {text-transform:none; font-size:1rem; letter-spacing:normal}
#initial,#evidence {border-top:3px solid #155950}
@media print {
  body {max-width:none; padding:0; color:black; font-size:10pt}
  a {display:none}
  h1 {font-size:17pt}
  h2,h3,h4,.meta {break-after:avoid; color:black}
  article,pre,li,.result {break-inside:avoid}
  pre {font-size:9pt; padding:.3em; margin:.2em 0}
  strong,.notice b {background:white; color:black; border:1px solid}
}
"""


def _depth(step):
    return f"Scope depth {step.depth}" + (" · Hypothetical" if step.depth else "")


def _context(step):
    shared = escape(", ".join(step.shared) or "none")
    rows = [f"<p>{_depth(step)} · Shared documents · {shared}</p>"]
    if any(voice.claims for voice in step.voices.values()):
        rows.append(_TRIAL_NOTE)
    if not step.voices:
        rows.append("<p>No speakers in scope.</p>")
    for name, voice in step.voices.items():
        books = ", ".join(voice.books) or "none"
        readings = ", ".join(f"{k} = {v}" for k, v in voice.lexicon.items()) or "none"
        claims = ", ".join(f"{p} ({who})" for p, who in voice.claims.items()) or "none"
        rows.append(f"<h3>Speaker {escape(name)}</h3>"
                    f"<p>Supplementary documents · {escape(books)}<br/>"
                    f"Readings · {escape(readings)}<br/>{_claims_label(voice)} · {escape(claims)}</p>")
    return "".join(rows)


def _print_move(previous, step):
    changes = []
    if previous.shared != step.shared:
        changes.append("<ul>" + _change("Shared", ", ".join(previous.shared),
                                         ", ".join(step.shared)) + "</ul>")
    for name in previous.voices | step.voices:
        old, new = previous.voices.get(name), step.voices.get(name)
        items = _local_changes(old, new)
        if new is None:
            items.insert(0, "<li>Speaker left scope</li>")
        if items:
            changes.append(f"<h3>Speaker {escape(name)}</h3><ul>{''.join(items)}</ul>")
    return (f'<article id="line-{step.line}">'
            f'<div class="meta">Line {step.line} · {_depth(step)}</div>'
            f'<h2><code>{escape(step.text) or "—"}</code></h2>'
            + _response(step, printing=True) + "".join(changes) + "</article>")


def _print_range(name, question, steps, first, last, *, excerpts=False):
    if not 1 <= first <= last <= len(steps):
        raise ValueError(f"expected 1 <= FIRST <= LAST <= {len(steps)}")
    initial = steps[first - 2] if first > 1 else Step(0, "", [], [], (), {}, 0)
    snapshots = [initial, *steps[first - 1:last]]
    moves = "".join(_print_move(before, after) for before, after in pairwise(snapshots))
    # Keep withdrawn documents in the key without adding them to the final context.
    books = {}
    for step in snapshots:
        books.update(dict.fromkeys(step.shared))
        for voice in step.voices.values():
            books.update(dict.fromkeys(voice.books))
    title = f"{escape(name)} · Lines {first}–{last}"
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {escape(question)}</title><style>{_STYLE}{_PRINT_STYLE}</style></head>
<body><header><div class="meta">Casaubon · {title}</div>
<h1>{escape(question)}</h1><a href="#evidence">Jump to evidence key</a></header>
<main><section id="initial"><h2>Initial context · before line {first}</h2>{_context(initial)}</section>
{moves}
<section id="evidence"><h2>Evidence key · after line {last}</h2>{_context(snapshots[-1])}
<p>Local commitments test hypothetical premises. Scope depth counts open suppositions.
An &amp; pools speakers for one question. Readings resolve phrases for future moves.</p>
<p>Each proof shows the conclusion first, then indented premises. A turn marks a local
origin, a document and passage mark a direct grant, and a rule marks an inference.
! is signed denial. OPEN means neither sign follows in this fragment.
Agda checks emitted judgment contexts only.</p>
<h2>Document mappings across the range</h2>
<p>Includes initial and withdrawn documents. The final context above lists those still active.</p>
{_books(books, printing=True, excerpts=excerpts)}
<a href="#initial">Back to initial context</a></section></main></body></html>
"""


def _write_page(path, page):
    # A failed exclusive open gives us no file to clean up.
    stream = path.open("x", encoding="utf-8", newline="\n")
    created = None
    write_error = None
    try:
        with stream as output:
            created = os.fstat(output.fileno())
            try:
                written = output.write(page)
                if written != len(page):
                    raise OSError(f"short write ({written} of {len(page)} characters)")
            except (OSError, ValueError) as error:
                # Closing a buffered stream can fail again while flushing.
                write_error = error
                raise
    except (OSError, ValueError) as error:
        detail = str(error)
        if write_error is not None and error is not write_error:
            detail = f"{write_error} (close failed: {error})"
        try:
            # A replacement at this name belongs to someone else.
            if created is not None and os.path.samestat(created, path.lstat()):
                path.unlink()
        except FileNotFoundError:
            pass
        except OSError as cleanup:
            raise OSError(f"{path}: {detail} (cleanup failed: {cleanup})") from error
        raise OSError(f"{path}: {detail}") from error


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", metavar="CASE", help="case number or slug")
    parser.add_argument("--print-range", nargs=2, type=int, metavar=("FIRST", "LAST"),
                        help="printable excerpt by inclusive physical line numbers (from 1)")
    parser.add_argument("--excerpts", action="store_true",
                        help="show local catalog IDs and locators for direct grants in --print-range")
    parser.add_argument("--output", required=True, type=Path, metavar="FILE")
    args = parser.parse_args(argv)
    if args.excerpts and not args.print_range:
        parser.error("--excerpts requires --print-range")
    try:
        case = get_case(args.case)
        lines = case.path.read_text(encoding="utf-8").splitlines()
        steps = trace(lines, case.name + "/dialogue.txt")
        if args.print_range:
            page = _print_range(case.name, case.question, steps, *args.print_range,
                                excerpts=args.excerpts)
        else:
            page = render(case.name, case.question, steps)
        _write_page(args.output, page)
    except (ValueError, OSError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
