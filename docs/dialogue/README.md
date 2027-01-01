# Find an invalid document grant

In [case 07](../../sources/07-wills/dialogue.txt),
[the mapping](../../sources/07-wills/case.json) of Constantinople III
(`681`) attributes a human mind to the incarnate Word. The entry
`mind(word)` is a **grant**, a premise available to readers who accept
the document in the dialogue.

Suppose a draft names Christ’s image instead, entering `mind(icon)` at
“Exposition, following the five synods”. Can a check that catches this
mistake also tell us which name belongs in the entry?

From the repository root, run the first command to check the loaded
grants and rules. Run the second to replay the dialogue only after
validation succeeds.

```sh
python3.12 -B -c 'from casaubon import dialogue; dialogue.validate()'
python3.12 -B -m casaubon run 07
```

Validation succeeds silently on the original mapping. The draft error ends with

```text
sources/07-wills/case.json — 681 passage 'Exposition, following the five synods' has invalid literal 'mind(icon)': mind argument 1 needs Person, got icon (Image).
```

The message locates the entry in document `681` and tells us why it
cannot serve as a premise. The argument of `mind` must name a `Person`,
and `icon` names an `Image`. Both `mind(word)` and `mind(mary)` pass
that check, since Mary too is a person. We choose `word`, the person
depicted, because we want to recover the editor’s reading. To judge
whether the passage warrants that reading, we would need the text itself.

Restore `mind(word)` and rerun validation. Once it succeeds, run
`python3.12 -B dialogue.py --language` to see `mind(Person)` and the
list of names for persons. This command also validates the collection
before printing the vocabulary, so it would stop at the same error
in the draft.

The same mistake in a speaker’s question leaves the document intact.
Suppose we start a separate dialogue with `use 681`. If A asks
`A ? mind(icon)`, the linter issues a warning. The interpreter registers
A and displays `ILL-TYPED`, adding no premise or judgment. The dialogue
can continue. When A corrects the question to `A ? mind(word)`, the
answer is `SUPPORTED`, and the proof cites the entry we restored.

In the recorded dialogue A asks about wills. Here the proof tells us
whether a denial comes directly from a grant or requires an inference.
On line 8, A asks whether the wills oppose each other. Under `OPPOSED`,
the proof points straight to `!opposition` at
“Exposition, natural volitions and action”. On line 5, A asks about one natural will.
The answer is again `OPPOSED`, but the same passage supplies a count
of two natural wills. A rule excludes one because both counts concern
the same kind of will. The [dialogue guide](../dialogues/README.md)
explains why the selected council clauses leave the personal count open.

The draft entry `mind(icon)` gets as far as validation because it has
the right form. [Discovery](../registry/README.md) checks structure and
spelling first, so a lone `!` in JSON fails during loading. For documents already in
`dialogue.DOCS`, `validate()` reports the first invalid literal as a
`ValueError`. Its `__cause__` and `__context__` both refer to the original
`SortError`.

<details>
<summary>How validation reports an in-memory draft</summary>

The path uses the document’s case folder under the repository’s `sources/`
even for a synthetic document with no file. Calling `discover` on another
directory leaves the loaded collection unchanged.

Inference and proof generation both use the literal as a key. To check
its spelling without changing the mapping or its keys, `validate()` reads
the stored characters of a `str` subclass as a built-in string. Even with
a case-insensitive `__ne__`, `MIND(word)` fails with a suggestion to use
`mind(word)`. A custom `lower()` cannot change the type error in
`mind(icon)`, nor can a custom `__repr__` display it as `fusion`.

The diagnostic also uses the stored text of the document key and locator.
Even if the key’s `__format__` or the locator’s `__repr__` raises or returns
misleading text, the message still reads
`Trial passage '§8' has invalid literal 'mind(icon)'`. Python’s built-in
string representation quotes the locator and literal, leaving the key
unquoted.

A proxy such as `MagicMock(spec=str)` can pass `isinstance(value, str)`
without storing string data. For these proxies and other non-string
literals, validation displays `repr` or, if that raises, `<unprintable>`.
The parser’s original error code survives either way.

</details>

## Inspect a session between turns

