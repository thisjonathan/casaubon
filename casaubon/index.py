"""Print an offline Markdown reference to the local documentary mappings."""
import argparse
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from html import escape
import re
import sys
from urllib.parse import quote, urlsplit


def selections(lines, label="session"):
    """Collect every selection, even one replaced or discharged before a query."""
    return _replay(lines, label)[0]


@dataclass(frozen=True)
class _Question:
    line: int
    speakers: str
    text: str
    reading: str | None
    read_line: int | None
    claim: str | None
    documents: tuple[str, ...]
    answer: str
    hypothetical: bool


def _replay(lines, label):
    from .dialogue import Session
    from .language import lookup_phrase

    questions = []
    session = Session(label=label)
    declarations = {}
    scopes = []
    used = set()
    for line in lines:
        before = len(session.samples)
        try:
            reply = session.turn(line)
        except ValueError as error:
            raise ValueError(f"{label}:{session.line} {error}") from error
        used.update(session.books)
        for voice in session.voices.values():
            used.update(voice.books)
        # Session owns the readings. Keep their physical origins in the same scopes.
        words = line.partition("#")[0].split()
        if words == ["push"]:
            scopes.append(declarations.copy())
        elif words == ["pop"]:
            declarations = scopes.pop()
        elif words[1:2] == ["read"]:
            declarations[words[0], words[2]] = session.line
        # Other moves can also record judgments, and diagnostics don't record any.
        if words[1:2] != ["?"]:
            continue
        speakers = words[0]
        text = " ".join(words[2:]).lower()
        reading = read_line = claim = None
        if len(session.samples) > before:
            docs, _, claim, answer, _ = session.samples[-1]
            if phrase := lookup_phrase(text):
                axis = phrase.key
                reading = f"{axis}={session.voices[speakers].lexicon[axis]}"
                read_line = declarations[speakers, axis]
        else:
            docs = ()
            answer = reply[0].split()[0]
        questions.append(_Question(session.line, speakers, text, reading, read_line, claim, docs,
                                   answer.upper(), bool(session.stack)))
    if session.stack:
        raise ValueError(f"{label} has unclosed suppositions")
    return used, questions


def _text(value):
    # Keep source prose on one line and outside Markdown syntax.
    plain = escape(" ".join(value.split()), quote=False)
    return re.sub(r"([\\`*_\[\]|~#])", r"\\\1", plain)


def _registry_text(value):
    # Double only backslash runs next to the escape, so a literal spelling
    # has an even count and a zero-width space adds one more before Markdown.
    value = re.sub(r"(?<!\\)\\+(?=u200b|\u200b)", lambda m: m[0] * 2, value)
    return _text(value.replace("\u200b", r"\u200b"))


def _passage_labels(locators):
    """Number only ambiguous labels, independent of passage order."""
    groups = defaultdict(list)
    for locator in locators:
        groups[_registry_text(locator)].append(locator)
    labels = {}
    for label, group in groups.items():
        if len(group) == 1:
            labels[group[0]] = label
            continue
        number = 1
        for locator in sorted(group):
            # A literal locator may already use a numbered suffix.
            while f"{label} (passage {number})" in groups:
                number += 1
            labels[locator] = f"{label} (passage {number})"
            number += 1
    return labels


def _edition(url):
    parts = urlsplit(url)
    if (not url.lower().startswith("https://") or not parts.hostname
            or parts.username is not None or "\\" in url or not url.isprintable()):
        raise ValueError("expected an HTTPS edition URL")
    # Only the authority can use literal IPv6 brackets. Slice the original
    # spelling so scheme case and trailing empty query/fragment survive.
    end = len("https://") + len(parts.netloc)
    safe = ":/?#@!$&'+,;=%-._~"
    target = quote(url[:end], safe=safe + "[]") + quote(url[end:], safe=safe)
    return f"[Edition]({escape(target, quote=False)})"


