"""Write a self-contained HTML guide to the historical collection."""

import argparse
from collections import defaultdict
from html import escape
import os
from pathlib import Path
import re
from tempfile import TemporaryDirectory

from . import catalog, dialogue, library
from .registry import CASES, DOCS


_VIEWS = {"case": "Cases", "document": "Documents",
          "transcription": "Transcriptions", "claim": "Claims"}


def _link(kind, key, label=None):
    return f'<a href="#{kind}-{escape(key)}">{escape(label or key)}</a>'


def _group(title, items, empty="None"):
    rows = "".join(f"<li>{item}</li>" for item in items)
    body = f"<ul>{rows}</ul>" if rows else f"<p>{empty}</p>"
    return f"<h3>{title}</h3>{body}"


_TOURS = (
    ("person", "Who suffered in the flesh?", "suffered(word,human)", (
        ("nestorius-passion", "Does a denial about divinity settle what happened to the Word as human?"),
        ("cyril-cross", "Read flesh as the human respect. Which two events does the mapping grant?"),
        ("leo-cross", "Identify the Son with the Word. What follows from crucifixion alone?"),
    )),
    ("nature", "Does union count natures?", "count(natures,two)", (
        ("vincent-union", "Look for union without confusion. Where would a number enter?"),
        ("chalcedon-natures", "Separate the explicit count from the four qualifications of union."),
    )),
    ("procession", "Does the Spirit proceed from the Son?", "proceeds(spirit,word)", (
        ("john-spirit", "Does naming the Father here exclude another relation?"),
        ("quicumque-spirit", "Read Father and Son distributively. Does that count principles?"),
        ("augustine-principle", "Would the count alone suffice without the reading of a joint origin?"),
    )),
)


def _tours(passages, closures):
    originals = {p.id: p for p in passages}
    links, paths = [], []
    for topic, title, claim, stops in _TOURS:
        links.append(_link("tour", topic, topic.title()))
        rows = []
        for key, prompt in stops:
            label = _link("stop", key, "#stop-" + key)
            p = originals.get(key)
            if p is None:
                body = "Unavailable · transcription missing."
            else:
                body = (
                    f'{_link("transcription", key, p.work)} · {escape(p.locator)}'
                    f'<blockquote lang="{p.language}">{escape(p.excerpt)}</blockquote>')
                if not p.document:
                    body += "Unavailable · no document mapping."
            if p and p.document:
                known = closures[p.document]
                answer = dialogue.status(known, claim).upper()
                if claim in DOCS[p.document].claims:
                    answer += " · direct"
                elif claim in known:
                    answer += " · inferred by " + known[claim].origin.partition(" · ")[0]
                body += (
                    f'<p>{escape(prompt)}</p>'
                    f'{_link("document", p.document)} · Reader ? {_link("claim", claim)}'
                    f' · <strong>{escape(answer)}</strong>')
            rows.append(f'<li id="stop-{key}" tabindex="-1">{body}<small>{label}</small></li>')
        paths.append(f'<h3 id="tour-{topic}" tabindex="-1">{topic.title()} · {escape(title)}</h3>'
                     f'<ol>{"".join(rows)}</ol>')
    return ('<aside id="tours" hidden aria-labelledby="tour-title">'
            '<h2 id="tour-title" tabindex="-1">Reading tours</h2>'
            f'<div>{" · ".join(links)}</div>'
            '<p class="instructions">Open a work for the transcription, gloss and editorial reading. '
            'Bookmark a stop with its # link. Print this view for all three outlines.</p>'
            '<p>Each answer uses one document alone. OPEN applies only to that fragment. '
            'Questions and prompts are editorial. These Python results add no Agda checks.</p>'
            + "".join(paths) + "</aside>")