Could B already defend “one will” before affirming it? In this variation
on [case 07](../../sources/07-wills/dialogue.txt), B asks about one personal
will, then adds the Cairo agreement and makes a commitment inside a supposition.
Run the example from the repository root. Each `Session.snapshot()`
saves a read-only view.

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

At the first snapshot, B’s question is `OPEN`. Neither the personal count
nor its denial follows from the selected council clauses and rules.
The [2014 §8 mapping](../../sources/07-wills/case.json) supplies the count
directly, so B has grounds for it before turn 6. The entry `B, turn 6`
records a separate local commitment. To see what justified the initial
judgment, take a snapshot **immediately before** the commitment.
A new clash can produce another judgment on the same turn.

A `SessionSnapshot` lists shared document keys in `books` and speakers
in declaration order in `voices`. Each `SpeakerSnapshot` keeps supplementary
keys in `books`, current readings in `lexicon` and the latest local origin
of each signed commitment in `claims`. A later reading leaves earlier
commitments in their original typed form.

After `pop` restores B’s earlier position, `trial` still shows
Cairo and the commitment. Snapshots store document keys in immutable
tuples and expose fresh plain dictionaries of readings and claims through
read-only views. Looking up a missing key such as `b.claims["fusion"]` raises
`KeyError` without adding a premise, even for a speaker using a `defaultdict`.

A snapshot declares no speaker, advances no line and records no judgment.
A rejected command still consumes a line. While `depth` counts open
suppositions from zero, the view covers only the active scope. It omits
saved frames, judgment history, document contents and inferred proofs.

## Select one speaker or pool several

A accepts Cairo. Another speaker, AB, chooses the personal reading of
“one will”. AB now has a precise question, but only A has the document
that answers it.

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

The comma in `("AB",)` marks a tuple with one name. Selecting `("A", "B")`
pools two speakers in order. Undeclared B contributes nothing, so A alone
supplies the answer. In a transcript, `A&B` requires two declared speakers.

`Session.context` and `Session.judge` check the entire iterable of names
before speaker lookup or claim evaluation. A bare string like `"AB"`, a
byte sequence or any non-string member raises `TypeError`. Neither call
advances the line. Only a successful `judge` records a judgment sample.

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

On lines 3 and 5, A’s “one will” goes from AMBIGUOUS to OPPOSED once
A counts natural wills. On lines 11 and 14 B keeps the personal reading.
Adding Cairo changes OPEN to SUPPORTED. Line 16 pools the evidence for
one explicit question. B contributes the direct 2014 §8 grant, while
A alone still has neither sign for that count. Both keep their readings.

Each `HistoryMove` keeps the input string as supplied, the operator,
ordered actor names, reply lines, original judgment samples and a read-only
post-move snapshot. Blank and comment-only lines count toward the one-based
line number but yield nothing. AMBIGUOUS, ILL-TYPED, REPORTED and BLOCKED
are displayed moves with empty samples. A successful `by` has a judgment
even though its operator differs from `?`.

A question leaves the evidence unchanged, so its judgment agrees with
the answer recomputed after the turn. A commitment can change it.
Here A’s earlier affirmation opposes the denial of `fusion`. Once A
adds the denial, both signs are present.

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

With Cairo as B’s only document and no shared grants, selecting the
undeclared speaker `Unknown` leaves the personal count open.

```python
from casaubon.dialogue import iter_history

move, = iter_history(["B uses 2014"])
claim = "count(personalwills,one)"
assert move.post_context(("B",)) == (("2014",), {})
assert move.post_status(claim, iter(["B"])) == "supported"
assert move.post_status(claim, ("Unknown",)) == "open"
```

Both methods accept a one-pass iterator of names. The same selection
checks apply here, so `("B", None)` raises `TypeError` before speaker
lookup or claim checking. With `("B",)`, `post_status` reaches the claim
check and `mind(icon)` raises `SortError`.

Inspecting a saved move cannot declare a speaker, authorize a pooled
command or record a judgment. Only the original samples supply transcript
judgments for certificates.

Each iteration starts with an empty session. Consume the stream fully to
validate the transcript. As in `run`, a rejected move raises a labeled
`ValueError` at that line and unclosed suppositions raise at exhaustion.
Earlier moves remain available if saved. The iterator keeps active state
and saved scopes. Retaining every move also retains a snapshot per move.
