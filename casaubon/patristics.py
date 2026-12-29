"""Read the local First1KGreek editions by their own numbered divisions."""

import argparse
from hashlib import sha256
from itertools import pairwise
import json
from pathlib import Path
import re
import sys
from unicodedata import combining, normalize
from xml.etree import ElementTree as ET

from .matching import _keys, _matches as _token_matches, _substring_key, fold

ROOT = Path(__file__).resolve().parents[1] / "sources" / "_texts" / "first1k"
TEI = "{http://www.tei-c.org/ns/1.0}"
_READING_CAUTION = "Reading text includes quotations and may include editorial prose."
_ARIANS_1_CAUTION = "Reading text includes reported speech. A match alone cannot identify the speaker."
_DIAGNOSTIC_LIMIT = 20


def editions():
    return json.loads((ROOT / "editions.json").read_text(encoding="utf-8"))["editions"]


def _parts(element, quote=None, label=None, *, include_notes=False):
    if element.tag in (TEI + "quote", TEI + "q"):
        quote = element
    elif element.tag == TEI + "label":
        label = element
    yield quote, label, None, element.text or ""
    for child in element:
        if child.tag != TEI + "del" and (include_notes or child.tag != TEI + "note"):
            yield from _parts(child, quote, label, include_notes=include_notes)
        # The tail belongs to the parent, even after a note or quotation.
        yield quote, label, child, child.tail or ""


def _words(element, *, include_notes=False):
    for _, _, _, text in _parts(element, include_notes=include_notes):
        yield text


def _divisions(node, numbers=()):
    for child in node.findall(TEI + "div"):
        yield from _divisions(child, (*numbers, child.attrib["n"]))
    paragraphs = node.findall(TEI + "p")
    if paragraphs:
        yield ".".join(numbers), paragraphs


def _section_text(paragraphs, *, include_notes=False):
    return "\n".join(" ".join("".join(_words(p, include_notes=include_notes)).split())
                     for p in paragraphs)


def _sections(node, numbers=()):
    for ref, paragraphs in _divisions(node, numbers):
        yield ref, _section_text(paragraphs)


def _section_paragraphs(key, reference):
    _, body = _load_edition(key)
    return _find_paragraphs(body, key, reference)


def _find_paragraphs(body, key, reference):
    for ref, paragraphs in _divisions(body):
        if ref == reference:
            return paragraphs
    raise ValueError(f"No section {reference} in {key}.")


def _edition_xml(key):
    entry = editions().get(key)
    if entry is None:
        raise ValueError(f"Unknown edition {key!r}.")
    raw = (ROOT / entry["file"]).read_bytes()
    if sha256(raw).hexdigest() != entry["sha256"]:
        raise ValueError(f"Unexpected bytes for {key}. Check the pinned edition.")
    root = ET.fromstring(raw)
    title = root.findtext(f".//{TEI}titleStmt/{TEI}title")
    body = root.find(f"{TEI}text/{TEI}body/{TEI}div")
    return title, body, root.find(TEI + "teiHeader")


def _load_edition(key):
    title, body, _ = _edition_xml(key)
    return title, body


def _reading_sections(key, body):
    sections = {}
    for ref, text in _sections(body):
        if not ref or ref in sections or not text.strip():
            raise ValueError(f"Invalid section {key} {ref}.")
        sections[ref] = text
    return sections


def read_edition(key):
    """Return the title, edition URN and ordered local references with reading text."""
    title, body = _load_edition(key)
    return title, body.attrib["n"], _reading_sections(key, body)


def _visible_parts(paragraphs, *, include_breaks=False):
    """Locate nonblank XML runs and optionally emit zero-width page breaks."""
    offset = 0
    for paragraph in paragraphs:
        beginning = offset
        space = False
        for quote, label, after, text in _parts(paragraph):
            if include_breaks and after is not None and after.tag == TEI + "pb":
                # A break applies even when its tail is blank or absent.
                yield quote, label, after, offset, offset
            words = text.split()
            if not words:
                space = space or bool(text)
                continue
            # Whitespace can cross markup. Count it only between visible runs.
            if offset > beginning and (space or text[0].isspace()):
                offset += 1
            start = offset
            offset += len(" ".join(words))
            yield quote, label, after, start, offset
            space = text[-1].isspace()
        offset += 1  # paragraph newline


_PageEvents = tuple[tuple[int, str], ...]


def incarnation_locator(
    reference: str, *, include_occupied: bool = False
) -> tuple[str, str, _PageEvents] | tuple[str, str, _PageEvents, tuple[str, ...]]:
    """Return the passage URN, inherited facs and ordered (offset, facs) events.

    >>> from casaubon.patristics import incarnation_locator
    >>> incarnation_locator("12.5")
    ('urn:cts:greekLit:tlg2035.tlg002.1st1K-grc1:12.5', '552464779_0033', ((326, '552464779_0033'), (326, '552464779_0034')))

    With include_occupied=True a fourth item lists distinct facsimile
    identifiers in order of first nonblank reading text. The terminal
    break in 11.7 sets the next section's inherited identifier without
    placing any text of 11.7 on that facsimile.

    >>> urn, inherited, events, occupied = incarnation_locator("11.7", include_occupied=True)
    >>> events, occupied
    (((256, '552464779_0033'),), ('552464779_0032',))

    Only exact section references in the pinned Robertson edition of
    On the Incarnation are accepted. Missing sections raise ValueError.
    The last pb before the section supplies its inherited identifier.
    Each internal pb records the Unicode length of the reading prefix
    after collapsing whitespace and trimming both ends. Repeated,
    coincident, quotation-internal and terminal markers retain XML order.
    The facs values are opaque XML identifiers. They establish neither
    printed page numbers nor the availability of scanned images.
    """
    _, body = _load_edition("incarnation")
    paragraphs = _find_paragraphs(body, "incarnation", reference)
    # The opening pb precedes the first chapter. A terminal pb in an
    # earlier paragraph still governs the start of the next section.
    inherited = body.find(TEI + "pb").attrib["facs"]
    for node in body.iter():
        if node is paragraphs[0]:
            break
        if node.tag == TEI + "pb":
            inherited = node.attrib["facs"]
    current = inherited
    events = []
    occupied = {}
    for _, _, marker, start, end in _visible_parts(paragraphs, include_breaks=True):
        if start == end:
            current = marker.attrib["facs"]
            events.append((start, current))
        elif include_occupied:
            occupied[current] = None
    locator = f"{body.attrib['n']}:{reference}", inherited, tuple(events)
    return (*locator, tuple(occupied)) if include_occupied else locator


def decrees_grc_locator(reference: str) -> tuple[tuple[int | None, ...], ...]:
    """Return successive page numbers for each reading paragraph of decrees-grc.

    >>> from casaubon.patristics import decrees_grc_locator
    >>> decrees_grc_locator("1.1")
    ((None,), (None,), (None, 193))

    The tuples correspond in order to the paragraphs returned by
    read_edition("decrees-grc")[2][reference].splitlines().
    Only nonblank reading text occupies a page. Notes and deletions are
    omitted. A terminal break in 1.17 carries forward to 2.1 without
    placing any of 1.17 on page 200.

    Numbers follow the pinned Greek XML's pb markers only. None means
    the text precedes the first marker. The locator neither infers an
    earlier number nor checks the printed edition. Missing or incomplete
    section references raise ValueError.
    """
    _, body = _load_edition("decrees-grc")
    paragraphs = _find_paragraphs(body, "decrees-grc", reference)
    current = None
    rows = []
    # Walk chapter/section children in order. A break can stand between
    # paragraphs or occur inside one, even in an earlier chapter.
    for node in body.iterfind(f"{TEI}div/{TEI}div/*"):
        if node.tag == TEI + "pb":
            current = int(node.attrib["n"])
        elif node.tag == TEI + "p":
            pages = []
            for _, _, marker, text in _parts(node):
                if marker is not None and marker.tag == TEI + "pb":
                    current = int(marker.attrib["n"])
                if text.strip() and (not pages or pages[-1] != current):
                    pages.append(current)
            if node in paragraphs:
                rows.append(tuple(pages))
            if node is paragraphs[-1]:
                break
    return tuple(rows)


