# Find an invalid document grant

In [case 07](../../sources/07-wills/dialogue.txt),
[the mapping](../../sources/07-wills/case.json) of Constantinople III
(`681`) attributes a human mind to the incarnate Word. The entry
`mind(word)` is a **grant**, a premise available to readers who accept
the document in the dialogue.

Suppose a draft gives `mind(icon)` at “Exposition, following the five synods”.
That entry attributes a human mind to Christ’s image. Can the check that
catches this mistake also tell us which name belongs in place of `icon`?

The first command checks the loaded grants and rules. The second
replays the dialogue so we can see which grants the proofs cite.
Run the commands from the repository root, stopping if validation fails.

```sh
python3.12 -B -c 'from casaubon import dialogue; dialogue.validate()'
python3.12 -B -m casaubon run 07
```

Validation succeeds silently on the original mapping. With the draft
entry, the error message ends with

```text
sources/07-wills/case.json — 681 passage 'Exposition, following the five synods' has invalid literal 'mind(icon)': mind argument 1 needs Person, got icon (Image).
```

The message identifies the passage in document `681` and tells us
what kind of name belongs in the entry. The argument of `mind` must
name a `Person`, and `icon` names an `Image`. Both `mind(word)` and
`mind(mary)` pass that check, since Mary too is a person. We restore
`mind(word)` because the editor attributes the mind to the person
depicted, the Word. To judge whether the passage warrants that reading,
we would need the text itself.

Why did Casaubon load the draft at all? [Discovery](../registry/README.md)
checks structure and spelling. A lone `!` in JSON fails at that stage,
but `mind(icon)` has the right form. Once the documents are in
`dialogue.DOCS`, `validate()` checks the types and reports the first
invalid literal as a `ValueError`. Its `__cause__` and `__context__`
both refer to the original `SortError`.

To check the vocabulary for yourself, restore `mind(word)` in the draft
and rerun validation. Then run `python3.12 -B dialogue.py --language`
to see `mind(Person)` and the list of names for persons. This command
also validates the collection before printing the vocabulary, so it
would stop at the same error in the draft.

<details>
<summary>How validation reports an in-memory draft</summary>

Even a synthetic document with no file gets a path in the error
message. Casaubon uses the document’s case folder under the repository’s
`sources/`. Calling `discover` on another directory leaves the loaded
collection unchanged.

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

What if `mind(icon)` occurs only in a speaker’s question? With the
original mapping intact, we can start a separate dialogue with `use 681`.
If A asks `A ? mind(icon)`, the linter issues a warning. The interpreter
registers A and displays `ILL-TYPED`, adding no premise or judgment.
The dialogue can continue. When A corrects the question to `A ? mind(word)`,
the answer is `SUPPORTED`, and the proof cites the entry we restored.

In the recorded dialogue A asks about Christ’s wills. This time we
can see what a denial looks like. On line 8, A asks whether the wills
oppose each other. Under `OPPOSED`, the proof points straight to
`!opposition` at “Exposition, natural volitions and action”.

On line 5, A asks whether Christ has only one natural will. The answer
is again `OPPOSED`, but here the proof needs an inference. The same
passage gives a count of two natural wills. A rule excludes one
because both counts concern the same kind of will. The
[dialogue guide](../dialogues/README.md) explains why the selected
council clauses and rules leave the personal count open.

## Inspect a session between turns

Could B already defend “one will” before affirming it? In this variation
on [case 07](../../sources/07-wills/dialogue.txt), B asks about one personal
will with only the council to go on. Inside a supposition, B adds the
Cairo agreement and then affirms that Christ has one personal will.

Run the example from the repository root. Each call to `Session.snapshot()`
saves a read-only view. We can compare B’s position after the question
with B’s position after the affirmation. The final assertion checks
that closing the supposition restores B’s earlier position.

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
On turn 5, B adds Cairo. The [2014 §8 mapping](../../sources/07-wills/case.json)
supplies the count directly, so B already has grounds for it when
turn 6 begins. The entry `B, turn 6` records B’s own commitment.

The timing matters because the interpreter judges an affirmation
before adding it to the speaker’s premises. If the new commitment
creates a clash, the interpreter can issue another judgment on the
same turn. To see the premises for the first judgment, take a snapshot
**immediately before** the commitment.

The two lists of documents show who can cite Cairo. A `SessionSnapshot`
lists shared document keys in `books` and speakers in declaration order
in `voices`. Only `681` is shared. Cairo appears in `b.books` because B
alone added it. Each `SpeakerSnapshot` keeps supplementary keys in
`books`, current readings in `lexicon`, and the latest local origin of
each signed commitment in `claims`. A later reading leaves earlier
commitments in their original typed form.

After `pop` restores B’s earlier position, `trial` still shows
Cairo and the commitment. Snapshots store document keys in immutable
tuples and expose fresh plain dictionaries of readings and claims through
read-only views. Looking up a missing key such as `b.claims["fusion"]` raises
`KeyError` without adding a premise, even for a speaker using a `defaultdict`.

