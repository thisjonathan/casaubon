# Chalcedon · How far does “without confusion” take us?

When Vincent of Lérins says that the Word united himself to humanity
“without confusion”, has he also excluded division? A reader might
hear as much in the word *union* itself. Why then does the Definition
of Chalcedon, after refusing confusion, go on to say *ἀδιαιρέτως*?

On the reading examined here, the two passages agree in rejecting
fusion. Only the Definition supplies the further denial needed to
establish union without division. Even lending Vincent the council’s
count of two natures leaves division undecided. To see why a reader
might hesitate to let one qualification stand for another, it helps
to ask how Vincent excludes change.

## Vincent14 · Who remains unchanged?

[vincent-union](../../sources/catalog.json#L285-L301) records Vincent of
Lérins, *Commonitorium*, **XIV, analogy of soul and flesh**. The catalog
credits [The Latin Library](https://thelatinlibrary.com/vicentius.html).

> Verbum Deus, absque ulla sui conversione, uniendo se homini, non confundendo, non imitando factus est homo, sed subsistendo

Local English gloss

> God the Word became human without any change of himself, uniting himself to humanity, without confusion or imitation, by subsisting.

How can the Word become human (*factus est homo*) and remain
unchanged? The one who becomes human is also the one who unites
himself to humanity (*uniendo se homini*). In *absque ulla sui conversione*
the reflexive *sui* (“of himself”) limits the denial of change to that
same Word. *Non confundendo* tells us how he unites himself to humanity.
The refusal of confusion alone settles no question of change. Neither
*non imitando* nor the analogy in the locator supplies a count of natures.

Casaubon records an editor’s reading of a passage as a set of premises,
or grants. In Vincent’s [three direct grants](../../sources/05-chalcedon/case.json#L28-L37),
*uniendo se homini* supplies `union` and *non confundendo* supplies
`!fusion`, where `!` marks an explicit denial. The third grant,
`!changed`, can stand for *absque ulla sui conversione* so long as we
are asking about the Word himself throughout. Since the
[predicate](../../casaubon/corpus.py#L45) has no argument for who changes,
a [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
keeps the qualification in the gloss and withholds the grant. On either
reading the denial of confusion does no duty as a denial of division.

## 451 · Count first, then read each adverb

[chalcedon-natures](../../sources/catalog.json#L156-L174) records the
Definition of Chalcedon, **Final confession, four adverbs**, from
[Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local English gloss

> Recognized in two natures without confusion, change, division or separation.

| Greek | Direct grant in the editorial reading | What Vincent’s mapping shares |
| --- | --- | --- |
| ἐν δύο φύσεσιν | `count(natures,two)` | No count |
| ἀσυγχύτως | `!fusion` | *non confundendo* |
| ἀτρέπτως | `!changed` | *absque ulla sui conversione*, with the scope caveat above |
| ἀδιαιρέτως | `!divided` | No corresponding grant |
| ἀχωρίστως | `!separated` | No corresponding grant |

The numeral belongs with *φύσεσιν*. All four adverbs qualify
*γνωριζόμενον* (“Recognized”). Where *ἀσυγχύτως* answers to Vincent’s
*non confundendo*, *ἀδιαιρέτως* excludes division in the very confession
that distinguishes two natures. The numeral alone leaves the manner of
union unspecified.

Even the two apparent agreements in the table differ in kind. Both
readings deny fusion, but the common sign `!changed` conceals a question
about the force of *ἀτρέπτως*. In the
[case notes](../../sources/05-chalcedon/README.md#L3-L12), the two
natures retain their properties. Vincent’s assurance about the Word
would guarantee as much only if the loss of a property by either nature
in the union would itself constitute a change in the Word. Neither the
refusal of confusion nor the count supplies that premise.

The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25) places
all five grants under **Definition, final confession**. Its `union` and
`count(subjects,one)` draw on the wider account of one Son and the union.
**Definition, exclusions** separately supplies `!suffered(word,divine)`.

The notation for suffering shows what is missing from `changed`.
In the [Ephesus study](04-ephesus.md), the model derives `suffered(word,human)`
under `431` while the mapping grants `!suffered(word,divine)`. The two
expressions name the same subject and allow the respect to vary.
With `changed` the reader has to supply the distinction.

The [case’s link to the Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
differs from the catalog’s Greek source. Only local records were consulted.
External links give the recorded attributions.

## Can one denial answer both questions?

The [comparison of three readings of “one nature”](../research/observations.md#what-wording-would-distinguish-all-three-readings-for-vincent)
shows that withholding Vincent’s denial of change leaves all three
answers intact. Asking about change directly might seem a better way
to recover what the editor meant. Yet `OPPOSED` beside `changed` tells
us only that the denial follows and the affirmation does not. There
are at least two questions the editor might have meant to answer.

* **W** asks whether the Word himself undergoes conversion in becoming
  human. This takes *sui* seriously even where *factus est homo* affirms
  that he became human.
* **N** asks whether either nature loses its own properties in the union.
  This takes the [case note on retention](../../sources/05-chalcedon/README.md#L3-L12)
  as the force of *ἀτρέπτως*. The excerpt describes how the one confessed
  is recognized in two natures. It supplies no separate grammatical subject
  “each nature” for the adverb. The move to loss of properties is editorial.

Neither question presupposes a general definition of change. In each
of the first two verdict columns, `changed` has one fixed meaning across
both witnesses. W retains the Latin denial and withholds the Greek one,
while N does the converse. A withheld qualification remains in the gloss
and all other grants of each **whole document** stay fixed. `OPEN` means
that neither sign follows from the selected fragment under these rules.
The merged column keeps every sign supplied at either scope and forgets
which question it answered.

| Assignment | W | N | Merged |
| --- | --- | --- | --- |
| Vincent14 | OPPOSED | OPEN | OPPOSED |
| 451 | OPEN | OPPOSED | OPPOSED |
| Across scopes | OPPOSED | SUPPORTED | BOTH |
| Within W | BOTH | OPEN | BOTH |

The first two merged entries reproduce the registered answers. If all
we saw were those two identical verdicts, we could easily take Vincent
and Chalcedon to be denying the same thing. Yet in the first row it is
the Word’s conversion that meets opposition and in the second it is
the loss of a nature’s properties.

The last two rows show how the same loss of information can make a
disagreement appear where the questions differ. Both begin with
Vincent’s three grants and read his denial at W. An affirmation at N
leaves the denial at W unchallenged, whereas an affirmation at W gives
opposing answers to the very same question. Neither affirmation is
attributed to Vincent. Erasing scope within each hypothetical assignment
leaves literally identical grants and hence identical closures, the full
sets of signed consequences. No speakers or alternative readings have
been pooled.

There is a good grammatical reason to resist the second row. A reader
who takes *ἀτρέπτως* of the one recognized may identify his remaining
unchanged with the Word’s freedom from conversion. Both registered
denials can then answer W. The restriction in *sui* survives either way.
What turns on the reading of the Greek is whether the adverb answers W
directly or supports the case note’s claim about the natures. To infer
a denial at N from one at W still requires the assumption that any such
loss would count as conversion of the Word. The reverse inference needs
the converse assumption. Neither direction is a registered rule.

### What survives the loss of scope?

The first two rows illustrate the [exact presentation bound](../../agda/Manifestation.agda#L28-L42).
Here the origin is an assignment and the context is a question at a
particular scope. If a report lets us recover the answer in every
context, equal reports must yield equal answers in each. On a finite
family the converse holds too. Whenever assignments with the same report
agree on every requested answer, choosing any one of them as representative
gives a well-defined decoder.

A single verdict can therefore answer both questions **verbatim** exactly
when their sign sets agree in every admissible assignment. Even if we
allow arbitrary decoding, which needs only the weaker condition above,
the merged verdict alone fails. Given `OPPOSED`, how could a decoder
know whether to return `OPPOSED` or `OPEN` for W? A document key or a
gloss would give it additional information.

More generally, for any number of scopes let P index those with an
affirmation and D those with a denial. Merging gives `BOTH` exactly
when P and D are both nonempty. A clash at a single scope requires
their intersection to be nonempty. This explains why the last two
rows need different answers to “is there a clash?” even though all
subsequent additions of the same unscoped grants leave them indistinguishable
by [contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling).

The choice of question matters even before any scopes are merged.
Neither sign of `changed` or `separated` occurs in a
[rule premise or conclusion](../../casaubon/corpus.py#L64-L101).
For any set of such isolated signs we can close the remaining grants
and restore just the isolated grants to obtain the full closure. At
each round every rule sees exactly the same premises and can add only
other signs. This accounts for the [unchanged phrase answers](../research/error-correction.md#what-does-one-latin-clause-contribute)
and for the silence of the separation qualification in the union test
below, even with arbitrary common additions.

Division marks the limit of that argument. Removing just `!divided`
from `451` takes `united` from `SUPPORTED` to `OPEN` because the rule
for this reading of union needs the denial. The difference concerns
the chosen rules and observations. The Agda bound proves the necessary
condition for exact reporting and selects no reading of either passage.

The [offline test](../../tests/test_foundations_change.py) compares
complete assignments with [`assess`](../../casaubon/observations.py),
checks the rule vocabulary and replays the original exchange and its
reduction.

So far we have had the advantage of a confession that gives the count
and the qualifications side by side. Where the numeral is missing,
could a distinction between what is said of the same Son in different
respects supply the count?

## Does Gregory count natures when he pairs predicates?

Who acts on the tree? In [`oration-29` §20](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2324-L2326)
Gregory of Nazianzus says of the Son “προσπήγνυται” (he is nailed fast),
then “ἀλλὰ τῷ ξύλῳ τῆς ζωῆς ἀποκαθίστησιν” (but by the tree of life
he restores). As the verb turns from passive to active, the subject
remains the same. The Son who suffers on the tree acts through the
tree of life.

The temptation to count two natures from such a pair is worth testing
against Gregory’s own distribution of the predicates. In [`oration-29` §18](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2047-L2049)
he answers the objections he has invited his interlocutor to list.
He assigns the higher sayings “τῇ θεότητι” (to the Godhead) and the
lower “τῷ συνθέτῳ” (to the composite). Where a reader expecting two
parallel labels might supply “humanity”, Gregory names the incarnate
bearer of the suffering.

In [`oration-30` §1](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L118)
Gregory recalls assigning the lower sayings “τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ”
(to the new Adam for our sake). The sentence continues across the
[page break](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L160)
with “καὶ θεῷ παθητῷ κατὰ τῆς ἁμαρτίας” (and to God capable of suffering
against sin). The adjective *παθητῷ* agrees with *θεῷ*. Does naming
God as the one capable of suffering also tell us in what respect he suffers?

[Mason’s note](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
distinguishes the two questions. The divine person suffered by virtue
of the nature he assumed, and Mason takes Gregory to exclude suffering
in the Godhead. That exclusion belongs to the editor’s explanation.
Gregory’s phrase describes a capacity, while the nailing in §20 of
the preceding oration supplies the event.

For a stronger case that Gregory has two natures in view, there is
his account of the names God and Father. In
[`oration-30` §8](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L941-L951)
Gregory calls the Son “διπλοῦς” (twofold) and speaks of “αἱ φύσεις”
(the natures) in explaining how the names are distinguished. The
change of voice comes with “Παύλου λέγοντος ἄκουσον” (hear Paul speaking).
The words about God and Father that follow are Paul’s. Gregory himself
has supplied the language of twofoldness and natures, and he goes on
to locate the oneness of the two in their coming together. A reader
could infer two natures from that argument. The contrast of high and
low alone gives a rule for attributing sayings, whereas Chalcedon’s
*ἐν δύο φύσεσιν* supplies the number and the noun together. This
comparison establishes no borrowing.

### What would the stronger reading change?

Suppose a reader P goes so far as to grant explicitly that the two
verbs have one subject. P takes the nailing as human crucifixion of
the Word and the restoring act as divine. Since the
[vocabulary](../../casaubon/corpus.py#L22-L50) has
no predicate for restoring, `god(word)` expresses P’s judgment about
the agent alone. Neither reader key supplies a document or a grant.

In this hypothetical dialogue P begins without documents, prior grants
or lexical choices. Each `+` shows the verdict before commitment. Between
`push` and `pop` P tries the further inference from §8. C then reads
Chalcedon independently.

```dialogue
P + crucified(word,human)  # OPEN
P + god(word)              # OPEN
P + count(subjects,one)    # OPEN
P ? suffered(word,human)   # SUPPORTED
P ? count(natures,two)     # OPEN
P ? count(natures,one)     # OPEN
push
P + count(natures,two)     # OPEN
P ? count(natures,one)     # OPPOSED
pop
P ? count(natures,one)     # OPEN
C uses 451
C ? count(natures,two)     # SUPPORTED
C ? count(natures,one)     # OPPOSED
```

The [`cross` rule](../../casaubon/corpus.py#L72-L73) takes P from
crucifixion to suffering in the human respect. Neither count of natures
follows. The evidence for one subject remains in place throughout, yet
one nature meets opposition only while P grants the proposed count
from §8. P’s `OPEN` concerns this fragment alone. C’s count of two natures
comes by direct grant, the result certified by [Answer 37](../../agda/Sessions.agda#L533-L549)
for line 4 of the canonical exchange.

### Does the Word suffer in the divine respect?

P can already identify the sufferer as God and locate the suffering
in his humanity. Taken together, `god(word)` and `suffered(word,human)`
go that far with Mason. They leave room, however, for a reader who
takes the adjective attached to *θεῷ* to specify the respect as well
as the bearer. P has supplied no denial of suffering in the divine
respect, whereas C has one directly from [`451`, Definition, exclusions](../../sources/05-chalcedon/case.json#L8-L10).

In the continuation P tries that rival reading of the suffering on
the tree. C retains `451` privately.

```dialogue
P ? suffered(word,divine)    # OPEN
C ? suffered(word,divine)    # OPPOSED
push
P + suffered(word,divine)    # OPEN
P ? suffered(word,divine)    # SUPPORTED
P ? count(natures,two)       # OPEN
P&C ? suffered(word,divine)  # BOTH
pop
P ? suffered(word,divine)    # OPEN
P&C ? suffered(word,divine)  # OPPOSED
```

Even attributing suffering in both respects leaves P’s count open.
What changes is the answer the two readers can give together. Pooling
brings P’s hypothetical affirmation and C’s signed denial into a single
argument, so `BOTH` records their conflict. Comparing their separate
conclusions would find neither sign in common. Once `pop` withdraws the
affirmation, P’s question is open again and C’s denial determines the
pooled answer.

The checked-in certificates cover the canonical exchange. For the
two Gregory blocks the [dialogue emitter](../dialogues/README.md#produce-and-verify-proofs)
produces 19 judgments for a separate Agda check. The two derivations
behind the pooled `BOTH` depend on different sources, P’s local premise
and C’s document. For P’s `OPEN` after discharge the certificate rules
out derivations of either sign in P’s restored context. Would the
pooled verdict reveal it if P already shared C’s denial?

### Texts and references

The XML headers give *De Filio (Orat. 29)* under Gregory of Nazianzus
and *De Filio (Orat. 30)* under Gregorius Nazianzenus. The dates
refer to Arthur James Mason’s print edition (1899) and Leipzig’s
electronic publication (2014). The speeches remain undated here. The
short Greek excerpts retain the XML wording. The §1 continuation joins
the text across the notes and page break with a single space.
English renderings here are tentative local glosses.
The [reader guide](../../sources/_texts/first1k/README.md)
documents Open Greek and Latin’s First1KGreek editions of
[29](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml)
and [30](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg010/tlg2022.tlg010.1st1K-grc1.xml)
under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

```sh
python3.12 -B -m casaubon.patristics oration-29 20
python3.12 -B -m casaubon.patristics oration-29 18
python3.12 -B -m casaubon.patristics oration-30 1
python3.12 -B -m casaubon.patristics oration-30 8
```

## Mason control · Who holds both signs?

Mason gives us a way to locate the disagreement more precisely.
In a fresh hypothetical exchange P retains the three starting grants
and C again takes `451` privately. This time P also adopts the exclusion
in [Mason’s commentary](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
on `oration-30` §1. Gregory names the sufferer. The added denial
expresses Mason’s judgment that he did not suffer in the Godhead.

```dialogue
P + crucified(word,human)    # OPEN
P + god(word)                # OPEN
P + count(subjects,one)      # OPEN
C uses 451
P + !suffered(word,divine)   # OPEN
P ? suffered(word,divine)    # OPPOSED
P&C ? suffered(word,divine)  # OPPOSED
push
P + suffered(word,divine)    # OPPOSED BOTH
P ? suffered(word,divine)    # BOTH
P ? count(natures,two)       # OPEN
P&C ? suffered(word,divine)  # BOTH
pop
P ? suffered(word,divine)    # OPPOSED
P&C ? suffered(word,divine)  # OPPOSED
```

The pooled answer follows exactly the same course in both trials,
from `OPPOSED` to `BOTH` and back to `OPPOSED`. The difference appears
in the two answers on the line where P commits to the affirmation.
It already meets opposition from P’s own denial. As soon as P commits,
the interpreter reports `BOTH` automatically, before P asks again.
Discharging the affirmation leaves P’s denial in place. The count of
two natures remains `OPEN` for P in this fragment.

Only in the first trial does the conflict require pooling. At all three
stages a comparison of the speakers’ separate conclusions finds neither
sign of divine suffering in common in the first trial and only the
denial in this control. C never shares P’s temporary affirmation. The
same distinction matters when we return to Vincent. If Chalcedon supplies
a premise, a pooled answer alone cannot tell us whether Vincent
supplies it too.

## Ask the same question twice

What can each reader establish independently? V for Vincent and C for
Chalcedon accept the full mappings. Asked first about change and then
about its denial, both hypothetical readers oppose the affirmation and
support the denial. Those matching answers conceal the difference in
scope. A third reader, Trial, keeps only `union` and `!fusion`. For
Trial both `changed` and its signed denial `!changed` remain `OPEN`.
In each passage the denial of change rests on a separate expression.

Division brings out the difference between affirming a union and
specifying what that union excludes. The [rule for `united`](../../casaubon/corpus.py#L74-L75)
reads “one nature” weakly as union without fusion or division. V and C
agree on the union and on the rejection of fusion. If that agreement
sufficed, both could answer the question alike. Only C has the third
premise, `!divided`, supplied by *ἀδιαιρέτως*.

V also lacks the count of two natures. Which omission explains the
difference? Adding the count alone leaves `united` open. When V
returns to the original grants and adds only the denial of division,
`united` follows while the count stays open. Neither `!changed` nor
`!separated` is required. The missing premise tells us nothing about
whether Vincent accepted division.

The count does decide one of C’s other two readings of “one nature”.
Given two natures, the [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes `count(natures,one)` without disturbing the count of one
subject. The fusion reading also meets opposition, this time because
the confession denies fusion directly. Across the three readings C
has changed only the question.

### Reproduction

From the repository root, `python3.12 -B -m casaubon catalog --case 05`
lists the two passages and `python3.12 -B -m unittest tests.test_foundations_change`
checks the scope comparison. For the Gregory trial the two dialogue
blocks run in order in one file with `python3.12 -B dialogue.py`. The
Mason control runs in a fresh `python3.12 -B dialogue.py` session.
The canonical exchange runs with `python3.12 -B -m casaubon run 05`.

The following [dialogue](../dialogues/README.md) also starts in a fresh
`python3.12 -B dialogue.py` session without documents, commitments or
readings. V and C select private fragments. “One nature” is a trial
question in the [interpreter’s vocabulary](../../casaubon/dialogue.py#L43-L59).
Comments give expected answers. A `+` line reports the verdict before
commitment. Each `pop` restores V’s original grants.

```text
V uses Vincent14
V ? union                # SUPPORTED
V ? !fusion              # SUPPORTED
V ? !changed             # SUPPORTED
V ? count(natures,two)   # OPEN
V ? !divided             # OPEN
V ? !separated           # OPEN
V read nature union
V ? one nature           # OPEN

C uses 451
C ? union                # SUPPORTED
C ? !fusion              # SUPPORTED
C ? !changed             # SUPPORTED
C ? count(natures,two)   # SUPPORTED
C ? !divided             # SUPPORTED
C ? !separated           # SUPPORTED
C read nature union
C ? one nature           # SUPPORTED
C read nature number
C ? one nature           # OPPOSED
C read nature fusion
C ? one nature           # OPPOSED

# Hypothetical additions to Vincent, one at a time
push
V + count(natures,two)   # OPEN
V ? united               # OPEN
pop
push
V + !divided             # OPEN
V ? united               # SUPPORTED
V ? count(natures,two)   # OPEN
pop
V ? united               # OPEN

# Hypothetical narrower reading of Vincent, starting empty
Trial + union            # OPEN
Trial + !fusion          # OPEN
Trial ? !changed         # OPEN
```

These paired questions continue the same session.

| Move | Expected answer |
| --- | --- |
| `V ? changed` | `OPPOSED` |
| `V ? !changed` | `SUPPORTED` |
| `C ? changed` | `OPPOSED` |
| `C ? !changed` | `SUPPORTED` |
| `Trial ? changed` | `OPEN` |
| `Trial ? !changed` | `OPEN` |

The command `python3.12 -B dialogue.py --common Vincent14 451`
intersects the separate closures. Only `!changed`, `!fusion` and `union`
are common to both. The pooled query `V&C ? united` returns `SUPPORTED`
because it lets both readers draw on C’s denial of division.

## Return to the canonical exchange

In the [original transcript](../../sources/05-chalcedon/dialogue.txt)
the readers deliberately share `451`. By the time A asks `A ? changed`
on line 6, questions about the count and fusion have already been
answered. Does the order matter? Keeping only lines 2 and 6 gives
`use 451` followed by `A ? changed`. From a fresh session without
grants or readings the same shared document gives the same `OPPOSED`
answer. No prior count or denial of fusion is needed as a dialogue move.

The two parts of [answer 39](../../agda/Sessions.agda#L561-L569)
explain what that verdict certifies. While `proof-11` derives the
signed denial from `451`, `absent-10` maps any derivation of the
affirmation to the empty type. This second proof establishes constructive
negation of derivability. The denial itself has its own textual premise.

Lines 2 and 7 isolate division in a fresh session.

```text
use 451
A ? divided
```

Here too the shared `451` suffices. A’s `OPPOSED` for the affirmation
matches C’s `SUPPORTED` for the denial. In [Answer 40](../../agda/Sessions.agda#L571-L579),
`absent-12` rules out a derivation of division while `proof-13` draws
the denial directly from the Definition.

[Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes).
The expanded dialogue runs in Python, and the historical readings
remain editorial judgments. A reader who hears indivisibility in the
very word *union* has already made the judgment at issue. On the more
modest reading of Vincent’s clause, *non confundendo* takes us as far
as Chalcedon’s *ἀσυγχύτως*. To say that the natures are united without
division, the argument still needs what Chalcedon says in *ἀδιαιρέτως*.
