# How far can a missing premise go unnoticed?

If Chalcedon confesses one Son, how could a reader rule out two
subjects and still be unsure whom Mary bore? The [case notes](../../sources/05-chalcedon/README.md)
take the final confession to speak of one and the same person as
both God and man. Suppose an editor keeps the count of one subject
but omits the identification of Mary’s child with the Word, the Son
of God.

The editor loses the argument for calling Mary *Theotokos*, Mother
of God. Yet **every recorded answer survives.** By adding one question
to the exchange about Chalcedon, we can expose the loss. We then
ask how much a single omission can cost before one of the recorded
answers changes, and why two omissions together can defeat an
argument that survives either one.

## What does the numeral settle?

In the [catalog excerpt](../../sources/catalog.json#L156-L174) from the
Definition’s final confession, *ἐν δύο φύσεσιν* counts two **natures**.
The four adverbs qualify their union. For the count of one **subject**
we rely on the [wider mapping for `451`](../../sources/05-chalcedon/case.json#L8-L25).
It records three further premises separately. Mary bore a human child,
the Word is God, and the child is the Word (`sameperson(child,word)`).
The excerpt alone hardly warrants these three premises. I consulted
only the local records, which link to the [Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
and the [council collection](https://www.papalencyclicals.net/councils/ecum04.htm).

Why record the identification separately if we already count just
one subject? Under the [registered rules](../../casaubon/corpus.py#L66-L101),
an exact count of one subject excludes two and three. To conclude
that the child and the Word must therefore be the same person, we
would have to know that both names refer to the subject being
counted. The count alone gives us no such assurance.

The identification matters as soon as we try to say who was born
of Mary. If Mary bore the child and the child is the Word, then
Mary bore the Word in his humanity. The rule `birth` lets us change
the name we use for the person Mary bore while keeping the birth
human. Given that the Word is God, the rule `title` then warrants
calling Mary Mother of God.

The first two lines below reproduce [lines 2–3 of the exchange](../../sources/05-chalcedon/dialogue.txt).
We start with no readings or local commitments. The command `use`
shares the mapping with every speaker, and A asks whether there are
two subjects. We add the third line to find out whether A can still
defend Mary’s title.

```text
use 451
A ? count(subjects,two)
A ? theotokos(mary)
```

With the full mapping A gets OPPOSED and then SUPPORTED. If we
withhold only the identification, A can still rule out two subjects
on the strength of the count. Withholding the count instead would
leave that question OPEN.

The added question exposes what the first one missed. The mapping
for Chalcedon grants neither the Word’s human birth nor Mary’s
title directly. Without the identification we cannot attribute the
birth to the Word. His divinity alone cannot establish the title.
The answer becomes OPEN because neither the title nor its denial
follows in this fragment. Withholding the child’s birth breaks the
argument at the same step. The added question detects either omission
but cannot tell them apart.

In each of the 18 recorded judgments that draw on `451`, either
omission costs three *signs*, counting affirmations and denials
separately. We lose the premise itself, the Word’s human birth, and
Mary’s title. None of those judgments asks about any of the three.
Even the clash over fusion survives. When B provisionally affirms
fusion and A and B pool their premises, the council’s direct denial
still stands alongside B’s affirmation.

[Two objections in case 11](../../sources/11-counterpositions/dialogue.txt#L23-L35)
show why it matters whose premises we pool. Chalcedon again supplies
the denial of fusion in reply to Mixture. But when Ephesus and Split
debate two subjects, the speaker for Chalcedon takes no part in
their exchange. Even withdrawing Chalcedon’s count of one subject
would leave *that* answer intact.

## Could a fourth sign disappear?

The [study of rule omissions](minimal-rule-set.md) holds the evidence
fixed. [Cyril’s missing premise](grant-bundles.md) asks which omission
a reader can identify. Here we withdraw one *grant*, a premise
attributed directly to one document, wherever that document occurs.
The full set of signs derivable in a context is its **closure**.
How many can disappear in one context while every answer in every
context survives?

The mapping for [Cyril’s second letter](../../sources/04-ephesus/README.md)
(`431`) attributes both birth and suffering to the child. Here the
identification of the child with the Word does double duty. Withdrawing
it costs the same three signs as at Chalcedon and a fourth, that the
Word suffered in the flesh. Having specified suffering in the flesh,
C asks about precisely this conclusion [at line 16](../../sources/04-ephesus/dialogue.txt#L9-L16).
The answer changes from SUPPORTED to OPEN.

Only two other single withdrawals reach four losses. In the readings of
[Florence](../../sources/09-florence/dialogue.txt#L3-L10) and
[Augustine](../../sources/13-procession/dialogue.txt#L15-L18), the Spirit’s
joint origin from Father and Son implies procession from each and
excludes the Father as sole source. Here three consequences follow
directly from one premise. The reader of Florence asks about joint
origin itself, the reader of Augustine about procession from the Son.
In all three cases at least one of the four lost signs figures in a
recorded question.

For each of 114 document–sign pairs I withdrew the grant, then
in a fresh trial replaced it with its opposite. All 61 rules stayed
in force. Pooling combines the selected grants and local commitments
before inference, so another supplier can preserve a sign.

I kept the contexts and readings of the 13 dialogues fixed and
checked both signs of each question. The 120 explicit judgments
exclude diagnostics. The full 150 also cover successful named
inferences, verdicts before a commitment, and new clashes. We need
the saved questions because changing a premise can block a named
inference or change which clashes the dialogue reports.

| Edit | Judgments | Detected | Document absent | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Withdraw | 120 | 50 | 7 | 7 | 34 | 6 | 10 | 0 |
| Withdraw | 150 | 54 | 7 | 6 | 34 | 4 | 9 | 0 |
| Reverse | 120 | 56 | 7 | 0 | 3 | 32 | 6 | 10 |
| Reverse | 150 | 59 | 7 | 0 | 3 | 32 | 4 | 9 |

The numbered columns group undetected edits by the largest total
of losses and gains in any one context. Zero means the document
participated but the closure stayed intact.
The [1994 declaration](../../sources/04-ephesus/case.json#L37-L49),
for instance, still proves the title after losing its direct grant.
The seven grants of `Tert25`, `Cyril12`, `Leo28`, and `Vincent14`
stand apart because no judgment draws on those documents.

Both withdrawal rows peak at three. The extra judgments can still
expose a loss of that size. If we withhold only the child’s birth
in Cyril, the identification remains available for the argument
about suffering. C’s question at line 16 therefore misses the loss.
The fuller record catches it because C explicitly invokes `birth`
and `title` at lines 9 and 10.

The reversal rows reach four for a different reason. Reversing
Chalcedon’s identification adds a denial to the three losses.
Reserving judgment gives no grounds for it.

## Which omissions can coexist?

At Chalcedon we could lose Mary’s title by withdrawing one premise.
In the mapping for 1994 the title can stand on its own or follow
from the Word’s human birth and divinity. Losing either proof leaves
the other.

By the [support criterion](theory.md#constructing-the-classes-without-a-table-of-partners),
a sign disappears exactly when the withdrawals break every proof
of it. We label grants by document and hold local commitments fixed.
For a single withdrawal, losing any premise breaks the route through
a rule, so we take the union of indispensable grants across its
premises. Only grants common to every route are indispensable to
the conclusion, so we take the intersection across proofs, including
direct grants.

For the full record, **any** set of withdrawals preserves every
answer exactly when it uses only the 60 individually undetected
grants and contains none of five pairs.

* [The creed and the letter](../../sources/03-constantinople/case.json)
  each grant that the Word and Father share one essence,
  `sameessence(word,father)`. Losing both copies changes
  [A’s answer at line 12](../../sources/03-constantinople/dialogue.txt#L9-L12).
* In each of `1994` and [`553`](../../sources/06-one-nature/case.json),
  withdrawing the direct title together with either the Word’s
  human birth or his divinity defeats both proofs. That makes
  two pairs per document.

Each pair alone changes an answer. To see why the list suffices,
suppose we keep withdrawing grants from the 60 until any further
withdrawal would complete a pair. This leaves one copy of common
essence and, among the three disputed grants in each title argument,
either the title alone or both its premises. Two choices at each
of three steps give eight maximal withdrawals.
Computing the closure in all eight confirms that every answer survives.
Every smaller allowed withdrawal amounts to restoring some premises
in one of these eight. Restoration can only recover signs from the
original closure, so the answers still agree.

Removing all 60 spoils three answers, but since it includes every
permitted withdrawal, its largest loss gives an upper bound of
**14 signs**. All eight maximal withdrawals reach it in [case 07](../../sources/07-wills/dialogue.txt#L10-L17).
A and B deliberately share `681` so that A can count natural wills
and B personal wills on the same evidence. Only B adds [Cairo `2014`](../../sources/07-wills/case.json),
which supplies the count of one personal will directly.

In B’s enlarged context the counts of subjects and natures disappear
with their four exclusions. We also lose the Word’s human mind and
divinity, Mary’s title, union, the denials of fusion, division, and
separation, and the inference to `united`. Yet B can still count one
personal will. At Chalcedon we could rule out two subjects without
knowing whom Mary bore. Here we can even lose the count of subjects
itself while preserving every recorded answer about wills.

## Offline check

The [companion](../../tests/test_inquiry_failure_locality.py) compares
forward closure with backward dependencies for every single withdrawal
in the 50 saved contexts. These Python trials leave the [Agda certificates](../../agda/README.md#what-the-check-establishes)
for the original inputs unchanged.

```sh
python3.12 -B -m unittest tests.test_inquiry_failure_locality
```
