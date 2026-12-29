"""Compare catalog passages by exact grant links and same-language words."""

import argparse
import json
import re
import sys
from dataclasses import asdict
from functools import cache
from itertools import combinations

from . import catalog, patristics
from .registry import DOCS


def _words(text):
    """Keep the separator before each word and the final remainder verbatim."""
    words = []
    end = 0
    for start, stop in catalog._word_spans(text):
        form = text[start:stop]
        words.append((text[end:start], form, catalog.fold(form)))
        end = stop
    return words, text[end:]


def _multiple_optima(a, b, lengths):
    """Count distinct occurrence pairs that can lie on an optimal chain."""
    optimum = lengths[0][0]
    if not optimum:
        return False
    viable = 0
    prefix = [0] * (len(b) + 1)
    for i, left in enumerate(a):
        current = [0]
        for j, right in enumerate(b):
            if left[2] == right[2]:
                # Best prefix, this pair, and best suffix use disjoint indices.
                current.append(prefix[j] + 1)
                if current[-1] + lengths[i + 1][j + 1] == optimum:
                    viable += 1
                    # A second chain must introduce at least one new pair.
                    if viable > optimum:
                        return True
            else:
                current.append(max(prefix[j + 1], current[-1]))
        prefix = current
    return False


def _align(left, right, *, multiplicity):
    a, tail_a = left
    b, tail_b = right
    m, n = len(a), len(b)
    if (m + 1) * (n + 1) > 100_000:
        raise ValueError("alignment exceeds 100000 table cells")

    # Longest common subsequence lengths for suffixes. Separators never
    # score, so a comma or a space cannot displace a repeated word.
    lengths = [[0] * (n + 1) for _ in range(m + 1)]
    for i in reversed(range(m)):
        for j in reversed(range(n)):
            if a[i][2] == b[j][2]:
                lengths[i][j] = 1 + lengths[i + 1][j + 1]
            else:
                lengths[i][j] = max(lengths[i + 1][j], lengths[i][j + 1])

    i = j = 0
    rows = []
    while i < m or j < n:
        match = i < m and j < n and a[i][2] == b[j][2]
        take_left = match or j == n or (i < m and lengths[i + 1][j] >= lengths[i][j + 1])
        take_right = match or not take_left
        if take_left and a[i][0]:
            rows.append([a[i][0], None])
        if take_right and b[j][0]:
            rows.append([None, b[j][0]])
        rows.append([a[i][1] if take_left else None, b[j][1] if take_right else None])
        i += take_left
        j += take_right
    if tail_a:
        rows.append([tail_a, None])
    if tail_b:
        rows.append([None, tail_b])
    result = dict(rows=rows)
    if multiplicity:
        result["multiple_optima"] = _multiple_optima(a, b, lengths)
    return result


def _select(ids):
    if isinstance(ids, (str, bytes, bytearray, memoryview)):
        raise ValueError("expected an iterable of passage IDs")
    try:
        items = enumerate(ids, 1)
    except TypeError:
        raise ValueError("expected an iterable of passage IDs") from None

    passages = {p.id: p for p in catalog.load()}
    selected = {}
    for position, key in items:
        if not isinstance(key, str):
            raise ValueError(f"item {position}: passage ID must be a string")
        if key not in passages:
            raise ValueError(f"unknown passage {key!r}")
        if key in selected:
            raise ValueError(f"duplicate passage {key!r}")
        selected[key] = passages[key]
    if len(selected) < 2:
        raise ValueError("choose at least two distinct passage IDs")
    return list(selected.values())


def _compare(passages, *, multiplicity):
    links = {}
    for p in passages:
        for grant in p.grants:
            origins = links.setdefault(grant, {})
            origins.setdefault(p.document, []).append(p.id)
    shared = {}
    for grant, origins in sorted(links.items()):
        if sum(map(len, origins.values())) >= 2:
            shared[grant] = {
                key: dict(locator=DOCS[key].claims[grant], ids=refs)
                for key, refs in origins.items()
            }
    words = cache(_words)
    alignments = [
        dict(left=a.id, right=b.id, language=a.language,
             **_align(words(a.excerpt), words(b.excerpt), multiplicity=multiplicity))
        for a, b in combinations(passages, 2) if a.language == b.language
    ]
    return dict(shared=shared, alignments=alignments)


def collate(ids, *, multiplicity=False):
    """Report distinct IDs in order, optionally flagging multiple optimal word pairings."""
    passages = _select(ids)
    records = [
        dict(asdict(p), grants=list(p.grants), case=p.case,
             locators={g: DOCS[p.document].claims[g] for g in p.grants})
        for p in passages
    ]
    return dict(passages=records, **_compare(passages, multiplicity=multiplicity))


