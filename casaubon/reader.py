"""Create a new, self-contained HTML reading desk for the historical catalog."""

import argparse
import hashlib
import json
import os
from dataclasses import asdict
from html import escape
from pathlib import Path
from tempfile import TemporaryDirectory


def _comparisons(passages):
    """Index four ordered groups by catalog pair, sharing identical layouts."""
    from .dialogue import flip

    positions = [{g: i for i, g in enumerate(p.grants)} for p in passages]

    def only(own, peer):
        return tuple(i for g, i in own.items() if g not in peer and flip(g) not in peer)

    layouts = {}

    def layout(a, b):
        shared = tuple((i, b[g]) for g, i in a.items() if g in b)
        opposite = tuple((i, b[flip(g)]) for g, i in a.items() if flip(g) in b)
        groups = shared, opposite, only(a, b), only(b, a)
        return layouts.setdefault(groups, len(layouts))

    pairs = [[layout(a, b) for b in positions] for a in positions]
    return json.dumps(dict(pairs=pairs, groups=list(layouts)), separators=(",", ":"))


def render():
    from . import catalog
    from .registry import DOCS

    rows = []
    passages = catalog.load()
    for p in passages:
        mapping = None
        if p.document is not None:
            doc = DOCS[p.document]
            mapping = dict(path=f"sources/{doc.case}/case.json", title=doc.title,
                           locators={grant: doc.claims[grant] for grant in p.grants})
        rows.append(dict(passage=asdict(p), mapping=mapping))
    # Even inert script elements terminate at an HTML end tag.
    payload = json.dumps(rows, ensure_ascii=False).replace("<", r"\u003c")
    references = {}
    for row in rows:
        data = json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
        references[row["passage"]["id"]] = hashlib.sha256(data.encode()).hexdigest()
    grants = sorted({g for p in passages for g in p.grants})
    options = "".join(f'<option value="{escape(g)}">{escape(g)}</option>' for g in grants)
    page = PAGE.replace("@GRANTS@", options).replace("@COMPARISONS@", _comparisons(passages))
    return page.replace("@REFS@", json.dumps(references)).replace("@DATA@", payload)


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
.pick {grid-template-columns:1fr 1fr auto auto; margin-top:1rem}
label {font-weight:600; min-width:0}
input,select,button {border:1px solid #637e77; border-radius:.35rem; padding:.6rem;
                     background:white; color:inherit; font:400 1rem/1.4 system-ui; min-height:2.8rem}
input,select {display:block; width:100%; margin-top:.3rem}
#expandIota {display:inline-block; width:1.2rem; height:1.2rem; min-height:0;
             margin:0 .25rem 0 0; vertical-align:middle}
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
article {background:#fffefa; border:1px solid #d9d3c5; border-top:4px solid #176055;
         scroll-margin-top:.5rem}
