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
