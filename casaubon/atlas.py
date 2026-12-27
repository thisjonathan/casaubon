"""Write an offline comparison of individual document fragments."""
import argparse
import io
import json
import os
from dataclasses import asdict
from pathlib import Path
from secrets import token_hex

from . import catalog, dialogue
from .corpus import PREDS, RULES, SORTS
from .registry import DOCS


def question(text, reading=None):
    lexicon = {"suffering": reading} if reading else {}
    label = f"{text} · {reading}" if reading else text
    try:
        formula = dialogue.elaborate(text, lexicon)
    except dialogue.Ambiguous as error:
        return dict(label=text + " · no reading", error="AMBIGUOUS", message=str(error))
    except dialogue.SortError as error:
        return dict(label=text, error="ILL-TYPED", message=str(error))
    head, _, body = formula.partition("(")
    terms = body[:-1].split(",") if body else []
    arguments = [dict(term=t, actual=dialogue.TERM_SORT[t], expected=s)
                 for t, s in zip(terms, PREDS[head])]
    return dict(label=label, formula=formula, opposite=dialogue.flip(formula),
                arguments=arguments)


def questions():
    yield question("God suffered", "flesh")
    for sense in dialogue.READINGS["suffering"]:
        if sense != "flesh":
            yield question("God suffered", sense)
    yield question("God suffered")
    yield question("suffered(icon,human)")
    yield question("sameperson(icon,word)")
    atoms = {"honourreaches(icon,father)"}
    for person in SORTS["Person"]:
        for nature in SORTS["Nature"]:
            atoms.add(f"suffered({person},{nature})")
    for doc in DOCS.values():
        atoms.update(p.lstrip("!") for p in doc.claims)
    for rule in RULES.values():
        atoms.update(p.lstrip("!") for p in (*rule.premises, rule.conclusion))
    for atom in sorted(atoms):
        yield question(atom)


def build_data():
    dialogue.validate()
    choices = list(questions())
    documents = {}
    for key, doc in DOCS.items():
        known = dialogue.close([key])
        proofs = {
            p: dict(kind="Direct grant" if p in doc.claims else "Derived",
                    origin=proof.origin, premises=[child.claim for child in proof.premises])
            for p, proof in known.items()
        }
        statuses = {q["formula"]: dialogue.status(known, q["formula"]).upper()
                    for q in choices if "formula" in q}
        documents[key] = dict(title=doc.title, url=doc.url, mapping=f"sources/{doc.case}/case.json",
                              grants=doc.claims, proofs=proofs, statuses=statuses, passages={})
    # Catalog links illustrate grants and never enter the closure.
    for passage in catalog.load():
        if passage.document is None:
            continue
        index = documents[passage.document]["passages"]
        for grant in passage.grants:
            index.setdefault(grant, []).append(asdict(passage))
    # close inserts premises before their conclusions. Count occurrences in
    # the displayed tree, even when two branches share a premise or excerpt.
    for doc in documents.values():
        coverage = {}
        for literal, proof in doc["proofs"].items():
            if literal in doc["grants"]:
                coverage[literal] = dict(covered=int(bool(doc["passages"].get(literal))), total=1)
            else:
                children = [coverage[p] for p in proof["premises"]]
                coverage[literal] = dict(covered=sum(c["covered"] for c in children),
                                         total=sum(c["total"] for c in children))
        doc["coverage"] = coverage
    # Keep every candidate last step for absent signs, including alternative rules.
    rules = {}
    steps = []
    for name, rule in RULES.items():
        alternatives = rules.setdefault(rule.conclusion, [])
        # Replay in close() order even when alternatives are interleaved.
        steps.append((rule.conclusion, len(alternatives)))
        alternatives.append(dict(name=name, reason=rule.reason, premises=rule.premises))
    atoms = sorted({q["formula"] for q in choices if "formula" in q})
    trial = dict(steps=steps, choices=[p for a in atoms for p in (a, dialogue.flip(a))])
    return dict(start=["431", "Nestorius"], documents=documents, questions=choices,
                rules=rules, trial=trial)


