"""Short transcriptions and editorial readings linked to the case registry."""

from __future__ import annotations

import argparse
import json
import re
import unicodedata
from dataclasses import asdict, dataclass, fields

from .corpus import SEVEN
from .matching import _contains, _keys, _matches, _substring_key, fold
from .registry import DOCS, SOURCES, _https, _unique, get_case
from .terms import require_canonical


@dataclass(frozen=True)
class Passage:
    id: str
    language: str
    work: str
    edition: str
    url: str
    locator: str
    excerpt: str
    gloss: str
    reading: str
    document: str | None
    grants: tuple[str, ...]

    @property
    def case(self):
        return DOCS[self.document].case if self.document else None


_PASSAGE_ID = re.compile(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*")


def _passage(row):
    names = {f.name for f in fields(Passage)}
    if not isinstance(row, dict) or row.keys() != names:
        raise ValueError("expected exactly " + ", ".join(sorted(names)))
    for name in sorted(names - {"document", "grants"}):
        value = row[name]
        if not isinstance(value, str) or not value.strip() or not value.isprintable():
            raise ValueError(f"invalid {name}")
    if not _PASSAGE_ID.fullmatch(row["id"]):
        raise ValueError("invalid passage id")
    if row["language"] not in ("grc", "la"):
        raise ValueError("expected grc or la")
    if not unicodedata.is_normalized("NFC", row["excerpt"]):
        raise ValueError("expected NFC excerpt")
    if not _https(row["url"]) or "\\" in row["url"]:
        raise ValueError("expected a public HTTPS edition URL")
    key, grants = row["document"], row["grants"]
    if not isinstance(grants, list) or not all(isinstance(g, str) for g in grants):
        raise ValueError("expected a list of grants")
    if len(grants) != len(set(grants)):
        raise ValueError("repeated grant")
    if key is None:
        if grants:
            raise ValueError("an unlinked excerpt cannot supply grants")
    elif not isinstance(key, str) or key not in DOCS:
        raise ValueError(f"unknown document {key!r}")
    else:
        for claim in grants:
            require_canonical(claim)
            if claim not in DOCS[key].claims:
                raise ValueError(f"{claim} is not a direct grant of {key}")
    return Passage(**{**row, "grants": tuple(grants)})


def _check_nested_keys(row):
    # Check objects even inside malformed field values before type validation.
    pending = list(row.values())
    while pending:
        value = pending.pop()
        if isinstance(value, tuple):
            pending.extend(_unique(value).values())
        elif isinstance(value, list):
            pending.extend(value)


def load(path=SOURCES / "catalog.json"):
    """Validate all links even if the caller will display only a subset."""
    try:
        # Keep object pairs distinct from JSON arrays until we know the entry number.
        rows = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=tuple)
        if not isinstance(rows, list) or not rows:
            raise ValueError("expected a nonempty passage list")
        result = {}
        for index, row in enumerate(rows, 1):
            try:
                if isinstance(row, tuple):
                    row = _unique(row)
                    _check_nested_keys(row)
                passage = _passage(row)
                if passage.id in result:
                    raise ValueError(f"duplicate passage {passage.id}")
                result[passage.id] = passage
            except ValueError as error:
                raise ValueError(f"entry {index} — {error}") from error
        return tuple(result.values())
    except ValueError as error:
        raise ValueError(f"{path} — {error}") from error


def _validate_selector(name, value):
    if not isinstance(value, str) or not any(
        not c.isspace() and unicodedata.category(c) != "Cf" for c in fold(value)
    ):
        raise ValueError(f"--{name} expects nonblank text")


