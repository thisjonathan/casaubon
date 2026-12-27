"""Export citation cards for one document and a signed typed claim."""
import argparse
from html import escape
import sys

from . import catalog, dialogue
from .registry import DOCS
from .terms import SortError


_STYLE = """
body { margin: auto; max-width: 43rem; padding: 1rem; color: #202f35;
       background: #f6f3ea; font: 1rem/1.5 system-ui, sans-serif; overflow-wrap: anywhere }
section, article { margin: 1rem 0; padding: 1rem; background: white;
                   border-top: .22rem solid #25615d }
article { border-color: #994521 }
h1, h2 { margin: 0; font: bold 1.35rem/1.3 Georgia, serif; color: #174841 }
h1 { font-size: 1.65rem }
p { margin: .55rem 0 0; white-space: pre-wrap }
b { color: #65432c }
span[lang] { font: 1.25rem/1.5 Georgia, serif }
@page { margin: 16mm }
@media print {
  body { background: white; color: black; max-width: none; padding: 0; font-size: 11pt }
  article { break-before: page }
  section, article { break-inside: avoid; padding: .6rem 0 }
  h1, h2 { break-after: avoid }
}
"""


def _cards(code, query):
    doc = DOCS[code]
    known = dialogue.close((code,))
    verdict = dialogue.status(known, query).upper()
    steps = {}

    def visit(proof):
        if proof.claim not in steps:
            for premise in proof.premises:
                visit(premise)
            steps[proof.claim] = f"Step {len(steps) + 1}"

    opposite = dialogue.flip(query)
    for literal in (query, opposite):
        if literal in known:
            visit(known[literal])

    def reference(literal):
        return f"{literal} — {steps.get(literal, 'absent in this fragment')}"

    yield f"{verdict} · {query}", {
        "Document": f"{code} · {doc.title}",
        "Document URL": doc.url,
        "Mapping": f"sources/{doc.case}/case.json",
        "Question": reference(query),
        "Opposite": reference(opposite),
        "Scope": "One fragment and its rules. ! marks signed denial. "
                 "No Agda certificate is issued. Edition URLs are unconsulted references.",
    }

    passages = catalog.load()
    excerpts = []
    for claim, step in steps.items():
        proof = known[claim]
        if claim not in doc.claims:
            yield f"{step} · Inference · {claim}", {
                "Rule": proof.origin,
                "Premises": ", ".join(f"{steps[p.claim]} · {p.claim}" for p in proof.premises),
            }
            continue
        linked = [p for p in passages if p.document == code and claim in p.grants]
        yield f"{step} · Direct grant · {claim}", {
            "Grant locator": doc.claims[claim],
            "Catalog": ", ".join(p.id for p in linked) or "UNCOVERED · No linked excerpt",
        }
        excerpts.extend((claim, p) for p in linked)

    # A detached excerpt still identifies the question and its exact proof leaf.
    for claim, p in excerpts:
        yield p.id, {
            "Question": f"{code} · {query} · {verdict}",
            "Direct grant": f"{steps[claim]} · {claim}",
            "Grant locator": doc.claims[claim],
            "Language": p.language,
            "Work": p.work,
            "Excerpt locator": p.locator,
            "Transcription": p.excerpt,
            "Gloss": p.gloss,
            "Editorial reading": p.reading,
            "Edition": p.edition,
            "Edition URL": p.url,
        }


def _select(document, claim):
    if document not in DOCS:
        raise ValueError(f"Unknown document {document!r}. Run python3 -m casaubon list.")
    query = dialogue.typed(claim)
    return query, tuple(_cards(document, query))


def _text(cards):
    return "\n\n".join("\n".join([title, *(f"{k} · {v}" for k, v in fields.items())])
                       for title, fields in cards)


def _html(document, query, cards):
    lines = ['<!doctype html><html lang="en"><meta charset="utf-8">',
             '<meta name="viewport" content="width=device-width, initial-scale=1">',
             f"<title>{escape(document)} · {escape(query)}</title>",
             f"<style>{_STYLE}</style><main>"]
    for index, (title, fields) in enumerate(cards):
        tag = "article" if "Transcription" in fields else "section"
        heading = "h2" if index else "h1"
        lines.append(f"<{tag}><{heading}>{escape(title)}</{heading}>")
        for label, value in fields.items():
            content = escape(value)
            if label == "Transcription":
                content = f'<span lang="{escape(fields["Language"])}">{content}</span>'
            lines.append(f"<p><b>{escape(label)} · </b>{content}</p>")
        lines.append(f"</{tag}>")
    lines.append("</main></html>")
    return "\n".join(lines)


def render(document, claim, *, html=False):
    """Return plain text or self-contained HTML without the CLI's trailing newline."""
    query, cards = _select(document, claim)
    return _html(document, query, cards) if html else _text(cards)


def render_pair(document: str, claim: str) -> tuple[str, str]:
    """Return (plain text, standalone HTML) from one proof and excerpt selection."""
    query, cards = _select(document, claim)
    return _text(cards), _html(document, query, cards)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("document")
    parser.add_argument("claim")
    parser.add_argument("--html", action="store_true", help="print standalone HTML instead of text")
    args = parser.parse_args(argv)
    try:
        result = render(args.document, args.claim, html=args.html)
    except SortError as error:
        parser.error(error.diagnostic())
    except ValueError as error:
        parser.error(str(error))
    sys.stdout.buffer.write((result + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
