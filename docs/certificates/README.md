# How does a reading become an Agda proposition?

If Christ’s human will follows the divine, in what sense could the two
be called one? In the [local account of Constantinople III](../../sources/07-wills/README.md),
the *Exposition of faith* distinguishes the two wills even as it describes
their agreement. The editor records both `count(naturalwills,two)` and
`concord` for [`681`, natural volitions and action](../../sources/07-wills/case.json#L16-L21).

Two readers, A and B, put the same phrase, “one will”, to the
council. By following A’s question into the Agda proof we can see
why the count of two settles A’s question and where the same
argument breaks down for B.

In the [opening exchange](../../sources/07-wills/dialogue.txt#L2-L5),
`use 681` gives both speakers the premises the editor draws from
the selected passages. When A asks `A ? one will`, the
[interpreter](../../casaubon/dialogue.py#L39-L77)
needs to know what to count. Does A mean a faculty belonging to a nature
or the will of the person who acts? Until A chooses, the reply is
`AMBIGUOUS`. There is no single proposition to certify.

With `A read will natural`, A chooses to count faculties. As the
[dialogue guide](../dialogues/README.md#what-does-one-count) explains,
that choice fixes the meaning of the question without granting the
claim. When A repeats `A ? one will` on line 5, the reply is
`OPPOSED  count(naturalwills,one)`. Beneath it the dialogue shows
how to derive the denial, `!count(naturalwills,one)`. How do we know
that A’s premises don’t also support the affirmation?

## What the two parts of the proof establish

In the [interpreter’s `Session`](../../casaubon/dialogue.py#L220-L226),
`judge` records the question in the form `count(naturalwills,one)`
alongside A’s grants, the verdict, and a note. The note
`07-wills/dialogue.txt line 5, A` leads us to
[`answer-61` in Sessions.agda](../../agda/Sessions.agda#L806-L821).
Within `Scope-15`, the only grant is `read-681`. A accepts the
document `681` and makes no local assumptions.

In Agda, [`p-count`](../../agda/Councils.agda#L42) takes two arguments.
A’s reading supplies the axis, the kind of thing we count
(`t-naturalwills`), and “one” supplies the number (`t-one`).
The sign `affirm` tells us that A asked about the claim that Christ
has exactly one natural will. The proposition after the colon says
that the verdict on this claim under `Grants` is `opposed`.
The second line names the two parts of the certificate. On the
left, `absent-1` rules out a proof of the affirmation. On the right,
`proof-3` establishes the denial.

```agda
answer-61 : Status Grants (affirm (p-count t-naturalwills t-one)) opposed
answer-61 = absent-1 , proof-3
```

We can recognize `proof-3` in the argument printed beneath the reply.
The [passage constructor](../../agda/Councils.agda#L257-L258)
`from-681-7` takes `read-681` and yields `proof-2`, the count of
two natural wills. Since two and one are incompatible exact counts
on the same axis, the [rule for exact counts](../../agda/Councils.agda#L479-L481)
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

The expression to the left of the arrow is the type of proofs of
the affirmation from A’s grants. The arrow to `⊥` expresses constructive
negation. Any such proof would give us an element of the empty type.
To see why, consider how such a proof could end. No document or rule
in this calculus concludes that Christ has one natural will.
That leaves only [`given`](../../agda/Councils.agda#L85-L86),
which needs a local grant. The empty pattern `()` marks the place where
that grant would have to go. Agda checks that the book `681` cannot
fill it and that we have exhausted the possibilities.

## What changes when B speaks?

[B’s personal reading](../../sources/07-wills/dialogue.txt#L10-L14)
changes the question while keeping the evidence fixed. On line 11,
`B ? one will` asks whether the person who acts has one will,
`count(personalwills,one)`. Since both speakers have the same grants,
they share `Scope-15`. The argument from `681` to two natural wills
still holds for B. But the rule for exact counts requires the same
axis throughout. Two natural wills cannot exclude one personal will.

Nor does the council’s count of one acting subject give B a count
of personal wills. No rule here takes us from the one count to the
other. [B’s answer](../../agda/Sessions.agda#L868-L885), `answer-66`,
pairs two impossibility proofs. Neither the affirmation nor its
denial follows in this fragment. That is why the dialogue replies
`OPEN` (Agda’s `unsettled`). Unlike A’s first question, B’s question
has a definite meaning.

One empty pattern tells us where to look next. In
`absent-13 (from-2014-8 ())`, the missing grant is the Cairo agreement.
On line 14 B repeats the same question after adding `2014` to
`681`. Now the [mapping of §8, p. 5](../../sources/07-wills/case.json#L34-L39)
supplies one personal will directly. In the [new scope](../../agda/Sessions.agda#L887-L908),
`from-2014-8 read-2014` fills the gap. The denial remains impossible,
so `answer-67` is `SUPPORTED`. Cairo counts one will for the acting
subject while retaining two natural wills.

Which text can we cite for the personal count? The proof of the
affirmation uses only `read-2014`. It takes the earlier certificate
for line 11 to show that the selected clauses of the *Exposition*
cannot supply an independent proof under these rules.

The [dialogue interpreter](../../casaubon/dialogue.py#L112-L141) works
forward from the grants and the [certificate generator](../../casaubon/certify.py)
works backward from both signs. They share the same passage mappings
and [acyclic ground rules](../../casaubon/corpus.py). Agda checks the
proofs against the grants, questions, and rules as emitted. It cannot
tell whether Python captured B’s choice or whether the *Exposition*
itself draws Cairo’s distinction. “One will” is an English dialogue
phrase. We used local summaries and mappings without consulting external
editions.

The [trace of a Marian title](../certify/README.md) shows how to follow
a longer proof through steps it shares with another answer.

## Generating certificates from Python

On line 9 A asks about agreement (`concord`), which the mapping of
`681` grants directly. Suppose B asks about its denial (`!concord`).
From the repository root with Python 3.10 or later,
[`sessions`](../../casaubon/certify.py)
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
each row, and either grant collection can be iterators. Strings and bytes,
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
other string subclasses before validation, deduplication, and formatting.

The dialogue resolves phrases before certification. The certificate
parser independently checks spelling, arity, and argument sorts. It
rejects whitespace, aliases, and empty parentheses. Invalid rows raise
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
