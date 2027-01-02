# How does a reading become an Agda proposition?

In the [local account of Constantinople III](../../sources/07-wills/README.md),
the *Exposition of faith* says that Christ’s human will follows his
divine will. The two wills remain distinct even where they agree.
The editor records both the count, `count(naturalwills,two)`, and
the agreement, `concord`, under [`681`, natural volitions and action](../../sources/07-wills/case.json#L16-L21).

Does the council’s count of two rule out speaking of “one will”?
Two readers put that phrase to the council. A asks whether Christ
has only one faculty of willing or a distinct faculty for each
nature. B asks whether the person who exercises both faculties
has one will. By following A’s question
into the Agda proof we can see where the argument depends on what
A counts and what further evidence would settle B’s question.

In the [opening exchange](../../sources/07-wills/dialogue.txt#L2-L5),
`use 681` gives both speakers the premises the editor draws from
the selected passages. A’s first question, `A ? one will`, gives the
[interpreter](../../casaubon/dialogue.py#L39-L77) the number but leaves
the choice between the two readings unresolved. The reply is
`AMBIGUOUS`. There is no single proposition to certify.

With `A read will natural`, A chooses to count faculties. As the
[dialogue guide](../dialogues/README.md#what-does-one-count) explains,
that choice fixes the meaning of the question without granting the
claim. When A repeats `A ? one will` on line 5, the reply is
`OPPOSED  count(naturalwills,one)`. Beneath it the dialogue shows
how to derive the denial, `!count(naturalwills,one)`. How do we know
that A’s premises don’t also support the affirmation?

## What the two parts of the proof establish

To rule out a proof of the affirmation, we need to know just what
A granted. In the [interpreter’s `Session`](../../casaubon/dialogue.py#L220-L226),
`judge` records A’s grants alongside the question `count(naturalwills,one)`,
the verdict, and a note. The note
`07-wills/dialogue.txt line 5, A` leads us to
[`answer-61` in Sessions.agda](../../agda/Sessions.agda#L806-L821).
In `Scope-15`, the only grant is `read-681`. A accepts the
document `681` and makes no local assumptions.

In Agda, [`p-count`](../../agda/Councils.agda#L42) takes two arguments.
A’s reading supplies the axis, the kind of thing we count
(`t-naturalwills`), and “one”
supplies the number (`t-one`). The sign `affirm` tells us that A
asked about the claim that Christ has exactly one natural will.
The proposition after the colon says that the verdict on that claim
under `Grants` is `opposed`. The second line gives the proof of
that verdict, the **certificate**.

```agda
answer-61 : Status Grants (affirm (p-count t-naturalwills t-one)) opposed
answer-61 = absent-1 , proof-3
```

The right half of the certificate, `proof-3`, establishes the denial
printed beneath the reply to A.
The [passage constructor](../../agda/Councils.agda#L257-L258)
`from-681-7` takes `read-681` and yields `proof-2`, the count of
two natural wills. Since two and one are incompatible exact counts
on the same axis, the [rule for exact counts](../../agda/Councils.agda#L479-L481)
`rule-naturalwillsTwoExcludesOne` turns `proof-2` into `proof-3`,
a derivation of `deny (p-count t-naturalwills t-one)`.

Why do we also need `absent-1` on the left? Suppose A added a local
assumption that Christ has one natural will. We could still derive
the denial from the council, but now we could also prove the
affirmation. The [definition of `Status`](../../agda/Councils.agda#L571-L575)
calls that verdict `both`. For `opposed`, the proof on the left must
rule out **every** derivation of the affirmation from A’s actual grants.

```agda
absent-1 : Derive Grants (affirm (p-count t-naturalwills t-one)) → ⊥
absent-1 (given ())
```

The expression to the left of the arrow is the type of proofs of
the affirmation from A’s grants. The arrow
to `⊥` expresses constructive negation. Any such proof would give us
an element of the empty type.

How could a proof of the affirmation end? No document or rule
in this calculus concludes that Christ has one natural will.
That leaves only [`given`](../../agda/Councils.agda#L85-L86),
which needs a local grant. The empty pattern `()` marks the place where
that grant would have to go. A’s only grant, `read-681`, is a book
grant. Agda checks that it cannot serve as a local assumption and
that we have exhausted the possibilities.

## What changes when B speaks?

On line 11 B has exactly the same grants as A, so both answers
belong to `Scope-15`. With [B’s personal reading](../../sources/07-wills/dialogue.txt#L10-L14),
however, `B ? one will` asks whether the person who acts has one
will, `count(personalwills,one)`. How far can B follow A’s proof?

B can use `proof-2` to establish that Christ has two natural wills.
The next step requires both counts to be on the same axis. Since
B has changed the axis from `naturalwills` to `personalwills`, the
rule that excludes one natural will leaves B’s question unanswered.

Could B argue for one personal will on the grounds that the council
counts one acting subject? No rule here takes us from the number of
subjects to the number of personal wills. [B’s answer](../../agda/Sessions.agda#L868-L885),
`answer-66`, pairs two impossibility proofs. Under these rules the
selected clauses yield neither the affirmation (`absent-13`) nor
its denial (`absent-16`). Unlike A’s first question, B’s question
has a definite meaning. It is the answer that remains `OPEN`
(Agda’s `unsettled`).

One empty pattern tells us where to look next. In
`absent-13 (from-2014-8 ())`, the missing grant is the Cairo revision
of the Anglican–Oriental Orthodox Agreed Statement on Christology (`2014`).
The [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
counts one will for the acting subject while retaining two natural
wills.

On line 14 B repeats the question after adding `2014` to `681`.
In the [new scope](../../agda/Sessions.agda#L887-L908),
`from-2014-8 read-2014` fills the gap. The denial of one personal
will remains impossible under these grants, so `answer-67` is
`SUPPORTED`. B can now affirm one personal will and still follow
A’s argument against one natural will.

Why keep the earlier certificate? The proof of the affirmation
on line 14 uses only `read-2014`, so we know that Cairo suffices.
It takes the certificate for line 11 to show that the selected
clauses of the *Exposition* cannot supply an independent proof
under these rules.

Could the dialogue and the certificate agree even if the editor
misread the passage?
The [dialogue interpreter](../../casaubon/dialogue.py#L112-L141) works
forward from the grants and the [certificate generator](../../casaubon/certify.py)
works backward from both signs of the question. Since they share
the same passage mappings and [acyclic ground rules](../../casaubon/corpus.py),
both could reproduce the same mistake in a mapping.

Agda checks the proofs against the grants, questions, and rules as
emitted. To see whether Python captured B’s choice, we have to
compare the proposition in the certificate with B’s words in the
dialogue. Whether the *Exposition* itself draws Cairo’s distinction
is a question for the text. “One will” is an English dialogue phrase.
We used local summaries and mappings without consulting external editions.

The [trace of a Marian title](../certify/README.md) shows how to follow
a longer proof through steps it shares with another answer.

## Generating certificates from Python

What happens to the two halves of a certificate if we change only
the sign of the question? On line 9 A asks about agreement between
the wills (`concord`), which the mapping of `681` grants directly.
Suppose B asks about its denial (`!concord`) on the same evidence.
We would expect A’s `supported` to become B’s `opposed`.

To check those verdicts, run this example from the repository root
with Python 3.10 or later. [`sessions`](../../casaubon/certify.py)
returns the Agda source for both judgments in `source`.

```python
from casaubon.certify import sessions

rows = [
    (["681"], [], "concord", "supported", "A asks about agreement"),
    (["681", "681"], [], "!concord", "opposed", "B asks about its denial"),
]
source = sessions(rows, module="Trial")
```

Repeating `681` adds no evidence. Rows with the same sets of documents
and local assumptions share a scope and proof lemmas regardless of
order or repetition. Each answer keeps its one-based input number
and note.

The left half always concerns the claim the speaker put to the
test. In `answer-1` it proves agreement. In `answer-2` it rules
out a proof of `!concord`. The two answers use the same lemmas
in reverse order, an instance of
[`status-opposite`](../../agda/StatusLaws.agda).
The [proof guide](../../agda/README.md#changing-the-sign-of-a-question)
explains why the obligations switch places.

### Rows and validation

Each row gives `sessions` the same five fields that `judge` recorded for A.
Supply a finite sequence of rows in the field order below. You can
use an iterator for the sequence, for each row, or for either collection
of grants. Strings and bytes, even empty ones, cannot serve as
collections. Write a single document as `["681"]`.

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
other string subclasses before validation, deduplication, and formatting.

The dialogue resolves phrases before certification. For A’s question
on line 5, supply `count(naturalwills,one)` in the query field.
The certificate parser independently checks spelling, arity, and
argument sorts. It rejects whitespace, aliases, and empty parentheses
in literals. Invalid rows raise
`ValueError` with the sample number. A mismatch reports the supplied
verdict and the result of backward search on both signs.

### Module names and verification

To check the custom module in Agda, save `source` in a fresh file
whose stem matches the module name, here `Trial.agda`.
The module name defaults to `Sessions`. It must begin with an uppercase
ASCII letter followed by zero or more ASCII letters or digits.
Before reading any samples, the generator reserves `Base` and `Councils`
in every letter case because names like `BASE` and `CoUnCiLs` collide
with required imports on case-insensitive filesystems. `Base2` and
`CouncilsTrial` are valid.

For registered dialogues, [regeneration](../regeneration/README.md)
produces `Councils.agda` and `Sessions.agda` together. From the
repository root, use the first command to replay case 07 and compare
the replies on lines 5, 11, and 14 with the certificates above.
The second command compares both files with a fresh rendering without
writing them. The last runs the [Agda check](../../agda/README.md#what-the-check-establishes)
on the proofs in the collection.

```sh
python3 -m casaubon run 07
python3 -m casaubon check
(cd agda && agda --no-libraries All.agda)
```
