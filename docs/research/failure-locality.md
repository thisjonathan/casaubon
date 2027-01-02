# How far can a missing premise go unnoticed?

If Chalcedon confesses one Son, how could a reader rule out two
subjects and still be unsure whom Mary bore? The [case notes](../../sources/05-chalcedon/README.md)
take the final confession to speak of one and the same person as
both God and man. Suppose an editor keeps the count of one subject
but omits the identification of Mary’s child with the Word, the Son
of God.

The editor loses the argument for calling Mary *Theotokos*, Mother
of God. Yet **every recorded answer survives.** We can see why by
comparing the first question in the dialogue about Chalcedon with
one we add about Mary’s title. We then ask how much a single
omission can cost before a recorded answer changes, and why two
omissions together can defeat an argument that survives either one.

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

With the full mapping A gets OPPOSED and then SUPPORTED. The first
two lines alone show how the omission escapes notice. A can deny
that there are two subjects on the strength of the count, whether
or not we identify the child with the Word. If we withheld the
count instead, the question about two subjects would be OPEN.

Mary’s title depends on both steps of the argument. The mapping
for Chalcedon grants neither the Word’s human birth nor the title
directly. Without the identification we cannot attribute the
birth to the Word. His divinity alone cannot establish the title.
The answer becomes OPEN because neither the title nor its denial
follows in this fragment. Withholding the child’s birth breaks the
argument at the same step. The added question detects either omission
but cannot tell them apart.

Do any of the recorded questions reveal either omission?
In each of the 18 recorded judgments that draw on `451`, either
omission costs three *signs*, counting affirmations and denials
separately. We lose the premise itself, the Word’s human birth, and
Mary’s title. None of those judgments asks about any of the three.
Even the clash over whether the two natures fuse survives. When B
provisionally affirms fusion and A and B pool their premises, the
council’s direct denial still stands alongside B’s affirmation.