def _cards(passages, closures):
    used_in = defaultdict(list)
    judgments = defaultdict(list)
    direct = defaultdict(list)
    inferred = defaultdict(list)
    excerpts = defaultdict(list)
    mapped = defaultdict(list)
    volumes = {key: library.read_book(key) for key in library.BOOKS}
    for p in passages:
        excerpts[p.document].append(_link("transcription", p.id))
        for grant in p.grants:
            mapped[grant].append(_link("transcription", p.id) + " · " + escape(p.document))

    for n, case in CASES.items():
        lines = case.path.read_text(encoding="utf-8").splitlines()
        used = set()
        turns = []
        session = dialogue.Session(label=case.name)
        for text in lines:
            try:
                reply = session.turn(text)
            except ValueError as error:
                raise ValueError(f"{case.name}:{session.line} {error}") from error
            if not text.strip():
                continue
            # Only these accepted moves introduce documents. A pop can
            # restore a selection, but it has already been counted.
            command = text.partition("#")[0].strip()
            words = command.split(None, 2)
            if command.startswith("use "):
                used.update(session.books)
            elif words[1:2] == ["uses"]:
                used.update(session.voices[words[0]].books)

            line_key = f"{n}-line-{session.line}"
            turn = f"<b>{session.line}</b> <code>{escape(text)}</code>"
            for i, (_, _, claim, verdict, _) in enumerate(session.samples):
                turn += " · " + _link("claim", claim)
                phase = ""
                if reply[0].startswith("BEFORE COMMITMENT "):
                    phase = "New clash after commitment · " if i else "Before commitment · "
                judgments[claim].append(
                    _link("case", line_key, f"{case.name} · line {session.line}") +
                    f" · {escape(text)} · {phase}{verdict.upper()}")
            session.samples.clear()
            if reply:
                turn += "<pre>" + escape("\n".join(reply)) + "</pre>"
            turns.append(f'<li id="case-{line_key}" tabindex="-1">{turn}</li>')
        if session.stack:
            raise ValueError(f"{case.name} has unclosed suppositions")
        for k in sorted(used):
            used_in[k].append(_link("case", n, case.name))
        role = "Constructed exercise" if not case.books and not used else "No new documents"
        body = _group("Defines", (_link("document", k) for k in case.books), role)
        body += _group("Selected during replay", (_link("document", k) for k in sorted(used)))
        body += (f"<p>sources/{case.name}/dialogue.txt · Starts empty. "
                 "Speaker commitments are hypothetical. &amp; pools voices for one question. "
                 "OPEN concerns only that fragment.</p>")
        body += f'<h3>Transcript and Python judgments</h3><ul>{"".join(turns)}</ul>'
        yield "case", n, f"{case.name} · {case.question}", body

    for k, doc in DOCS.items():
        source = _link("document", k)
        body = (f'<p>Defined in {_link("case", doc.case[:2], doc.case)} · '
                f'sources/{doc.case}/case.json</p><small>{escape(doc.url)}</small>')
        body += _group("Selected in", used_in[k])
        body += _group("Transcriptions", excerpts[k], "No transcription in this catalog.")
        grants, deductions = [], []
        for claim, proof in closures[k].items():
            link = _link("claim", claim)
            if claim in doc.claims:
                locator = escape(doc.claims[claim])
                direct[claim].append(source + " · " + locator)
                grants.append(link + " · " + locator)
            else:
                reason = escape(proof.origin)
                inferred[claim].append(source + " · " + reason)
                deductions.append(link + "<pre>" + escape("\n".join(proof.lines())) + "</pre>")
        body += _group("Direct signed grants", grants)
        body += _group("Inferences from this document alone", deductions)
        yield "document", k, f"{k} · {doc.title}", body

    for p in passages:
        language = "Greek" if p.language == "grc" else "Latin"
        body = (f'<blockquote lang="{p.language}">{escape(p.excerpt)}</blockquote>'
                f"<p>{escape(p.locator)} · {escape(p.edition)}</p><small>{escape(p.url)}</small>"
                f"<h3>Editorial gloss</h3><p>{escape(p.gloss)}</p>"
                f"<h3>Editorial reading</h3><p>{escape(p.reading)}</p>")
        if ref := library.JOHN_REFS.get(p.id):
            body += f"<details><summary>Read John {ref} offline in Greek and Latin</summary>"
            for key, lang in (("wh", "grc"), ("clementine", "la")):
                label = library.BOOKS[key][1]
                body += (f"<h3>{escape(label)}</h3>"
                         f'<p lang="{lang}">{escape(volumes[key][ref])}</p>')
            body += ("<p>Separate witnesses for comparison. The catalog quotes the Nova Vulgata "
                     "for Latin. The local full text uses the Clementine Vulgate.</p></details>")
        if p.document:
            doc = DOCS[p.document]
            body += f'<p>Document {_link("document", p.document, p.document + " · " + doc.title)}</p>'
            body += _group("Mapped direct grants", (
                _link("claim", g) + " · " + escape(doc.claims[g]) for g in p.grants))
        else:
            body += "<p>Catalog only · no document mapping.</p>"
        yield "transcription", p.id, f"{p.id} · {language} · {p.work}", body

    claims = direct.keys() | inferred.keys() | judgments.keys()
    for claim in sorted(claims, key=lambda c: (c.lstrip("!"), c)):
        body = f"<p>Typed question</p><pre>Reader ? {escape(claim)}</pre>"
        opposite = dialogue.flip(claim)
        if opposite in claims:
            body += f'<p>Other sign · {_link("claim", opposite)}</p>'
        body += _group("Direct signed grants", direct[claim], "No direct grants in this collection.")
        body += _group("Explicit transcription mappings", mapped[claim])
        body += _group("Single-document inferences", inferred[claim])
        body += _group("Dialogue judgments · speaker commitments are hypothetical", judgments[claim])
        body += "<p>OPEN applies only to the fragment at that turn.</p>"
        yield "claim", claim, claim, body