def render():
    # HTML parses script end tags even inside JSON strings.
    payload = json.dumps(build_data(), ensure_ascii=False).replace("<", r"\u003c")
    return PAGE.replace("@DATA@", payload)


PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy"
      content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'">
<title>Casaubon · Source comparison</title>
<style>
* { box-sizing:border-box }
body { margin:auto; padding:clamp(1rem,4vw,3rem); max-width:76rem; color:#202e39;
       background:#f6f3ed; font:1rem/1.55 system-ui,sans-serif; overflow-wrap:anywhere }
h1,h2,p { margin:0 0 .65rem }
h1 { font:normal clamp(2rem,5vw,3.4rem) Georgia,serif }
h2 { font:normal 1.5rem Georgia,serif }
label,summary,strong { font-weight:650 }
label,select,code { display:block }
select { width:100%; min-width:0; padding:.6rem; margin:.3rem 0 .8rem; color:inherit;
         font:inherit; border:1px solid #65757b; border-radius:.3rem; background:white }
:focus-visible { outline:3px solid #a44712; outline-offset:3px }
main { display:grid; grid-template-columns:repeat(2,minmax(0,1fr)); gap:1rem; margin:1rem 0 }
section,article { padding:clamp(.8rem,2vw,1.5rem); border:1px solid #d4cec0;
                  background:white; border-radius:.6rem; min-width:0 }
section { background:#e4eeeb }
details { padding:.65rem 0; border-top:1px solid #ddd8cd }
summary { cursor:pointer }
code { font-size:.96rem; margin:.35rem 0 }
strong { display:inline-block; color:#125648; letter-spacing:.04em; margin-bottom:.4rem }
.error { color:#942f10 }
.trial { margin-top:1rem; padding:.8rem; border-radius:.4rem; background:#faf0dc }
button { font:inherit; cursor:pointer; padding:.35rem .6rem; margin:0 .5rem .5rem 0;
         max-width:100%; overflow-wrap:anywhere; color:#fff; background:#125648;
         border:0; border-radius:.3rem }
.trial button { background:#704015 }
.trial strong { color:#704015 }
.trial ul { margin:.4rem 0; padding-left:1.2rem }
.trial .selection { display:none }
@media(max-width:56rem) { .trial .selection { display:block } }
.branch { margin:.65rem 0 .65rem .25rem; border-left:2px solid #91ada8; padding-left:.65rem }
.branch > button { display:block; margin:.5rem 0 0 }
.uncovered-only .covered { display:none }
.filter { cursor:pointer; padding:.5rem 0 }
.filter input { margin:0 .6rem 0 .2rem; width:1rem; height:1rem }
.passage { margin-top:.7rem; padding:.75rem; background:#f6f3ed; border-radius:.3rem }
.passage blockquote { margin:.6rem 0; font:1.16rem/1.5 Georgia,serif }
small,footer { color:#485661; font-size:.92rem }
@media(max-width:46rem) { main { grid-template-columns:minmax(0,1fr) } }
</style>
<header>
<strong>CASAUBON / SOURCE ATLAS</strong>
<h1>One question, two documents</h1>
<p>Choose a reading of “God suffered” or inspect a formula. Both sides ask the same
question, each with its own document. Expand either sign to trace the argument.
Try hypothetical grants below each published answer.</p>
</header>
<noscript>Enable JavaScript to explore the embedded results offline.</noscript>
<section aria-label="Question">
<label for="question">Reading or formula</label>
<select id="question" aria-describedby="question-hint"></select>
<p id="question-hint">If the arrow keys don’t work, type <kbd>g</kbd> repeatedly to cycle
through the three “God suffered” options, then the formula god(word).</p>
<div id="types" aria-live="polite"></div>
</section>
<main></main>
<footer>
<p>Copy the address to reopen this published comparison in the same atlas.
This example compares Nicaea with the Alexandrian synod.</p>
<code>#q=created(word)&amp;left=325&amp;right=362</code>
<p>Use the exact question label (q) and document keys (left and right), each
once, with values URL-encoded. Missing, invalid or extra fields restore the
opening comparison. The address omits hypothetical grants, filters and
expanded evidence.</p>
<p>OPEN means neither sign follows in this fragment. A denial (!) is a separate claim.
Missing evidence never supplies a denial. An ill-typed question receives no verdict.</p>
<p>Passage locators and grants reflect the local interpretation. Edition addresses are
provided for reference. Python computes published answers. Browser trials use the same
rules and have no certificates. Agda checks separately emitted contexts only.</p>
</footer>
<script type="application/json" id="atlas">@DATA@</script>
<script>
"use strict";
const data = JSON.parse(document.getElementById("atlas").textContent);
const choice = document.getElementById("question");
const types = document.getElementById("types");
function add(parent, tag, text) {
  const node = document.createElement(tag);
  if (text !== undefined) node.textContent = text;
  parent.append(node);
  return node;
}
function disclosure(parent, title, context) {
  const box = add(parent, "details");
  const summary = add(box, "summary", title);
  if (context) summary.setAttribute("aria-label", title + " · " + context);
  return box;
}
function transcriptions(parent, rows, context) {
  if (!rows.length) {
    add(parent, "small", "No catalog transcription linked to this grant. The grant still applies.");
    return;
  }
  const box = disclosure(parent, "Transcriptions (" + rows.length + ")", context);
  for (const row of rows) {
    const item = add(box, "div");
    item.className = "passage";
    const language = row.language === "grc" ? "Greek" : "Latin";
    add(item, "b", language + " · " + row.id);
    add(item, "div", row.work + " · " + row.locator);
    add(item, "blockquote", row.excerpt).lang = row.language;
    add(item, "p", "Local gloss · " + row.gloss);
    add(item, "p", "Local reading · " + row.reading);
    add(item, "small", "Edition · " + row.edition + " · " + row.url);
  }
}
function coverageControl(box, counts, context, id) {
  const {covered, total} = counts;
  add(box, "div", "Direct grant leaves linked · " + covered + "/" + total + " · " +
      (total - covered) + " uncovered");
  if (!covered) return;
  const title = "Show uncovered leaves only";
  const label = add(box, "label");
  label.className = "filter";
  const filter = add(label, "input");
  filter.type = "checkbox";
  filter.id = id;
  filter.setAttribute("aria-label", title + " · " + context);
  label.append(title);
  const notice = add(box, "small");
  notice.setAttribute("role", "status");
  filter.addEventListener("change", () => {
    box.classList.toggle("uncovered-only", filter.checked);
    notice.textContent = !filter.checked ? "Full proof shown." :
      covered === total ? "No uncovered leaves in this proof." :
      "Only paths to uncovered leaves are shown. The verdict is unchanged.";
  });
}
// Proof edges are the interpreter's selected premises. For an absent sign
// follow each candidate rule in the acyclic ground graph instead.
function trace(parent, doc, literal, context, role, path = []) {
  const branch = add(parent, "div");
  branch.className = "branch";
  const proof = doc.proofs[literal];
  add(branch, "small", role);
  add(branch, "code", literal);
  if (proof) {
    const counts = doc.coverage?.[literal];
    if (counts && counts.covered === counts.total) branch.classList.add("covered");
    add(branch, "div", proof.kind + " · " + proof.origin);
    if (proof.kind === "Direct grant") {
      // A shared proof can repeat even the same immediate premise and parent.
      const route = path.length ? " · Path " + path.join(".") : "";
      transcriptions(branch, doc.passages[literal] || [], context + route + " · " + role +
                     (role === "Local conclusion" ? "" : " · " + literal));
    }
    proof.premises.forEach((p, i) =>
      trace(branch, doc, p, context, "Local premise " + (i + 1) + " for " + literal,
            path.concat(i + 1)));
    return;
  }
  const rules = data.rules[literal] || [];
  if (!rules.length) add(branch, "div", "Missing · no grant or concluding rule");
  for (const rule of rules) {
    add(branch, "div", "Blocked · " + rule.name + " · " + rule.reason);
    const missing = rule.premises.filter(p => !doc.proofs[p]);
    add(branch, "small", "Missing premises · " + missing.join(", "));
    // Alternatives can share the same proof at the same premise position.
    rule.premises.forEach((p, i) =>
      trace(branch, doc, p, context + " · Candidate rule " + rule.name,
            "Candidate premise for " + rule.name, path.concat(i + 1)));
  }
}
function signs(parent, doc, q, side, index) {
  for (const [sign, p] of [["Affirmation", q.formula], ["Denial", q.opposite]]) {
    const proof = doc.proofs[p];
    const context = side + " · " + sign + " · " + p;
    const box = disclosure(parent, sign + " · " + (proof ? proof.kind : "No proof"), side + " · " + p);
    if (doc.coverage) {
      box.id = "proof" + index + sign;
      if (proof) coverageControl(box, doc.coverage[p], context, "filter" + index + sign);
      else add(box, "small", "No proof to audit. Coverage does not apply.");
    }
    trace(box, doc, p, context, proof ? "Local conclusion" : "Unproved target");
  }
}
// Start from grants, not published conclusions. A local premise can replace
// a derivation, but a duplicate document grant keeps its original locator.
function trialProofs(doc, local) {
  const proofs = Object.create(null);
  for (const p of Object.keys(doc.grants)) proofs[p] = doc.proofs[p];
  for (const p of local) {
    proofs[p] ??= {kind:"Hypothetical grant", origin:"This trial only", premises:[]};
  }
  let changed;
  do {
    changed = false;
    for (const [p, i] of data.trial.steps) {
      const rule = data.rules[p][i];
      if (!proofs[p] && rule.premises.every(x => proofs[x])) {
        proofs[p] = {kind:"Derived", origin:rule.name + " · " + rule.reason, premises:rule.premises};
        changed = true;
      }
    }
  } while (changed);
  return proofs;
}
function trialPanel(card, index, select) {
  const local = new Set();
  const box = add(card, "div");
  box.className = "trial";
  add(box, "h2", "What if?");
  add(box, "small", "This panel only. ! marks a denial. Changing this document clears the trial.");
  const label = add(box, "label", "Hypothetical grant");
  const picker = add(box, "select");
  label.htmlFor = picker.id = "grant" + index;
  for (const p of data.trial.choices) picker.add(new Option(p, p));
  // Native selects can clip the distinguishing argument on narrow screens.
  const selection = add(box, "code");
  selection.className = "selection";
  function preview() {
    selection.textContent = "Selected · " + picker.value;
  }
  picker.addEventListener("change", preview);
  const commit = add(box, "button", "Add grant");
  commit.id = "add" + index;
  const reset = add(box, "button", "Reset trial");
  reset.id = "reset" + index;
  const output = add(box, "div");
  output.setAttribute("aria-live", "polite");
  function update() {
    preview();
    const doc = data.documents[select.value];
    const side = (index ? "Second" : "First") + " document · " + select.value + " · hypothetical";
    for (const control of [picker, commit, reset]) {
      control.setAttribute("aria-label", (control === picker ? label : control).textContent + " · " + side);
    }
    output.replaceChildren();
    if (!local.size) {
      add(output, "small", "No hypothetical grants.");
      return;
    }
    add(output, "b", "Hypothetical grants (" + local.size + ")");
    const list = add(output, "ul");
    for (const p of local) {
      const position = list.children.length;
      const item = add(list, "li");
      const remove = add(item, "button", "Remove " + p);
      remove.id = "remove" + index + "-" + position;
      remove.setAttribute("aria-label", remove.textContent + " · " + side);
      if (Object.hasOwn(doc.grants, p)) add(item, "small", "Already granted by the document.");
      remove.addEventListener("click", () => {
        local.delete(p);
        update();
        // Continue with the next grant, or the preceding one at the end.
        const remaining = output.querySelectorAll("li button");
        (remaining[position] || remaining[position - 1] || picker).focus();
      });
    }
    const proofs = trialProofs(doc, local);
    function verdict(p) {
      const denial = proofs["!" + p];
      return proofs[p] ? (denial ? "BOTH" : "SUPPORTED") : (denial ? "OPPOSED" : "OPEN");
    }
    const q = data.questions[choice.selectedIndex];
    if (q.error) {
      add(output, "strong", "Hypothetical · " + q.error + " · no verdict");
    } else {
      add(output, "code", q.formula);
      add(output, "strong", "Hypothetical · " + verdict(q.formula));
      add(output, "div", "Published · " + doc.statuses[q.formula]);
      signs(output, {proofs, passages:doc.passages}, q, side, index);
    }
    const changes = Object.entries(doc.statuses).filter(([p, old]) => verdict(p) !== old);
    add(output, "b", "Changed answers (" + changes.length + ") · published → hypothetical");
    const delta = add(output, "ul");
    for (const [p, old] of changes) add(delta, "li", p + " · " + old + " → " + verdict(p));
  }
  function clear() {
    local.clear();
    picker.selectedIndex = 0;
    update();
  }
  commit.addEventListener("click", () => {
    local.add(picker.value);
    update();
  });
  reset.addEventListener("click", clear);
  return {update, clear};
}
function panel(key, index) {
  const card = add(document.querySelector("main"), "article");
  const label = add(card, "label", index ? "Second document" : "First document");
  const select = add(card, "select");
  label.htmlFor = select.id = "doc" + index;
  for (const [code, doc] of Object.entries(data.documents)) {
    select.add(new Option(code + " · " + doc.title, code));
  }
  select.value = key;
  const result = add(card, "div");
  result.setAttribute("aria-live", "polite");
  const trial = trialPanel(card, index, select);
  function update() {
    const doc = data.documents[select.value];
    const side = label.textContent + " · " + select.value;
    const q = data.questions[choice.selectedIndex];
    result.replaceChildren();
    add(result, "h2", doc.title);
    add(result, "div", "Published answer");
    if (q.error) {
      add(result, "strong", q.error + " · no verdict").className = "error";
    } else {
      add(result, "strong", doc.statuses[q.formula]);
      signs(result, doc, q, side, index);
    }
    const source = disclosure(result, "Passages and direct grants (" +
                              Object.keys(doc.grants).length + ")", side);
    add(source, "p", doc.mapping);
    add(source, "small", "Edition · " + doc.url);
    for (const [literal, locator] of Object.entries(doc.grants)) {
      const row = add(source, "div");
      row.className = "branch";
      add(row, "small", locator);
      add(row, "code", literal);
      const context = side + " · Direct grant · " + literal;
      transcriptions(row, doc.passages[literal] || [], context);
      const denied = literal.startsWith("!");
      const formula = denied ? literal.slice(1) : literal;
      const sign = denied ? "Denial" : "Affirmation";
      const ask = add(row, "button", "Ask " + formula);
      ask.setAttribute("aria-label", ask.textContent + " · " + context + " · Show " + sign);
      ask.addEventListener("click", () => {
        choice.selectedIndex = formulaIndex.get(formula);
        compare();
        publish();
        const proof = document.getElementById("proof" + index + sign);
        proof.open = true;
        proof.querySelector("summary").focus();
      });
    }
  }
  // Compare with the rendered key, even if history restored a form value.
  function refresh(next, questionChanged) {
    select.value = next;
    const changed = key !== next;
    if (!changed && !questionChanged) return;
    key = next;
    const focused = document.activeElement;
    update();
    if (changed) trial.clear();
    else trial.update();
    if (!focused.isConnected) select.focus();
  }
  select.addEventListener("change", () => refresh(select.value, false));
  select.addEventListener("change", publish);
  return {select, refresh};
}
// A named reading can elaborate to the same formula as a typed option.
const formulaIndex = new Map();
for (const q of data.questions) {
  if (q.label === q.formula) formulaIndex.set(q.formula, choice.length);
  choice.add(new Option(q.label));
}
choice.selectedIndex = 0;
const panels = data.start.map(panel);
let renderedQuestion;
function compare(keys = panels.map(p => p.select.value)) {
  renderedQuestion = choice.selectedIndex;
  const q = data.questions[choice.selectedIndex];
  types.replaceChildren();
  if (q.error) {
    add(types, "strong", q.error).className = "error";
    add(types, "div", q.message);
  } else {
    add(types, "code", q.formula);
    if (!q.arguments.length) add(types, "small", "No arguments");
    q.arguments.forEach((arg, i) => add(types, "div",
      (i + 1) + ". " + arg.term + " (" + arg.actual + ") · requires " + arg.expected));
  }
  panels.forEach((panel, i) => panel.refresh(keys[i], true));
}
function publish() {
  const [left, right] = panels.map(p => encodeURIComponent(p.select.value));
  location.hash = "q=" + encodeURIComponent(choice.value) + "&left=" + left + "&right=" + right;
}
function selection() {
  const fields = new URLSearchParams(location.hash.slice(1));
  const names = ["q", "left", "right"];
  const index = data.questions.findIndex(q => q.label === fields.get("q"));
  const keys = [fields.get("left"), fields.get("right")];
  if ([...fields].length === names.length && names.every(name => fields.getAll(name).length === 1)
      && index >= 0 && keys.every(key => Object.hasOwn(data.documents, key))) {
    return [index, ...keys];
  }
  return [0, ...data.start];
}
function restore() {
  const [index, ...keys] = selection();
  choice.selectedIndex = index;
  // Our own hashchange must leave the shortcut's open proof and focus intact.
  if (index !== renderedQuestion) compare(keys);
  else panels.forEach((panel, i) => panel.refresh(keys[i], false));
  // Collapsing a long transcription can move a surviving control off screen.
  const focused = document.activeElement;
  if (focused.matches(":focus-visible")) focused.scrollIntoView({block:"nearest"});
}
choice.addEventListener("change", () => compare());
choice.addEventListener("change", publish);
window.addEventListener("hashchange", restore);
restore();
</script>
</html>
"""


def _publish(path, page):
    # Keep the parent spelling intact so the filesystem handles link/..
    # identically for creation and replacement.
    stage = path.parent / f".atlas-{token_hex(16)}.tmp"
    created = False

    def create_stage(name, flags):
        # Stream setup can still fail after exclusive creation succeeds.
        nonlocal created
        fd = os.open(name, flags, 0o600)
        created = True
        return fd

    try:
        with io.open(stage, "x", encoding="utf-8", opener=create_stage) as stream:
            written = stream.write(page)
            if written != len(page):
                raise OSError(f"short write ({written} of {len(page)} characters)")
        stage.replace(path)
    except BaseException:
        if created:
            stage.unlink(missing_ok=True)
        raise


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, metavar="FILE")
    args = parser.parse_args(argv)
    try:
        page = render()
    except (ValueError, OSError) as error:
        parser.exit(1, f"{parser.prog}: {error}\n")
    try:
        _publish(args.output, page)
    except OSError as error:
        detail = error.strerror or str(error)
        parser.exit(1, f"{parser.prog}: cannot publish {args.output}: {detail}\n")


if __name__ == "__main__":
    main()