def _decrees_lat_sections():
    _, body = _load_edition("decrees-lat")
    # All seven pb markers are inside paragraphs. Only the page carries
    # across sections, while reading offsets restart at zero.
    current = None
    for ref, paragraphs in _divisions(body):
        spans = []
        for _, _, marker, start, end in _visible_parts(paragraphs, include_breaks=True):
            if start == end:
                current = marker.attrib["n"]
            elif spans and spans[-1][0] == current:
                spans[-1] = (current, spans[-1][1], end)
            else:
                spans.append((current, start, end))
        yield ref, spans


def decrees_lat_page_spans(reference: str) -> list[tuple[str | None, int, int]]:
    """Return (page, start, end) in reading order for an exact Latin section.

    >>> from casaubon.patristics import decrees_lat_page_spans, read_edition
    >>> decrees_lat_page_spans("1.6")
    [('194', 0, 242), ('195', 243, 324)]
    >>> page, start, end = decrees_lat_page_spans("1.6")[1]
    >>> passage = read_edition("decrees-lat")[2]["1.6"][start:end]

    Page labels follow the pinned translation's TEI pb numbers as strings.
    None marks text before the first pb in 1.1. The alternate folio in
    1.10 does not change the printed page. Zero-based, half-open Unicode
    offsets exclude separator whitespace in the normalized reading, which
    omits notes and deletions. A missing section or page number used as a
    section raises ValueError. Use decrees_lat_page(195) for a whole page.
    """
    for ref, spans in _decrees_lat_sections():
        if ref == reference:
            return spans
    raise ValueError(f"No section {reference} in decrees-lat.")


def decrees_lat_page(page: int) -> list[tuple[str, int, int]]:
    """Return (section, start, end) in reading order for one printed page.

    >>> from casaubon.patristics import decrees_lat_page, read_edition
    >>> decrees_lat_page(195)
    [('1.6', 243, 324), ('1.7', 0, 391), ('1.8', 0, 482)]
    >>> ref, start, end = decrees_lat_page(195)[0]
    >>> passage = read_edition("decrees-lat")[2][ref][start:end]

    Only integer pages 193 through 199 in the pinned Latin De decretis
    translation are available. Other inputs raise ValueError. TEI pb
    markers govern the text until the next pb or the end of 1.17. The
    prefix before the first marker has no assigned page. The alternate
    folio in 1.10 leaves the printed page unchanged.

    Zero-based, half-open Unicode offsets exclude boundary whitespace
    and use the ordinary reading text, which omits notes and deletions.
    The edition CLI continues to select exact section references.
    """
    if type(page) is not int or not 193 <= page <= 199:
        raise ValueError("Expected an integer page from 193 to 199 in decrees-lat.")
    label = str(page)
    return [(ref, start, end) for ref, spans in _decrees_lat_sections()
            for number, start, end in spans if number == label]


def arians_2_page(page: int) -> list[tuple[str, int, int]]:
    """Locate a printed page in Bright's Against the Arians II (1884).

    >>> from casaubon.patristics import arians_2_page, read_edition
    >>> arians_2_page(73)
    [('4', 2765, 2870), ('5', 0, 1772), ('6', 0, 175)]
    >>> chapters = read_edition("arians-2")[2]
    >>> passages = [chapters[ref][start:end] for ref, start, end in arians_2_page(73)]

    Each row gives a chapter in XML order and zero-based, half-open
    Unicode offsets into its reading text. Notes and deletions are omitted,
    their tails retained, and spaces between pages excluded. Only integer
    pages 68 through 153 of the pinned arians-2 edition are supported.
    Other inputs raise ValueError. The edition CLI still selects chapters.
    """
    if type(page) is not int or not 68 <= page <= 153:
        raise ValueError("Expected an integer page from 68 to 153 in arians-2.")
    _, body = _load_edition("arians-2")
    rows = []
    current = None
    for node in body:
        # Four breaks, including the first, stand outside the chapters.
        if node.tag == TEI + "pb":
            current = int(node.attrib["n"])
        elif node.tag == TEI + "div":
            first = None
            paragraphs = node.findall(TEI + "p")
            for _, _, marker, start, end in _visible_parts(paragraphs, include_breaks=True):
                if start == end:
                    current = int(marker.attrib["n"])
                elif current == page:
                    if first is None:
                        first = start
                    last = end
            if first is not None:
                rows.append((node.attrib["n"], first, last))
    return rows


def oration_28_page(page: int) -> list[tuple[str, int, int, int]]:
    """Locate a printed page in the pinned Mason edition of Oration 28.

    >>> from casaubon.patristics import oration_28_page, read_edition
    >>> oration_28_page(28)
    [('5', 1, 46, 800)]
    >>> ref, paragraph, start, end = oration_28_page(65)[0]
    >>> passage = read_edition("oration-28")[2][ref][start:end]

    Each row gives the chapter reference, one-based paragraph within it
    and zero-based, half-open Unicode offsets in the chapter reading text.
    Rows follow XML order and exclude boundary whitespace, headings and
    notes. Page numbers follow TEI pb markers (integers 21 through 72).
    Invalid pages raise ValueError. The ordinary reader still selects
    chapters only.
    """
    if type(page) is not int:
        raise ValueError("Expected an integer page number.")
    _, body = _load_edition("oration-28")
    # The first marker precedes the chapters. Later ones can follow a
    # chapter's last paragraph and govern the start of the next chapter.
    current = int(body.find(TEI + "pb").attrib["n"])
    rows = []
    for chapter in body.findall(TEI + "div"):
        ref = chapter.attrib["n"]
        ordinal = offset = 0
        for child in chapter:
            if child.tag == TEI + "pb":
                current = int(child.attrib["n"])
            if child.tag != TEI + "p":
                continue
            ordinal += 1
            first = None
            end = 0
            for _, _, after, start, end in _visible_parts([child], include_breaks=True):
                if start == end:
                    current = int(after.attrib["n"])
                elif current == page:
                    if first is None:
                        first = offset + start
                    last = offset + end
            if first is not None:
                rows.append((ref, ordinal, first, last))
            # The final run ends at the trimmed paragraph length.
            offset += end + 1  # paragraph newline
    if not rows:
        raise ValueError(f"No page {page} in oration-28.")
    return rows


def note_tail_spans(key):
    """Return ordered (reference, start, end) triples for direct paragraph note tails.

    >>> note_tail_spans("oration-30")
    [('9', 43, 143)]

    Half-open Unicode indices slice read_edition(key)[2][reference]. Only
    nonblank text immediately after a direct TEI note child of a paragraph
    counts, up to the next tag and excluding surrounding whitespace.
    This records XML position alone. It neither assigns authorship nor
    removes any text from the reading view.
    """
    _, body = _load_edition(key)
    result = []
    for ref, paragraphs in _divisions(body):
        notes = {note for p in paragraphs for note in p.findall(TEI + "note")}
        for _, _, after, start, end in _visible_parts(paragraphs):
            if after in notes:
                result.append((ref, start, end))
    return result


def punctuation_spans(key, reference, *, guillemets=False, modifier_apostrophe=False):
    """Return ordered (start, end) pairs inside ‘…’ or, with guillemets=True, »…«.

    >>> from casaubon.patristics import punctuation_spans
    >>> punctuation_spans("arians-3", "62")
    [(116, 140), (275, 294), (395, 464), (1833, 1873)]
    >>> punctuation_spans("marcellus", "2.2.38", guillemets=True)
    [(836, 854)]

    Zero-based, half-open Unicode offsets slice read_edition(key)[2][reference].
    Each selected opener replaces any pending opener. The next matching
    closer ends the span, even when it marks elision. With modifier_apostrophe=True,
    either ’ (U+2019) or ʼ (U+02BC) closes ‘. This option has no effect on
    guillemets. The scan skips empty pairs and unmatched marks and stops
    at the section boundary. A missing section raises
    ValueError. These punctuation candidates identify neither a speaker
    nor endorsement. The separate quotation_spans API reads TEI quotation
    markup independently of punctuation.
    """
    text = _section_text(_section_paragraphs(key, reference))
    if guillemets:
        pattern = "»([^»«]+)«"
    elif modifier_apostrophe:
        pattern = "‘([^‘’ʼ]+)[’ʼ]"
    else:
        pattern = "‘([^‘’]+)’"
    return [match.span(1) for match in re.finditer(pattern, text)]