def search(passages, query="", *, language=None, document=None, case=None, grant=None,
           caseless=False, edition=None, locator=None, linked=None, passage_id=None):
    """Search substrings in excerpts and metadata, keeping each passage once.

    Edition and locator restrict substring matching to those fields. Linked
    selects by document presence. An exact passage_id must exist in the
    supplied passages before filtering. Errors surface during iteration.

    Omit document to include all passages, even unlinked excerpts. Supply
    one exact key, "seven" for the seven councils in catalog order, or
    "none" for no passages. All filters apply to the same passage.

    >>> from casaubon import catalog
    >>> [p.id for p in catalog.search(catalog.load(), "ουκ ην", document="seven")]
    ['nicaea-before']
    >>> [p.id for p in catalog.search(catalog.load(), "γεννηθη ἤτοι ΚΤΙΣΘΗΙ", caseless=True)]
    ['arius-before']

    With caseless=True each Greek iota subscript in either string can
    independently be omitted or expanded to ι. Spaces and punctuation
    still match literally within a single field. For normalized lengths
    m (query) and n (field), at most m*n character pairs are compared.
    Thus τῷ matches both τω (default) and τωι (expanded subscript). A written
    iota can coincide with an expansion. The relation is nontransitive:
    searching for τωι misses plain τω, including substrings such as τω in τως.
    """
    folder = get_case(case).name if case is not None else None
    documents = None
    if document == "seven":
        documents = SEVEN
    elif document == "none":
        documents = ()
    elif document is not None:
        if document not in DOCS:
            raise ValueError(f"unknown document {document!r}")
        documents = (document,)
    if grant is not None:
        require_canonical(grant)
    if linked is not None and type(linked) is not bool:
        raise ValueError("linked expects True, False or None")
    if passage_id is not None and (
        not isinstance(passage_id, str) or not _PASSAGE_ID.fullmatch(passage_id)
    ):
        raise ValueError(f"invalid passage id {passage_id!r}")
    normalize = _substring_key if caseless else fold
    needle = normalize(query.strip())
    filters = {}
    for name, value in (("edition", edition), ("locator", locator)):
        if value is not None:
            _validate_selector(name, value)
            filters[name] = normalize(value.strip())
    found_id = False
    for p in passages:
        if passage_id is not None:
            if p.id != passage_id:
                continue
            found_id = True
        if linked is not None and (p.document is not None) != linked:
            continue
        if language is not None and p.language != language:
            continue
        if documents is not None and p.document not in documents:
            continue
        if folder is not None and p.case != folder:
            continue
        if grant is not None and grant not in p.grants:
            continue
        if any(not _contains(normalize(getattr(p, name)), value)
               for name, value in filters.items()):
            continue
        if not needle or any(
            _contains(normalize(s), needle)
            for s in (p.id, p.work, p.edition, p.locator, p.excerpt, p.gloss, p.reading)
        ):
            yield p
    if passage_id is not None and not found_id:
        raise ValueError(f"unknown passage {passage_id!r}")


def _word_spans(text):
    """Scan the original string so normalization cannot shift a reference."""
    start = None
    for i, char in enumerate(text):
        if char.isalpha():
            if start is None:
                start = i
        elif start is not None and not unicodedata.category(char).startswith("M"):
            yield start, i
            start = None
    if start is not None:
        yield start, len(text)


def concordance(passages, word=None, *, caseless=False):
    """Group excerpt occurrences by default key, in passage and offset order.

    >>> from casaubon import catalog
    >>> catalog.concordance(catalog.load(), "τῷ".upper(), caseless=True)[0]["word"]
    'τω'

    caseless=True also tries casefolding before accent removal per word.
    Written and expanded iotas can coincide. Distinct default keys retain
    separate rows even for a single query. Frequencies are unchanged.
    """
    needle = None
    if word is not None:
        word = word.strip()
        if list(_word_spans(word)) != [(0, len(word))]:
            raise ValueError("--word expects a single word without punctuation")
        needle = _keys(word, caseless)

    groups = {}
    for passage in passages:
        for start, end in _word_spans(passage.excerpt):
            form = passage.excerpt[start:end]
            keys = _keys(form, caseless and needle is not None)
            if needle is None or _matches(keys, needle):
                groups.setdefault(keys[0], []).append(
                    {"id": passage.id, "start": start, "end": end, "form": form}
                )
    return [
        {"word": key, "count": len(groups[key]), "occurrences": groups[key]}
        for key in sorted(groups, key=lambda k: (-len(groups[k]), k))
    ]