def passage_id(key, locator):
    # The digest distinguishes punctuation, accents and non-Latin locators.
    slug = re.sub("[^a-z0-9]+", "-", locator.lower()).strip("-")[:48]
    suffix = sha256(locator.encode("utf-8")).hexdigest()[:12]
    return f"ref-passage-{key}-{slug or 'text'}-{suffix}"


def _claim_id(claim):
    # Canonical predicate and argument names contain no hyphens.
    sign = "deny" if claim.startswith("!") else "affirm"
    parts = re.findall("[a-z0-9]+", claim)
    return f"ref-claim-{sign}-" + "-".join(parts)


def _question_id(text):
    slug = re.sub("[^a-z0-9]+", "-", text).strip("-")[:48]
    return f"ref-question-{slug}-{sha256(text.encode()).hexdigest()[:12]}"


def render():
    from . import catalog, dialogue
    from .language import lookup_phrase
    from .registry import CASES, DOCS

    dialogue.validate()
    excerpts = sorted(catalog.load(), key=lambda p: p.id)
    by_grant = defaultdict(list)
    for p in excerpts:
        for grant in p.grants:
            by_grant[p.document, grant].append(p.id)

    lines = ["# Casaubon · Source index", ""]
    anchors, targets = set(), set()

    def mark(anchor):
        if anchor in anchors:
            raise ValueError(f"duplicate fragment {anchor}")
        anchors.add(anchor)
        lines.extend([f'<a id="{anchor}"></a>', ""])

    def heading(level, anchor, title):
        mark(anchor)
        lines.extend(["#" * level + " " + title, ""])

    def link(label, anchor):
        targets.add(anchor)
        return f"[{label}](#{anchor})"

    def documents(keys):
        return ", ".join(link(f"`{k}`", f"ref-doc-{k}") for k in sorted(keys)) or "none"

    def cases(numbers):
        return ", ".join(link(n, f"ref-case-{n}") for n in sorted(numbers)) or "none"

    def question_link(text):
        return link(_text(text), _question_id(text))

    sections = ("Cases", "Documents", "Signed predicates", "Questions", "Signed claims", "Excerpts")
    lines.extend([
        " · ".join(link(s, "ref-" + s.lower().replace(" ", "-")) for s in sections), "",
        "Direct grants are local passage readings. `!` marks a signed denial. "
        "Signed claims list rules separately. Only transcript answers use speaker commitments. "
        "Edition links are external references. "
        "Paths starting with `sources/` are relative to the Casaubon repository root.", "",
    ])
    heading(2, "ref-cases", "Cases")
    lines.extend([cases(CASES), ""])
    used_in = defaultdict(list)
    questions = defaultdict(list)
    asked = defaultdict(set)
    for number, case in sorted(CASES.items()):
        transcript_path = f"sources/{case.name}/dialogue.txt"
        try:
            transcript = case.path.read_text(encoding="utf-8").splitlines()
        except UnicodeDecodeError as error:
            raise ValueError(f"{transcript_path}: {error}") from error
        used, turns = _replay(transcript, case.name)
        for key in used:
            used_in[key].append(number)
        heading(3, f"ref-case-{number}", f"{case.name} · {_text(case.question)}")
        definition = documents(case.books) if case.books else "Exercise without new documents"
        lines.extend([f"- Defines · {definition}", f"- Transcript uses · {documents(used)}", ""])
        if turns:
            lines.extend([f"Questions in `{transcript_path}`", ""])
        for line in sorted({turn.read_line for turn in turns if turn.read_line is not None}):
            mark(f"ref-read-{number}-{line}")
            lines.extend([f"Reading on line {line} · {_text(transcript[line - 1])}", ""])
        for turn in turns:
            questions[turn.text].append((number, turn))
            if turn.claim:
                asked[turn.claim].add(turn.text)
            mark(f"ref-line-{number}-{turn.line}")
            original = _text(transcript[turn.line - 1])
            lines.extend([link(f"Line {turn.line}", _question_id(turn.text)) + f" · {original}", ""])

    heading(2, "ref-documents", "Documents and direct grants by passage")
    lines.extend([documents(DOCS), ""])
    predicates = defaultdict(list)
    direct = defaultdict(list)
    for key, doc in sorted(DOCS.items()):
        heading(3, f"ref-doc-{key}", f"`{key}` · {_registry_text(doc.title)}")
        lines.extend([f"Defined in {cases([doc.case[:2]])} · `sources/{doc.case}/case.json` "
                      f"· {_edition(doc.url)}", "", f"Used in {cases(used_in[key])}", ""])
        passages = defaultdict(list)
        for grant, locator in doc.claims.items():
            passages[locator].append(grant)
        labels = _passage_labels(passages)
        lines.extend([" · ".join(link(labels[loc], passage_id(key, loc)) for loc in passages), ""])
        for locator, grants in passages.items():
            anchor = passage_id(key, locator)
            heading(4, anchor, labels[locator])
            lines.extend([f"Direct grants · {documents([key])}", ""])
            for grant in sorted(grants):
                predicate = grant.partition("(")[0]
                predicates[predicate].append((grant, key, anchor))
                direct[grant].append((key, labels[locator], anchor))
                row = link(f"`{grant}`", _predicate_id(predicate))
                row += " · " + link("Claim", _claim_id(grant))
                for pid in by_grant[key, grant]:
                    row += " · " + link(pid, f"ref-excerpt-{pid}")
                lines.append("- " + row)
            lines.append("")

    heading(2, "ref-signed-predicates", "Signed predicates")
    ordered = sorted(predicates, key=lambda p: (p.lstrip("!"), p.startswith("!")))
    lines.extend([" · ".join(link(f"`{p}`", _predicate_id(p)) for p in ordered), ""])
    for predicate in ordered:
        heading(3, _predicate_id(predicate), f"`{predicate}`")
        for grant, key, anchor in sorted(predicates[predicate]):
            lines.append(f"- `{grant}` · " + link(f"`{key}`", anchor))
        lines.append("")

    incoming = defaultdict(list)
    for name, rule in sorted(dialogue.RULES.items()):
        incoming[rule.conclusion].append((name, rule))
    claims = direct.keys() | incoming.keys()
    closures = {key: set(dialogue.close([key])) for key in DOCS}

    def claim_link(claim):
        label = f"`{claim}`"
        return link(label, _claim_id(claim)) if claim in claims else label

    heading(2, "ref-questions", "Transcript questions")
    lines.extend(["Readings are alternatives. Each row records one turn in its own context. "
                  "A selected reading links to the speaker’s declaration in that case. "
                  "Active documents list the selections available for a judgment. "
                  "A proof may use only some of them. Replay the case to see proof dependencies. "
                  "Pooled questions combine speakers’ premises. Local commitments are hypothetical. "
                  "OPEN concerns only that fragment. AMBIGUOUS and ILL-TYPED give no judgment.", ""])
    lines.extend([" · ".join(map(question_link, sorted(questions))), ""])
    for text, turns in sorted(questions.items()):
        heading(3, _question_id(text), _text(text))
        if phrase := lookup_phrase(text):
            alternatives = [
                f"`{phrase.key}={sense}` → {claim_link(str(claim))}"
                for sense, claim in phrase.readings.items()
            ]
            lines.extend(["Readings · " + " · ".join(alternatives), ""])
        voices = defaultdict(set)
        for number, turn in turns:
            voices[number].update(turn.speakers.split("&"))
        multiple = [n for n, names in voices.items() if len(names) > 1]
        if multiple:
            lines.extend(["Multiple speakers in " + cases(multiple), ""])
        for number, turn in turns:
            row = [cases([number]), link(f"line {turn.line}", f"ref-line-{number}-{turn.line}"),
                   f"`{turn.speakers}`"]
            if "&" in turn.speakers:
                row.append("pooled")
            if turn.hypothetical:
                row.append("inside supposition")
            if turn.reading:
                row.append(link(f"`{turn.reading}`", f"ref-read-{number}-{turn.read_line}"))
            if turn.claim:
                row.append(claim_link(turn.claim))
                opposite = dialogue.flip(turn.claim)
                if opposite in claims:
                    row.append("opposite " + claim_link(opposite))
                row.append("Active documents · " + documents(turn.documents))
            lines.append("- " + " · ".join([*row, turn.answer]))
        lines.append("")

    heading(2, "ref-signed-claims", "Signed claims")
    lines.extend(["Direct grants link to registry passages and their mapped excerpts. "
                  "Each possible rule lists the documents that supply all its premises "
                  "when closed separately. A rule with no such document is conditional. "
                  "A missing derivation does not establish a denial.", ""])
    ordered_claims = sorted(claims, key=lambda c: (c.lstrip("!"), c.startswith("!")))
    lines.extend([" · ".join(map(claim_link, ordered_claims)), ""])
    for claim in ordered_claims:
        heading(3, _claim_id(claim), f"`{claim}`")
        lines.extend(["**Direct grants**" + ("" if claim in direct else " · none"), ""])
        for key, label, anchor in direct.get(claim, ()):
            row = link(f"`{key}` · {label}", anchor)
            for pid in by_grant[key, claim]:
                row += " · " + link(pid, f"ref-excerpt-{pid}")
            lines.append("- " + row)
        if claim in direct:
            lines.append("")
        lines.extend(["**Possible rules**" + ("" if claim in incoming else " · none"), ""])
        for name, rule in incoming.get(claim, ()):
            premises = " and ".join(map(claim_link, rule.premises))
            applicable = [k for k, known in closures.items() if known.issuperset(rule.premises)]
            lines.append(f"- `{name}` requires {premises} · Applies in {documents(applicable)}"
                         f" · Editorial reason · {_text(rule.reason)}")
        if claim in incoming:
            lines.append("")
        if claim in asked:
            lines.extend(["Asked as · " + " · ".join(map(question_link, sorted(asked[claim]))), ""])
        opposite = dialogue.flip(claim)
        if opposite in asked:
            lines.extend(["Opposite asked as · " +
                          " · ".join(map(question_link, sorted(asked[opposite]))), ""])

    heading(2, "ref-excerpts", "Catalog excerpts")
    lines.extend(["IDs refer to `sources/catalog.json`. The edition locator can differ "
                  "from the registry passage.", ""])
    lines.extend([" · ".join(link(p.id, f"ref-excerpt-{p.id}") for p in excerpts), ""])
    for p in excerpts:
        heading(3, f"ref-excerpt-{p.id}", f"{p.id} · {p.language}")
        lines.extend([f"{_text(p.work)} · {_text(p.locator)} · "
                      f"{_text(p.edition)} · {_edition(p.url)}", ""])
        lines.extend([f"Transcription · {_text(p.excerpt)}", "",
                      f"Local gloss · {_text(p.gloss)}", "",
                      f"Editorial reading · {_text(p.reading)}", ""])
        if p.document:
            lines.extend([f"Direct grants · {documents([p.document])}", ""])
            for grant in p.grants:
                locator = DOCS[p.document].claims[grant]
                lines.append("- " + link(f"`{grant}`", passage_id(p.document, locator))
                             + " · " + link("Claim", _claim_id(grant)))
        else:
            lines.append("Catalog only · no document grants")
        lines.append("")

    if targets - anchors:
        raise ValueError(f"missing fragment {min(targets - anchors)}")
    return "\n".join(lines)


def _predicate_id(predicate):
    sign = "deny" if predicate.startswith("!") else "affirm"
    return f"ref-predicate-{sign}-{predicate.lstrip('!')}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args(argv)
    try:
        sys.stdout.buffer.write(render().encode("utf-8"))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
