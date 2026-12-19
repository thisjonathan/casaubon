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

## Inspect a session between turns

Call `Session.snapshot()` before or after a move to keep a read-only view.
This example uses [case 07](../../sources/07-wills/dialogue.txt) and adds a
hypothetical commitment inside a supposition. Run it from the repository root.

```sh
python3.12 -B - <<'PY'
from casaubon.dialogue import Session, elaborate

s = Session(label="trial")
for move in ("use 681", "B read will personal", "B ? one will"):
    s.turn(move)
before = s.snapshot()
s.turn("push")
s.turn("B uses 2014")
s.turn("B + one will")
trial = s.snapshot()
s.turn("pop")

b = trial.voices["B"]
claim = elaborate("one will", b.lexicon)
print(trial.label, trial.line, trial.depth)  # trial 6 1
print(trial.books, b.books)                 # ('681',) ('2014',)
print(claim, b.claims[claim])              # count(personalwills,one) B, turn 6
assert s.snapshot().voices == before.voices
PY
```

The `SessionSnapshot` keeps shared document keys in `books` and declared
speakers in `voices`, in declaration order. Each `SpeakerSnapshot` keeps
supplementary keys in `books`, current readings in `lexicon` and signed local
commitments in `claims`, with the latest origin for each literal. Changing a
reading leaves earlier commitments in their original typed form.

Here the personal question is `OPEN` in the selected 681 fragment. The
[2014 §8 mapping](../../sources/07-wills/case.json) grants the personal count
directly. B's hypothetical commitment records a separate local origin.
Capture the view **before** a commitment to see the grounds for its initial
judgment. A single move can also produce a later clash judgment.

Snapshots preserve immutable document tuples and read-only copies of the
mappings. Later turns and scope changes leave them intact. Taking one declares
no speaker, advances no line and records no judgment. A rejected command
still consumes its own line. `depth` counts open suppositions from zero.
Only the active scope is captured. Saved frames, judgment history, document
contents and inferred proofs are outside the view.
