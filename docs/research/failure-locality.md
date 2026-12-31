# How far can a missing premise go unnoticed?

If Chalcedon confesses one Son, how could a reader rule out two
subjects and still be unsure whom Mary bore? The [case notes](../../sources/05-chalcedon/README.md)
take the final confession to speak of one and the same person as
both God and man. An editor who keeps the count but omits the
identification of Mary’s child with the Word loses the argument
for calling her *Theotokos*, Mother of God. **Every recorded
answer survives.**

## What does the numeral settle?

In the [catalog excerpt](../../sources/catalog.json#L156-L174) from the
Definition’s final confession, *ἐν δύο φύσεσιν* counts two **natures**.
The four adverbs qualify their union. The [wider mapping for `451`](../../sources/05-chalcedon/case.json#L8-L25)
counts one subject and records three further premises separately.
Mary bore a human child, the Word is God, and the child is the Word
(`sameperson(child,word)`). The excerpt alone hardly warrants these
three premises. I consulted only the local records, which link to the [Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
and the [council collection](https://www.papalencyclicals.net/councils/ecum04.htm).

The smallest example occupies [lines 2–3 of the exchange](../../sources/05-chalcedon/dialogue.txt).
In an empty session with no readings or local commitments, `use`
shares the mapping with every speaker. A asks whether there are
two subjects. The third line adds a question about Mary’s title.

```text
use 451
A ? count(subjects,two)
A ? theotokos(mary)
```

With the full mapping A gets OPPOSED and then SUPPORTED. Without
the identification the first answer remains OPPOSED. Under the
[registered rules](../../casaubon/corpus.py#L66-L101), one subject excludes
two and three. Withholding the count instead would leave that question
OPEN.

If counting one subject also identified the child with the Word,
the second answer would survive too. But the count supplies no names.
Without the identification, `birth` cannot attribute the child’s birth
to the Word in his humanity, so `title` lacks the birth it needs
alongside the Word’s divinity. The added question becomes OPEN
because neither the title nor its denial follows in this fragment.
Withholding the child’s birth breaks the same argument at the same
step. Asking about the title detects either omission but cannot
tell them apart.

In each of the 18 judgments using `451`, either omission costs
three *signs*, counting affirmations and denials separately. We
lose the premise itself, the Word’s human birth and Mary’s title.
Even the clash over fusion survives when B provisionally affirms
what the council denies and A and B pool their premises.

[Two objections in case 11](../../sources/11-counterpositions/dialogue.txt#L23-L35)
show two reasons an answer can survive. Chalcedon contributes to
the answer about fusion, which needs none of the lost signs. When
Ephesus and Split debate two subjects, Chalcedon is present but
outside their pool. No change to Chalcedon’s grants could matter there.

## Could a fourth sign disappear?

The [study of rule omissions](minimal-rule-set.md) holds the evidence
fixed. [Cyril’s missing premise](grant-bundles.md) asks which omission
a reader can identify. Here we withdraw one *grant*, a premise
attributed directly to one document, wherever that document occurs.
The full set of signs derivable in a context is its **closure**.
How many can disappear in one context while every answer in every
context survives?

In [Cyril’s second letter](../../sources/04-ephesus/README.md) the mapping
for `431` also attributes suffering to the child. Withdrawing the same
identification now costs a fourth sign, that the Word suffered in
the flesh. This time C asks about the lost conclusion [at line 16](../../sources/04-ephesus/dialogue.txt#L9-L16).

Only two other withdrawals reach four losses. In the readings of
[Florence](../../sources/09-florence/dialogue.txt#L3-L10) and
[Augustine](../../sources/13-procession/dialogue.txt#L15-L18), the Spirit’s
joint origin from Father and Son implies procession from each and
excludes the Father as sole source. Both exchanges expose the loss.
The first asks about joint origin itself and the second about
procession from the Son.

For each of 114 document–sign pairs I withdrew the grant, then
in a fresh trial replaced it with its opposite. All 61 rules stayed
in force. Pooling combines the selected grants and local commitments
before inference, so another supplier can preserve a sign.

I kept the contexts and readings of the 13 dialogues fixed and
checked both signs of each question. The 120 explicit judgments
exclude diagnostics. The full 150 also cover successful named
inferences, verdicts before a commitment and new clashes. We need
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
The seven grants of `Tert25`, `Cyril12`, `Leo28` and `Vincent14`
stand apart because no judgment draws on those documents.

Both withdrawal rows peak at three. Yet only the fuller record
detects the loss of the child’s birth in Cyril, because C explicitly
invokes `birth` and `title`. The reversal rows reach four for a
different reason. Reversing Chalcedon’s identification adds a denial
to the three losses. Reserving judgment gives no grounds for it.

## Which omissions can coexist?

In 1994 the title can stand on its own or follow from the Word’s
human birth and divinity. Losing either proof leaves the other.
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
divinity, Mary’s title, union, the denials of fusion, division and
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