def quotation_spans(key, reference, *, include_rend=False, include_labels=False):
    """Return ordered (start, end) pairs for TEI quote or q in one section.

    >>> quotation_spans("incarnation", "35.6")
    [(188, 193), (206, 279)]
    >>> quotation_spans("marcellus", "2.2.41")
    [(36, 489)]
    >>> quotation_spans("marcellus", "2.2.41", include_rend=True)
    [(36, 489, 'blockquote')]
    >>> quotation_spans("flacillus", "1", include_labels=True)
    [(523, 559, ((523, 532),))]

    include_rend appends the XML rend value verbatim or None if absent.
    Each visible quote keeps its own span, even for "merge" values.
    include_labels then appends a tuple of section-relative (start, end)
    pairs for visible TEI labels inside that quote, in order, or ().

    The pinned incarnation edition marks quotations with q. Text after a
    page break inside q stays in the span. An attribution between two q
    elements stays outside both. Zero-based, half-open Unicode code point
    offsets slice read_edition(key)[2][reference]. Labels inside quotes
    and paragraph newlines count. Surrounding whitespace
    is excluded. This supports the pinned editions with non-nested
    quotes and non-nested labels. Markup alone identifies neither speakers nor
    unmarked quotations. A missing section raises ValueError.
    """
    paragraphs = _section_paragraphs(key, reference)
    return _quotation_spans(_visible_parts(paragraphs), include_rend, include_labels)


def _quotation_spans(parts, include_rend, include_labels):
    spans = {}
    labels = {}
    for quote, label, _, start, end in parts:
        if quote is not None:
            spans.setdefault(quote, [start, end])[1] = end
            if include_labels and label is not None:
                embedded = labels.setdefault(quote, {})
                embedded.setdefault(label, [start, end])[1] = end
    result = []
    for quote, (start, end) in spans.items():
        row = (start, end)
        if include_rend:
            row += (quote.get("rend"),)
        if include_labels:
            ranges = labels.get(quote, {}).values()
            row += (tuple((a, b) for a, b in ranges),)
        result.append(row)
    return result


def marcellus_quotation_chains(reference):
    """Return one chain per visible quotation in this exact section, in order.

    Each chain ends at the requested quotation. Its (reference, start, end,
    label_spans) rows use quotation_spans(include_labels=True) offsets in
    their own sections. Only an unlabelled opening block marked for merge
    can continue a quotation ending the immediately preceding section.
    Both rend spellings occur in the pinned edition. These links identify
    neither a speaker nor endorsement. Missing sections raise ValueError.
    """
    _, body = _load_edition("marcellus")
    previous = ()
    for ref, paragraphs in _divisions(body):
        parts = list(_visible_parts(paragraphs))
        chains = []
        for start, end, rend, labels in _quotation_spans(parts, True, True):
            chain = ((ref, start, end, labels),)
            if (start == 0 and not labels
                    and rend in ("blockquote, merge", "blockquote; merge")):
                chain = previous + chain
            chains.append(chain)
        if ref == reference:
            return chains
        # A second quotation can replace the opening continuation. Prose
        # after the last quotation breaks the link to the next section.
        previous = chains[-1] if parts and parts[-1][0] is not None else ()
    raise ValueError(f"No section {reference} in marcellus.")


def _enclosing_quote(quotes, start, end):
    return next((row for row in quotes if row[0] <= start and end <= row[1]), None)


def _region_name(quote, label):
    if label is not None:
        return "label"
    return "quote" if quote is not None else "outside"


def _match_region(parts, start, end):
    # Element identity distinguishes adjacent quotations even with equal rend.
    regions = {(quote, label) for quote, label, _, a, b in parts
               if a < end and start < b}
    if len(regions) > 1:
        return "mixed"
    return _region_name(*regions.pop())


def _region_spans(parts):
    """Coalesce visible runs by element identity before clipping to hits."""
    spans = []
    previous = None

    def append(a, b, identity):
        nonlocal previous
        if identity == previous:
            a = spans.pop()[0]
        spans.append((a, b, _region_name(*identity)))
        previous = identity

    for quote, label, _, start, end in parts:
        if spans and spans[-1][1] < start:
            # Normalized separators retain only markup shared by both sides.
            outer = quote if quote is previous[0] else None
            inner = label if label is previous[1] else None
            append(spans[-1][1], start, (outer, inner))
        append(start, end, (quote, label))
    return spans


def _checked_span_text(paragraphs, start, end):
    text = _section_text(paragraphs)
    if (type(start) is not int or type(end) is not int
            or not 0 <= start < end <= len(text) or not text[start:end].strip()):
        raise ValueError("Expected a nonblank span within the section.")
    return text


def marcellus_locator(reference, start, end, *, paired=False):
    """Return the TEI page markers covering a span of Against Marcellus.

    >>> from casaubon.patristics import marcellus_locator
    >>> marcellus_locator("2.2.41", 163, 166)
    {'facs': ('eusebiuswerke04euse_0080', 'eusebiuswerke04euse_0081'), 'n': ('43v',)}
    >>> marcellus_locator("2.2.41", 163, 166, paired=True)
    (('eusebiuswerke04euse_0080', '43v'), ('eusebiuswerke04euse_0081', '43v'))

    The zero-based, half-open span counts Unicode code points in
    text = read_edition("marcellus")[2][reference]. Integer bounds must
    satisfy 0 <= start < end <= len(text). Unknown sections, invalid
    bounds and blank slices raise ValueError. Spaces and paragraph
    newlines count toward offsets but select no page on their own.

    Each pb attribute carries forward independently across sections. By
    default the two tuples list successive values separately, with () for
    an unmarked series. With paired=True, each run of nonspace characters
    under the same markers contributes one (facs, n) pair in reading order.
    Whitespace alone never splits a run. A missing coordinate is None.
    These pairs record co-occurrence in the XML. They do not establish
    a physical correspondence between images and folios.
    """
    _, body = _load_edition("marcellus")
    paragraphs = _find_paragraphs(body, "marcellus", reference)
    text = _checked_span_text(paragraphs, start, end)

    # A division can supply a break outside any paragraph.
    current = {}
    for element in body.iter():
        if element is paragraphs[0]:
            break
        if element.tag == TEI + "pb":
            current.update(element.attrib)

    pairs = []
    for _, _, after, a, b in _visible_parts(paragraphs, include_breaks=True):
        if a >= end:
            break
        if a == b:
            current.update(after.attrib)
        elif b > start and text[max(a, start):min(b, end)].strip():
            pair = (current.get("facs"), current.get("n"))
            if not pairs or pairs[-1] != pair:
                pairs.append(pair)
    if paired:
        return tuple(pairs)

    result = {"facs": [], "n": []}
    for facs, n in pairs:
        for name, value in (("facs", facs), ("n", n)):
            values = result[name]
            if value is not None and (not values or values[-1] != value):
                values.append(value)
    return {name: tuple(values) for name, values in result.items()}


def marcellus_structure(reference, start, end):
    """Locate one occurrence in the pinned marcellus reading text.

    >>> marcellus_structure("1.4.49", 1, 7)
    {'region': 'label', 'quote_span': (0, 332), 'brackets': 'outside'}

    Use a marcellus concordance hit's reference and half-open Unicode
    offsets. Missing sections, invalid bounds and blank slices raise
    ValueError. Region follows concordance(include_region=True), except
    that surrounding text in a Pin chapter is "index". A single enclosing
    quote_span survives a mixed label/text match within that quotation.
    Otherwise it is None when no one quotation contains the entire slice.

    Literal square-bracket pairs in this edition are non-nested and local
    to a section. "inside" includes the delimiters, "mixed" crosses a
    boundary and "outside" touches no pair. TEI deletions and notes are
    absent from reading text. These positions imply no speaker or endorsement.
    """
    paragraphs = _section_paragraphs("marcellus", reference)
    text = _checked_span_text(paragraphs, start, end)

    parts = list(_visible_parts(paragraphs))
    region = _match_region(parts, start, end)
    if region == "outside" and "Pin" in reference.split("."):
        region = "index"
    quotes = _quotation_spans(parts, False, False)
    quote_span = _enclosing_quote(quotes, start, end)
    brackets = "outside"
    for pair in re.finditer(r"\[[^\[\]]*\]", text):
        a, b = pair.span()
        if a < end and start < b:
            brackets = "inside" if a <= start and end <= b else "mixed"
            break
    return dict(region=region, quote_span=quote_span, brackets=brackets)


