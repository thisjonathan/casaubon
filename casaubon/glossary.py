"""Print a self-contained HTML reference for the typed dialogue language."""
import argparse
from collections import defaultdict
from html import escape
import sys


_HEADER = """<!doctype html>
<html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Casaubon · Predicate and sort reference</title>
<style>
body { margin:auto; max-width:65rem; padding:1rem; color:#243344; background:#faf9f5;
       font:1rem/1.55 system-ui,sans-serif; overflow-wrap:anywhere }
h1,h2,h3 { font-family:Georgia,serif; line-height:1.2; color:#183952 }
h2 { margin-top:2em; border-bottom:2px solid #a96943 }
h3 { font-size:1.35rem; margin:.4em 0 }
article,section { background:white; margin:1rem 0; padding:1rem; border:1px solid #cbd3d8 }
a { color:#075d70; text-underline-offset:.18em }
nav a { display:inline-block; padding:.35rem .5rem; max-width:100%; box-sizing:border-box }
code { font-size:1em; color:#72351e }
ul { padding-left:1.2rem }
li { margin:.5em 0 }
summary { cursor:pointer; color:#075d70; font-weight:bold; padding:.35em 0 }
:target { background:#fff3d7 }
:focus-visible { outline:3px solid #853b13; outline-offset:2px }
[id] { scroll-margin:1rem }
</style>
<main>
<h1 id="index" tabindex="-1">Predicate and sort reference</h1>
<nav aria-label="Contents"><a href="#predicates">Predicates</a>
<a href="#sorts">Sorts</a> <a href="#texts">Transcriptions</a> <a href="#rules">Rules</a></nav>
<p>Copy a formula after <b>A ?</b> in a dialogue. A leading <b>!</b> marks signed denial.
Direct grants are editorial mappings. Derived claims follow by rule within one document.
Follow a premise to trace its grounds.</p>
<p>Trial judgments use the transcript’s own context, including hypothetical commitments.
OPEN means neither sign follows there. Agda checks proofs against emitted contexts only.</p>"""


def _link(target, label):
    return f'<a href="#{escape(target)}">{escape(label)}</a>'


def _claim(p, target=None):
    from .terms import require_canonical

    require_canonical(p)
    code = f'<code class="claim">{escape(p)}</code>'
    return f'<a href="#{escape(target)}">{code}</a>' if target else code


def _head(p):
    from .terms import parse_claim

    return parse_claim(p).atom.head


def _fact(key, p, proof, anchors, excerpts):
    from .corpus import DOCS

    doc = DOCS[key]
    head = _head(p)
    predicate = _link("pred-" + head, "Predicate " + head)
    if p in doc.claims:
        kind = "Direct"
        source = escape(doc.claims[p])
        if excerpts[key, p]:
            source += " · Transcriptions " + ", ".join(excerpts[key, p])
    else:
        kind = "Derived"
        name = proof.origin.partition(" · ")[0]
        source = _link("rule-" + name, name)
        if proof.premises:
            source += " from " + " and ".join(
                _claim(q.claim, anchors[key, q.claim]) for q in proof.premises)
    return (f'<li id="{anchors[key, p]}" tabindex="-1"><strong>{kind}</strong> · {escape(key)} · '
            f'{_claim(p)} · {predicate} · {escape(doc.case)} · {source}</li>')


def _phrase_note(move):
    from .language import lookup_phrase

    if move.op not in ("?", "+", "-") or len(move.actors) != 1:
        return ""
    command = move.text.partition("#")[0].strip()
    phrase = lookup_phrase(command.split(None, 2)[2])
    if phrase is None:
        return ""
    # Questions and commitments leave the speaker's reading unchanged.
    sense = move.after.voices[move.actors[0]].lexicon[phrase.key]
    return (f"<br>Phrase · <code>{escape(command)}</code> · Reading · "
            f"<code>{escape(phrase.key)}={escape(sense)}</code>")


def _trials():
    from . import dialogue

    trials = defaultdict(list)
    for case in dialogue.CASES.values():
        location = case.name + "/dialogue.txt"
        try:
            lines = case.path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError as error:
            error.dialogue_path = location
            raise
        for move in dialogue.iter_history(lines, location):
            for index, (docs, local, p, verdict, location) in enumerate(move.samples):
                # Subsequent samples are clashes in the revised context.
                note = _phrase_note(move) if index == 0 else ""
                books = ", ".join(map(escape, docs)) or "none"
                assumptions = ", ".join(map(_claim, local)) or "none"
                trials[_head(p)].append(
                    f"{_claim(p)} · {verdict.upper()} · {escape(location)}"
                    f"<br>Documents · {books}<br>Hypothetical commitments · {assumptions}{note}")
    return trials


