# When does a phrase need a definition?

“God suffered” leaves a question unanswered. In which nature did the
Word suffer? Both readings in the [language guide](../language.md#what-a-document-can-settle)
name the same person. **A definition chooses between two well-formed
questions.** The proposed formula `suffered(icon,human)` fails earlier.
No choice of nature can make an image a person.

In this [dialogue](../dialogues/README.md#a-first-session), A starts with
the selected passage from Leo alone, no local claims and no reading.
The comments give the interpreter’s answers.

```text
use Leo28
A ? God suffered           # AMBIGUOUS
A ? suffered(icon,human)   # ILL-TYPED
A read suffering flesh
A ? God suffered           # SUPPORTED
A read suffering divinity
A ? God suffered           # OPEN
```

The [vocabulary](../../casaubon/corpus.py#L12-L50) gives `suffered` two
places. The first takes a `Person`, the second a `Nature`. The image
`icon` belongs in the first place of `represents(icon,word)`. In
`suffered(icon,human)`, [the parser](../../casaubon/terms.py) stops at
the first argument and reports these fields on `SortError`.

| Failure | Where | Required and supplied | Offending name |
| --- | --- | --- | --- |
| `code='wrong_sort'` | `head='suffered'`, `position=1` | `expected='Person'`, `actual='Image'` | `value='icon'` |

For `suffered(wrod,human)`, the name is unknown. A spelling suggestion
offers `word` for review. For `icon` there is no suggestion. Replacing
the image with the Word changes whom the question concerns.

## What does Leo’s fragment settle?

Only the last two questions reach the evidence. For *Letter 28 to
Flavian*, V, opening paragraph, the [editorial mapping](../../sources/04-ephesus/case.json#L61-L69)
grants just `crucified(word,human)`. On the `flesh` reading, the
[`cross` rule](../../casaubon/corpus.py#L72-L73) derives
`suffered(word,human)`. On the `divinity` reading, `suffered(word,divine)`
passes both argument checks. Neither it nor its denial follows in this
fragment. That is what `OPEN` records.

The [source note](../../sources/04-ephesus/README.md#god-suffered)
reads “in His weak human nature” as locating the crucifixion.
Reading the contrast as excluding divine suffering would add
`!suffered(word,divine)` and change the answer to `OPPOSED`. The
[Cyril mapping](../../sources/04-ephesus/case.json#L16-L19) already
grants that denial under `431`, “Cyril II, suffering”. The two documents
can thus give different answers to exactly the same typed question.
The [proof guide](../../agda/README.md#what-the-check-establishes)
distinguishes a signed denial from a proof that no derivation exists.
The case 04 transcript omits `Leo28`, so its certificates do not cover
this example.

## Typed claim diagnostics

The examples and checks below run from the repository root with Python
3.10 or newer and the standard library.

[`parse_claim`](../../casaubon/terms.py) accepts a string such as
`!suffered(word, human)`. Calling `str` on the result gives
`!suffered(word,human)`. Both `fusion` and `fusion()` parse, with or without
`!`. Only the bare spelling is canonical. `require_canonical` checks
keys for closure. The [certificate generator](../../casaubon/certify.py)
checks canonical inputs with its own parser.

For a `SortError` (a `ValueError`), `str(error)` gives the message for
display. Both signs of `born(icon,mary,mystery)` give
`born argument 1 needs Person, got icon (Image).` Only `head` changes
from the fields above, to `'born'`.

The parser checks the input type, outer syntax, predicate and arity before
checking arguments from left to right. It resolves each name and checks
its sort before moving on. An empty slot in `born(word,,icon)` is an
unknown name at position 2. In `suffered(icon)` the missing second
argument takes precedence over the sort of the first.

`Atom` requires a tuple before checking the predicate and arity. Each slot
must contain a `Term`. For example, `Atom("suffered", (Term("icon"), "mystery"))`
reports the first sort mismatch. Python evaluates a nested `Term("mystery")`
before calling `Atom`, so that separate failure has no predicate or position.

### Reading the fields

`head` holds the predicate when available. `position` counts from one.
`value` retains the offending object, including a supplied `Term`, or the
trimmed argument name for parsed input. Unavailable details default to
`None`. The message uses `<unprintable>` if converting a value to text
raises an exception, including Python's integer conversion limit. The
original object remains available in `value`. Rendering it again can fail.

| Code | Expected and actual |
| --- | --- |
| `non_string` | `str` and the input type name |
| `syntax` | Neither field is set. The full input is in `value`. |
| `unknown_predicate`, `unknown_term` | For unknown strings only the required argument sort is supplied when known. For non-string names the fields give `str` and the type name. |
| `arity` | Required and supplied counts. The position identifies the first missing or extra argument. Only an extra argument supplies a value. |
| `wrong_sort` | Required and registered sorts |
| `not_term` | Required sort and supplied Python type name |
| `not_tuple`, `not_atom`, `not_bool` | Required and supplied Python type names |
| `noncanonical` | Canonical spelling and original input |

### Suggest spellings without changing a claim

These two misspellings of the [case 07](../../sources/07-wills/dialogue.txt)
natural-will question differ in which vocabulary the search can use.

```python
from casaubon.terms import SortError, parse_claim

for text in ("counnt(naturalwills,one)", "count(naturalwills,onee)"):
    try:
        parse_claim(text)
    except SortError as error:
        hints = error.suggestions(limit=1)
        print(error.code, hints.names, hints.truncated)
# unknown_predicate ('count',) False
# unknown_term ('one',) False

# A separate call checks the reviewed spelling.
print(parse_claim("count(naturalwills,one)"))
```

The original input still fails with the same diagnostic. A hint neither
chooses a reading nor adds a grant. Predicate hints search all `PREDS`
before any arity or argument check. For an unknown argument, only registered
names in the required sort's `SORTS` selection at the time of the hint
request qualify. The search accepts strings and instances of `str`
subclasses. It skips other objects before lookup, even if they advertise
`__class__ = str` or compare equal to a registered name. An isolated
`Term("onee")` lacks a required sort. It gets no hints, as do empty names,
non-string inputs, known names of the wrong sort and other error codes.

The search compares the offending spelling case-sensitively with each
eligible name. It skips length differences above two and ranks matches
by one or two single-character insertions, deletions or substitutions,
then alphabetically. Swapping adjacent distinct letters costs two edits.
`limit` defaults to 3 and accepts nonnegative integers excluding booleans.
It caps the returned tuple of names. `truncated` reports whether more
matches qualified, even at zero. For example, `usion` ties `fusion` and
`union`, so a limit of one returns only `fusion` with `truncated=True`.

### Why does a dialogue accept `god(WOrd)`?

The parser looks up `WOrd` exactly as written and raises `SortError`
with code `unknown_term`. The hint search offers `word` because changing
the two capitals takes two substitutions. In a [single speaker’s assertion](../../casaubon/dialogue.py#L64-L69),
the interpreter lowercases the utterance before parsing it, so the parser
receives `god(word)` and succeeds without consulting any hints.

```python
from casaubon.dialogue import Session
from casaubon.terms import SortError, parse_claim

try:
    parse_claim('god(WOrd)')
except SortError as error:
    print(error.code, error.suggestions().names)  # unknown_term ('word',)

session = Session()
print(session.turn('A + god(WOrd)')[-1])  # A commits to god(word).
```

The transposition in `god(wrod)` yields the same hint, but lowercasing
leaves the letters in place. The interpreter therefore answers
`A + god(wrod)` with `ILL-TYPED` and adds no commitment or judgment sample.

A [pooled question](../../casaubon/dialogue.py#L266-L271) passes its formula
directly to the parser. In a fresh session, the reports `A ~ fusion` and
`B ~ fusion` declare both speakers without committing either. Calling
`session.turn('A&B ? god(WOrd)')` then raises `SortError` and leaves the
sample list empty.

### List typed questions

`GroundAtoms` can hold the natural-will axis fixed while varying the
number and the sign.

```python
from casaubon.terms import GroundAtoms

page = GroundAtoms("count", bindings={1: "naturalwills"},
                   signs=(False, True), limit=3)
print(page.total, page.truncated)  # 6 True
for question in page:
    print("A ?", question)
```

The three lines after the count can go directly into a dialogue.

```text
A ? count(naturalwills,one)
A ? !count(naturalwills,one)
A ? count(naturalwills,two)
```

These are candidate questions. In [case 07](../../sources/07-wills/case.json),
`681` grants two natural wills at “Exposition, natural volitions and action”.
The exact-count rule infers the denial of one on that axis. With
`{1: "personalwills"}`, the question of one personal will
is `OPEN` in that fragment. The mapping for `2014` §8 grants it directly.
Enumeration chooses no reading, supplies no grants and checks no proofs.
The `!` asks about a signed denial, distinct from proving impossibility.

Each runtime selection in `SORTS` must be finite and reusable. Both
arguments of `proceeds` draw independently from `Person`, so consuming
an iterator for the first would leave no choices for the second.
Even for a unary predicate like `god`, a caller who corrects an invalid
binding needs the original selection to try again.

`GroundAtoms` rejects both an iterator and a wrapper that returns the
same iterator object on two successive calls to `iter(selection)`.
It raises `ValueError` before consuming any names from that selection
or checking bindings and signs, even at `limit=0`. The caller can therefore
use `tuple(selection)` to save the names for reuse. A wrapper that returns
a fresh `iter(("word",))` each time works directly. Distinct iterators can
still share underlying state, so callers remain responsible for ensuring
that each traversal yields the same finite sequence.

```python
from unittest.mock import patch
from casaubon.corpus import SORTS
from casaubon.terms import GroundAtoms

selection = (name for name in SORTS["Person"] if name == "word")
with patch.dict(SORTS, Person=tuple(selection)):
    page = GroundAtoms("proceeds", limit=1)
    print(page.total, page.truncated, list(map(str, page)))
    # 1 False ['proceeds(word,word)']
```

* Each predicate in [PREDS](../../casaubon/corpus.py) admits bindings
  from one-based positions to exact term names. Omitting `bindings`
  or passing `{}` leaves all positions free. Each varies independently in
  `SORTS` declaration order, rightmost first. An empty domain yields no
  results. A nullary has one assignment, so
  `list(map(str, GroundAtoms("fusion", limit=1)))` gives `["fusion"]`.
* Runtime selections in `SORTS` may reorder, repeat or omit names, including
  selecting an empty domain. Every name must already be registered in
  `TERM_SORT` for the declared sort. Construction snapshots each domain
  and checks every entry, even at `limit=0`. It then keeps each name once
  in order of first occurrence
  before applying bindings and computing totals. With `Faculty` set to
  `("intellect", "intellect")`, `GroundAtoms("healed", limit=1)` returns
  a complete page of one question, just as it does with `bindings={1: "intellect"}`.
* An invalid entry raises an error even if a binding would exclude it.
  For example, appending `"four"` to `Number` alone makes
  `GroundAtoms("count", limit=4)` raise `SortError` for argument 2.
* Omitting `signs` yields `Atom` values. A collection of boolean denial
  flags requests `SignedClaim` values, with `(True,)` for denials alone or
  `()` for no results. Each selected sign appears once per atom, with
  affirmation first when both are selected. `str` gives canonical text.
* The required `limit` is a nonnegative integer, excluding booleans.
  It caps each iteration, even halfway through a pair of signs.
  `total` counts all matches by multiplying domain sizes and sign choices.
  `truncated` means `total > limit`. Zero gives a count alone. Each
  iteration starts over and constructs atoms on demand. Input domains
  are held in memory and the Cartesian product is never materialized.
* Filters are validated at construction even for zero results.
  A bound name must be a string or an instance of a subclass of `str`.
  Even if another object hashes and compares like `"word"`, `GroundAtoms`
  rejects it before looking up the name. The error reports `unknown_term`
  with `expected="str"` and offers no spelling hints.
  `SortError` identifies unknown predicates, unknown terms, wrong sorts
  and invalid positions. For code `position`, `expected` gives the arity
  and `actual` the supplied index. Invalid limits, binding containers or
  sign selections raise `ValueError`.

### Offline checks

The [dialogue test](../../tests/test_guide_terms.py) replays the questions
about Leo. The [parser tests](../../tests/test_term_errors.py) enumerate
both signs of every product of the declared argument domains, including
the empty product. Invalid inputs are selected examples. The final two
commands check spelling suggestions and enumeration.

```sh
python3.12 -B -m unittest tests.test_guide_terms
python3 -B -m unittest tests.test_term_errors
python3.12 -B -m unittest tests.test_typed_hint
python3.12 -B -m unittest tests.test_grounding
```
