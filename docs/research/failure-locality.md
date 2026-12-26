# How far can a missing premise go unnoticed?

If Chalcedon confesses one Son, can a reader who rejects a count of
two subjects still be unsure whom Mary bore? The [case notes](../../sources/05-chalcedon/README.md)
take the final confession to identify the subject of divine and human
predicates. Yet an editor can record how many subjects there are
without recording that Mary's child is the Word. The difference costs
the argument for calling Mary *Theotokos*. **Every recorded answer
survives**, including the objection to two subjects.

## What does the numeral settle?

The [catalog excerpt](../../sources/catalog.json#L156-L174) from the
Definition, final confession, gives *ἐν δύο φύσεσιν* and the four
adverbs. The two are natures. The [wider mapping for `451`](../../sources/05-chalcedon/case.json#L8-L25)
also counts one subject and grants the child's human birth, the
Word's divinity and `sameperson(child,word)` separately. Those last
three premises belong to the editor's reconstruction of the confession.
The excerpt alone would hardly warrant them. I consulted the local
records only. The [Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)
and [council collection](https://www.papalencyclicals.net/councils/ecum04.htm)
are the respective source links.

Suppose the editor retains the count but reserves judgment about
identifying the two names. If counting one subject licensed that
identification, the reservation would make no difference. In the
[registered rules](../../casaubon/corpus.py#L66-L101), one excludes two
and three on the same axis. It supplies no names. Without the identity
premise, `birth` can no longer attribute the child's birth to the Word
in his humanity, so `title` lacks the birth it needs alongside the
Word's divinity. Withholding the child's birth instead costs the same
two conclusions. Asking about the title detects either omission but
cannot tell them apart.

The first two moves retain [lines 2–3 of the exchange](../../sources/05-chalcedon/dialogue.txt).
The session starts empty, with no readings or local commitments.
`use` makes the whole mapping available to every speaker. The last
line adds a question.

```text
use 451
A ? count(subjects,two)
A ? theotokos(mary)
```

The first answer remains OPPOSED, whereas the added answer falls from
SUPPORTED to OPEN. Neither the title nor its denial follows in the
reduced fragment. Withholding the count of one instead makes the first
answer OPEN. In the full exchange B provisionally affirms fusion against
the shared denial. Even their pooled clash survives the loss of identity.
Across this dialogue and [the two objections in case 11](../../sources/11-counterpositions/dialogue.txt#L23-L35),
the closure behind each of the 18 judgments using `451` loses the same
three signs. In case 11 the speaker Chalcedon participates in the
question about fusion. The lost signs are irrelevant to that answer.
When Ephesus and Split discuss two subjects, Chalcedon is present in
the dialogue but absent from their pool. No change to Chalcedon's
grants could affect that answer.

## Could a fourth sign disappear?

The [study of rule omissions](minimal-rule-set.md) holds the evidence
fixed. [Cyril's missing premise](grant-bundles.md) asks which omission
a reader can identify. Here the unit of change is one document's direct
grant everywhere it occurs. The question is how much of the full set
of derivable affirmations and denials can change in **one recorded
context** while the answers agree **in every context**.

A fourth loss is possible in [Cyril's second letter](../../sources/04-ephesus/README.md)
as mapped under `431`. The child also suffered, so losing identity
costs the attribution of suffering to the Word as well. But C asks
about precisely that event [at line 16](../../sources/04-ephesus/dialogue.txt#L9-L16).
The only other grants reaching four losses in these contexts are joint origin
in [Florence](../../sources/09-florence/dialogue.txt#L3-L10) and
[Augustine](../../sources/13-procession/dialogue.txt#L15-L18).
The first exchange asks about joint origin itself and the second about
procession from the Son. Both expose the withdrawal.

For each of 114 document–sign pairs I withheld the grant, then in a
separate trial replaced it with its opposite. Each trial starts afresh
with all 61 rules. Pooling combines the selected grants and local
commitments before inference. Another supplier can therefore preserve
a sign. I froze the original contexts and readings of the 13 dialogues,
comparing both signs of each question. The 120 explicit judgments
exclude diagnostics. The full 150 include successful named inferences,
pre-commitment verdicts and new clashes. This measures answers to saved
questions, since a changed premise can block a named inference or alter
which clashes get reported.

| Edit | Judgments | Detected | Document absent | 0 | 1 | 2 | 3 | 4 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Withdraw | 120 | 50 | 7 | 7 | 34 | 6 | 10 | 0 |
| Withdraw | 150 | 54 | 7 | 6 | 34 | 4 | 9 | 0 |
| Reverse | 120 | 56 | 7 | 0 | 3 | 32 | 6 | 10 |
| Reverse | 150 | 59 | 7 | 0 | 3 | 32 | 4 | 9 |

The numbered columns group undetected edits by the largest symmetric
difference between signed closures. Zero means the document participated
but the closure never changed. For instance, the [1994 declaration](../../sources/04-ephesus/case.json#L37-L49)
still proves the title after losing its direct grant. By contrast no
judgment draws on `Tert25`, `Cyril12`, `Leo28` or `Vincent14`.
Their seven grants had no occasion to matter.

Both withdrawal rows peak at three, yet only the fuller record detects
the loss of the child's birth in Cyril. C explicitly invokes `birth`
and `title` there. Reversing Chalcedon's identity grant adds a fourth
difference, the denial itself. An editor's refusal to grant identity
would give no grounds for that denial.

## Which omissions can coexist?

The [support criterion](theory.md#constructing-the-classes-without-a-table-of-partners)
applies with each grant labelled by its document and local commitments
fixed. A sign disappears exactly when the withdrawals meet every proof
of it. For a single loss the indispensable grants therefore combine by
union across the premises of a rule and by intersection across alternative
proofs, including direct grants. Indeed, breaking any premise breaks
that route, but every route must break to lose the sign. This explains
why the bound for one withdrawal cannot simply be repeated.

For the full record there is an exact test for **any** set of withdrawals.
All must belong to the 60 individually undetected grants, and the set
must avoid five pairs.

* [The creed and the letter](../../sources/03-constantinople/case.json)
  each grant `sameessence(word,father)`. Removing both copies loses
  [A's answer at line 12](../../sources/03-constantinople/dialogue.txt#L9-L12).
* In each of `1994` and [`553`](../../sources/06-one-nature/case.json),
  removing the direct Marian title together with either the Word's
  human birth or his divinity defeats both routes to the title.
  These are four pairs within documents.

Each pair changes an answer by itself. Conversely, a maximal withdrawal
avoiding them retains one of the two copies of common essence and, in
each title argument, either the title alone or both its premises among
the three disputed grants. That gives eight choices. All eight preserve
the record by direct closure. Every smaller allowed withdrawal lies
below one of them, and restoring premises can only recover signs up to
the original closure. This proves sufficiency without enumerating all
subsets.

The sharp joint loss is **14 signs**. Removing all 60 gives an upper
bound even though it spoils three answers. Each of the eight permitted
extremes attains that bound in [case 07](../../sources/07-wills/dialogue.txt#L10-L17).
A and B deliberately share `681` while counting natural and personal
wills respectively. Only B adds [Cairo `2014`](../../sources/07-wills/case.json).
In B's enlarged context the counts of subjects and natures disappear
with their four exclusions, along with mind, divinity, the title, union,
three denials and the inference to `united`. The answers about wills
survive. Even a record that distinguishes the two readings so well can
leave the identity of the acting subject poorly documented.

## Offline check

The [companion](../../tests/test_inquiry_failure_locality.py) compares
forward closure with backward dependencies for every single withdrawal
in the 50 saved contexts. These Python trials leave the [Agda certificates](../../agda/README.md#what-the-check-establishes)
for the original inputs unchanged.

```sh
python3.12 -B -m unittest tests.test_inquiry_failure_locality
```