To tell whether a question could reveal an omission, we also need
to know whose premises the speakers pool. In [two objections in case 11](../../sources/11-counterpositions/dialogue.txt#L23-L35),
Mixture affirms fusion and Split counts two subjects. The speaker
for Chalcedon supplies the denial of fusion in reply to Mixture.
But Split faces the speaker for Ephesus, who can rule out two
subjects on the evidence of Ephesus alone. Even withdrawing
Chalcedon’s count of one subject would leave *that* answer intact.

## Could a fourth sign disappear?

What else depends on identifying Mary’s child with the Word?
The mapping for [Cyril’s second letter](../../sources/04-ephesus/README.md)
(`431`) attributes both birth and suffering to the child. Here the
identification lets us say both that the Word was born of Mary
and that he suffered in the flesh. Withdrawing it costs the same
three signs as at Chalcedon and a fourth, the Word’s suffering in
the flesh.

In Cyril’s dialogue the fourth loss gives the omission away.
Cyril’s reader C specifies suffering in the flesh and then asks [at line 16](../../sources/04-ephesus/dialogue.txt#L9-L16)
whether God suffered. The answer changes from SUPPORTED to OPEN.

Only two other single withdrawals reach four losses. In the readings of
[Florence](../../sources/09-florence/dialogue.txt#L3-L10) and
[Augustine](../../sources/13-procession/dialogue.txt#L15-L18), the Spirit’s
joint origin from Father and Son implies procession from each and
excludes the Father as sole source. Here three consequences follow
directly from one premise. The reader of Florence asks about joint
origin itself, the reader of Augustine about procession from the Son.
In all three cases at least one of the four lost signs figures in a
recorded question.

How do we know that no single omission can cost us more than
three signs unnoticed? The [study of rule omissions](minimal-rule-set.md)
holds the evidence fixed and varies the rules. Here we keep the
rules and withdraw one *grant*, a premise attributed directly to
one document, wherever that document occurs. [Cyril’s missing premise](grant-bundles.md)
asks which omission a reader can identify. For our purposes a
change in any answer suffices, even if several omissions could
explain it.

For each of 114 document–sign pairs I withdrew the grant, then
in a fresh trial replaced it with its opposite. All 61 rules stayed
in force. Each combination of documents and local commitments gives
us a *context*. We pool the premises before drawing inferences, so
a second document or a speaker may still supply a premise we
withdrew from the first document. The full set of signs derivable
in a context is its **closure**.

I kept the contexts and readings of the 13 dialogues fixed and
checked both signs of each question. The 120 judgments on explicit
questions exclude diagnostics. The full 150 also cover successful
named inferences, verdicts before a commitment, and new clashes.
Changing a premise can block a named inference or change which
clashes the dialogue reports. To compare answers to the same
questions throughout, I saved the original judgments and checked
each again against the revised closure.

Each row accounts for all 114 grants. The numbered columns group
undetected edits to documents in use by the largest total of losses
and gains in any one context.

| Edit | Judgments | Detected | Document absent | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Withdraw | 120 | 50 | 7 | 7 | 34 | 6 | 10 | 0 |
| Withdraw | 150 | 54 | 7 | 6 | 34 | 4 | 9 | 0 |
| Reverse | 120 | 56 | 7 | 0 | 3 | 32 | 6 | 10 |
| Reverse | 150 | 59 | 7 | 0 | 3 | 32 | 4 | 9 |

A zero means that the document contributed premises but every
closure stayed intact. The [1994 declaration](../../sources/04-ephesus/case.json#L37-L49),
for instance, grants Mary’s title directly. If we withdraw that
grant, the Word’s human birth and divinity still establish the
title. The seven grants of `Tert25`, `Cyril12`, `Leo28`, and `Vincent14`
stand apart because no judgment draws on those documents.

Both withdrawal rows peak at three. The extra judgments can still
expose a loss of that size. If we withhold only the child’s birth
in Cyril, the identification remains available for the argument
about suffering. C’s question at line 16 therefore misses the loss.
The fuller record catches it because C explicitly invokes `birth`
and `title` at lines 9 and 10.

The reversal rows reach four because we can gain a sign as well
as lose three. Reversing Chalcedon’s identification, for instance,
adds a denial that the child is the Word. Simply withholding the
identification gives us no grounds for that denial.

## Which omissions can coexist?

The reader of the 1994 declaration has two proofs of Mary’s title.
Withdrawing the Word’s human birth alone leaves the direct grant
intact. Withdrawing that grant as well costs us the title. How can
we tell which other omissions would change an answer only if we
made them together?

By the [support criterion](theory.md#constructing-the-classes-without-a-table-of-partners),
a sign disappears exactly when the withdrawals break every proof
of it. We label grants by document and hold local commitments fixed.

For a single withdrawal we can work backwards from the conclusion.
A rule needs all its premises, so losing any one of them blocks
that inference. We take the union of the sets of grants indispensable
to the individual premises. If several inferences or direct grants
can establish the conclusion, only a grant common to every proof
is indispensable. We therefore take the intersection across proofs.

The table shows that 54 of the 114 grants are indispensable to
at least one answer in the full record. Further withdrawals cannot
restore a lost proof. Among the remaining 60, **any** set of
withdrawals preserves every answer exactly when it contains none
of five pairs.

* [The creed and the letter](../../sources/03-constantinople/case.json)
  each grant that the Word and Father share one essence,
  `sameessence(word,father)`. Losing both copies changes
  [A’s answer at line 12](../../sources/03-constantinople/dialogue.txt#L9-L12).
* In each of `1994` and [`553`](../../sources/06-one-nature/case.json),
  withdrawing the direct title together with either the Word’s
  human birth or his divinity defeats both proofs. That makes
  two pairs per document.

Each pair alone changes an answer. Could a larger set drawn from
the 60 change an answer without containing any of the five pairs?
It suffices to check the sets for which any further withdrawal
from the 60 would complete a pair.

Such a set includes every grant among the 60 that belongs to no
pair. We keep exactly one copy of the claim about common essence.
In each of `1994` and `553`, if we keep the direct grant of Mary’s
title, we can withdraw both premises of the inference. If we
withdraw the direct grant, we must keep both premises. Two choices
at each of three independent steps give eight maximal sets of
withdrawals.

Computing the closures for all eight sets confirms that every
answer survives. Any smaller set of the 60 that avoids the pairs
can be extended to one of the eight. Returning to the smaller set
restores premises. We keep every proof that survived the larger
withdrawal and can recover only signs from the original closure.
So the answers still agree.

How many signs can we lose in one context while preserving every
answer? Removing all 60 grants spoils three answers, but it gives
us an upper bound. The largest loss in any one context when we remove
all 60 is **14 signs**. Every set of withdrawals that preserves
the answers is a subset of those 60, so it can cost us no more.

All eight maximal sets of withdrawals reach that bound in [case 07](../../sources/07-wills/dialogue.txt#L10-L17).
Here A and B deliberately share the evidence of Constantinople III
(`681`). A takes *will* to mean a natural faculty. The council’s
count of two natural wills rules out one. B asks instead whether
Christ has one personal will. Even though the council counts one
subject, no rule takes us from that count to one personal will.
B’s question remains OPEN until B alone adds [Cairo `2014`](../../sources/07-wills/case.json),
which supplies the personal count directly.

In B’s enlarged context all eight trials cost us the counts
of subjects and natures along with their four exclusions.
We also lose the Word’s human mind and divinity, Mary’s title,
union, the denials of fusion, division, and separation, and the
inference to `united`.

The council still gives A grounds to count two natural wills, and
B can still cite Cairo for one personal will. At Chalcedon we could
rule out two subjects without knowing whom Mary bore. Here we can
even lose the count of subjects itself while preserving every
recorded answer about wills.

## Offline check

The [companion](../../tests/test_inquiry_failure_locality.py) compares
forward closure with backward dependencies for every single withdrawal
in the 50 saved contexts. These Python trials leave the [Agda certificates](../../agda/README.md#what-the-check-establishes)
for the original inputs unchanged.

```sh
python3.12 -B -m unittest tests.test_inquiry_failure_locality
```
