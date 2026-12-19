# Typed claim diagnostics

[`parse_claim`](../../casaubon/terms.py) accepts a string such as
`!suffered(word, human)`. Calling `str` on the result gives
`!suffered(word,human)`. Both `fusion` and `fusion()` parse, with or without
`!`. Only the bare spelling is canonical. Use `require_canonical` to check
keys for closure. The [certificate generator](../../casaubon/certify.py)
checks canonical inputs with its own parser.

Catch `SortError` (a `ValueError`) and use `str(error)` for display. For
example, both signs of `born(icon,mary,mystery)` give
`born argument 1 needs Person, got icon (Image).` The fields are
`code="wrong_sort"`, `head="born"`, `position=1`, `expected="Person"`,
`actual="Image"` and `value="icon"`.

The parser checks the input type, outer syntax, predicate and arity before
checking arguments from left to right. It resolves each name and checks
its sort before moving on. An empty slot in `born(word,,icon)` is an
unknown name at position 2. In `suffered(icon)` the missing second
argument takes precedence over the sort of the first.

`Atom` requires a tuple before checking the predicate and arity. Each slot
must contain a `Term`. For example, `Atom("suffered", (Term("icon"), "mystery"))`
reports the first sort mismatch. Python evaluates a nested `Term("mystery")`
before calling `Atom`, so that separate failure has no predicate or position.

## Reading the fields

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

Run `python3 -B -m unittest tests.test_term_errors` from the repository
root. The [tests](../../tests/test_term_errors.py) enumerate both signs of
every product of the declared argument domains, including the empty product.
Invalid inputs in the tests are selected examples.

## Suggest spellings without changing a claim

Catch the first error and ask for hints explicitly. Try these misspellings
of the [case 07](../../sources/07-wills/dialogue.txt) natural-will question
from the repository root.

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

# Only submit a spelling after reviewing it.
print(parse_claim("count(naturalwills,one)"))
```

The original input still fails with the same diagnostic. A hint neither
chooses a reading nor adds a grant. Predicate hints search all `PREDS`
before any arity or argument check. For an unknown argument, only registered
names in the required sort's current `SORTS` selection qualify. Request
hints before changing that selection. An isolated `Term("onee")` lacks a
required sort. It gets no hints, as do empty names, non-string inputs,
known names of the wrong sort and other error codes.

The search compares the offending spelling case-sensitively with each
eligible name. It skips length differences above two and ranks matches
by one or two single-character insertions, deletions or substitutions,
then alphabetically. Swapping adjacent distinct letters costs two edits.
`limit` defaults to 3 and accepts nonnegative integers excluding booleans.
It caps the returned tuple of names. `truncated` reports whether more
matches qualified, even at zero. For example, `usion` ties `fusion` and
`union`, so a limit of one returns only `fusion` with `truncated=True`.

Run `python3.12 -B -m unittest tests.test_typed_hint` to check the examples
and boundaries.

## List typed questions

Run this example from the repository root with Python 3.10 or newer.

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
The exact-count rule infers the denial of one on that axis. Change the
binding to `{1: "personalwills"}` and the question of one personal will
is OPEN in that fragment. The mapping for `2014` §8 grants it directly.
Enumeration chooses no reading, supplies no grants and checks no proofs.
The `!` asks about a signed denial, distinct from proving impossibility.

* Supply one predicate from [PREDS](../../casaubon/corpus.py). Bind any
  subset of its one-based positions to exact term names. Omit `bindings`
  or use `{}` to leave all positions free. Each varies independently in
  `SORTS` declaration order, rightmost first. An empty domain yields no
  results. A nullary has one assignment, so
  `list(map(str, GroundAtoms("fusion", limit=1)))` gives `["fusion"]`.
* Runtime selections in `SORTS` may reorder or omit names, including
  selecting an empty domain. Every name must already be registered in
  `TERM_SORT` for the declared sort. Construction snapshots and checks
  each argument domain before applying bindings, even at `limit=0`.
  For example, appending `"four"` to `Number` alone makes
  `GroundAtoms("count", limit=4)` raise `SortError` for argument 2.
* Omit `signs` for `Atom` values. A collection of boolean denial flags
  requests `SignedClaim` values. Use `(True,)` for denials alone or
  `()` for no results. Each selected sign appears once per atom, with
  affirmation first when both are selected. Use `str` for canonical text.
* The required `limit` is a nonnegative integer, excluding booleans.
  It caps each iteration, even halfway through a pair of signs.
  `total` counts all matches by multiplying domain sizes and sign choices.
  `truncated` means `total > limit`. Use zero for a count alone. Each
  iteration starts over and constructs atoms on demand. Input domains
  are held in memory and the Cartesian product is never materialized.
* Filters are validated at construction even for zero results.
  `SortError` identifies unknown predicates, unknown terms, wrong sorts
  and invalid positions. For code `position`, `expected` gives the arity
  and `actual` the supplied index. Invalid limits, binding containers or
  sign selections raise `ValueError`.

Run `python3.12 -B -m unittest tests.test_grounding` to check enumeration.
