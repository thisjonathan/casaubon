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
invalid grant as a `ValueError`. Its `__cause__` and `__context__` both refer
to the original `SortError`.

An in-memory draft can supply a subclass of `str` that treats uppercase
and lowercase spellings as equal. Because the literal serves as a key
for both inference and proof generation, `validate()` checks its stored
characters as a built-in string. Even with a case-insensitive `__ne__`,
`MIND(word)` therefore fails with a suggestion to use `mind(word)`.
Likewise, a custom `lower()` cannot change the type error for `mind(icon)`.
The original claim mapping and its keys stay intact.

The diagnostic uses the same text as the parser, so a custom `__repr__`
cannot substitute `fusion` for the offending literal. It also uses the
underlying text of the document key and passage locator. In a hypothetical
draft, the message still reads `Trial passage '§8' has invalid literal 'mind(icon)'`
even if the key's `__format__` or the locator's `__repr__` raises an
exception or returns misleading text. The key appears unquoted, while
Python's built-in string representation quotes the locator and literal.

A proxy such as
`MagicMock(spec=str)` can pass `isinstance(value, str)` without storing string
data. For these proxies and other non-string literals, validation shows `repr` when
available and `<unprintable>` if it raises. This affects only how validation
displays the grant. The parser's original error code stays intact.

The path uses the document's case folder name under the repository's
`sources/` directory.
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

Snapshots keep document keys in immutable tuples. Each speaker's readings
and claims are copied into fresh plain dictionaries and exposed through
read-only views. Even if the speaker uses a `defaultdict`, looking up a
missing key such as `b.claims["fusion"]` raises `KeyError` without adding
a premise. Later turns and scope changes leave the saved entries intact.

Taking a snapshot declares no speaker, advances no line and records no
judgment. A rejected command still consumes its own line. `depth` counts
open suppositions from zero.
Only the active scope is captured. Saved frames, judgment history, document
contents and inferred proofs are outside the view.

## Select one speaker or pool several

Suppose A accepts Cairo while a speaker named AB chooses the personal
reading of “one will”. That reading fixes AB’s question. Only A has
adopted the document that answers it.

```python
from casaubon.dialogue import Session

s = Session()
s.turn("A uses 2014")
s.turn("AB read will personal")
claim = "count(personalwills,one)"
assert s.context(("AB",)) == ((), {})
assert s.judge(("AB",), claim)[0] == "OPEN  count(personalwills,one)"
assert s.judge(("A", "B"), claim)[0] == "SUPPORTED  count(personalwills,one)"
```

The comma in `("AB",)` makes a tuple with one name. The pair `("A", "B")`
pools two names in order. Here B is undeclared and contributes nothing,
so A supplies the entire basis for the pooled answer. A transcript question
with `A&B` requires both speakers to have been declared.

Both `Session.context` and `Session.judge` accept an iterable of names
and check the entire selection before looking up a speaker. A bare
string such as `"AB"`, a byte sequence or a group containing a non-string
raises `TypeError` before claim evaluation. Neither call advances the line.
Only a successful `judge` call records a sample.

## Follow questions through a transcript

Use `iter_history` to read [case 07](../../sources/07-wills/dialogue.txt)
one accepted move at a time. This example selects explicit questions and
shows the readings of each participant in transcript order.

```sh
python3.12 -B - <<'PY'
from casaubon.dialogue import CASES, iter_history

with CASES["07"].path.open(encoding="utf-8") as lines:
    for move in iter_history(lines, "07-wills/dialogue.txt"):
        if move.op != "?":
            continue
        readings = [(n, dict(move.after.voices[n].lexicon)) for n in move.actors]
        print(move.line, move.text.strip(), readings, move.reply[0])
        for docs, local, claim, verdict, location in move.samples:
            assert move.post_status(claim) == verdict
        if move.line == 16:
            assert move.post_status("count(personalwills,one)", ("A",)) == "open"
PY
```

On lines 3, 5, 11 and 14, “one will” gives AMBIGUOUS, OPPOSED, OPEN
and SUPPORTED. Line 16 pools A and B for one typed question. B brings
the direct 2014 §8 grant to the pool. A alone still has neither sign
in this fragment. Pooling leaves both speakers' readings intact.

Each `HistoryMove` keeps the input string as supplied, the operator,
ordered actor names, reply lines, original judgment samples and a read-only
post-move snapshot. Blank and comment-only lines count toward the one-based
line number but yield nothing. AMBIGUOUS, ILL-TYPED, REPORTED and BLOCKED
are displayed moves with empty samples. A successful `by` has a judgment
even though its operator differs from `?`.

For a hypothetical commitment, compare the first sample with the new scope.

```python
from casaubon.dialogue import iter_history

add, deny = iter_history(["A + fusion", "A - fusion"])
assert deny.samples[0][2:4] == ("!fusion", "opposed")
assert deny.post_status("!fusion") == "both"
assert deny.samples[1][2:4] == ("fusion", "both")  # new clash
```

`post_context` returns the ordered documents and read-only local origins
that `post_status` uses to recompute closure for a canonical signed formula.
Both default to the move’s actors. On `use`, `push` and `pop` that group
is empty, so only shared documents count. An explicit empty group has
the same effect on any move.

With Cairo as B’s only document, the difference between an undeclared
name and a malformed selector matters. An undeclared speaker contributes
no grants, so the personal count stays open for that speaker alone.

```python
from casaubon.dialogue import iter_history

move, = iter_history(["B uses 2014"])
claim = "count(personalwills,one)"
assert move.post_context(("B",)) == (("2014",), {})
assert move.post_status(claim, iter(["B"])) == "supported"
assert move.post_status(claim, ("Unknown",)) == "open"
```

Both methods accept an iterable of string names, including a one-pass
iterator. A bare string, a bytes object or any non-string member such
as the `None` in `("B", None)` raises `TypeError` before speaker lookup.
This takes precedence over a claim error in `post_status`. With `("B",)`,
the ill-typed claim `mind(icon)` still raises `SortError`.

These observations cannot declare a speaker, authorize a pooled command
or record a judgment. Only the original samples supply transcript judgments
for certificates.

Each iteration starts with an empty session. Consume the stream fully to
validate the transcript. As in `run`, a rejected move raises a labeled
`ValueError` at that line and unclosed suppositions raise at exhaustion.
Earlier moves remain available if saved. The iterator keeps active state
and saved scopes. Retaining every move also retains a snapshot per move.