def _search_needle(term, limit, width, *, whole_words=False, caseless=False,
                   spelling_sensitive=False, subscript_sensitive=False):
    for name, value, maximum in (("limit", limit, 1000), ("width", width, 240)):
        if type(value) is not int or not 1 <= value <= maximum:
            raise ValueError(f"--{name} expects an integer from 1 to {maximum}")
    needle = fold(term.strip())
    if len(needle) > width or (not whole_words and not needle.strip()):
        raise ValueError("Concordance requires a nonempty folded term within --width.")
    if whole_words:
        words = [keys for keys, _, _ in
                 _key_tokens(term, caseless, spelling_sensitive, subscript_sensitive)]
        if not words:
            raise ValueError("Whole-word concordance requires at least one word.")
        return words
    return needle


def _matches(text, needle):
    folded = fold(text)
    pos = folded.find(needle)
    if pos < 0:
        return
    # Dropped marks belong to the preceding letter in the original text.
    offsets = [i for i, char in enumerate(text) for _ in fold(char)]
    offsets.append(len(text))
    while pos >= 0:
        yield offsets[pos], offsets[pos + len(needle)]
        pos = folded.find(needle, pos + 1)


def _key_tokens(text, caseless, spelling_sensitive=False, subscript_sensitive=False):
    from .catalog import _phrase_spans

    for start, end in _phrase_spans(text):
        word = text[start:end]
        if spelling_sensitive:
            # Lower each character separately so a terminal Σ stays σ.
            keys = ("".join(c.lower() for c in normalize("NFD", word)),)
        elif subscript_sensitive:
            # Compare the entire key, including each preserved U+0345.
            keys = (_substring_key(word),)
        else:
            keys = _keys(word, caseless)
        yield keys, start, end


def _word_tokens(text):
    for keys, start, end in _key_tokens(text, False):
        yield keys[0], start, end


def _line_breaks(paragraphs, edition):
    """Yield reading spans of separators verified before whitespace collapses."""
    latin = edition == "decrees-lat"
    offset = 0
    for paragraph in paragraphs:
        chunks = []
        lines, excluded = set(), set()
        pos = 0
        for _, _, after, chunk in _parts(paragraph):
            if after is not None:
                if after.tag == TEI + "lb" and not latin:
                    lines.add(pos)
                # In Latin §1.11 the footnote interrupts a word at a page turn.
                # Only a newline outside the omitted note can license the join.
                elif after.tag == TEI + "del" or (after.tag == TEI + "note" and not latin):
                    excluded.add(pos)
            chunks.append(chunk)
            pos += len(chunk)
        raw = "".join(chunks)
        for gap in re.finditer(r"-\s*", raw):
            boundaries = range(gap.start(), gap.end() + 1)
            if not excluded.isdisjoint(boundaries):
                continue
            if "\n" not in gap.group() and lines.isdisjoint(boundaries[1:]):
                continue
            continuation = gap.end()
            if edition == "decrees-grc" and raw.startswith(">", continuation):
                continuation += 1
            if continuation == len(raw) or continuation in excluded:
                continue
            start = offset + len(" ".join(raw[:gap.end()].split())) - 1
            # The hyphen survives, its following whitespace occupies at most
            # one position, and the optional marker occupies one more.
            separator = "-" if gap.group() == "-" else "- "
            separator += raw[gap.end():continuation]
            yield start, start + len(separator)
        offset += len(" ".join(raw.split())) + 1


def _word_matches(text, terms, breaks=None, *, latin=False, caseless=False, spelling_sensitive=False,
                  subscript_sensitive=False):
    tokens = []
    for word, start, end in _key_tokens(text, caseless, spelling_sensitive, subscript_sensitive):
        if breaks and tokens and (tokens[-1][2], start) in breaks:
            left, first, _ = tokens[-1]
            if re.fullmatch("[a-z]+" if latin else "[α-ω]+", fold(left[0] + word[0])):
                joined = tuple(a + b for a, b in zip(left, word))
                tokens[-1] = (joined, first, end)
                continue
        tokens.append((word, start, end))
    size = len(terms)
    for i in range(len(tokens) - size + 1):
        if (_token_matches(tokens[i][0], terms[0]) and
                all(_token_matches(tokens[i + j][0], terms[j]) for j in range(1, size))):
            start, end = tokens[i][1], tokens[i + size - 1][2]
            if breaks is None or "\n" not in text[start:end]:
                yield start, end, tokens[i:i + size]


def lookup_phrase(key, term, *, limit=20):
    """Find consecutive whole words in one edition without a context window.

    >>> from casaubon.patristics import lookup_phrase
    >>> result = lookup_phrase("decrees-lat", "sunt sicut", limit=1)
    >>> [(h["reference"], h["start"], h["end"], h["form"]) for h in result["hits"]]
    [('1.14', 530, 541, 'sunt, sicut')]

    De decretis, decrees-lat §1.14, Open Greek and Latin, First1KGreek,
    CC BY-SA 4.0. The query omits the comma. The reading retains it.
    https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml

    As in whole-word concordance, punctuation separates words and case
    and accents fold for lookup. The trimmed, folded query must contain
    a word and fit 240 Unicode code points. The original form may be
    longer. Its zero-based, half-open offsets slice the reading text
    in read_edition(key)[2][reference]. Marked notes and deletions are
    omitted. Inline editorial prose remains searchable, so a match
    alone cannot identify a speaker.

    Overlapping hits follow reading order and stay within one section.
    The limit is 1–1000 hits (default 20). Only a further hit sets truncated.
    """
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("limit expects an integer from 1 to 1000")
    if len(fold(term.strip())) > 240:
        raise ValueError("The folded phrase exceeds 240 code points.")
    terms = [keys for keys, _, _ in _key_tokens(term, False)]
    if not terms:
        raise ValueError("Expected at least one word.")
    _, urn, sections = read_edition(key)
    hits = []
    for ref, text in sections.items():
        for start, end, _ in _word_matches(text, terms):
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            hits.append(dict(edition=key, urn=urn, reference=ref, start=start,
                             end=end, form=text[start:end]))
    return {"hits": hits, "truncated": False}


def marcellus_page_candidates(term, *, limit=20):
    """Find editorial candidates for one word split across a TEI page break.

    >>> from casaubon.patristics import marcellus_page_candidates
    >>> hit, = marcellus_page_candidates("γεννηθῆναι")["hits"]
    >>> hit["reference"], hit["start"], hit["end"], hit["form"], hit["facs"]
    ('1.1.17', 795, 806, 'γεννη θῆναι', 'eusebiuswerke04euse_0041')

    Eusebius, Against Marcellus 1.1.17, Klostermann (1906), Open Greek
    and Latin, First1KGreek, CC BY-SA 4.0. Only the key omits the space.
    https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2018/tlg007/tlg2018.tlg007.1st1K-grc1.xml

    The trimmed key must be one word of at most 240 folded code points.
    Only two complete tokens separated by one reading space with exactly
    one pb qualify. Case and accents fold for comparison. A page can also
    divide independent words, so the proposed join needs editorial review.
    The form preserves the original read_edition("marcellus")[2][reference]
    slice at zero-based, half-open Unicode offsets. facs and n come from
    that marker alone, with None for an absent attribute. Results follow
    reading order. Only a further hit beyond limit (1–1000) sets truncated.
    """
    terms = _search_needle(term, limit, 240, whole_words=True)
    if len(terms) != 1 or terms[0][0] != fold(term.strip()):
        raise ValueError("Expected exactly one word.")
    _, body = _load_edition("marcellus")
    hits = []
    for ref, paragraphs in _divisions(body):
        pages = {}
        for _, _, marker, a, b in _visible_parts(paragraphs, include_breaks=True):
            if a == b:
                # Pending whitespace counts only when the next visible run starts.
                pages.setdefault(a, []).append(marker)
        if not pages:
            continue
        text = _section_text(paragraphs)
        for (left, start, gap), (right, resume, end) in pairwise(_word_tokens(text)):
            markers = pages.get(gap, ())
            if len(markers) != 1 or text[gap:resume] != " " or left + right != terms[0][0]:
                continue
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            marker, = markers
            hits.append(dict(edition="marcellus", urn=body.attrib["n"], reference=ref,
                             start=start, end=end, form=text[start:end],
                             facs=marker.get("facs"), n=marker.get("n")))
    return {"hits": hits, "truncated": False}