def render():
    """Build the complete offline page from the current registry and signature."""
    # These imports discover case files, so defer them until after CLI parsing.
    from . import catalog, dialogue
    from .corpus import DOCS, PREDS, RULES, SORTS
    from .terms import parse_claim

    dialogue.validate()
    facts = defaultdict(list)
    anchors = {}
    used_terms = set()
    for key in sorted(DOCS):
        for p, proof in sorted(dialogue.close([key]).items()):
            anchors[key, p] = f"fact-{len(anchors)}"
            atom = parse_claim(p).atom
            used_terms.update(t.name for t in atom.args)
            facts[atom.head].append((key, p, proof))

    passages = sorted((x for x in catalog.load() if x.grants), key=lambda x: x.id)
    excerpts = defaultdict(list)
    for x in passages:
        for p in x.grants:
            excerpts[x.document, p].append(_link("text-" + x.id, x.id))

    trials = _trials()

    roles = defaultdict(list)
    for name, rule in sorted(RULES.items()):
        for head in sorted({_head(p) for p in rule.premises}):
            roles[head, "Premise"].append(_link("rule-" + name, name))
        roles[_head(rule.conclusion), "Conclusion"].append(_link("rule-" + name, name))

    out = [_HEADER]
    for title, prefix, entries in (("Predicates", "pred", PREDS), ("Sorts", "sort", SORTS)):
        out.append(f'<h2 id="{title.lower()}" tabindex="-1">{title}</h2>')
        out.append(f'<nav aria-label="{title}">')
        out.extend(_link(prefix + "-" + name, name) for name in sorted(entries))
        out.append("</nav>")

    back = _link("index", "Back to index")
    out.append("<p>Unused means absent from all single-document closures. "
               "Axis lists the units of exact counts. A count excludes other "
               "numbers on that axis only.</p>")
    for sort, terms in sorted(SORTS.items()):
        out.append(f'<section id="sort-{escape(sort)}" tabindex="-1"><h3>{escape(sort)}</h3>')
        names = [f"<code>{escape(t)}</code>" + ("" if t in used_terms else " · unused")
                 for t in terms]
        positions = [_link("pred-" + h, f"{h} · {i}")
                     for h, domain in sorted(PREDS.items())
                     for i, s in enumerate(domain, 1) if s == sort]
        out.append(", ".join(names) + "<p>Argument positions · "
                   + (", ".join(positions) or "unused") + f"</p>{back}</section>")

    out.append("<h2>Signed examples by predicate</h2>")
    for head, domain in sorted(PREDS.items()):
        out.append(f'<article id="pred-{escape(head)}" tabindex="-1"><h3><code>{escape(head)}</code></h3>')
        positions = [_link("sort-" + s, f"{i} · {s}") for i, s in enumerate(domain, 1)]
        out.append(f"<p>Arity {len(domain)} · " + (" / ".join(positions) or "nullary, no arguments") + "</p>")
        for role in ("Premise", "Conclusion"):
            links = roles[head, role]
            if len(links) > 5:
                out.append(f"<details><summary>{role} in {len(links)} rules</summary>"
                           + ", ".join(links) + "</details>")
            else:
                out.append(f"<p>{role} in " + (", ".join(links) or "no rules") + "</p>")

        if not facts[head]:
            out.append("<p>Unused in single-document closures.</p>")
        else:
            direct = sum(p in DOCS[key].claims for key, p, _ in facts[head])
            out.append(f"<p>Direct grants · {direct} / Derived · {len(facts[head]) - direct}</p><ul>")
            out.extend(_fact(key, p, proof, anchors, excerpts) for key, p, proof in facts[head])
            out.append("</ul>")
        if trials[head]:
            out.append(f"<details><summary>Trial judgments ({len(trials[head])})</summary><ul>")
            out.extend(f"<li>{row}</li>" for row in trials[head])
            out.append("</ul></details>")
        out.append(back + "</article>")

    out.append('<h2 id="texts" tabindex="-1">Mapped transcriptions</h2>')
    for x in passages:
        out.append(f'<section id="text-{x.id}" tabindex="-1"><h3>{x.id} · {x.document} · {x.language}</h3>')
        out.append(f'<p lang="{x.language}">{escape(x.excerpt)}</p>')
        out.append(f"<p>{escape(x.work)} · {escape(x.locator)} · {escape(x.edition)} · {escape(x.url)}</p>")
        out.append(f"<p>Local gloss · {escape(x.gloss)}</p><p>Editorial reading · {escape(x.reading)}</p>")
        out.append("Direct grants · " + ", ".join(_claim(p, anchors[x.document, p]) for p in x.grants))
        out.append(f"<p>{back}</p></section>")

    out.append('<h2 id="rules" tabindex="-1">Ground rules</h2>')
    for name, rule in sorted(RULES.items()):
        inputs = " and ".join(_claim(p, "pred-" + _head(p)) for p in rule.premises)
        result = _claim(rule.conclusion, "pred-" + _head(rule.conclusion))
        out.append(f'<section id="rule-{escape(name)}" tabindex="-1"><h3>{escape(name)}</h3>')
        out.append(f'{inputs} → {result}<p>{escape(rule.reason)}</p>{back}</section>')
    out.append("</main></html>")
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    # Discovery checks that each transcript exists before rendering reads it.
    try:
        from . import registry
    except (ValueError, OSError) as error:
        parser.exit(1, f"{parser.prog}: case registry: {error}\n")
    try:
        page = render()
    except (ValueError, OSError) as error:
        path = getattr(error, "dialogue_path", None)
        detail = f"{path}: {error}" if path else str(error)
        parser.exit(1, f"{parser.prog}: {detail}\n")
    sys.stdout.buffer.write(page.encode("utf-8"))


if __name__ == "__main__":
    main()