def render():
    """Return the complete offline page as Unicode."""
    dialogue.validate()
    passages = catalog.load()
    closures = {k: dialogue.close([k]) for k in DOCS}
    lists = defaultdict(list)
    cards = []
    for kind, key, title, body in _cards(passages, closures):
        lists[kind].append(f"<li>{_link(kind, key, title)}</li>")
        # textContent joins adjacent blocks even on hidden cards. Separate
        # the generated blocks and source addresses, keeping inline links intact.
        body = re.sub(r"(?=<(?:blockquote|details|h3|li|p|pre|small|summary)\b)", "\n", body)
        cards.append(f'<article id="{kind}-{escape(key)}" hidden>'
                     f'<h2 tabindex="-1">{escape(title)}</h2>{body}</article>')
    nav, sections = [], []
    for kind, title in _VIEWS.items():
        items = lists[kind]
        nav.append(f'<a href="#{kind}s">{title} ({len(items)})</a>')
        sections.append(f'<section id="{kind}s" hidden><h2 tabindex="-1">{title}</h2>'
                        f'<ul>{"".join(items)}</ul></section>')
    nav.append('<a href="#tours">Reading tours</a>')
    return (_HEADER + "".join(nav) + _FILTER + "".join(sections) +
            _tours(passages, closures) + "".join(cards) + _FOOTER)


_HEADER = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy"
 content="default-src 'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; base-uri 'none'">