def _phrase_spans(text):
    # U+02BC counts as a letter. Substitute a separator of equal length
    # for scanning only, so all slices still refer to the original text.
    return _word_spans(text.replace("ʼ", "’"))


def _positions(words, terms, gap, prefix=()):
    """Yield increasing token positions in order, sharing one gap budget."""
    if len(prefix) == len(terms):
        yield prefix
        return
    start = prefix[-1] + 1 if prefix else 0
    stop = len(words) - (len(terms) - len(prefix)) + 1
    if prefix:
        stop = min(stop, start + gap + 1)
    for i in range(start, stop):
        if _matches(words[i], terms[len(prefix)]):
            remaining = gap - (i - start) if prefix else gap
            yield from _positions(words, terms, remaining, prefix + (i,))


def _answer(passage, claim, closures, excerpt_verdicts):
    from . import dialogue

    key = passage.document
    answer = {
        "claim": claim, "direct": dialogue.status(passage.grants, claim).upper(),
        "key": key, "document": None, "grounds": {},
    }
    if excerpt_verdicts is not None:
        # One question per search. Excerpts sharing a document can differ in grants.
        grants = passage.grants
        if grants not in excerpt_verdicts:
            local = dialogue.close(local=dict.fromkeys(grants, passage.id))
            excerpt_verdicts[grants] = dialogue.status(local, claim).upper()
        answer["excerpt_closure"] = excerpt_verdicts[grants]
    if key is not None:
        if key not in closures:
            closures[key] = dialogue.close((key,))
        known = closures[key]
        answer["document"] = dialogue.status(known, claim).upper()
        for sign in (claim, dialogue.flip(claim)):
            if sign in known:
                proof = known[sign]
                answer["grounds"][sign] = {
                    "origin": proof.origin, "premises": [p.claim for p in proof.premises],
                }
    return answer


def phrase_windows(passages, phrase, *, gap=0, context=3, limit=100, with_mapping=False,
                   caseless=False, question=None, excerpt_closure=False):
    """Find ordered whole words with half-open offsets in original excerpts.

    >>> from casaubon import catalog
    >>> catalog.phrase_windows(catalog.load(), "τῷ".upper(), caseless=True)["hits"][0]["form"]
    'τῷ'

    caseless=True also tries casefolding before accent removal per token.
    Written and expanded iotas can coincide. Each matching position counts
    once regardless of how many keys match. Token boundaries stay fixed.

    question accepts a canonical signed literal. Compare direct grants of
    the entire excerpt with the linked document's closure, if available.
    With a question, excerpt_closure=True adds the verdict after applying
    the registered rules to that excerpt's mapped grants alone, regardless
    of the displayed context. OPEN means neither sign follows in that scope.
    Unlinked excerpts have no grants and no document verdict. Grounds still
    describe the document alone.

    >>> result = catalog.phrase_windows(catalog.load(), "crucifixus",
    ...     question="suffered(word,human)", excerpt_closure=True)
    >>> result["hits"][0]["question"]["excerpt_closure"]
    'SUPPORTED'
    """
    for name, value, low, high in (
        ("gap", gap, 0, 8), ("context", context, 0, 50), ("limit", limit, 1, 1000)
    ):
        if type(value) is not int or not low <= value <= high:
            raise ValueError(f"--{name} expects an integer from {low} to {high}")
    if not isinstance(phrase, str):
        raise ValueError("--phrase expects text")
    for name, value in (
        ("caseless", caseless), ("with_mapping", with_mapping), ("excerpt_closure", excerpt_closure)
    ):
        if type(value) is not bool:
            raise ValueError(f"{name} expects True or False")

    terms = [_keys(phrase[a:b], caseless) for a, b in _phrase_spans(phrase)]
    if not 1 <= len(terms) <= 8:
        raise ValueError("--phrase expects 1 to 8 words")

    if excerpt_closure and question is None:
        raise ValueError("--excerpt-closure requires --question")
    if question is not None:
        require_canonical(question)
    closures = {}
    excerpt_verdicts = {} if excerpt_closure else None
    hits = []
    for passage in passages:
        text = passage.excerpt
        spans = list(_phrase_spans(text))
        words = [_keys(text[a:b], caseless) for a, b in spans]
        for positions in _positions(words, terms, gap):
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            first, last = positions[0], positions[-1]
            start, end = spans[first][0], spans[last][1]
            left = spans[max(0, first - context)][0]
            right = spans[min(len(spans) - 1, last + context)][1]
            tokens = []
            for i in positions:
                a, b = spans[i]
                tokens.append({"start": a, "end": b, "form": text[a:b]})
            hit = {
                "id": passage.id, "start": start, "end": end, "form": text[start:end],
                "tokens": tokens, "context_start": left, "context_end": right,
                "context": text[left:right],
            }
            if with_mapping:
                hit["mapping"] = {
                    "document": passage.document, "locator": passage.locator,
                    "url": passage.url, "reading": passage.reading,
                    "grants": {g: DOCS[passage.document].claims[g] for g in passage.grants},
                }
            if question is not None:
                hit["question"] = _answer(passage, question, closures, excerpt_verdicts)
            hits.append(hit)
    return {"hits": hits, "truncated": False}