def adjacent_pair(key, term, *, limit=20):
    """Find two adjacent whole words in either order in one reading edition.

    >>> from casaubon.patristics import adjacent_pair
    >>> result = adjacent_pair("oration-27", "μοναι πολλαι")
    >>> [(h["reference"], h["start"], h["end"], h["reversed"]) for h in result["hits"]]
    [('8', 129, 141, True)]

    As in whole-word concordance, letters with attached marks form words.
    Other characters separate words. Case and accents fold only for lookup.
    The query must yield exactly two words. Overlapping pairs follow reading
    order and never cross a section boundary. Equal folded words count once
    in direct order. Each form keeps the original separators and spelling at
    zero-based, half-open offsets in read_edition(key)[2][reference].

    The limit is 1–1000 hits (default 20). Only a further hit sets truncated.
    A match alone establishes neither attribution nor dependence.
    """
    if type(limit) is not int or not 1 <= limit <= 1000:
        raise ValueError("limit expects an integer from 1 to 1000")
    terms = tuple(word for word, _, _ in _word_tokens(term))
    if len(terms) != 2:
        raise ValueError("Expected exactly two words.")
    reverse = terms[::-1]
    _, urn, sections = read_edition(key)
    hits = []
    for ref, text in sections.items():
        for (left, start, _), (right, _, end) in pairwise(_word_tokens(text)):
            pair = (left, right)
            if pair != terms and pair != reverse:
                continue
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            hits.append(dict(edition=key, urn=urn, reference=ref, start=start,
                             end=end, form=text[start:end], reversed=pair != terms))
    return {"hits": hits, "truncated": False}