Taking a snapshot declares no speaker, advances no line, and records
no judgment. Even a rejected command consumes a line. The `depth`
field counts open suppositions from zero, but the view covers only
the active scope. It omits saved frames, judgment history, document
contents, and inferred proofs.

## Select one speaker or pool several

Suppose A accepts Cairo and a second speaker named AB chooses the
personal reading of “one will”. Only A has the document that answers
AB’s question. How do we ask what AB alone can defend?

The example keeps the claim of one personal will fixed. It first
selects the single speaker AB, then pools the evidence of A and B.
Here B has yet to enter the dialogue.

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

The comma in `("AB",)` marks a tuple with one name. AB has a reading
but no premises, so the answer is `OPEN`. Selecting `("A", "B")` pools
two speakers in order. Undeclared B contributes nothing, so A alone
supplies the grounds for `SUPPORTED`. In a transcript, `A&B` requires
two declared speakers.

`Session.context` and `Session.judge` check the entire iterable of names
before looking up speakers or evaluating a claim. A bare string like
`"AB"`, a byte sequence, or any non-string member raises `TypeError`.
Neither call advances the line. Only a successful `judge` records a
judgment sample.

## Follow questions through a transcript

In [case 07](../../sources/07-wills/dialogue.txt), A and B each put
the same question twice and get different replies. Did they change
what they meant or the evidence they accepted?

Use `iter_history` to follow the dialogue one accepted move at a time.
The example selects explicit questions and prints each speaker’s
reading alongside the reply. On line 16, it also checks how A would
fare alone on the question the two speakers ask together.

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

On line 3, A’s “one will” is `AMBIGUOUS`. By line 5, A has chosen
to count natural wills. The evidence is unchanged, but the question
now has an answer, `OPPOSED`.

B keeps the personal reading on lines 11 and 14. Adding Cairo changes
the answer from `OPEN` to `SUPPORTED`. On line 16 the speakers pool
their evidence for the explicit question about one personal will.
B contributes the direct grant from 2014 §8. A alone still has grounds
for neither the count nor its denial. Both speakers keep their readings.

Line 3 also shows why `HistoryMove` keeps replies and judgments
separately. The interpreter displays `AMBIGUOUS` but records no
judgment sample. The same holds for `ILL-TYPED`, `REPORTED`, and
`BLOCKED`. A successful `by` supplies a judgment even though the
example selects only `?`.

Along with the reply lines and original judgment samples, each
`HistoryMove` keeps the input string as supplied, the operator, ordered
actor names, and a read-only snapshot after the move. Blank and
comment-only lines count toward the one-based line number but yield
no move.

Why can the example check each judgment against the snapshot taken
after the question? Asking leaves the evidence unchanged. A commitment
can change it. Suppose A first affirms `fusion` and then denies it.
The interpreter judges the denial against A’s earlier affirmation.
Once it adds the denial, both signs are present.

```python
from casaubon.dialogue import iter_history

add, deny = iter_history(["A + fusion", "A - fusion"])
assert deny.samples[0][2:4] == ("!fusion", "opposed")
assert deny.post_status("!fusion") == "both"
assert deny.samples[1][2:4] == ("fusion", "both")  # new clash
```

The first sample judges `!fusion` before the commitment. The second
reports the new clash for `fusion`. Recomputing the answer for
`!fusion` with `post_status` uses the later evidence and gives `both`.

Whose premises enter that calculation? `post_context` returns the
ordered documents and read-only local origins that `post_status` uses
to recompute closure for a canonical signed formula. Both methods
default to the move’s actors. On `use`, `push`, and `pop` that group
is empty, so only shared documents count. An explicit empty group has
the same effect on any move.

To see what depends on the choice of speaker, we give B Cairo alone
and leave the shared documents empty. B can now defend the personal
count. Selecting the undeclared speaker `Unknown` leaves it open.

```python
from casaubon.dialogue import iter_history

move, = iter_history(["B uses 2014"])
claim = "count(personalwills,one)"
assert move.post_context(("B",)) == (("2014",), {})
assert move.post_status(claim, iter(["B"])) == "supported"
assert move.post_status(claim, ("Unknown",)) == "open"
```

Both methods accept a one-pass iterator of names. As in a live session,
they check the names first. Passing `("B", None)` raises `TypeError`
before speaker lookup or claim checking. With `("B",)`, `post_status`
reaches the claim check and `mind(icon)` raises `SortError`.

We can ask what would follow for `Unknown` without making that speaker
a participant. Inspecting a saved move cannot declare a speaker,
authorize a pooled command, or record a judgment. Only the original
samples supply transcript judgments for certificates.

Each call to `iter_history` starts with an empty session. To validate
the whole transcript, consume the stream fully. As in `run`, a rejected
move raises a labeled `ValueError` at that line, but an unclosed
supposition raises `ValueError` only at the end of the input.

The iterator keeps the active state and saved scopes. Earlier moves
remain available if saved, even after an error. Keeping every move
also means keeping a snapshot for each one.