class _FieldSelector(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        _validate_selector(self.dest, values)
        setattr(namespace, self.dest, values)


class _PassageId(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if namespace.passage_id is not None:
            parser.error("--id may only be specified once")
        namespace.passage_id = values


def configure(parser):
    parser.formatter_class = argparse.RawDescriptionHelpFormatter
    parser.epilog = ("python3.12 -B -m casaubon catalog --phrase crucifixus "
                     "--question 'suffered(word,human)' --excerpt-closure")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("query", nargs="?", help="accent-insensitive substring")
    mode.add_argument("--word", "--w", help="find a whole word in excerpts only")
    mode.add_argument("--phrase", help="find 1–8 ordered whole words in excerpts")
    mode.add_argument("--frequencies", action="store_true", help="index excerpt words by frequency")
    parser.add_argument("--expand-iota", "--ex", action="store_true",
                        help="also match Greek iota subscripts written as a separate iota")
    parser.add_argument("--gap", type=int, help="total skipped words in --phrase (0–8, default 0)")
    parser.add_argument("--context", type=int, help="words per side of --phrase (0–50, default 3)")
    parser.add_argument("--limit", "--li", type=int, help="maximum --phrase hits (1–1000, default 100)")
    parser.add_argument("--with-mapping", action="store_true",
                        help="show excerpt readings and direct grants for --phrase hits")
    parser.add_argument("--question", metavar="CLAIM",
                        help="compare direct excerpt grants and document closure for a signed --phrase question")
    parser.add_argument("--excerpt-closure", action="store_true",
                        help="with --phrase and --question, apply rules to each whole excerpt's "
                             "mapped grants alone. OPEN is relative to those grants and rules. "
                             "Unlinked hits have no document verdict. Grounds cover the document only.")
    # Keep the formerly unique abbreviations when adding phrase options.
    parser.add_argument("--language", "--l", choices=("grc", "la"))
    parser.add_argument("--document", metavar="KEY",
                        help="exact key, seven (seven councils) or none (no passages). "
                             "Omit to include unlinked excerpts too.")
    parser.add_argument("--case", "--c", help="case number or slug")
    parser.add_argument("--grant", "--g", help="exact direct signed formula")
    parser.add_argument("--edition", "--e", action=_FieldSelector, help="substring of the edition label")
    parser.add_argument("--locator", action=_FieldSelector, help="substring of the passage locator")
    parser.add_argument("--id", dest="passage_id", action=_PassageId, metavar="ID",
                        help="exact passage ID (at most once, e.g. --id arius-ages)")
    links = parser.add_mutually_exclusive_group()
    links.add_argument("--linked", action="store_true", default=None, help="has a document key")
    links.add_argument("--unlinked", dest="linked", action="store_false", help="has no document key")
    parser.add_argument("--json", action="store_true", help="emit structured results")


def format_passage(p):
    lines = [
        f"[{p.id} · {p.language}] {p.work} — {p.locator}",
        f"  {p.excerpt}",
        f"  Gloss · {p.gloss}",
        f"  Reading · {p.reading}",
        f"  {p.edition} · {p.url}",
    ]
    if p.document:
        lines.append(f"  [{p.document}] sources/{p.case}/case.json")
        for claim in p.grants:
            lines.append(f"    {claim}  ←  {DOCS[p.document].claims[claim]}")
    else:
        lines.append("  Catalog only · no document grants")
    return "\n".join(lines)


def show(args):
    if args.excerpt_closure and args.question is None:
        raise ValueError("--excerpt-closure requires --question")
    if args.question is not None and args.phrase is None:
        raise ValueError("--question requires --phrase")
    if args.with_mapping and args.phrase is None:
        raise ValueError("--with-mapping requires --phrase")
    options = {k: v for k, v in vars(args).items()
               if k in ("gap", "context", "limit") and v is not None}
    if options and args.phrase is None:
        raise ValueError("--gap, --context and --limit require --phrase")
    matches = list(
        search(
            load(),
            args.query or "",
            caseless=args.expand_iota,
            language=args.language,
            document=args.document,
            case=args.case,
            grant=args.grant,
            edition=args.edition,
            locator=args.locator,
            linked=args.linked,
            passage_id=args.passage_id,
        )
    )
    if args.phrase is not None:
        result = phrase_windows(matches, args.phrase, with_mapping=args.with_mapping,
                                caseless=args.expand_iota, question=args.question,
                                excerpt_closure=args.excerpt_closure, **options)
        if args.json:
            print(json.dumps(result, ensure_ascii=False, indent=2))
        elif not result["hits"]:
            print("No matching phrases.")
        else:
            for hit in result["hits"]:
                print(f"{hit['id']}[{hit['start']}:{hit['end']}] {hit['form']}")
                print(f"  {hit['context']}")
                if args.with_mapping:
                    mapping = hit["mapping"]
                    key = mapping["document"]
                    label = f"[{key}]" if key else "Catalog only · no document"
                    print(f"  Excerpt mapping · {label} · {mapping['locator']}")
                    print(f"    Edition · {mapping['url']}")
                    print(f"    Editorial reading · {mapping['reading']}")
                    for claim, locator in mapping["grants"].items():
                        print(f"    Direct grant · {claim}  ←  {locator}")
                    if not mapping["grants"]:
                        print("    No linked direct grants")
                if "question" in hit:
                    answer = hit["question"]
                    print(f"  Question · {answer['claim']}")
                    print(f"    Direct excerpt grants · {answer['direct']}")
                    if "excerpt_closure" in answer:
                        print(f"    Excerpt closure · {answer['excerpt_closure']}")
                    if answer["document"] is None:
                        print("    No document judgment available")
                    else:
                        print(f"    Document [{answer['key']}] · {answer['document']}")
                        for sign, ground in answer["grounds"].items():
                            label = "Inference" if ground["premises"] else "Document grant"
                            print(f"      {label} · {sign}  ←  {ground['origin']}")
                            for premise in ground["premises"]:
                                print(f"        Premise · {premise}")
            if result["truncated"]:
                print("Results truncated.")
        return
    if args.word is not None or args.frequencies:
        rows = concordance(matches, args.word, caseless=args.expand_iota)
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=2))
        elif not rows:
            print("No matching words.")
        else:
            for row in rows:
                print(f"{row['word']}  {row['count']}")
                for hit in row["occurrences"]:
                    print(f"  {hit['id']}[{hit['start']}:{hit['end']}] {hit['form']}")
        return
    if args.json:
        print(
            json.dumps(
                [dict(asdict(p), case=p.case) for p in matches], ensure_ascii=False, indent=2
            )
        )
        return
    if not matches:
        print("No matching excerpts.")
    for p in matches:
        print(format_passage(p), end="\n\n")