def _context(text, start, end, width):
    spare = width - (end - start)
    if spare < 0:
        raise ValueError("The original match exceeds --width. Increase the width.")
    left = max(0, min(start - spare // 2, len(text) - width))
    while left < start and combining(text[left]):
        left += 1
    right = min(len(text), left + width)
    while end < right < len(text) and combining(text[right]):
        right -= 1
    return text[left:right]


def _outer_notes(node):
    if node.tag == TEI + "note":
        yield node
    else:
        for child in node:
            yield from _outer_notes(child)


def _notes(node, numbers=(), *, group_nested=False):
    ordinal = 0
    for child in node:
        if child.tag == TEI + "div":
            yield from _notes(child, (*numbers, child.attrib["n"]), group_nested=group_nested)
        else:
            notes = _outer_notes(child) if group_nested else child.iter(TEI + "note")
            for note in notes:
                ordinal += 1
                yield ".".join(numbers), ordinal, note


def section_footnotes(key, reference):
    """Return marked footnotes in XML order for one exact reading section.

    >>> from casaubon.patristics import section_footnotes
    >>> notes = section_footnotes("decrees-lat", "1.4")
    >>> [(n["note"], n["placement"]) for n in notes]
    [(1, 'paragraph'), (2, 'paragraph')]

    Only TEI notes with type="footnote" qualify. The one-based note number
    counts all notes in the division, as in lookup_notes. Text has decoded
    entities and collapsed whitespace, excluding deletions and nested notes,
    which have their own numbers. Placement records containment in a paragraph
    or otherwise the division. It establishes neither attribution nor alignment
    with a lemma. A section without footnotes returns an empty list. Unknown
    editions and missing sections raise ValueError.
    """
    return _section_notes(key, reference, "footnote")


def marginal_notes(key, reference):
    """Return TEI notes marked type="marginal" in one section's XML order.

    >>> from casaubon.patristics import marginal_notes
    >>> notes = marginal_notes("arians-2", "68")
    >>> [(n["note"], n["placement"]) for n in notes if n["placement"] == "division"]
    [(1, 'division'), (6, 'division')]

    As in section_footnotes, note counts all notes from one in the division
    and placement distinguishes paragraph from division. Each record keeps
    retained text in "text" and a tuple of TEI del strings in "deleted",
    both with whitespace collapsed. A wholly deleted note has empty text.
    The pinned marginal notes contain no nested notes. Placement alone
    identifies neither a speaker nor a quotation boundary and adds no grant.
    A section without marginal notes returns []. An unknown edition or
    missing reading section raises ValueError.
    """
    return _section_notes(key, reference, "marginal")


def _section_notes(key, reference, note_type):
    _, body = _load_edition(key)
    paragraphs = next((ps for ref, ps in _divisions(body) if ref == reference), None)
    if paragraphs is None:
        raise ValueError(f"No section {reference} in {key}.")
    inline = {note for p in paragraphs for note in p.iter(TEI + "note")}
    result = []
    for ref, ordinal, note in _notes(body):
        if ref != reference or note.get("type") != note_type:
            continue
        row = dict(note=ordinal, placement="paragraph" if note in inline else "division",
                   text=_section_text([note]))
        if note_type == "marginal":
            row["deleted"] = tuple(_section_text([d]) for d in note.iter(TEI + "del"))
        result.append(row)
    return result


def _apparatus(node, numbers=()):
    for child in node:
        if child.tag == TEI + "div":
            yield from _apparatus(child, (*numbers, child.attrib["n"]))
        else:
            # A deletion can also stand directly in a paragraph.
            for element in child.iter():
                if element.tag == TEI + "del":
                    yield ".".join(numbers), "deletion", element
                elif element.tag == TEI + "note" and element.get("type") == "marginal":
                    yield ".".join(numbers), "marginal", element


def search_apparatus(key, term, *, limit=20, width=80):
    """Find overlapping substrings in marginal notes and marked deletions.

    >>> from casaubon.patristics import search_apparatus
    >>> result = search_apparatus("arians-3", "de incarn.29")
    >>> [(h["reference"], h["region"]) for h in result["hits"]]
    [('57', 'marginal')]

    One digest-checked edition is searched in element opening order, then
    left to right within each element. A marginal note keeps the text after
    a nested deletion. The deleted words appear only in the deletion region.
    Each form and context keeps its spelling with whitespace collapsed.
    Neither region establishes a speaker or adds a grant.

    Limit is 1–1000 occurrences (default 20). One further hit sets truncated.
    Width is 1–240 code points (default 80), including the match. Blank
    case- and accent-folded terms and oversized terms or matches raise ValueError.
    """
    needle = _search_needle(term, limit, width)
    _, body = _load_edition(key)
    hits = []
    for ref, region, element in _apparatus(body):
        text = _section_text([element])
        for start, end in _matches(text, needle):
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            hits.append(dict(edition=key, reference=ref, region=region,
                             form=text[start:end], context=_context(text, start, end, width)))
    return {"hits": hits, "truncated": False}


def _matching_notes(body, needle, reference, *, group_nested=False):
    for ref, ordinal, note in _notes(body, group_nested=group_nested):
        if reference is not None and ref != reference:
            continue
        text = _section_text([note], include_notes=group_nested)
        if needle in fold(text):
            yield ref, ordinal, note, text


def lookup_notes(key, term, *, reference=None, limit=20, group_nested=False):
    """Return each matching TEI note once, in the pinned edition's XML order.

    >>> from casaubon.patristics import lookup_notes
    >>> result = lookup_notes("oration-29", "μονογενης θεος", reference="17")
    >>> [(h["reference"], h["note"]) for h in result["hits"]]
    [('17', 9)]

    With no reference the search covers one digest-checked edition. An
    explicit reference must be an exact read_edition section or raises
    ValueError. Each hit gives the edition key, urn, structural reference,
    one-based note ordinal within that division and full normalized text.
    As in search_notes, all TEI note types count, including notes outside
    paragraphs. By default nested notes count separately. With group_nested=True
    only outer notes receive numbers and each includes its nested text in place.
    Whitespace collapses and marked deletions are omitted. Position implies
    no quotation, speaker, endorsement or grant.

    >>> result = lookup_notes("oration-30", "Jer, xlvii", reference="2", group_nested=True)
    >>> [(h["reference"], h["note"]) for h in result["hits"]]
    [('2', 11)]

    The trimmed substring must have 1–240 code points after accent and
    case folding. Limit is 1–1000 notes (default 20). The first additional
    matching note sets truncated and ends the search. Invalid bounds and
    blank folded terms raise ValueError.
    """
    needle = _search_needle(term, limit, 240)
    _, body = _load_edition(key)
    if reference is not None and not any(ref == reference for ref, _ in _divisions(body)):
        raise ValueError(f"No section {reference} in {key}.")
    hits = []
    for ref, ordinal, _, text in _matching_notes(body, needle, reference,
                                                group_nested=group_nested):
        if len(hits) == limit:
            return {"hits": hits, "truncated": True}
        hits.append(dict(edition=key, urn=body.attrib["n"], reference=ref,
                         note=ordinal, text=text))
    return {"hits": hits, "truncated": False}


def search_notes(key, term, *, limit=20, width=80, group_nested=False,
                 include_offsets=False):
    """Find overlapping substrings in one digest-checked edition's TEI notes.

    >>> from casaubon.patristics import search_notes
    >>> result = search_notes("oration-28", "αγενητον", limit=1, width=40)
    >>> [(h["reference"], h["note"]) for h in result["hits"]], result["truncated"]
    ([('9', 1)], False)

    Hits follow XML order, then position within each note. The reference
    names the enclosing numbered division. Note numbers start at one there
    and include both paragraph and division notes, regardless of type.
    By default nested notes count separately and their text is omitted
    from the enclosing note. With group_nested=True only outer notes
    receive numbers and nested text appears in place within its outer note.
    The reference records XML containment. A note may discuss another section.

    >>> result = search_notes("oration-30", "κτιζειν", group_nested=True, limit=3)
    >>> [(h["reference"], h["note"]) for h in result["hits"]], result["truncated"]
    ([('2', 5), ('2', 12), ('12', 5)], False)

    Both modes exclude marked deletions within the searched text.
    Whitespace collapses as in the reader. Lookup ignores case and accents
    but form and context retain the original spelling.

    With include_offsets=True, start and end are zero-based, half-open
    Unicode indices in the full normalized note. They slice the text returned
    by lookup_notes for the same reference, note number and group_nested setting.
    Even identical windows can then be distinguished.

    >>> result = search_notes("decrees-grc", "θεου", width=4, include_offsets=True)
    >>> [(h["reference"], h["note"], h["start"], h["end"]) for h in result["hits"]]
    [('2.3', 2, 108, 112), ('2.3', 2, 132, 136), ('2.3', 2, 145, 149)]

    Limit is 1–1000 hits (default 20). Only a further hit sets truncated.
    Width is 1–240 code points (default 80), including the entire match.
    Blank folded queries and oversized queries or matches raise ValueError.
    XML location implies no quotation boundaries, speaker or grant.
    """
    needle = _search_needle(term, limit, width)
    _, body = _load_edition(key)
    hits = []
    for ref, ordinal, note in _notes(body, group_nested=group_nested):
        text = _section_text([note], include_notes=group_nested)
        for start, end in _matches(text, needle):
            if len(hits) == limit:
                return {"hits": hits, "truncated": True}
            hit = dict(edition=key, reference=ref, note=ordinal,
                       form=text[start:end], context=_context(text, start, end, width))
            if include_offsets:
                hit.update(start=start, end=end)
            hits.append(hit)
    return {"hits": hits, "truncated": False}


# Exact concordance hits map to a reading, its source and the enclosing clause.
_EDITORIAL_ATTRIBUTIONS = {
    ("oration-31", "8", 546, 557): (
        "Gospel citation (John 15:26)", "docs/studies/13-procession.md#66", 508, 557),
    ("oration-31", "8", 583, 594): (
        "Gregory’s inference", "docs/studies/13-procession.md#79", 559, 605),
}


def editorial_spans(key, reference):
    """Return selected editorial readings in section order, each with local evidence.

    Zero-based, half-open Unicode code point offsets [start, end) slice
    read_edition(key)[2][reference]. Only Oration 31 §8 is annotated.
    Other sections return an empty list. A missing section raises ValueError.

    >>> from casaubon.patristics import editorial_spans
    >>> [(s["start"], s["end"], s["attribution"]) for s in editorial_spans("oration-31", "8")]
    [(508, 557, 'Gospel citation (John 15:26)'), (559, 605, 'Gregory’s inference')]

    Mason's note (tlg2022.tlg011.1st1K-grc1.xml, lines 786–787) identifies
    John 15:26. The procession study reads the repeated verb as part of
    Gregory's argument against classifying the Spirit as a creature. The
    spans end before the printed stops and cover only these two clauses.
    These judgments supply neither TEI quotation markup nor case grants.
    Concordance attributions remain limited to the exact verb hits.
    """
    _section_paragraphs(key, reference)
    return [
        dict(start=start, end=end, attribution=attribution, evidence=evidence)
        for (edition, ref, _, _), (attribution, evidence, start, end)
        in _EDITORIAL_ATTRIBUTIONS.items()
        if (edition, ref) == (key, reference)
    ]


def concordance(term, *, limit=20, width=80, include_region=False,
                include_region_spans=False, include_editorial=False, whole_words=False,
                include_quote=False, edition=None, reference=None, include_tokens=False,
                join_line_breaks=False, caseless=False, spelling_sensitive=False,
                subscript_sensitive=False):
    """Find overlapping substrings in manifest, section and occurrence order.

    Offsets are half-open Python indices into read_edition section text.
    Width includes the match. One further occurrence establishes truncation.

    With whole_words=True, consecutive words must match within one section.
    As in catalog.phrase_windows, words consist of letters with attached
    marks. Punctuation (including ʼ) and other nonletters separate words.
    By default, case and accents fold for comparison. The query must contain a word.
    Both the folded query and the original match, including any intervening
    punctuation, must fit the width (1–240 code points, default 80).
    The limit is 1–1000 hits (default 20).

    With whole_words=True, caseless=True also compares each word with
    Greek iota subscripts expanded, as in catalog.phrase_windows. Written
    iotas stay literal. Only the comparison keys change.

    With whole_words=True, subscript_sensitive=True preserves iota
    subscript (U+0345) after canonical decomposition while folding case,
    final sigma and other accents. A written iota remains distinct.
    This Python option excludes caseless=True and spelling_sensitive=True.
    The usual width and hit limits apply.

    >>> result = concordance("ΣΩΤΗΡΙΑ", edition="incarnation", whole_words=True,
    ...                      subscript_sensitive=True, limit=1)
    >>> [(h["reference"], h["start"], h["end"]) for h in result["hits"]]
    [('37.7', 122, 129)]
    >>> result["truncated"]
    False

    Athanasius, On the Incarnation §37.7 (Robertson, 1893), incarnation.
    Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Query uppercased without accents.
    https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml

    >>> from casaubon.patristics import concordance, read_edition
    >>> query = read_edition("flacillus")[2]["1"][574:577].upper()
    >>> result = concordance(query, edition="flacillus", reference="1",
    ...                      whole_words=True, caseless=True)
    >>> [(h["start"], h["end"]) for h in result["hits"]]
    [(574, 577)]

    The Python option spelling_sensitive=True requires whole_words=True
    and cannot be combined with caseless=True. It compares words after
    canonical decomposition (NFD) and per-character lowercasing, keeping
    accents, iota subscripts and the distinction between σ and ς. Only
    matching spellings count toward the limit and truncation. The same
    width bounds apply to the folded query and original reading slice.

    >>> from casaubon.patristics import concordance
    >>> result = concordance("θεοῖ", edition="oration-31", whole_words=True,
    ...                      spelling_sensitive=True, limit=1, width=80)
    >>> [(h["reference"], h["start"], h["end"]) for h in result["hits"]]
    [('28', 501, 505)]
    >>> result["truncated"]
    False

    Gregory of Nazianzus, Oration 31 §28 (Mason, 1899), oration-31.
    Open Greek and Latin, First1KGreek, CC BY-SA 4.0. Query unchanged.
    https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml

    An edition key restricts the scan before counting hits. An exact
    reference within that edition restricts it to one reading section.
    Neither mode searches headings, notes or marked deletions.

    >>> result = concordance("λογος και", edition="oration-28", reference="1",
    ...                      whole_words=True)
    >>> [(h["start"], h["end"]) for h in result["hits"]]
    [(242, 252)]

    With whole_words=True, include_tokens=True adds a list of matched
    words in reading order. Each form retains its spelling. Its start
    and end index the original section, excluding intervening separators.

    >>> result = concordance("ο του", edition="decrees-grc", reference="1.2",
    ...                      whole_words=True, width=6, include_tokens=True)
    >>> [(t["start"], t["end"]) for t in result["hits"][0]["tokens"]]
    [(9, 10), (12, 15)]

    With whole_words=True, join_line_breaks=True confines phrases to one
    paragraph and treats Greek word parts separated by a hyphen and a
    source newline or TEI lb as one token. An intervening note or deletion
    blocks joining. In decrees-grc a literal > immediately before the
    continuation is included in the span. This search convention leaves
    the reading unchanged. All separators count toward width and offsets.

    >>> result = concordance("ανδριαντα", edition="oration-27", reference="7",
    ...                      whole_words=True, join_line_breaks=True)
    >>> [(h["start"], h["end"]) for h in result["hits"]]
    [(206, 217)]

    In decrees-lat, Latin parts (a–z after folding) require a physical
    newline outside notes. A footnote may intervene, but a deletion
    blocks the join. In §1.11 the seven letters occupy nine positions
    in the reading, so the minimum width for this match is nine.

    >>> result = concordance("subtile", edition="decrees-lat", reference="1.11",
    ...                      whole_words=True, join_line_breaks=True, width=9, limit=1)
    >>> [(h["start"], h["end"]) for h in result["hits"]], result["truncated"]
    ([(80, 89)], False)

    De decretis, decrees-lat §1.11, Open Greek and Latin, First1KGreek,
    CC BY-SA 4.0. The query joins the word across the page break.
    https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg003/tlg2035.tlg003.1st1K-lat1.xml

    In Oration 30 §13 a comma separates the two parts of John 17:3.
    The last ten words of the local Westcott–Hort verse span 59 code
    points in the query and 60 in the reading text. The default substring
    search misses the join. Whole-word search retains the comma in form
    and context. It can cross a clause boundary but cannot skip a word.

    >>> from casaubon.library import read_book
    >>> from casaubon.patristics import concordance
    >>> phrase = " ".join(read_book("wh")["17:3"].split()[8:])
    >>> result = concordance(phrase, edition="oration-30", reference="13",
    ...                      whole_words=True, width=60)
    >>> [(h["start"], h["end"]) for h in result["hits"]]
    [(38, 98)]

    With include_region=True the reader can also check whether the
    edition marks a match as a quotation, as here for John 1:1.

    >>> verse = read_book("wh")["1:1"]
    >>> result = concordance(verse, whole_words=True, include_region=True)
    >>> [(h["start"], h["end"], h["region"]) for h in result["hits"]
    ...  if (h["edition"], h["reference"]) == ("marcellus", "2.2.11")]
    [(360, 429, 'quote')]

    The label in Against Marcellus 2.2.11 falls outside even a window
    of 80 characters around John 1:1. With include_quote=True, either
    search mode adds enclosing_quote to each hit. It holds the full
    (start, end, label_spans) row from quotation_spans(include_labels=True)
    in section offsets, or None unless one TEI quotation contains the
    entire match. The context window never clips these offsets.
    Numbers separate words, so a whole-word query cannot distinguish
    numbered labels. Their original text remains available by slicing.

    >>> from casaubon.patristics import read_edition
    >>> result = concordance(verse, whole_words=True, include_quote=True, limit=1)
    >>> hit = result["hits"][0]
    >>> hit["edition"], hit["reference"], hit["enclosing_quote"]
    ('marcellus', '2.2.11', (149, 491, ((149, 157),)))
    >>> text = read_edition(hit["edition"])[2][hit["reference"]]
    >>> labels = [text[a:b] for a, b in hit["enclosing_quote"][2]]
    >>> len(labels)
    1

    >>> concordance("Nr. 33", include_region=True)["hits"][0]["region"]
    'label'
    >>> letter = read_edition("flacillus")[2]["1"]
    >>> result = concordance(letter[557:561], limit=1000, width=4, include_region_spans=True)
    >>> [h["region_spans"] for h in result["hits"] if h["edition"] == "flacillus"]
    [((557, 559, 'quote'), (559, 561, 'outside'))]

    Independently, include_region_spans adds region_spans, an ordered tuple
    of (start, end, region) triples partitioning each match in section offsets.
    Normalized spaces and newlines between runs take their shared enclosing
    markup or "outside". Adjacent distinct quotations keep separate spans.

    With include_region, each hit gains a region for the match alone.
    A TEI label takes precedence over its enclosing quote or q ("quote").
    Other text is "outside". Matches spanning distinct labels, quotations
    or regions are "mixed". As in quotation_spans, the pinned editions
    have non-nested quotations and non-nested labels. Markup identifies
    neither a speaker nor endorsement.

    With include_editorial=True, each hit gains an editorial field with
    an attribution and a local evidence path#line, or None if unassigned.
    Only the two exact verb occurrences in oration-31 §8 are annotated.
    The edition, reference and both reading offsets must match. Shorter
    or longer phrases inherit nothing. These are editorial readings of
    the printed text, independent of TEI quotation spans and case grants.

    >>> hits = concordance("εκπορευεται", include_editorial=True)["hits"]
    >>> [(h["start"], h["editorial"]["attribution"]) for h in hits if h["editorial"]]
    [(546, 'Gospel citation (John 15:26)'), (583, 'Gregory’s inference')]
    """
    if include_tokens and not whole_words:
        raise ValueError("Token locations require whole_words=True.")
    if join_line_breaks and not whole_words:
        raise ValueError("Joining line breaks requires whole_words=True.")
    if caseless and not whole_words:
        raise ValueError("Expanded iota comparison requires whole_words=True.")
    if spelling_sensitive and not whole_words:
        raise ValueError("Spelling comparison requires whole_words=True.")
    if spelling_sensitive and caseless:
        raise ValueError("spelling_sensitive and caseless cannot be combined.")
    if subscript_sensitive and not whole_words:
        raise ValueError("Subscript comparison requires whole_words=True.")
    if subscript_sensitive and (caseless or spelling_sensitive):
        raise ValueError("subscript_sensitive cannot be combined with caseless or spelling_sensitive.")
    comparison = dict(caseless=caseless, spelling_sensitive=spelling_sensitive,
                      subscript_sensitive=subscript_sensitive)
    needle = _search_needle(term, limit, width, whole_words=whole_words, **comparison)
    hits = []
    need_markup = include_region or include_region_spans or include_quote
    if reference is not None and edition is None:
        raise ValueError("A section reference requires an edition.")
    keys = editions() if edition is None else (edition,)
    for key in keys:
        if need_markup or join_line_breaks:
            _, body = _load_edition(key)
            urn = body.attrib["n"]
            sections = _reading_sections(key, body)
            paragraphs = dict(_divisions(body))
        else:
            _, urn, sections = read_edition(key)
        if reference is not None:
            if reference not in sections:
                raise ValueError(f"No section {reference} in {key}.")
            sections = {reference: sections[reference]}
        for ref, text in sections.items():
            parts = None
            if whole_words:
                breaks = None
                if join_line_breaks:
                    breaks = set(_line_breaks(paragraphs[ref], key)) if "-" in text else set()
                occurrences = _word_matches(text, needle, breaks, latin=key == "decrees-lat",
                                            **comparison)
            else:
                occurrences = ((a, b, ()) for a, b in _matches(text, needle))
            for start, end, tokens in occurrences:
                if len(hits) == limit:
                    return {"hits": hits, "truncated": True}
                if whole_words and end - start > width:
                    required = end - start
                    advice = (f"This occurrence needs at least --width {required}."
                              if required <= 240 else
                              f"Its {required} code points exceed the maximum width of 240.")
                    raise ValueError(f"The original match at {key} [{ref}] [{start}:{end}] "
                                     f"exceeds --width. {advice}")
                if parts is None and need_markup:
                    parts = list(_visible_parts(paragraphs[ref]))
                    if include_region_spans:
                        spans = _region_spans(parts)
                    if include_quote:
                        quotes = _quotation_spans(parts, False, True)
                hit = dict(edition=key, urn=urn, reference=ref, start=start,
                           end=end, form=text[start:end], context=_context(text, start, end, width))
                if include_tokens:
                    hit["tokens"] = [
                        dict(start=a, end=b, form=text[a:b]) for _, a, b in tokens
                    ]
                if include_editorial:
                    entry = _EDITORIAL_ATTRIBUTIONS.get((key, ref, start, end))
                    hit["editorial"] = (dict(attribution=entry[0], evidence=entry[1])
                                        if entry else None)
                if include_region:
                    hit["region"] = _match_region(parts, start, end)
                if include_quote:
                    hit["enclosing_quote"] = _enclosing_quote(quotes, start, end)
                if include_region_spans:
                    hit["region_spans"] = tuple(
                        (max(start, a), min(end, b), region)
                        for a, b, region in spans if a < end and start < b
                    )
                hits.append(hit)
    return {"hits": hits, "truncated": False}


def _diagnose(needle, sections, body, header, reference):
    """Report each matching location once, keeping independent result limits."""
    found = False
    regions = "reading text or notes"
    if reference is None:
        regions = "reading text, notes, header or headings"
        if header is not None and needle in fold(_section_text([header])):
            print("TEI header")
            found = True
        for number, head in enumerate(body.iter(TEI + "head"), 1):
            if needle in fold(_section_text([head])):
                print(f"Heading {number}")
                found = True

    readings = (ref for ref, text in sections.items() if needle in fold(text))
    for index, ref in enumerate(readings):
        if index == _DIAGNOSTIC_LIMIT:
            print(f"Truncated after {index} reading sections.")
            break
        print(f"[{ref}] Reading text")
        found = True
    for index, (ref, ordinal, note, _) in enumerate(_matching_notes(body, needle, reference)):
        if index == _DIAGNOSTIC_LIMIT:
            print(f"Truncated after {index} notes.")
            break
        kind = "Footnote" if note.get("type") == "footnote" else "Note"
        print(f"[{ref}] {kind} {ordinal}")
        found = True
    if not found:
        print(f"No occurrence in {regions}.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=("With no arguments list the editions. See sources/_texts/first1k/README.md.\n"
                "python3.12 -B -m casaubon.patristics oration-28 1 --phrase 'λογος και'\n"
                "python3.12 -B -m casaubon.patristics oration-29 17 --phrase 'θεον και' --width 9\n"
                "python3.12 -B -m casaubon.patristics decrees-grc 1.2 --phrase 'ο του' --width 6 --tokens\n"
                "python3.12 -B -m casaubon.patristics incarnation 18.2 --phrase 'γινωσκητε οτι' --width 14 --tokens\n"
                "python3.12 -B -m casaubon.patristics oration-29 17 --search Hort --diagnose"),
    )
    parser.add_argument("edition", nargs="?")
    parser.add_argument("reference", nargs="?", help="Exact section, e.g. 8 or 1.1")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--search", help=(
        "Find a substring, ignoring case and accents. The reading text includes "
        "embedded speech and omits marked notes and deletions. A match does not "
        "identify the speaker. Punctuation must match."))
    mode.add_argument("--phrase", metavar="TERM", help=(
        "Find consecutive whole words in the selected edition or section, ignoring "
        "case and accents. The query must contain at least one word. "
        "Each match stays within one section but may cross a "
        "clause boundary because punctuation separates words. The folded query "
        "and the original match, including punctuation, must each fit --width. "
        "Offsets count Unicode code points from zero and exclude the end."))
    mode.add_argument("--concordance", metavar="TERM",
                      help="Find a substring across editions, ignoring case and accents")
    parser.add_argument("--diagnose", action="store_true", help=(
        f"With --search, list up to {_DIAGNOSTIC_LIMIT} reading sections and "
        f"{_DIAGNOSTIC_LIMIT} notes. Note numbers follow XML order within each division. "
        "Whole-edition searches also check the header and headings. Marked deletions "
        "are excluded. Locations alone cannot identify a speaker."))
    parser.add_argument("--tokens", action="store_true", help=(
        "With --phrase, append each word's [start:end] offsets in the reading section, "
        "excluding separators."))
    parser.add_argument("--limit", type=int, help="Phrase or concordance matches (1–1000, default 20)")
    parser.add_argument("--width", type=int, help="Phrase or concordance context length (1–240, default 80)")
    args = parser.parse_args(argv)
    if args.tokens and args.phrase is None:
        parser.error("--tokens requires --phrase.")
    if args.diagnose and args.search is None:
        parser.error("--diagnose requires --search.")
    bounds = {k: v for k, v in vars(args).items() if k in ("limit", "width") and v is not None}
    if bounds and args.concordance is None and args.phrase is None:
        parser.error("--limit and --width require --concordance or --phrase.")
    needle = fold(args.search.strip()) if args.search is not None else None
    if needle is not None and (not args.edition or not needle.strip()):
        parser.error("Search requires an edition and a nonempty term.")
    if args.reference == "":
        parser.error(f"No section in {args.edition} has an empty reference.")
    try:
        if args.concordance is not None or args.phrase is not None:
            if args.phrase is not None:
                if not args.edition:
                    parser.error("--phrase requires an edition.")
                result = concordance(args.phrase, whole_words=True, edition=args.edition,
                                     reference=args.reference, include_tokens=args.tokens, **bounds)
            elif args.edition is not None:
                parser.error("--concordance takes no edition or reference.")
            else:
                result = concordance(args.concordance, **bounds)
            print(_ARIANS_1_CAUTION if args.edition == "arians-1" else _READING_CAUTION)
            for hit in result["hits"]:
                context = hit["context"].replace("\n", " ")
                if args.tokens:
                    context += "  tokens " + " ".join(
                        f"[{t['start']}:{t['end']}]" for t in hit["tokens"])
                print(f"{hit['edition']} [{hit['reference']}] {hit['urn']} "
                      f"[{hit['start']}:{hit['end']}] {context}")
            if result["truncated"]:
                print(f"Truncated after {len(result['hits'])} matches.")
            if not result["hits"]:
                print("No matches.")
            return
        if not args.edition:
            for key in editions():
                title, _, sections = read_edition(key)
                print(f"{key:14} {title} ({len(sections)} sections)")
            return
        if args.diagnose:
            title, body, header = _edition_xml(args.edition)
            urn = body.attrib["n"]
            sections = _reading_sections(args.edition, body)
        else:
            title, urn, sections = read_edition(args.edition)
        if args.reference is not None:
            if args.reference not in sections:
                message = f"No section {args.reference} in {args.edition}."
                if args.edition == "oration-27" and args.reference == "10":
                    message += " “10.” appears inline in the second paragraph of section 9."
                parser.error(message)
            sections = {args.reference: sections[args.reference]}
        if needle is not None:
            print(_ARIANS_1_CAUTION if args.edition == "arians-1" else _READING_CAUTION,
                  file=sys.stderr)
        print(title, urn, sep="\n")
        if args.diagnose:
            return _diagnose(needle, sections, body, header, args.reference)
        found = False
        for ref, text in sections.items():
            if needle is None or needle in fold(text):
                print(f"\n[{ref}] {text}")
                found = True
        if not found:
            print("No matching sections.")
    except (OSError, ValueError, ET.ParseError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
