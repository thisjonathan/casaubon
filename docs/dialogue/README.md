# Find an invalid document grant

From the repository root, validate the loaded grants and rules, then replay
[case 07](../../sources/07-wills/dialogue.txt).

```sh
python3.12 -B -c 'from casaubon import dialogue; dialogue.validate()'
python3.12 -B -m casaubon run 07
```

Validation is silent on success. In [the mapping](../../sources/07-wills/case.json),
document `681` grants `mind(word)` at “Exposition, following the five synods”.
Suppose a draft substitutes `mind(icon)`. The error ends with

```text
sources/07-wills/case.json — 681 passage 'Exposition, following the five synods' has invalid literal 'mind(icon)': mind argument 1 needs Person, got icon (Image).
```

Check the intended passage and argument against `python3.12 -B dialogue.py --language`,
correct the draft and rerun validation. A type check cannot justify the
editorial mapping. At “Exposition, natural volitions and action”, for example,
`!opposition` is a direct signed denial. The denial of one natural will
comes from a rule applied to the count of two. See the
[dialogue guide](../dialogues/README.md) for readings and judgments.

[Discovery](../registry/README.md) checks file structure and spelling first,
so a lone `!` in JSON fails during loading. For documents already in
`dialogue.DOCS`, including in-memory fixtures, `validate()` reports the first
invalid grant as a `ValueError` with the original `SortError` in `__cause__`.
For string subclasses, the diagnostic quotes the underlying text using
Python's built-in string representation. Even if a subclass overrides
`__repr__` to raise an exception, a lone `!` appears as `'!'`. A proxy such as
`MagicMock(spec=str)` can pass `isinstance(value, str)` without storing string
data. For these proxies and other non-strings, validation shows `repr` when
available and `<unprintable>` if it raises. This affects only how validation
displays the grant. The parser's original error code stays intact.

`validate()` checks canonical spelling without rewriting grants. The path uses the
document's case folder name under the repository's `sources/` directory.
For synthetic documents this identifies the expected location even if no
file exists. Calling `discover` on another directory does not replace the
loaded collection.