def _unique_span(text, form):
    spans = [(a, b) for a, b in catalog._word_spans(text) if text[a:b] == form]
    if len(spans) != 1:
        raise ValueError(f"expected one exact whole word {form!r}, found {len(spans)}")
    return spans[0]


def collate_footnote(edition, reference, printed, note_reference, note, alternative):
    """Align a pinned reading section with a proposed one-word substitution.

    Both forms must be unique exact words in their respective locations.
    Spans are zero-based, half-open offsets in the normalized reading and
    footnote separately. Language describes the edition, even for mixed notes.
    The caller proposes the link and the replacement. The right column is
    hypothetical, not a second transcription or a source of grants.
    """
    result, _ = _footnote_comparison(edition, reference, printed, note_reference, note, alternative)
    return result


def collate_apparatus_entry(edition, reference, printed, note_reference, note, alternative):
    """Check the two bracketed comparisons with Latin parallels at Nicomedia.

    Return the ordinary comparison plus the lemma as it appears in the
    whitespace-normalized note, with its own span before any join. Unsupported
    locations and proposals without a matching entry raise ValueError.
    """
    if (edition, reference, note_reference, note) != ("decrees-grc", "1.3", "1.4", 2):
        raise ValueError("No apparatus entry check for these locations.")
    result, text = _footnote_comparison(
        edition, reference, printed, note_reference, note, alternative)
    # These intervening words identify the two local layouts. Never search
    # across a bracket for a later variant or join breaks throughout the note.
    layout = (r"(?<!\S)(?P<lemma>[^ -]+(?:- [^ -]+)?) "
              r"(?:= divisam|Athan\. B sequax) L\] (?P<variant>\S+) HSS\b")
    for match in re.finditer(layout, text):
        lemma = match["lemma"]
        if (match.span("variant") == result["footnote"]["span"]
                and lemma.replace("- ", "") == printed):
            result["lemma"] = dict(span=match.span("lemma"), form=lemma)
            return result
    raise ValueError("The proposed words do not belong to the same apparatus entry.")


def _footnote_comparison(edition, reference, printed, note_reference, note, alternative):
    _, body = patristics._load_edition(edition)
    paragraphs = patristics._find_paragraphs(body, edition, reference)
    text = patristics._section_text(paragraphs)
    start, end = _unique_span(text, printed)
    entry = next((element for ref, ordinal, element in patristics._notes(body)
                  if ref == note_reference and ordinal == note
                  and element.get("type") == "footnote"), None)
    if type(note) is not int or entry is None:
        raise ValueError(f"No footnote {note} in {edition} {note_reference}.")
    note_text = patristics._section_text([entry])
    span = _unique_span(note_text, alternative)
    trial = text[:start] + alternative + text[end:]
    return dict(edition=edition, urn=body.attrib["n"],
                language=body.attrib["{http://www.w3.org/XML/1998/namespace}lang"],
                reading=dict(reference=reference, span=(start, end), form=printed),
                footnote=dict(reference=note_reference, note=note, span=span, form=alternative),
                **_align(_words(text), _words(trial), multiplicity=True)), note_text


def _report(passages, *, multiplicity):
    report = _compare(passages, multiplicity=multiplicity)
    if len({p.language for p in passages}) > 1:
        yield "Different languages · juxtaposition only, no word alignment or translation."
    yield "Direct links only · passages under one document key share its premises."
    for p in passages:
        yield ""
        yield catalog.format_passage(p)
    yield "\nShared signed grants"
    if not report["shared"]:
        yield "  None"
    for grant, origins in report["shared"].items():
        yield f"  {grant}"
        for key, origin in origins.items():
            yield f"    [{key}] {origin['locator']} · {', '.join(origin['ids'])}"
    for pair in report["alignments"]:
        yield f"\n{pair['language']} · Left {pair['left']} · Right {pair['right']}"
        if multiplicity:
            yield "  Optimal occurrence pairings: " + ("multiple" if pair["multiple_optima"] else "unique")
        for left, right in pair["rows"]:
            if left and right:
                yield f"  Match       {left} | {right}"
            else:
                token = left or right
                if not token.isspace():
                    side = "Left" if left else "Right"
                    label = "only" if token[0].isalpha() else "separator"
                    yield f"  {side} {label}  {token!r}"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ids", nargs="+", metavar="ID", help="exact catalog passage ID")
    parser.add_argument("--json", action="store_true", help="include lossless alignment rows")
    parser.add_argument("--multiplicity", action="store_true",
                        help="show whether optimal word occurrence pairings are unique")
    args = parser.parse_args(argv)
    try:
        if args.json:
            report = collate(args.ids, multiplicity=args.multiplicity)
            print(json.dumps(report, ensure_ascii=False, indent=2))
        else:
            print("\n".join(_report(_select(args.ids), multiplicity=args.multiplicity)))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
