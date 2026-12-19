"""Create a new, self-contained HTML reading desk for the historical catalog."""

import argparse
import json
from dataclasses import asdict
from pathlib import Path


def render():
    from . import catalog
    from .registry import DOCS

    rows = []
    for p in catalog.load():
        mapping = None
        if p.document is not None:
            doc = DOCS[p.document]
            mapping = dict(path=f"sources/{doc.case}/case.json", title=doc.title,
                           locators={grant: doc.claims[grant] for grant in p.grants})
        rows.append(dict(passage=asdict(p), mapping=mapping))
    # Even inert script elements terminate at an HTML end tag.
    payload = json.dumps(rows, ensure_ascii=False).replace("<", r"\u003c")
    return PAGE.replace("@DATA@", payload)


PAGE = r"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'">
<title>Casaubon · Reading desk</title>
<style>
* {box-sizing:border-box}
body {margin:auto; padding:clamp(1rem,4vw,3rem); max-width:78rem; color:#252e30;
      background:#f6f3eb; font:1rem/1.5 system-ui,sans-serif; overflow-wrap:anywhere}
h1,h2,blockquote {font-family:Georgia,serif; font-weight:normal; line-height:1.2}
h1 {font-size:clamp(2.2rem,5vw,3.6rem); margin:.2rem 0 .5rem}
h2 {font-size:1.55rem; margin:.55rem 0}
p {margin:.25rem 0 .8rem}
strong,h3 {font-size:.81rem; letter-spacing:.09em; text-transform:uppercase; color:#175a50}
h3 {margin:1rem 0 .25rem}
section,article {padding:clamp(.85rem,2vw,1.5rem); border-radius:.6rem}
section {background:#dfebe5}
.filters,.pick,main {display:grid; gap:1rem; align-items:end}
.filters {grid-template-columns:2fr 1fr 1fr auto}
.pick {grid-template-columns:1fr auto auto; margin-top:1rem}
label {font-weight:600; min-width:0}
input,select,button {border:1px solid #637e77; border-radius:.35rem; padding:.6rem;
                     background:white; color:inherit; font:400 1rem/1.4 system-ui; min-height:2.8rem}
input,select {display:block; width:100%; margin-top:.3rem}
button {cursor:pointer; font-weight:600; padding-inline:1rem}
.pick button {background:#15594f; color:white}
button:disabled {background:#596762; cursor:default}
button:hover:enabled {box-shadow:inset 0 0 0 2px currentColor}
:focus-visible {outline:3px solid #ac440c; outline-offset:3px}
a {color:#165751; text-underline-offset:.2em}
.examples {margin-top:.6rem; font-size:.92rem}
#preview {margin-top:.55rem}
.examples button {background:none; border:none; padding:.25rem; min-height:2rem;
                  text-decoration:underline; text-underline-offset:.2em; color:#164841}
main {grid-template-columns:repeat(2,minmax(0,1fr)); align-items:stretch; margin:1.25rem 0}
article {background:#fffefa; border:1px solid #d9d3c5; border-top:4px solid #176055}
article + article {border-top-color:#a75630}
article + article strong {color:#903e1f}
blockquote {margin:1rem 0; font-size:1.4rem; line-height:1.55; color:#183f3b}
aside,footer,small {font-size:.92rem; color:#465557}
aside {border-top:1px solid #d9d3c5; margin-top:1rem}
code,small {display:block}
code {color:#343032; font-size:.94rem; margin-top:.5rem}
#notice {color:#8e3513; font-weight:600}
@media(max-width:46rem) {
  main {grid-template-columns:minmax(0,1fr)}
  .filters,.pick {grid-template-columns:repeat(2,minmax(0,1fr)); gap:.7rem}
  label:first-child,#reset {grid-column:1/-1}
  button {padding-inline:.4rem}
}
</style>
<header>
<strong>Casaubon · Historical catalog</strong>
<h1>Reading desk</h1>
<p>Find a passage and open it in A or B. Filtering keeps both readings on the desk.</p>
</header>
<noscript>Enable JavaScript to read the embedded catalog offline.</noscript>
<section aria-label="Find passages">
<div class="filters">
<label>Search without accents<input id="query" type="search" placeholder="Words, notes or ID"></label>
<label>Language<select id="language"><option value="">All</option>
<option value="grc">Greek</option><option value="la">Latin</option></select></label>
<label>Document<select id="document"><option value="">All</option></select></label>
<button id="reset">Reset desk</button>
</div>
<div class="examples">Try
<button lang="grc" id="plain">ομοουσιον</button> or
<button lang="grc" id="accented">ὁμοούσιον</button></div>
<div class="pick">
<label><span id="count" role="status"></span><select id="matches"></select></label>
<button id="openA">Open A</button><button id="openB">Open B</button>
</div>
<small id="preview"></small>
</section>
<p role="alert" id="notice"></p>
<main><article id="A" tabindex="-1"></article><article id="B" tabindex="-1"></article></main>
<footer>
<p>The gloss and reading are local editorial choices. Each grant belongs to the mapped
document. A leading ! marks a signed denial. Two passages with the same key share one
set of premises. This desk neither pools premises nor draws conclusions.</p>
<a href="#query" id="back">Back to search</a>
</footer>
<script type="application/json" id="catalog">@DATA@</script>
<script>
"use strict";
const byId = id => document.getElementById(id);
const rows = JSON.parse(byId("catalog").textContent);
const index = new Map(rows.map(row => [row.passage.id, row]));
const query = byId("query"), language = byId("language"), doc = byId("document");
const matches = byId("matches");
const names = {grc:"Greek", la:"Latin"};
const keys = new Set(rows.map(r => r.passage.document));
for (const key of [...keys].filter(Boolean).sort()) doc.add(new Option(key, key));
if (keys.has(null)) doc.add(new Option("Unlinked", "-"));

function fold(text) {
  return text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().replace(/ς/g, "σ");
}
function preview() {
  const p = index.get(matches.value)?.passage;
  byId("preview").textContent = p ? [names[p.language], p.work, p.locator].join(" · ") : "";
}
matches.addEventListener("input", preview);
function search() {
  const needle = fold(query.value.trim());
  matches.replaceChildren();
  for (const {passage:p} of rows) {
    if (language.value && p.language !== language.value) continue;
    if (doc.value && (p.document ?? "-") !== doc.value) continue;
    if (![p.id,p.work,p.edition,p.locator,p.excerpt,p.gloss,p.reading]
        .some(field => fold(field).includes(needle))) continue;
    matches.add(new Option(p.id, p.id));
  }
  const n = matches.length;
  byId("count").textContent = n ? (n === 1 ? "1 passage" : n + " passages")
                               : "No matches. Change filters or reset the desk.";
  matches.disabled = byId("openA").disabled = byId("openB").disabled = !n;
  preview();
}
for (const input of [query, language, doc]) input.addEventListener("input", search);
for (const id of ["plain","accented"]) {
  byId(id).onclick = () => {
    query.value = byId(id).textContent;
    search();
  };
}

function add(parent, tag, text) {
  const node = document.createElement(tag);
  node.textContent = text;
  parent.append(node);
  return node;
}
function show(side, id) {
  const card = byId(side);
  card.replaceChildren();
  if (!id) {
    add(card, "h2", side + " · No passage selected");
    add(card, "p", "Choose a result and press Open " + side + ".");
    return;
  }
  const {passage:p, mapping} = index.get(id);
  add(card, "strong", side + " · " + names[p.language] + " transcription");
  add(card, "h2", p.work);
  add(card, "a", "#" + id).href = "#" + id;
  add(card, "blockquote", p.excerpt).lang = p.language;
  add(card, "h3", "Editorial gloss");
  add(card, "p", p.gloss);
  add(card, "h3", "Local reading");
  add(card, "p", p.reading);
  const source = add(card, "aside", "");
  add(source, "h3", "Edition");
  add(source, "div", p.edition);
  add(source, "small", p.url);
  add(source, "h3", "Passage locator");
  add(source, "div", p.locator);
  add(source, "h3", "Document mapping");
  if (!mapping) {
    add(source, "div", "Catalog only · no document or direct grants");
    return;
  }
  add(source, "div", "[" + p.document + "] " + mapping.title);
  add(source, "small", mapping.path);
  add(source, "h3", "Linked direct grants");
  if (!p.grants.length) add(source, "div", "No grants linked to this passage.");
  for (const grant of p.grants) {
    add(source, "code", grant);
    add(source, "small", mapping.locators[grant]);
  }
}

const initial = index.has("nicaea-son") && index.has("nicaea-latin")
  ? ["nicaea-son","nicaea-latin"] : [...index.keys()].slice(0,2);
let selected, focusAfterChange;
function readAddress() {
  const ids = location.hash ? location.hash.slice(1).split(",") : initial;
  const valid = ids.length <= 2 && ids.every(id => index.has(id));
  byId("notice").textContent = valid ? "" : "Unknown passage address. Reset or choose a result.";
  selected = valid ? ids.slice() : [];
  show("A", selected[0]);
  show("B", selected[1]);
  if (focusAfterChange || location.hash) {
    byId(focusAfterChange || (valid ? "A" : "query")).focus();
  }
  focusAfterChange = null;
}
function navigate(fragment, target) {
  focusAfterChange = target;
  if (location.hash.slice(1) === fragment) readAddress();
  else location.hash = fragment;
}
function openPassage(side) {
  const id = matches.value;
  const pair = side === "A" ? [id, selected[1]] : [selected[0] || initial[0], id];
  navigate(pair.filter(Boolean).join(","), side);
}
byId("openA").onclick = () => openPassage("A");
byId("openB").onclick = () => openPassage("B");
byId("reset").onclick = () => {
  query.value = language.value = doc.value = "";
  search();
  navigate("", "query");
};
byId("back").onclick = event => {
  event.preventDefault();
  query.focus();
};
window.addEventListener("hashchange", readAddress);
search();
readAddress();
</script>
</html>
"""


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, metavar="FILE")
    args = parser.parse_args(argv)
    try:
        page = render()
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(page)
    except FileExistsError:
        parser.error(f"refusing to overwrite {args.output}")
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
