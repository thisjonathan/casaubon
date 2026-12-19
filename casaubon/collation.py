"""Compare catalog passages by exact grant links and same-language words."""

import argparse
import json
import sys
from dataclasses import asdict
from itertools import combinations

from . import catalog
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


def _align(left, right):
    a, tail_a = _words(left)
    b, tail_b = _words(right)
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
    return rows


def _select(ids):
    passages = {p.id: p for p in catalog.load()}
    selected = {}
    for key in ids:
        if key not in passages:
            raise ValueError(f"unknown passage {key!r}")
        if key in selected:
            raise ValueError(f"duplicate passage {key!r}")
        selected[key] = passages[key]
    if len(selected) < 2:
        raise ValueError("choose at least two distinct passage IDs")
    return list(selected.values())


def _compare(passages):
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
    alignments = [
        dict(left=a.id, right=b.id, language=a.language, rows=_align(a.excerpt, b.excerpt))
        for a, b in combinations(passages, 2) if a.language == b.language
    ]
    return dict(shared=shared, alignments=alignments)


def collate(ids):
    """Return a JSON-ready report for distinct catalog IDs in selection order."""
    passages = _select(ids)
    records = [
        dict(asdict(p), grants=list(p.grants), case=p.case,
             locators={g: DOCS[p.document].claims[g] for g in p.grants})
        for p in passages
    ]
    return dict(passages=records, **_compare(passages))


def _report(passages):
    report = _compare(passages)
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
    args = parser.parse_args(argv)
    try:
        if args.json:
            print(json.dumps(collate(args.ids), ensure_ascii=False, indent=2))
        else:
            print("\n".join(_report(_select(args.ids))))
    except (OSError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
