# How does a reading become an Agda proposition?

If Christ’s human will follows the divine, in what sense could the two
be called one? In the [local account of Constantinople III](../../sources/07-wills/README.md),
agreement presupposes two natural wills. The editor therefore grants both
`concord` and `count(naturalwills,two)` for the same passage of the
*Exposition of faith* ([`681`, natural volitions and action](../../sources/07-wills/case.json#L16-L21)).
Whether that count answers a question about “one will” depends on
what the speaker means by *will*.

In the [opening exchange](../../sources/07-wills/dialogue.txt#L2-L5),
A accepts the council and asks twice about “one will.” The first question
is `AMBIGUOUS` and yields no proposition to certify. With
`A read will natural`, A chooses to count natural faculties. The
[interpreter](../../casaubon/dialogue.py#L39-L77) can now express the
question as `count(naturalwills,one)`. A has supplied a meaning without
granting that the count is one.

The answer, `OPPOSED`, makes **two claims**. We can derive the denial of
one natural will, and we can rule out every derivation of the affirmation
from A’s grants. Why would a proof of the denial alone leave anything
undecided?

## What the two parts of the proof establish

The [interpreter’s record of the judgment](../../casaubon/dialogue.py#L220-L226)
passes five things to the generator. A has the document `681`, no
local assumptions, the question `count(naturalwills,one)`, the verdict
`opposed` and a note identifying the transcript, line and speaker.
The note lets us find A’s question again. Only the grants determine
which premises the proof can use.

In Agda, [`p-count`](../../agda/Councils.agda#L42) takes an axis and a
number and returns a claim. Wrapping it in `affirm` specifies the sign
A asks about. The [certificate for line 5](../../agda/Sessions.agda#L806-L821)
places that signed question in `Scope-15`, where the sole grant is
`read-681` and there are no local assumptions.

```agda
answer-61 : Status Grants (affirm (p-count t-naturalwills t-one)) opposed
answer-61 = absent-1 , proof-3
```

The right member of the pair shows how the denial follows.
The [passage constructor](../../agda/Councils.agda#L257-L258)
`from-681-7` applied to `read-681` proves two natural wills (`proof-2`).
The [rule for exact counts](../../agda/Councils.agda#L479-L481)
`rule-naturalwillsTwoExcludesOne` takes that proof to `proof-3`, a
derivation of `deny (p-count t-naturalwills t-one)`. The editor recorded
two directly. The denial of one follows by inference on the same axis.

Suppose A also granted one natural will locally. The argument from two
would still go through, but the local grant would establish the affirmation
as well. The [definition of `Status`](../../agda/Councils.agda#L571-L575)
calls that result `both`. To establish `opposed` in the actual exchange,
the left member must therefore do something stronger than report that
a search found no proof.

```agda
absent-1 : Derive Grants (affirm (p-count t-naturalwills t-one)) → ⊥
absent-1 (given ())
```

This is constructive negation. Any proposed derivation of the affirmation
would yield an inhabitant of the empty type `⊥`. No document constructor
or rule concludes this particular affirmation, so its only possible last
step is [`given`](../../agda/Councils.agda#L85-L86), which requires a local
grant. The empty pattern `()` marks the impossible case. The only grant
in this scope is a book. Agda checks that these cases exhaust the ways
to construct the proposed derivation.

## What changes when B speaks?

[B’s personal reading](../../sources/07-wills/dialogue.txt#L10-L14) changes
the axis to `personalwills`. Since the speakers share the council and
neither has added a premise, [B’s answer](../../agda/Sessions.agda#L868-L885)
belongs to the same scope as A’s. The count of two natural faculties
can no longer supply the denial. Neither sign follows for one personal
will in this fragment, so `answer-66` pairs two impossibility proofs.
Agda calls this verdict `unsettled`, the dialogue `OPEN`.

One case in B’s proof points to the very evidence that would change the
answer. In `absent-13 (from-2014-8 ())`, the missing grant is the Cairo
agreement. When B adds `2014`, the [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
supplies one personal will directly. In the [new scope](../../agda/Sessions.agda#L887-L908)
`from-2014-8 read-2014` now proves what B had asked about all along.
The verdict becomes `SUPPORTED` without any change to the natural count.

The [dialogue interpreter](../../casaubon/dialogue.py#L112-L141) computes
forward closure. The [certificate generator](../../casaubon/certify.py)
works backward on both signs from the same document mappings and
[acyclic ground rules](../../casaubon/corpus.py). Agda checks each proof
against the grants and rules as emitted. It cannot certify that Python
recorded the speaker’s choices faithfully or that the editor’s reading
of the *Exposition* is sound. “One will” is an English dialogue phrase.
The evidence used here consists of local summaries and mappings. The
external editions were not consulted.

The [dialogue guide](../dialogues/README.md#what-does-one-count) follows
the distinction between choosing a sense and accepting a premise.
The [proof guide](../../agda/README.md#changing-the-sign-of-a-question)
explains why reversing a question exchanges the two obligations.
The [trace of a Marian title](../certify/README.md) follows a longer
argument through the lemmas it shares with another answer.

## Generating certificates from Python

Reversing a question is especially easy to see with the council’s
direct grant of agreement. The following example runs from the repository
root with Python 3.10 or later. [`sessions`](../../casaubon/certify.py)
returns Agda source for a finite sequence of judgments.

```python
from casaubon.certify import sessions

rows = [
    (["681"], [], "concord", "supported", "A asks about agreement"),
    (["681", "681"], [], "!concord", "opposed", "B asks about its denial"),
]
source = sessions(rows, module="Trial")
```

The repeated key gives B no extra evidence. Both rows share a scope,
and the second answer uses the first answer’s proof and impossibility
lemma in reverse order. This is an instance of
[`status-opposite`](../../agda/StatusLaws.agda). Equal sets of documents
and local assumptions share proof lemmas regardless of order or
repetition. Each answer retains its one-based input number and note.

### Rows and validation

Each row has five ordered fields. The sequence of rows, an individual
row and either grant collection can all be iterators. Strings and bytes
cannot stand in for collections, even when empty. A single document
can be written as `["681"]`.

| Field | Expected input |
| --- | --- |
| Documents | Registered, case-sensitive string keys from the [source index](../../sources/README.md) |
| Assumptions | Canonical signed literal strings granted locally |
| Query | One canonical signed literal string, such as `!count(naturalwills,one)` |
| Verdict | Exactly `supported`, `opposed`, `open` or `both`, relative to the query's sign |
| Note | UTF-8 encodable text. Whitespace collapses into a single line comment. |

All text fields and the module name require strings or actual string
subclasses. A weak reference proxy does not qualify.
The generator extracts plain text from string-backed Enum members and
other string subclasses before validation, deduplication and formatting.

The dialogue resolves phrases before certification. The certificate
parser independently checks spelling, arity and argument sorts. It
rejects whitespace, aliases and empty parentheses. Invalid rows raise
`ValueError` with the sample number. A mismatch reports the supplied
verdict and the result of backward search on both signs.

### Module names and verification

The module name defaults to `Sessions`. It begins with an uppercase
ASCII letter followed by zero or more ASCII letters or digits.
Before reading any samples, the generator reserves `Base` and `Councils`
in every letter case because names like `BASE` and `CoUnCiLs` collide
with required imports on case-insensitive filesystems. `Base2` and
`CouncilsTrial` are valid. Custom output belongs in a fresh file whose
stem matches the module name, here `Trial.agda`.

For the registered dialogues, [regeneration](../regeneration/README.md)
produces `Councils.agda` and `Sessions.agda` together. From the repository
root, the first command below replays the exchange, the second compares
both generated modules with the checked-in files without writing them,
and the last runs the [Agda check](../../agda/README.md#what-the-check-establishes).

```sh
python3 -m casaubon run 07
python3 -m casaubon check
(cd agda && agda --no-libraries All.agda)
```
