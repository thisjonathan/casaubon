# When does a phrase need a definition?

Does Leo’s account of the crucifixion support the claim that
“God suffered”? Both readings in the [language guide](../language.md#what-a-document-can-settle)
name the Word, the Son of God, as the one who suffered. The answer
depends on which nature we mean, human or divine.

**Look up the predicate, then the names.** In the [vocabulary](../../casaubon/corpus.py#L12-L50),
the entry for `suffered` under `PREDS` gives the kinds of terms
(*sorts*) its arguments require, in order. The first argument names
the sufferer (`Person`), and the second names the nature (`Nature`).
In `SORTS`, the list for `Person` includes `word`. The list for
`Nature` gives us two choices, `human` and `divine`.

To ask whether the Word suffered in the flesh, speaker A can write
`A ? suffered(word,human)` directly. The command `A read suffering flesh`
lets A ask the same question in English with `A ? God suffered`.
Here `flesh` names the reading and `human` fills the second place
in the claim. Switching the reading to `divinity` makes the same
English words ask about `suffered(word,divine)`. Neither choice
adds a premise.

In this [dialogue](../dialogues/README.md#a-first-session), A starts
with Leo’s passage alone, no local claims, and no reading. Each `?`
asks a question. The comment after `#` gives the result.

```text
use Leo28
A ? God suffered           # AMBIGUOUS
A ? suffered(icon,human)   # ILL-TYPED
A read suffering flesh
A ? God suffered           # SUPPORTED
A read suffering divinity
A ? God suffered           # OPEN
```

The first question is `AMBIGUOUS` because A has yet to choose between
the two natures. The second specifies `human`, but it is `ILL-TYPED`.
In `suffered(icon,human)`, [the parser](../../casaubon/terms.py) stops
at the first name. The `SortError` fields below tell us which entry
to look up in `PREDS` (`head`), which argument to check (`position`),
and where to look in `SORTS` for a suitable name (`expected`).

| Failure | Where | Required and supplied | Offending name |
| --- | --- | --- | --- |
| `code='wrong_sort'` | `head='suffered'`, `position=1` | `expected='Person'`, `actual='Image'` | `value='icon'` |

The parser recognizes `icon` as an `Image`, so it offers no spelling
hint for this mismatch. In `represents(icon,word)`, the image comes
first because we are asking whether it depicts the Word.
If we mean to ask whether the Word suffered in the flesh, we need
`suffered(word,human)`. Replacing `icon` with `word` changes the subject.

For `suffered(wrod,human)`, the name is unknown. A spelling suggestion
offers `word` for review.

## What does Leo’s fragment settle?

Only the last two questions in the dialogue reach the evidence.
For *Letter 28 to Flavian*, V, opening paragraph (`Leo28`), the
[editorial mapping](../../sources/04-ephesus/case.json#L61-L69)
takes “in His weak human nature” to locate the crucifixion and grants
only `crucified(word,human)`. The [`cross` rule](../../casaubon/corpus.py#L72-L73)
infers suffering from crucifixion and keeps both arguments in place.
Its conclusion, `suffered(word,human)`, is exactly the claim A asks
about on the `flesh` reading. That is why A gets `SUPPORTED`.

When A switches to `divinity`, the second argument in the question
changes to `divine`. The conclusion from the cross still has `human`
in that place. A gets `OPEN` because neither `suffered(word,divine)`
nor its denial follows from this fragment and the rules.

The [source note](../../sources/04-ephesus/README.md#god-suffered)
considers a stronger reading of Leo’s contrast. If it excludes divine
suffering, adding `!suffered(word,divine)` changes the answer to
`OPPOSED`. The [Cyril mapping](../../sources/04-ephesus/case.json#L16-L19)
already grants that denial under `431`, “Cyril II, suffering”.

As the [proof guide](../../agda/README.md#what-the-check-establishes)
explains, `!` marks a denial. Proving that the affirmation has no
derivation requires a separate argument. The case 04 transcript
omits `Leo28`, so its certificates do not cover this example.

## Typed claim diagnostics

The Python examples and checks run from the repository root with
Python 3.10 or newer and the standard library.

[`parse_claim`](../../casaubon/terms.py) reads a string such as
`!suffered(word, human)`. Applying `str` to the result gives the
standard (canonical) spelling `!suffered(word,human)`. For a predicate
with no arguments, both `fusion` and `fusion()` parse, with or
without `!`. Only the form without parentheses is canonical.
`require_canonical` checks the keys used to store claims and their
consequences. The [certificate generator](../../casaubon/certify.py)
checks canonical inputs with its own parser.

**Which error comes first?** The parser checks the input type, outer
syntax, predicate and number of arguments (arity) in that order.
So `suffered(icon)` reports a missing second argument before checking
`icon`. With the right number of places, it checks each name and its
sort from left to right. The empty place in `born(word,,icon)` counts
as an unknown name at position 2.

For a `SortError` (a `ValueError`), `str(error)` gives the display
message. With or without `!`, `born(icon,mary,mystery)` gives
`born argument 1 needs Person, got icon (Image).` The parser never
reaches `mystery`. Only `head='born'` differs from the table above.

**Building a claim in Python.** `Atom` requires a tuple before it
checks the predicate and arity. Each entry must be a `Term`.
`Atom("suffered", (Term("icon"), "mystery"))` reports the first sort
mismatch. Replacing the string with `Term("mystery")` changes which
check runs first. Python tries to build that term before calling
`Atom`, so the error has no predicate or position.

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

In the [case 07](../../sources/07-wills/dialogue.txt) question about
one natural will, `counnt` needs a predicate name. For `onee` the
parser already knows that `count` requires a `Number` in place 2.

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

A hint leaves the error in place and neither chooses a reading nor
adds a grant. For `unknown_predicate`, the search covers all of
`PREDS` because the parser has yet to check arity or arguments.
For `unknown_term`, it considers only registered names of the
required sort in `SORTS` at the time of the request. An isolated
`Term("onee")` has no required sort, so it gets no hints.

The search accepts strings and instances of `str` subclasses.
It skips other objects before lookup, even if they advertise
`__class__ = str` or compare equal to a registered name. Empty names,
known names of the wrong sort and other error codes yield no hints.

Matches cost one or two single-character insertions, deletions or
substitutions. The search respects case, skips length differences
above two and ranks by cost, then alphabetically. Swapping adjacent distinct
letters costs two edits.

`limit` caps the tuple of names and defaults to 3. It accepts
nonnegative integers excluding booleans. Even at zero, `truncated`
reports whether more matches qualified. For `usion`, `fusion` and
`union` tie, so a limit of one returns only `fusion` with `truncated=True`.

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

In [PREDS](../../casaubon/corpus.py), `count` takes what we count
(`Axis`) and how many (`Number`). Fixing the first place at
`naturalwills` leaves three choices for the second (`one`, `two`,
`three`). Asking about both signs of each count gives six questions.

```python
from casaubon.terms import GroundAtoms

page = GroundAtoms("count", bindings={1: "naturalwills"},
                   signs=(False, True), limit=3)
print(page.total, page.truncated)  # 6 True
for question in page:
    print("A ?", question)
```

With `limit=3` the page ends halfway through the pair for `two`,
so `truncated` is true. These lines can go directly into a dialogue.

```text
A ? count(naturalwills,one)
A ? !count(naturalwills,one)
A ? count(naturalwills,two)
```

In [case 07](../../sources/07-wills/case.json), the third question
has a direct answer. Constantinople III (`681`) grants two natural
wills at “Exposition, natural volitions and action”. Because a count of
two excludes one on the same axis, the rule for exact counts also
yields the denial marked by `!` in the second line.

With `{1: "personalwills"}` we count the will of the person who acts.
One personal will remains `OPEN` in the council fragment, whereas
the Cairo agreement (`2014`) grants it directly in §8. `GroundAtoms`
lists questions without choosing a reading, supplying grants or
checking proofs.

**Choosing names.** `bindings` maps positions starting at one to exact
term names. Omit it or pass `{}` to leave all places free. Free places
vary independently in `SORTS` order, rightmost first. An empty set of
choices for any place gives no results. A predicate with no places has
one assignment, so `list(map(str, GroundAtoms("fusion", limit=1)))`
gives `["fusion"]`.

**Choosing signs.** Omit `signs` for `Atom` values. A collection of
boolean denial flags gives `SignedClaim` values, with `(True,)` for
denials alone or `()` for no results. Each selected sign appears once
per atom, affirmation first. `str` gives canonical text.

**Page size.** The required `limit` is a nonnegative integer excluding
booleans. Zero gives a count alone. `total` multiplies the domain
sizes and sign choices. `truncated` means `total > limit`. Each
iteration starts over and builds atoms on demand up to the limit.
`GroundAtoms` stores the input domains and never builds the full
Cartesian product in memory.

**Reusing a selection.** Both places in `proceeds` draw independently
from `Person`. An iterator exhausted by the first would leave nothing
for the second. Even for `god`, with one place, a caller correcting
a binding needs the selection again.

Each selection in `SORTS` must be finite and reusable. `GroundAtoms`
rejects iterators and wrappers that return the same iterator on two
successive calls to `iter(selection)`. Even at `limit=0`, it raises
`ValueError` before consuming that selection or checking bindings
and signs. You can still save the names with `tuple(selection)`.

A wrapper returning a fresh `iter(("word",))` each time works directly.
Distinct iterators can share state, so callers must ensure that each
traversal yields the same finite sequence.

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

**Changing a domain.** A runtime selection in `SORTS` may reorder,
repeat or omit names, even all of them. `GroundAtoms` copies each
domain at construction and checks every entry against `TERM_SORT`
for the declared sort, even at `limit=0`. A binding cannot hide an
invalid entry. Appending `"four"` to `Number` alone makes
`GroundAtoms("count", limit=4)` raise `SortError` for argument 2.

Before applying bindings and computing totals, `GroundAtoms` keeps
each name once in order of first occurrence. With `Faculty` set to
`("intellect", "intellect")`, `GroundAtoms("healed", limit=1)` gives
a complete page of one question, just as with `bindings={1: "intellect"}`.

**Invalid filters.** Construction checks filters even for zero results.
A bound name must be a string or an instance of a `str` subclass.
An object of another type that hashes and compares like `"word"`
fails before lookup with `unknown_term`, `expected="str"` and no hints.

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
