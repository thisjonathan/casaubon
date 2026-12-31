# How does a reading become an Agda proposition?

If Christ’s human will follows the divine, in what sense could the two
be called one? In the [local account of Constantinople III](../../sources/07-wills/README.md),
the *Exposition of faith* distinguishes the two wills even as it describes
their agreement. The editor records both `count(naturalwills,two)` and
`concord` for [`681`, natural volitions and action](../../sources/07-wills/case.json#L16-L21).

In the [opening exchange](../../sources/07-wills/dialogue.txt#L2-L5),
`use 681` gives both speakers the council’s selected passages. When A
asks `A ? one will`, the [interpreter](../../casaubon/dialogue.py#L39-L77)
needs to know what to count. Does A mean a faculty belonging to a nature
or the will of the person who acts? Until A chooses, the reply is
`AMBIGUOUS`. There is no single proposition to certify.

With `A read will natural`, A chooses the first sense. On line 5 the same
words now ask whether Christ has exactly one natural will,
`count(naturalwills,one)`. As the [dialogue guide](../dialogues/README.md#what-does-one-count)
explains, A has selected a meaning without granting the claim.
What would it take to prove that the answer is `OPPOSED`?

## What the two parts of the proof establish

In the [interpreter’s `Session`](../../casaubon/dialogue.py#L220-L226),
`judge` records the question and verdict alongside A’s grants and a
note. The note `07-wills/dialogue.txt line 5, A` leads us to
[`answer-61` in Sessions.agda](../../agda/Sessions.agda#L806-L821).
Its scope, `Scope-15`, specifies the evidence available to A,
the document `681` (`read-681`) with no local assumptions.

In Agda, [`p-count`](../../agda/Councils.agda#L42) combines what we count
(the axis) with a number. The sign `affirm` tells us which side A asked
about. The first line below says that, given these grants, the verdict
on that affirmation is `opposed`. The second names the two proofs
that together certify this verdict.

```agda
answer-61 : Status Grants (affirm (p-count t-naturalwills t-one)) opposed
answer-61 = absent-1 , proof-3
```

Start on the right, with the denial. The [passage constructor](../../agda/Councils.agda#L257-L258)
`from-681-7` takes `read-681` as evidence that A accepts the council
and yields `proof-2`, the count of two natural wills. Since two and one
are incompatible exact counts on the same axis, the [rule for exact counts](../../agda/Councils.agda#L479-L481)
`rule-naturalwillsTwoExcludesOne` turns `proof-2` into `proof-3`,
a derivation of `deny (p-count t-naturalwills t-one)`.

Why do we also need `absent-1`? Suppose A granted one natural will
locally. We could still derive the denial from the council, but now
we could also prove the affirmation. The [definition of `Status`](../../agda/Councils.agda#L571-L575)
calls that verdict `both`. For `opposed`, the proof on the left must
rule out **every** derivation of the affirmation from A’s actual grants.

```agda
absent-1 : Derive Grants (affirm (p-count t-naturalwills t-one)) → ⊥
absent-1 (given ())
```

The arrow to `⊥` expresses constructive negation. It says that any proof
of the affirmation would give us an element of the empty type.
To see why, consider how such a proof could end. No document or rule
in this calculus concludes that Christ has one natural will.
That leaves only [`given`](../../agda/Councils.agda#L85-L86),
which needs a local grant. The empty pattern `()` marks the place where
that grant would have to go. Agda checks that the book `681` cannot
fill it and that we have exhausted the possibilities.

## What changes when B speaks?

[B’s personal reading](../../sources/07-wills/dialogue.txt#L10-L14)
changes the question while keeping the evidence fixed. In the same
`Scope-15`, [B’s answer](../../agda/Sessions.agda#L868-L885) concerns
`count(personalwills,one)`. Two natural faculties cannot exclude one
personal will because the rule requires the same axis. Neither sign
follows in this fragment. So `answer-66` pairs two impossibility proofs,
the verdict Agda calls `unsettled` and the dialogue calls `OPEN`.

One empty pattern tells us where to look next. In
`absent-13 (from-2014-8 ())`, the missing grant is the Cairo agreement.
When B adds `2014`, the [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
supplies one personal will directly. In the [new scope](../../agda/Sessions.agda#L887-L908),
`from-2014-8 read-2014` fills the gap. The denial remains impossible,
so `answer-67` is `SUPPORTED`. Cairo counts one will for the acting
subject while retaining two natural wills.

The [dialogue interpreter](../../casaubon/dialogue.py#L112-L141) works
forward from the grants and the [certificate generator](../../casaubon/certify.py)
works backward from both signs. They share the same passage mappings
and [acyclic ground rules](../../casaubon/corpus.py). Agda checks the
proofs against the grants, questions and rules as emitted. It cannot
tell whether Python captured B’s choice or whether the *Exposition*
itself draws Cairo’s distinction. “One will” is an English dialogue
phrase. We used local summaries and mappings without consulting external
editions.

The [trace of a Marian title](../certify/README.md) shows how to follow
a longer proof through steps it shares with another answer.

## Generating certificates from Python

On line 9 A asks about agreement (`concord`), which the council grants
directly. Suppose B asks about its denial (`!concord`). From the repository
root with Python 3.10 or later, [`sessions`](../../casaubon/certify.py)
returns Agda source for these two judgments.

```python
from casaubon.certify import sessions

rows = [
    (["681"], [], "concord", "supported", "A asks about agreement"),
    (["681", "681"], [], "!concord", "opposed", "B asks about its denial"),
]
source = sessions(rows, module="Trial")
```

Repeating `681` adds no evidence. Equal sets of documents and local
assumptions share a scope and proof lemmas regardless of order or
repetition. Here B’s answer uses A’s proof and impossibility lemma in
reverse order, an instance of [`status-opposite`](../../agda/StatusLaws.agda).
The [proof guide](../../agda/README.md#changing-the-sign-of-a-question)
explains why the obligations switch places. Each answer keeps its
one-based input number and note.

### Rows and validation

Supply a finite sequence of rows in the field order below. The sequence,
each row and either grant collection can be iterators. Strings and bytes,
even empty ones, cannot serve as collections. Write a single document
as `["681"]`.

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

For registered dialogues, [regeneration](../regeneration/README.md)
produces `Councils.agda` and `Sessions.agda` together. From the repository
root, replay the exchange, compare both files with a fresh rendering
without writing them, then run the [Agda check](../../agda/README.md#what-the-check-establishes).

```sh
python3 -m casaubon run 07
python3 -m casaubon check
(cd agda && agda --no-libraries All.agda)
```
