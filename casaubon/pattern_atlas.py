"""Write an offline, interactive comparison of the named fork and chain."""

import argparse
from itertools import permutations
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from . import explore


def snapshot(model):
    return dict(vertices=model.vertices, names=model.names,
                edges=sorted(model.relations["E"]))


def _trial(source, target, initial, sorts=None):
    """Index every occurrence of a vertex by the same assignment slot."""
    explore._check_signature(source, target)
    (kinds, _), (_, domain) = explore._domains((source, target), sorts)
    right = {v: i for i, v in enumerate(target.vertices)}
    slots = []
    for x in source.vertices:
        names = [n for n, v in source.names.items() if v == x]
        choices = [right[y] for y in domain[kinds[x]]
                   if all(target.names[n] == y for n in names)]
        image = right[initial[x]]
        if image not in choices:
            raise ValueError("initial image violates a name or sort")
        slots.append(dict(vertex=x, sort=kinds[x], names=names, choices=choices, image=image))

    def facts(model):
        index = {v: i for i, v in enumerate(model.vertices)}
        return [(key, [index[x] for x in row]) for key, row in explore._facts(model)]

    return dict(slots=slots, targets=target.vertices, facts=facts(source), allowed=facts(target))


def _examples():
    # The sorted pair in docs/explore and one graph from the rooted
    # two-vertex family in tests/test_countermodels.py.
    vertices = (0, 1, 2)
    kinds = {0: "person", 1: "text", 2: "person"}
    left = explore.Model(vertices, {"R": {(0, 1)}, "S": {(1, 0)}})
    right = explore.Model(vertices, {"R": {(0, 1)}, "S": {(1, 2)}})
    loop = explore.Model((0, 1), {"E": {(0, 1), (1, 1)}}, {"root": 0})
    return [_trial(left, right, {v: v for v in vertices}, (kinds, kinds)),
            _trial(loop, loop, {0: 0, 1: 1})]


def comparisons():
    for reach in (False, True):
        fork = explore.graph(explore.FORK, named=True, reach=reach)
        for order in permutations(fork.vertices):
            chain = explore.graph(explore.CHAIN, named=True, reach=reach)
            chain.names = dict(zip(fork.names, order, strict=True))
            product = explore.product(fork, chain)
            core, retract = explore.core(product)
            full = snapshot(product)
            yield dict(order=order, reach=reach, fork=snapshot(fork),
                       chain=snapshot(chain), product=full, core=snapshot(core),
                       images=[retract[v] for v in product.vertices],
                       trial=_trial(product, core, retract),
                       retained=[e in core.relations["E"] for e in full["edges"]])


def embed(value):
    """Keep JSON in the script data state even for HTML end tags and comments."""
    return json.dumps(value, ensure_ascii=True).replace("<", r"\u003c")


def render():
    page = PAGE.replace("@EXAMPLES@", embed(_examples()))
    return page.replace("@DATA@", embed(list(comparisons())))