<title>Casaubon · Historical collection</title>
<style>
* {box-sizing:border-box}
[hidden] {display:none}
body {margin:auto; max-width:66rem; padding:clamp(1rem,4vw,3rem);
      font:1rem/1.55 system-ui,sans-serif; color:#252b32; background:#f7f4eb; overflow-wrap:anywhere}
h1,h2,blockquote {font:normal clamp(1.6rem,4vw,2.6rem)/1.22 Georgia,serif; margin:.5rem 0}
h2,blockquote {font-size:1.55rem}
h3,b,header {color:#85401e; font-size:.95rem; font-weight:650}
h3 {margin:1.25rem 0 .35rem}
header {letter-spacing:.12em; text-transform:uppercase}
nav,div {display:flex; flex-wrap:wrap; gap:.55rem; margin:1rem 0}
nav a,button,input {font:inherit; padding:.5rem .7rem; border:1px solid #58746b;
                    color:#184b43; background:white; border-radius:.3rem}
input {min-width:0; flex:1 1 10rem}
button,nav a {cursor:pointer; font-weight:600}
nav a[aria-current] {background:#174f46; color:white}
a {color:#09574e; text-underline-offset:.18em}
:focus-visible {outline:3px solid #be500c; outline-offset:3px}
article,section,aside {background:#fffefa; padding:clamp(1rem,3vw,2rem); border-top:4px solid #246659}
ul {padding:0; list-style:none; margin:.3rem 0}
li {padding:.55rem 0; border-bottom:1px solid #dedbd1}
li[id] {scroll-margin-top:1rem}
li:target {background:#fff2ce}
section a {display:block}
blockquote {margin:1rem 0; color:#174f46; line-height:1.5}
pre {white-space:pre-wrap; font-size:.92rem; background:#edf3ef; padding:.7rem}
small,footer {color:#45545b; font-size:.92rem}
footer {margin-top:1rem}
#tour-title {scroll-margin-block:1rem}
aside h3 {font-size:1.2rem; scroll-margin-top:1rem}
aside ol {padding-left:1.4rem}
aside blockquote {font-size:1.2rem; margin:.5rem 0}
aside small {display:block; margin-top:.4rem}
@media print {
  body:has(#tours:not([hidden])) :is(nav,footer),aside div,.instructions {display:none}
  body:has(#tours:not([hidden])),aside {background:white; padding:0; font:10pt/1.3 serif}
  aside li:target {background:white}
  aside li {break-inside:avoid}
  aside h3 {break-after:avoid}
  aside blockquote {font-size:11pt}
  aside p,aside blockquote {margin:.25rem 0}
  aside a {color:black; text-decoration:none}
}
</style>
<header>Casaubon</header>
<h1>Historical collection</h1>
<noscript>Enable JavaScript to browse this file offline.</noscript>
<nav aria-label="Browse">"""

_FILTER = """</nav>
<div id="filters">
<label for="query">Filter this list</label>
<input id="query" type="search" placeholder="Words, phrase or ID">
<button id="reset">Clear</button>
</div>
<p id="count" role="status"></p>
<main>
<p id="missing" tabindex="-1" hidden>Unknown link. Choose a list above.</p>
"""

_FOOTER = r"""</main>
<footer>
<a href="#cases" id="return">Return to list</a>
<p>! marks signed denial. It differs from constructive negation. Transcriptions can
share one document mapping. Browsing adds no premises. Agda checks verdicts in
emitted contexts only. Edition addresses are offline references.</p>
</footer>
<script>
"use strict";
const get = id => document.getElementById(id);
const lists = [...document.querySelectorAll("section")];
const cards = new Map([...document.querySelectorAll("article")].map(a => [a.id, a]));
const query = get("query");
const tours = get("tours");
const searches = new Map();
let current;
function fold(text) {
  return text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().replace(/ς/g, "σ");
}
function filter() {
  searches.set(current.id, query.value);
  const term = fold(query.value.trim());
  let count = 0;
  for (const item of current.querySelectorAll("li")) {
    const card = cards.get(item.firstElementChild.hash.slice(1));
    item.hidden = !fold(card.textContent).includes(term);
    if (!item.hidden) count++;
  }
  get("count").textContent = count ? count + " shown" : "No matches. Clear the filter to see all items.";
}
function show(initial) {
  const hash = location.hash.slice(1) || "cases";
  let id;
  try { id = decodeURIComponent(hash); } catch { id = ""; }
  if (current) current.hidden = true;
  const turn = get(id)?.matches("article li[id]") ? get(id) : null;
  const card = turn ? turn.closest("article") : cards.get(id);
  const stop = get(id)?.matches("#tours h3[id], #tours li[id]") ? get(id) : null;
  const list = stop ? "tours" : card ? card.id.split("-")[0] + "s" : id;
  const section = lists.find(s => s.id === list);
  current = card || section || (list === "tours" ? tours : get("missing"));
  current.hidden = false;
  for (const a of document.querySelectorAll("nav a")) {
    if (a.hash === "#" + list) a.setAttribute("aria-current", "true");
    else a.removeAttribute("aria-current");
  }
  get("filters").hidden = !section || !!card;
  get("count").textContent = "";
  get("return").hidden = !card;
  if (card) {
    get("return").href = "#" + list;
    get("return").textContent = "Return to " + section.querySelector("h2").textContent;
  } else if (section) {
    query.value = searches.get(list) || "";
    filter();
  }
  const heading = current.querySelector("h2") || current;
  document.title = heading.textContent + " · Casaubon";
  const target = turn || stop;
  if (target) {
    target.focus({preventScroll:true});
    target.scrollIntoView();
  } else if (!initial || location.hash) {
    (current === section ? query : heading).focus({preventScroll:true});
    if (current === tours) heading.scrollIntoView({block:"nearest"});
    else window.scrollTo(0, 0);
  }
}
query.oninput = filter;
get("reset").onclick = () => { query.value = ""; filter(); query.focus(); };
for (const a of document.querySelectorAll("nav a")) {
  a.onclick = event => {
    if (a.hash === location.hash && !event.ctrlKey && !event.metaKey && !event.shiftKey) {
      event.preventDefault();
      if (current === tours) show(false);
      else query.focus();
    }
  };
}
window.addEventListener("hashchange", () => show(false));
show(true);
</script>
</html>
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, metavar="FILE")
    args = parser.parse_args(argv)
    try:
        page = render()
        # Resolve symlinks before tempfile normalizes any following "..".
        parent = os.path.realpath(args.output.parent)
        if not args.output.parent.samefile(parent):
            raise ValueError(f"Cannot resolve output directory {args.output.parent}")
        with TemporaryDirectory(dir=parent) as folder:
            staged = Path(folder) / "collection.html"
            try:
                with staged.open("x", encoding="utf-8", newline="") as stream:
                    written = stream.write(page)
            except OSError as error:
                parser.error(f"cannot write {args.output}: {error}")
            if written != len(page):
                raise OSError(f"incomplete collection for {args.output} "
                              f"({written} of {len(page)} characters written)")
            # Publish only after close. An existing destination wins the race.
            os.link(staged, args.output)
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