article + article {border-top-color:#a75630}
article + article strong {color:#903e1f}
blockquote {margin:1rem 0; font-size:1.4rem; line-height:1.55; color:#183f3b; white-space:pre-wrap}
aside,footer,small {font-size:.92rem; color:#465557}
aside {border-top:1px solid #d9d3c5; margin-top:1rem}
code,small {display:block}
code {color:#343032; font-size:.94rem; margin-top:.5rem}
#notice,#listFileError {color:#8e3513; font-weight:600}
#listFileError:not(:empty) {margin-top:.5rem}
#comparison {margin-bottom:1rem}
#comparison h2 {margin-top:0}
#groups {display:grid; grid-template-columns:repeat(auto-fit,minmax(min(100%,14rem),1fr)); gap:.8rem}
#groups > div {background:#fffefa; padding:.8rem; border-radius:.35rem}
#groups h3 {margin-top:0}
#reading {margin-top:1rem}
#reading fieldset {border:0; padding:0; margin:0; min-width:0}
#reading button {margin:.3rem .3rem .3rem 0; max-width:100%; overflow-wrap:anywhere}
#reading button:disabled {color:white}
#reading ol {padding-left:1.5rem}
#reading li {border-top:1px solid #96b4a8; padding:.6rem 0}
#reading li p {white-space:pre-wrap; background:#fffefa; padding:.6rem}
#note {display:block; width:100%; font:inherit; padding:.5rem; resize:vertical}
#listStatus {font-weight:600}
@media(max-width:46rem) {
  main {grid-template-columns:minmax(0,1fr)}
  .filters,.pick {grid-template-columns:repeat(2,minmax(0,1fr)); gap:.7rem}
  label:first-child,.pick label,#reset {grid-column:1/-1}
  button {padding-inline:.4rem}
}
</style>
<header>
<strong>Casaubon · Historical catalog</strong>
<h1>Reading desk</h1>
<p>Open a passage in A or B. Filtering keeps both readings on the desk.
Save passages and personal notes in My reading list below the cards.</p>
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
<div class="examples">
<label><input id="expandIota" type="checkbox" aria-describedby="iotaHelp"> Expand Greek iota subscripts</label>
<small id="iotaHelp">For lookup only, each subscript in the query or passage can match a written
ι or be omitted. Written iotas and punctuation stay literal. Try
<span lang="grc">ὉΜΟΟΎΣΙΟΝ ΤΩ͂Ι ΠΑΤΡῚ</span> to find <span lang="grc">ὁμοούσιον τῷ πατρὶ</span>.</small>
</div>
<div class="examples">Try
<button lang="grc" id="plain">ομοουσιον</button> or
<button lang="grc" id="accented">ὁμοούσιον</button></div>
<div class="pick">
<label>Direct signed grant<select id="grant"><option value="">All</option>@GRANTS@</select></label>
<label><span id="count" role="status"></span><select id="matches"></select></label>
<button id="openA">Open A</button><button id="openB">Open B</button>
</div>
<small id="preview"></small>
</section>
<p role="alert" id="notice"></p>
<main><article id="A" tabindex="-1"></article><article id="B" tabindex="-1"></article></main>
<section id="comparison" aria-labelledby="compareTitle">
<h2 id="compareTitle">Compare direct grants</h2>
<p id="pair" role="status"></p>
<div id="groups"></div>
</section>
<footer>
<p>The gloss and reading are local editorial choices. Each grant belongs to the mapped
document. A leading ! marks a signed denial. Two passages with the same key share one
set of premises. This desk neither pools premises nor draws conclusions.</p>
<a href="#query" id="back">Back to search</a>
</footer>
<section id="reading" aria-labelledby="listTitle">
<h2 id="listTitle">My reading list</h2>
<p>Save a passage with an optional personal note. Notes have no effect on grants.
Export before closing or reloading this tab. Nothing is stored automatically.</p>
<p id="listStatus" role="status" tabindex="-1">Saved passages: 0</p>
<div id="editor" hidden>
<label><span id="noteLabel"></span><textarea id="note" rows="4" maxlength="4000"></textarea></label>
<button id="saveNote">Save to list</button><button id="cancelNote">Cancel</button>
</div>
<fieldset id="listActions">
<button id="addA"></button><button id="addB"></button>
<ol id="entries"></ol>
<button id="exportList">Export JSON</button>
<p>Import replaces the entire list. Export a backup first.</p>
<label for="listFile">Reading list file (UTF-8 JSON, up to 1 MiB)</label>
<input type="file" id="listFile" accept=".json,application/json" aria-describedby="listFileError">
<div id="listFileError"></div>
<button id="importList">Import and replace list</button>
</fieldset>
</section>
<script type="application/json" id="references">@REFS@</script>
<script type="application/json" id="comparisons">@COMPARISONS@</script>
<script type="application/json" id="catalog">@DATA@</script>
<script>
"use strict";
const byId = id => document.getElementById(id);
const rows = JSON.parse(byId("catalog").textContent);
const comparisons = JSON.parse(byId("comparisons").textContent);
const index = new Map(rows.map(row => [row.passage.id, row]));
const query = byId("query"), language = byId("language"), doc = byId("document");
const expandIota = byId("expandIota");
const grant = byId("grant"), matches = byId("matches");
const names = {grc:"Greek", la:"Latin"};
const keys = new Set(rows.map(r => r.passage.document));
for (const key of [...keys].filter(Boolean).sort()) doc.add(new Option(key, key));
if (keys.has(null)) doc.add(new Option("Unlinked", "-"));

function fold(text) {
  return text.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase().replace(/ς/g, "σ");
}
const subscript = "\u0345";
function searchKey(text) {
  if (!expandIota.checked) return fold(text);
  return text.normalize("NFD").split(subscript).map(fold).join(subscript);
}
function letter(char) {
  return char === subscript ? "ι" : char;
}
function contains(text, needle) {
  if (!text.includes(subscript) && !needle.includes(subscript)) return text.includes(needle);
  if (needle.replaceAll(subscript, "").length > text.length) return false;
  needle = Array.from(needle);
  // As in matching._contains, row[j] matches a prefix of length j to a suffix
  // of the field so far. Only U+0345 can be skipped, independently on either side.
  let row = [true];
  for (let j = 0; j < needle.length; j++) row.push(row[j] && needle[j] === subscript);
  for (const char of text) {
    const previous = row;
    row = [true];
    for (let j = 1; j <= needle.length; j++) {
      const q = needle[j - 1];
      row.push((previous[j - 1] && letter(char) === letter(q)) ||
               (char === subscript && previous[j]) ||
               (q === subscript && row[j - 1]));
    }
    if (row[needle.length]) return true;
  }
  return row[needle.length];
}
function preview() {
  const p = index.get(matches.value)?.passage;
  byId("preview").textContent = p ? [names[p.language], p.work, p.locator].join(" · ") : "";
}
let pendingReveal;
function cancelReveal() {
  if (pendingReveal) document.removeEventListener("scrollend", pendingReveal);
  pendingReveal = null;
}
matches.addEventListener("blur", cancelReveal);
matches.addEventListener("keydown", cancelReveal);
document.addEventListener("wheel", cancelReveal, {passive:true});
document.addEventListener("pointerdown", cancelReveal);
matches.addEventListener("input", () => {
  preview();
  cancelReveal();
  function reveal() {
    if (document.activeElement !== matches) return;
    const {top, bottom} = matches.getBoundingClientRect();
    if (top < 0 || bottom > window.innerHeight) matches.scrollIntoView({block:"center"});
  }
  reveal();
  // Native scrolling can outlast type-ahead. Recheck until the next gesture
  // because a preceding Tab can finish scrolling first.
  pendingReveal = reveal;
  document.addEventListener("scrollend", reveal);
});
matches.addEventListener("keydown", event => {
  if (event.key !== "Home" && event.key !== "End") return;
  if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  if (matches.disabled || event.isComposing) return;
  // A collapsed select can scroll the page instead of moving the selection.
  event.preventDefault();
  matches.selectedIndex = event.key === "Home" ? 0 : matches.length - 1;
  matches.dispatchEvent(new Event("input"));
});
// PageDown can still be scrolling when Tab leaves the selector, even
// without a selection change. Only the focused button may correct it.
for (const button of [byId("openA"), byId("openB")]) {
  button.addEventListener("blur", cancelReveal);
  button.addEventListener("keydown", cancelReveal);
  button.addEventListener("focus", () => {
    if (!button.matches(":focus-visible")) return;
    function reveal() {
      if (document.activeElement !== button) return;
      const {top, bottom} = button.getBoundingClientRect();
      if (top < 0 || bottom > window.innerHeight) button.scrollIntoView({block:"center"});
    }
    pendingReveal = reveal;
    document.addEventListener("scrollend", reveal);
  });
}
function search() {
  const needle = searchKey(query.value.trim());
  matches.replaceChildren();
  for (const {passage:p} of rows) {
    if (language.value && p.language !== language.value) continue;
    if (doc.value && (p.document ?? "-") !== doc.value) continue;
    if (grant.value && !p.grants.includes(grant.value)) continue;
    if (![p.id,p.work,p.edition,p.locator,p.excerpt,p.gloss,p.reading]
        .some(field => contains(searchKey(field), needle))) continue;
    matches.add(new Option(p.id, p.id));
  }
  const n = matches.length;
  byId("count").textContent = n ? (n === 1 ? "1 passage" : n + " passages")
                               : "No matches. Change filters or reset the desk.";
  matches.disabled = byId("openA").disabled = byId("openB").disabled = !n;
  preview();
}
for (const input of [query, language, doc, grant, expandIota]) input.addEventListener("input", search);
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

function compare(left, right) {
  const groups = byId("groups"), pair = byId("pair");
  groups.replaceChildren();
  if (!left || !right) {
    pair.textContent = "Open both A and B to compare their linked grants.";
    return;
  }
  const a = left.passage.grants, b = right.passage.grants;
  pair.textContent = "A · " + left.passage.id + " / B · " + right.passage.id;
  if (!a.length) pair.textContent += " · A has no linked grants.";
  if (!b.length) pair.textContent += " · B has no linked grants.";
  if (left.mapping && left.passage.document === right.passage.document) {
    pair.textContent += " · Same document mapping, counted once.";
  }
  function group(id, title) {
    const box = add(groups, "div", "");
    box.id = id;
    add(box, "h3", title);
    return box;
  }
  function cite(box, side, row, grant) {
    add(box, "small", side + " [" + row.passage.document + "] · " + row.mapping.locators[grant]);
  }
  const shared = group("shared", "Shared grants"), opposite = group("opposite", "Opposite signs");
  const onlyA = group("onlyA", "A only"), onlyB = group("onlyB", "B only");
  const layout = comparisons.pairs[rows.indexOf(left)][rows.indexOf(right)];
  const [same, opposed, aOnly, bOnly] = comparisons.groups[layout];
  for (const [i, j] of same) {
    add(shared, "code", a[i]);
    cite(shared, "A", left, a[i]);
    cite(shared, "B", right, b[j]);
  }
  for (const [i, j] of opposed) {
    add(opposite, "code", a[i]);
    cite(opposite, "A", left, a[i]);
    add(opposite, "code", b[j]);
    cite(opposite, "B", right, b[j]);
  }
  for (const [box, side, row, positions] of [[onlyA,"A",left,aOnly], [onlyB,"B",right,bOnly]]) {
    for (const i of positions) {
      const g = row.passage.grants[i];
      add(box, "code", g);
      cite(box, side, row, g);
    }
  }
  for (const box of groups.children) {
    if (!box.querySelector("code")) add(box, "div", "None");
  }
}

const initial = index.has("nicaea-son") && index.has("nicaea-latin")
  ? ["nicaea-son","nicaea-latin"] : [...index.keys()].slice(0,2);
let selected, focusAfterChange;
function readAddress(hashChange) {
  const ids = location.hash ? location.hash.slice(1).split(",") : initial;
  const valid = ids.length <= 2 && ids.every(id => index.has(id));
  byId("notice").textContent = valid ? "" : "Unknown passage address. Reset or choose a result.";
  selected = valid ? ids.slice() : [];
  show("A", selected[0]);
  show("B", selected[1]);
  compare(index.get(selected[0]), index.get(selected[1]));
  for (const [i, side] of ["A","B"].entries()) {
    const button = byId("add" + side);
    button.disabled = !selected[i];
    button.textContent = "Add or edit " + side + " · " + (selected[i] || "empty");
    button.onclick = () => editNote(selected[i]);
  }
  if (hashChange || focusAfterChange || location.hash) {
    byId(focusAfterChange || (location.hash && valid ? "A" : "query")).focus();
    // History can restore a different scroll position without changing focus.
    if (location.hash && valid) document.activeElement.scrollIntoView();
  }
  focusAfterChange = null;
}
function navigate(fragment, target) {
  // Record the address without queuing a hashchange that could steal focus
  // after the next keystroke. Links and history traversal still use hashchange.
  if (location.hash.slice(1) !== fragment) {
    history.pushState(null, "", "#" + fragment);
  }
  focusAfterChange = target;
  readAddress();
}
function openPassage(side) {
  const id = matches.value;
  const pair = side === "A" ? [id, selected[1]] : [selected[0] || initial[0], id];
  navigate(pair.filter(Boolean).join(","), side);
}
byId("openA").onclick = () => openPassage("A");
byId("openB").onclick = () => openPassage("B");
byId("reset").onclick = () => {
  query.value = language.value = doc.value = grant.value = "";
  expandIota.checked = false;
  search();
  navigate("", "query");
};
byId("back").onclick = event => {
  event.preventDefault();
  query.focus();
};
const references = JSON.parse(byId("references").textContent);
const actions = byId("listActions"), statusLine = byId("listStatus");
const editor = byId("editor"), note = byId("note");
const format = "casaubon-reading-list", version = 1;
let entries = new Map(), editing;

function renderList(message) {
  const list = byId("entries");
  list.replaceChildren();
  for (const [id, text] of entries) {
    const item = add(list, "li", "");
    add(item, "b", id);
    if (text) add(item, "p", text).dir = "auto";
    const controls = add(item, "div", "");
    function button(label, action) {
      const control = add(controls, "button", label);
      control.setAttribute("aria-label", label + " " + id);
      control.onclick = action;
    }
    button("Open in A", () => navigate([id, selected[1]].filter(Boolean).join(","), "A"));
    button("Edit", () => editNote(id));
    button("Delete", () => {
      entries.delete(id);
      renderList("Deleted " + id + ".");
    });
  }
  statusLine.textContent = message + " Saved passages: " + entries.size;
  statusLine.focus();
  statusLine.scrollIntoView({block:"center"});
}

function editNote(id) {
  editing = id;
  actions.disabled = true;
  editor.hidden = false;
  byId("noteLabel").textContent = "Personal note for " + id + " (optional, up to 4000 UTF-16 units)";
  note.value = entries.get(id) ?? "";
  note.focus();
  editor.scrollIntoView({block:"center"});
}
function finishEdit(message) {
  editor.hidden = true;
  actions.disabled = false;
  note.value = "";
  renderList(message);
}
byId("saveNote").onclick = () => {
  entries.set(editing, note.value);
  finishEdit("Saved " + editing + ".");
};
byId("cancelNote").onclick = () => finishEdit("Edit cancelled.");

// Fixed-length arrays avoid ambiguous duplicate JSON object keys.
function serializeList() {
  const records = Array.from(entries, ([id, text]) => [id, references[id], text]);
  return JSON.stringify([format, version, records], null, 2);
}
function parseList(source) {
  const data = JSON.parse(source);
  // The exact format string contains no comma. Check the token after its
  // separator too, since JSON.parse rounds 1.0000000000000001 to 1.
  if (!Array.isArray(data) || data.length !== 3 || data[0] !== format ||
      data[1] !== version || !/^[^,]*,\s*1\s*,/.test(source) || !Array.isArray(data[2])) {
    throw new Error("Invalid reading list or unsupported version.");
  }
  const result = new Map();
  for (const record of data[2]) {
    if (!Array.isArray(record) || record.length !== 3) throw new Error("Invalid record.");
    const [id, reference, text] = record;
    if (typeof id !== "string" || typeof reference !== "string" ||
        typeof text !== "string" || text.length > note.maxLength ||
        /[\r\uD800-\uDFFF]/u.test(text)) throw new Error("Invalid passage or note.");
    if (result.has(id)) throw new Error("Duplicate passage ID: " + id);
    if (!index.has(id) || references[id] !== reference) {
      throw new Error("Stale or unknown passage: " + id);
    }
    result.set(id, text);
  }
  return result;
}
byId("exportList").onclick = () => {
  const blob = new Blob([serializeList()], {type:"application/json"});
  const link = document.createElement("a");
  link.download = "casaubon-reading-list.json";
  link.href = URL.createObjectURL(blob);
  link.click();
  setTimeout(() => URL.revokeObjectURL(link.href), 30000);
};
function clearFileError() {
  byId("listFileError").textContent = "";
}
byId("listFile").onchange = clearFileError;
byId("importList").onclick = async () => {
  const file = byId("listFile").files[0];
  if (!file) {
    byId("listFileError").textContent = "Choose a reading list file first.";
    byId("listFile").focus();
    byId("listFile").scrollIntoView({block:"center"});
    return;
  }
  clearFileError();
  actions.disabled = true;
  let message;
  try {
    if (file.size > 1048576) throw new Error("File exceeds 1 MiB.");
    const source = new TextDecoder("utf-8", {fatal:true}).decode(await file.arrayBuffer());
    entries = parseList(source);
    message = "Imported list.";
  } catch (error) {
    message = "List unchanged. " + error.message.slice(0, 160);
  } finally {
    actions.disabled = false;
    byId("listFile").value = "";
  }
  renderList(message);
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
        with TemporaryDirectory(dir=args.output.parent) as folder:
            staged = Path(folder) / "desk.html"
            with staged.open("x", encoding="utf-8", newline="") as stream:
                written = stream.write(page)
                if written != len(page):
                    raise OSError(f"short write ({written} of {len(page)} characters)")
            # Publish only after close, without replacing a concurrent writer's file.
            os.link(staged, args.output)
    except FileExistsError:
        parser.error(f"refusing to overwrite {args.output}")
    except OSError as error:
        parser.error(f"{error} (output {args.output})")
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