PAGE = """<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The fourth witness · Casaubon</title>
<style>
* {box-sizing:border-box}
body {margin:0 auto; padding:1.4rem 4%; max-width:1080px; color:#152e39;
      background:#f7f5ef; font:1rem/1.5 system-ui,sans-serif}
header {border-top:4px solid #12665f; padding-top:1rem}
small, caption {font-weight:700; letter-spacing:.08em; color:#14635e}
h1,h2 {font-family:Georgia,serif; margin:0; line-height:1.2}
h1 {font-size:clamp(2rem,5vw,3.2rem)}
p {margin:.5rem 0 1rem; max-width:76ch}
.controls,.graphs {display:grid; gap:1rem}
.controls {grid-template-columns:repeat(3,1fr)}
label {font-weight:600}
select {display:block; font:inherit; width:100%; margin-top:.25rem; color:inherit;
        background:white; padding:.55rem; border:1px solid #597078; border-radius:.4rem}
:focus-visible {outline:3px solid #ad401b; outline-offset:3px}
#trace {background:#153944; color:white; border-radius:.5rem; padding:.9rem 1rem;
        margin:1rem 0; max-width:none}
.graphs {grid-template-columns:1fr 1fr}
article {background:white; border:1px solid #cdd7d4; padding:1rem; border-radius:.6rem}
article div {color:#415963}
svg {display:block; margin:auto; width:100%; max-width:370px}
text {font:bold 16px system-ui; text-anchor:middle; fill:#153944}
rect {fill:#f1f5f4; stroke:#526e74; stroke-width:1.5}
.named rect {stroke-width:2.5; stroke:#12665f; fill:#dff3eb}
.active rect {fill:#ffdf9f; stroke:#88350f; stroke-width:3}
.pick {cursor:pointer}
.pick:hover rect {stroke:#88350f; stroke-width:3}
table {border-collapse:collapse; width:100%; background:white; text-align:left}
caption {text-align:left; margin:1.4rem 0 .4rem}
td,th {padding:.55rem; border-bottom:1px solid #d6dedc}
thead {background:#dff3eb}
tr.selected {background:#ffdf9f}
td span {display:inline-block; margin-right:.9rem}
#checker {margin-top:1rem; padding:1rem; background:#e7efeb; border-radius:.6rem}
#checker .controls {align-items:end}
#checker label {min-width:0}
button {font:inherit; padding:.4rem .8rem; border:1px solid #12665f;
        background:white; color:#12534e; border-radius:.4rem; cursor:pointer}
#verdict {font-weight:700; margin:.75rem 0}
.missing {color:#8b2c0d; background:#fff0e8}
#assignments {display:flex; flex-wrap:wrap; gap:.4rem; padding:0; list-style:none}
#assignments li {padding:.25rem .5rem; background:white; border-radius:.3rem}
#assignments .selected {background:#ffdf9f}
#checker td,#checker th {overflow-wrap:anywhere}
@media(max-width:960px) {
 .controls {grid-template-columns:1fr; gap:.5rem}
}
@media(max-width:650px) {
 .graphs {grid-template-columns:1fr}
 article {padding:.75rem}
 td,th {padding:.4rem .18rem; font-size:.875rem}
}
</style>
<header>
<small>CASAUBON / PATTERNS</small>
<h1>The fourth witness</h1>
<p>Who points to c? With the original alignment and immediate arrows, the fork
uses a and the chain uses b. Their pair (a,b) supplies a fourth vertex alongside
the three fixed names.</p>
</header>
<main>
<noscript>Enable JavaScript to explore the diagrams and tables offline.</noscript>
<div class="controls">
<label>Chain positions for a, b, c<select id="alignment"></select></label>
<label>Arrows in each input<select id="relation">
<option>Immediate</option><option>Reachability (nonempty paths)</option>
</select></label>
<label>Trace product vertex<select id="vertex"></select></label>
</div>
<p id="trace" role="status" aria-atomic="true"></p>
<p>Choose a pair above or click a product vertex. Gold follows your selection.
Brackets show fixed names. Solid product arrows survive in the core.
Dashed arrows map to surviving arrows.</p>
<div class="graphs" id="graphs"></div>
<section id="checker" aria-labelledby="checkTitle">
<h2 id="checkTitle">Check a custom map</h2>
<p>Try a hypothetical map. Each vertex has one image of the same sort
everywhere it occurs. Names in brackets stay fixed. The diagrams above
keep the original retraction.</p>
<div class="controls">
<label>Trial<select id="trial">
<option>Product → core</option>
<option>Person and text</option>
<option>Rooted loop</option>
</select></label>
<label>Source vertex<select id="source"></select></label>
<label>Target image<select id="image"></select></label>
</div>
<p id="verdict" role="status" aria-atomic="true"></p>
<button type="button" id="reset">Reset map</button>
<ul id="assignments" aria-label="Trial vertex images"></ul>
<table>
<caption id="incident"></caption>
<thead><tr><th>Source fact</th><th>Image</th><th>In target?</th></tr></thead>
<tbody id="facts"></tbody>
</table>
<p id="targetFacts"></p>
</section>
<table>
<caption>Projections and retraction</caption>
<thead><tr><th>Pair</th><th>Fork</th><th>Chain</th><th>Image</th><th>Name</th></tr></thead>
<tbody id="maps"></tbody>
</table>
<p>Every pair equal to its image stays fixed, including unnamed witnesses.
A dash means no name.</p>
<table>
<caption>Directed edges</caption>
<thead><tr><th>Graph</th><th>Source → target</th></tr></thead>
<tbody id="edges"></tbody>
</table>
<p>The product pairs assignments. The core preserves the existence of solutions
to existential conjunctions of facts and equalities, but several assignments
can have the same image.</p>
</main>
<script type="application/json" id="data">@DATA@</script>
<script type="application/json" id="examples">@EXAMPLES@</script>
<script>
"use strict";
const byId = id => document.getElementById(id);
const cases = JSON.parse(byId("data").textContent);
const alignment = byId("alignment"), relation = byId("relation"), vertex = byId("vertex");
const label = v => Array.isArray(v) ? "(" + v.join(",") + ")" : String(v);
const same = (x,y) => label(x) === label(y);
const nameOf = (model,v) => Object.keys(model.names).find(k => same(model.names[k],v));
for (const c of cases.filter(c => !c.reach)) alignment.add(new Option(c.order.join(", ")));
for (const v of cases[0].product.vertices) vertex.add(new Option(label(v)));
alignment.selectedIndex = relation.selectedIndex = 0;
vertex.selectedIndex = cases[0].product.vertices.findIndex(v => !nameOf(cases[0].product,v)
    && cases[0].core.vertices.some(w => same(v,w)));

function add(parent,tag,text) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  parent.append(element);
  return element;
}
function draw(parent,tag,attributes) {
  const el = document.createElementNS("http://www.w3.org/2000/svg",tag);
  for (const [key,value] of Object.entries(attributes)) el.setAttribute(key,value);
  parent.append(el);
  return el;
}

// In both pair graphs every edge runs from a source to a sink.
// Reserve the bottom row for isolated pairs, including any isolated names.
function layout(key,model) {
  if (key === "fork") return [[52,55],[263,25],[263,85]];
  if (key === "chain") return [[50,76],[160,76],[270,76]];
  const column = i => [...new Set(model.edges.map(e => label(e[i])))];
  const degree = v => model.edges.filter(e => label(e[1])===v).length;
  const left = column(0), right = column(1).sort((a,b) => degree(a)-degree(b));
  const isolated = model.vertices.map(label).filter(v => !left.includes(v) && !right.includes(v));
  return model.vertices.map(v => {
    const s = label(v);
    for (const side of [left,right]) {
      const i = side.indexOf(s);
      if (i >= 0) return [side === left ? 49 : 271, (i+.5)*208/side.length];
    }
    return [(isolated.indexOf(s)+.5)*320/isolated.length,248];
  });
}
function diagram(key,title,model,selected,retained) {
  const card = add(byId("graphs"),"article");
  add(card,"h2",title);
  const n = model.edges.length;
  add(card,"div",model.vertices.length+" vertices · "+n+(n===1?" edge":" edges"));
  const pairs = key==="product" || key==="core";
  const svg = draw(card,"svg",{"aria-hidden":"true",viewBox:"0 0 320 "+(pairs?276:112)});
  const marker = draw(draw(svg,"defs",{}),"marker",{id:key,markerWidth:6,markerHeight:6,
    refX:5,refY:3,orient:"auto"});
  draw(marker,"path",{d:"M0 0 L6 3 L0 6 Z",fill:"#153944"});
  const points = layout(key,model);
  const index = v => model.vertices.findIndex(w => same(v,w));
  const radius = pairs ? 45 : 32;
  model.edges.forEach(([u,v],i) => {
    const [x,y] = points[index(u)], [a,b] = points[index(v)];
    const shortcut = key==="chain" && index(v)-index(u)>1;
    const incoming = model.edges.filter(e => same(e[1],v));
    const offset = !pairs || incoming.length===1 ? 0 : same(incoming[0][0],u) ? -9 : 9;
    const path = shortcut ? "M50 55 Q160 -34 270 52" :
      "M"+(x+radius)+" "+y+" L"+(a-radius-4)+" "+(b+offset);
    draw(svg,"path",{d:path,fill:"none",stroke:"#153944","stroke-width":2.3,
      "stroke-dasharray":retained && !retained[i] ? "6 4" : "none",
      "marker-end":"url(#"+key+")"});
  });
  model.vertices.forEach((v,i) => {
    const [x,y] = points[i], name = nameOf(model,v);
    const group = draw(svg,"g",{class:(name?"named ":"")+(same(v,selected)?"active ":"")
      +(key==="product"?"pick":"")});
    draw(group,"rect",{x:x-radius,y:y-19,width:radius*2,height:38,rx:12});
    draw(group,"text",{x,y:y+5}).textContent = label(v)+(name?" ["+name+"]":"");
    if (key==="product") group.onclick = () => {vertex.selectedIndex=i; update();};
  });
}

const examples = JSON.parse(byId("examples").textContent);
const trial = byId("trial"), source = byId("source"), imageSelect = byId("image");
let model, images;
trial.selectedIndex = 0;

function checkMap() {
  const i = source.selectedIndex;
  const target = j => label(model.targets[j]);
  const origin = j => label(model.slots[j].vertex);
  const fact = (key,row,show) => key+"("+row.map(show).join(", ")+")";
  const assignments = byId("assignments"), facts = byId("facts");
  assignments.replaceChildren();
  facts.replaceChildren();
  model.slots.forEach((slot,j) => {
    const item = add(assignments,"li",namedVertex(slot)+" → "+target(images[j]));
    if (i===j) item.className="selected";
  });
  let incident = 0;
  const failures = [];
  for (const [key,row] of model.facts) {
    const mapped = row.map(j => images[j]);
    const ok = model.allowed.some(([k,r]) => key===k && r.length===mapped.length &&
      r.every((v,j) => v===mapped[j]));
    const before = fact(key,row,origin), after = fact(key,mapped,target);
    if (!ok) failures.push(before+" → "+after);
    const tr = add(facts,"tr");
    if (row.includes(i)) {
      incident++;
      tr.className="selected";
    }
    add(tr,"th",before).scope="row";
    add(tr,"td",after);
    const result = add(tr,"td",ok ? "Yes" : "Missing");
    if (!ok) result.className="missing";
  }
  byId("verdict").textContent = origin(i)+" → "+target(images[i])+
    (model.slots[i].names.length ? " (fixed name)" : "")+" · "+
    (failures.length ? "Invalid map. Missing "+failures.length+" of "+model.facts.length+
      ". First failure: "+failures[0] : "Valid map. All "+model.facts.length+" facts preserved.");
  byId("verdict").className = failures.length ? "missing" : "";
  byId("incident").textContent = "All facts · "+incident+" involving "+origin(i)+" in gold";
  byId("targetFacts").textContent = "Target facts: "+
    model.allowed.map(([key,row]) => fact(key,row,target)).join(" · ");
}
function namedVertex(slot) {
  return label(slot.vertex)+slot.names.map(n => " ["+n+"]").join("");
}
function selectSource() {
  const i = source.selectedIndex, slot = model.slots[i];
  imageSelect.replaceChildren();
  for (const j of slot.choices) imageSelect.add(new Option(label(model.targets[j]),j));
  imageSelect.value = images[i];
  imageSelect.disabled = slot.choices.length===1;
  checkMap();
}
function resetMap() {
  images = model.slots.map(s => s.image);
  selectSource();
}
function startMap() {
  model = trial.selectedIndex ? examples[trial.selectedIndex-1] : comparison().trial;
  source.replaceChildren();
  for (const s of model.slots) source.add(new Option(namedVertex(s)+" · "+s.sort));
  source.selectedIndex = Math.max(0,model.slots.findIndex(s => s.choices.length>1));
  resetMap();
}
function comparison() {
  return cases.filter(c => c.reach === (relation.selectedIndex===1))[alignment.selectedIndex];
}
function update() {
  const c = comparison();
  if (!trial.selectedIndex && model !== c.trial) startMap();
  const i = vertex.selectedIndex, pair = c.product.vertices[i], image = c.images[i];
  const name = nameOf(c.product,pair);
  byId("trace").textContent = label(pair)+" · Fork "+pair[0]+" · Chain "+pair[1]+
    " · Core image "+label(image)+(name?" · Fixed name "+name:
    same(pair,image)?" · Unnamed witness retained":" · Folded")+
    " — "+c.core.vertices.length+" vertices remain.";
  for (const id of ["graphs","edges","maps"]) byId(id).replaceChildren();
  for (const [key,title,selected] of [["fork","Fork",pair[0]],["chain","Chain",pair[1]],
       ["product","Product",pair],["core","Core",image]]) {
    const model = c[key], flags = key==="product" ? c.retained : null;
    diagram(key,title,model,selected,flags);
    const row = add(byId("edges"),"tr");
    add(row,"th",title).scope = "row";
    const cell = add(row,"td");
    model.edges.forEach(([x,y],j) => add(cell,"span",label(x)+" → "+label(y)+
      (flags ? (flags[j]?" (retained)":" (folded)") : "")));
  }
  c.product.vertices.forEach((v,j) => {
    const row = add(byId("maps"),"tr");
    if (i===j) row.className="selected";
    add(row,"th",label(v)).scope="row";
    for (const value of [...v,label(c.images[j]),nameOf(c.product,v) || "—"]) add(row,"td",value);
  });
}
function navigate(control,change) {
  function keepVisible() {
    const bounds = control.getBoundingClientRect();
    if (bounds.top < 6 || bounds.bottom > innerHeight-6) control.scrollIntoView({block:"center"});
  }
  // A new navigation gesture supersedes any pending reveal.
  const cancelReveal = () => document.removeEventListener("scrollend",keepVisible);
  control.addEventListener("keydown",cancelReveal);
  control.addEventListener("blur",cancelReveal);
  document.addEventListener("wheel",cancelReveal,{passive:true});
  document.addEventListener("pointerdown",cancelReveal);
  control.onchange = () => {
    change();
    keepVisible();
    // Tab can finish scrolling before PageDown. Recheck both until the next gesture.
    document.addEventListener("scrollend",keepVisible);
  };
  // Closed native selects handle these keys differently across platforms.
  // A preceding PageDown may finish scrolling after the first measurement.
  control.onkeydown = event => {
    if (event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
    const i = control.selectedIndex, last = control.options.length-1;
    const target = {ArrowDown:i+1,ArrowUp:i-1,Home:0,End:last}[event.key];
    if (typeof target !== "number") return;
    event.preventDefault();
    control.selectedIndex = Math.max(0, Math.min(target,last));
    if (control.selectedIndex !== i) change();
    keepVisible();
    if (control.selectedIndex !== i) document.addEventListener("scrollend",keepVisible,{once:true});
  };
}
for (const control of [alignment,relation,vertex]) navigate(control,update);
navigate(trial,startMap);
navigate(source,selectSource);
navigate(imageSelect,() => {
  images[source.selectedIndex] = Number(imageSelect.value);
  checkMap();
});
byId("reset").onclick = resetMap;
update();
</script>
</html>
"""


def _publish(staged, destination, page):
    with staged.open("x", encoding="utf-8", newline="\n") as output:
        if output.write(page) != len(page):
            raise OSError("short write")
    # Only this operation claims the destination. Cleanup owns the staging tree.
    os.link(staged, destination)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, metavar="FILE")
    args = parser.parse_args(argv)
    page = render()
    folder = failure = None
    try:
        with TemporaryDirectory(dir=args.output.parent) as folder:
            try:
                _publish(Path(folder) / "patterns.html", args.output, page)
            except OSError as error:
                # Keep the original reason even if directory cleanup also fails.
                failure = error.strerror or str(error) or "export failed"
    except OSError as error:
        reason = error.strerror or str(error)
        if folder is None:
            parser.error(f"{args.output}: {reason}")
        parser.error(f"{args.output}: {failure or 'published'}. "
                     f"Cleanup of {folder} failed: {reason}")
    if failure is not None:
        parser.error(f"{args.output}: {failure}")


if __name__ == "__main__":
    main()
