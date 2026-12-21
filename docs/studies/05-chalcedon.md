# Chalcedon · How far does “without confusion” take us?

Whose change does “without confusion” exclude? The refusal of confusion
alone settles no question of change. In Vincent it is *sui* (“of himself”)
that tells us who remains unchanged. In the Definition, change has its
own adverb. The shared denial `!changed` obscures this difference.

## Vincent14 · Who remains unchanged?

[vincent-union](../../sources/catalog.json#L285-L301) records Vincent of
Lérins, *Commonitorium*, **XIV, analogy of soul and flesh**. The catalog
credits [The Latin Library](https://thelatinlibrary.com/vicentius.html).

> Verbum Deus, absque ulla sui conversione, uniendo se homini, non confundendo, non imitando factus est homo, sed subsistendo

Local English gloss

> God the Word became human without any change of himself, uniting himself to humanity, without confusion or imitation, by subsisting.

The Word who became human (*factus est homo*) is the one who unites
himself to humanity (*uniendo se homini*). The reflexive *sui* in
*absque ulla sui conversione* limits the denial to that same Word.
*Non confundendo* describes how he unites
himself to humanity. Neither *non imitando* nor the analogy in the
locator supplies a count of natures.

The [three direct grants](../../sources/05-chalcedon/case.json#L28-L37)
render *uniendo se homini* as `union`, *non confundendo* as `!fusion`
and *absque ulla sui conversione* as `!changed`. The last choice works
if the question concerns the Word himself throughout. But the
[predicate](../../casaubon/corpus.py#L45) has no argument for who changes.
A [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
therefore withholds that grant while retaining Vincent’s qualification
in the gloss.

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

The adverbs qualify *γνωριζόμενον* (“Recognized”). In the
[case notes](../../sources/05-chalcedon/README.md#L3-L12), the two
natures retain their properties. Could Vincent’s words guarantee as
much? Only if we assume that the loss of a property by either nature
in the union would itself constitute a change in the Word.
Neither the refusal of confusion nor the count supplies that premise.

The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25) places
all five grants under **Definition, final confession**. Its `union` and
`count(subjects,one)` draw on the wider account of one Son and the union.
**Definition, exclusions** separately supplies `!suffered(word,divine)`.
Here the [Ephesus study](04-ephesus.md) offers a test of what the
notation preserves. Under `431`, the model derives `suffered(word,human)`
while the mapping grants `!suffered(word,divine)`. The subject stays
fixed as the respect varies. With `changed` there is no way to make
that comparison.

The [case’s link to the Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
differs from the catalog’s Greek source. Only local records were consulted.
External links give the recorded attributions.

## Can one denial answer both questions?

What could a reader infer from seeing only `OPPOSED` beside `changed`?
The [comparison of three readings of “one nature”](../research/observations.md#what-wording-would-distinguish-all-three-readings-for-vincent)
already shows why withholding Vincent’s denial leaves those answers
intact. Even a reader who asks about change directly still needs to know
which question the editor meant.

* **W** asks whether the Word himself undergoes conversion in becoming
  human. This takes *sui* seriously even where *factus est homo* affirms
  that he became human.
* **N** asks whether either nature loses its own properties in the union.
  This takes the [case note on retention](../../sources/05-chalcedon/README.md#L3-L12)
  as the force of *ἀτρέπτως*. The excerpt describes how the one confessed
  is recognized in two natures. It supplies no separate grammatical subject
  “each nature” for the adverb. The move to loss of properties is editorial.

These are two possible questions about the clauses, with no general
definition of change assumed. Each of the first two verdict columns uses
`changed` with its meaning fixed across the witnesses. W retains the
Latin denial and withholds the Greek one. N does the converse. Withholding
leaves the qualification in the gloss. All other grants of each **whole
document** stay fixed. The merged column forgets the distinction and
keeps each sign supplied at either scope. Its first two entries reproduce
the registered answers.

| Assignment | W | N | Merged |
| --- | --- | --- | --- |
| Vincent14 | OPPOSED | OPEN | OPPOSED |
| 451 | OPEN | OPPOSED | OPPOSED |
| Across scopes | OPPOSED | SUPPORTED | BOTH |
| Within W | BOTH | OPEN | BOTH |

The last two rows are stress tests. Both start from Vincent’s three
grants, with the denial read at W. The first adds an affirmation at N,
the second at W. Only the second puts opposing signs on the same
question. The merged grants are literally identical, so even their full
closures agree. Neither affirmation is attributed to Vincent. This is
a test of erasing scope within an assignment. No alternative readings
or speakers have been pooled.

A serious rival reads *ἀτρέπτως* of the one recognized and identifies
his remaining unchanged with the Word’s freedom from conversion. On
that reading both registered denials can answer W. The question about
retention still needs a further judgment. Inferring a denial at N from
the denial at W assumes that any such loss would count as conversion
of the Word. The reverse inference needs the converse assumption.
Neither direction is a registered rule. The Latin restriction
survives in either reading.
What changes is whether the Greek adverb answers W directly or supports
the case note’s claim about the natures.

### What survives the loss of scope?

The collision is an instance of the [exact presentation bound](../../agda/Manifestation.agda#L28-L42).
Take an assignment as the origin and a question about a particular scope
as the context. Equal reports must give equal answers in every context.
Conversely, on a finite family, if every pair with equal reports agrees
on every requested answer, any representative gives a well-defined
decoder. Thus a single verdict can serve both questions **verbatim**
exactly when their sign sets agree in every admissible assignment.
For arbitrary decoding the weaker condition above suffices. The first
two rows violate even that condition for the merged verdict alone.
Document keys or glosses would give the decoder additional information.

More generally, for any number of scopes let P index those with an
affirmation and D those with a denial. Merging gives `BOTH` exactly
when P and D are both nonempty. A clash at a single scope requires
their intersection to be nonempty. This explains why the last two
rows need different answers to “is there a clash?” even though all
subsequent additions of the same unscoped grants leave them indistinguishable
by [contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling).

There is a second limit even before merging. Neither sign of `changed`
or `separated` occurs in a [rule premise or conclusion](../../casaubon/corpus.py#L64-L101).
For any set of such isolated signs, closing the remaining grants and
restoring just the isolated grants gives the full closure. Every rule
sees exactly the same premises at each round and can add only other
signs. This explains both the [unchanged phrase answers](../research/error-correction.md#what-does-one-latin-clause-contribute)
and the silence of the separation qualification in the union test below,
even with arbitrary common additions. It fails for `!divided`. Removing
just that grant from `451` takes `united` from `SUPPORTED` to `OPEN`.
These arguments apply to the chosen observations and rules. The Agda
bound proves the necessary condition for exact reporting. It selects
no reading of either passage.

The [offline test](../../tests/test_foundations_change.py) uses
[`assess`](../../casaubon/observations.py) on complete assignments,
checks the rule vocabulary and replays the original exchange and its
reduction. It runs with `python3.12 -B -m unittest tests.test_foundations_change`.

## Does Gregory count natures when he pairs predicates?

Who acts on the tree? In [`oration-29` §20](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2324-L2326)
Gregory of Nazianzus says of the Son “προσπήγνυται” (he is nailed fast),
then “ἀλλὰ τῷ ξύλῳ τῆς ζωῆς ἀποκαθίστησιν” (but by the tree of life
he restores). The Son suffers on the tree and acts through the tree
of life. The verb changes from passive to active without a change of
subject.

How does he distribute the predicates? In [`oration-29` §18](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2047-L2049)
Gregory answers the objections he has invited his interlocutor to list.
He assigns the higher sayings “τῇ θεότητι” (to the Godhead) and the
lower “τῷ συνθέτῳ” (to the composite). The second term matters. It
names the incarnate bearer of the suffering where a reader expecting
two parallel labels might supply “humanity”.

In [`oration-30` §1](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L118)
Gregory recalls assigning the lower sayings “τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ”
(to the new Adam for our sake). The sentence continues across the
[page break](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L160)
with “καὶ θεῷ παθητῷ κατὰ τῆς ἁμαρτίας” (and to God capable of suffering
against sin). The adjective *παθητῷ* agrees with *θεῷ*. Does naming
God as the one capable of suffering also tell us in what respect he suffers?

[Mason’s note](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
answers that the divine person suffered by virtue of the nature he
assumed. Mason takes Gregory to exclude suffering in the Godhead.
That exclusion belongs to the editor’s explanation. Gregory’s phrase
describes a capacity. The nailing in §20 of the preceding oration
supplies the event.

Does the distinction nevertheless presuppose two natures? In
[`oration-30` §8](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L941-L951)
Gregory calls the Son “διπλοῦς” (twofold) and speaks of “αἱ φύσεις”
(the natures) in explaining how the names are distinguished. These are
Gregory’s words. “Παύλου λέγοντος ἄκουσον” (hear Paul speaking)
introduces Paul’s words about God and Father. Gregory then locates the
oneness of the two in their coming together. A reader could infer two natures
from that argument. The contrast of high and low alone gives a rule
for attributing sayings. Chalcedon’s *ἐν δύο φύσεσιν* supplies the
number and the noun together. This comparison establishes no borrowing.

### What would the stronger reading change?

In a fresh `python3.12 -B dialogue.py` session P tries a hypothetical
reading with no documents, prior grants or lexical choices. P takes
the nailing as human crucifixion of the Word and the restoring act as
divine, granting even an explicit count of one subject. The
[vocabulary](../../casaubon/corpus.py#L22-L50) has no predicate for
restoring. `god(word)` expresses P’s judgment about the agent alone.
Neither reader key supplies a document or a grant.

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

The [`cross` rule](../../casaubon/corpus.py#L72-L73) yields suffering
in the human respect. Neither nature count follows. Only while P adds
the proposed count from §8 does one nature meet opposition. Each `+`
shows the verdict before commitment. C independently has the count
by direct grant. [Answer 37](../../agda/Sessions.agda#L533-L549)
certifies that result for line 4 of the canonical exchange. P’s
`OPEN` concerns this fragment alone.

### Does the Word suffer in the divine respect?

P’s `god(word)` and `suffered(word,human)` together identify the sufferer
as God while locating the suffering in his humanity. This much fits
Mason’s reading. P has supplied no denial of suffering in the divine
respect. C has one directly from [`451`, Definition, exclusions](../../sources/05-chalcedon/case.json#L8-L10).

A rival reading takes the adjective attached to *θεῷ* to specify the
respect as well as the bearer. Continuing the same session, P tries
that extra premise for the suffering on the tree. C retains `451` privately.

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
The pooled question brings P’s hypothetical affirmation together with
C’s signed denial. `BOTH` records their conflict. A comparison of their
separate conclusions would find neither sign in common. After `pop`,
P’s question is open again and C’s denial still determines the pooled
answer.

The checked-in certificates cover the canonical exchange. With both
Gregory blocks in order in one file, the [dialogue emitter](../dialogues/README.md#produce-and-verify-proofs)
produces 19 judgments for a separate Agda check. For the pooled
`BOTH`, the two derivations use P’s local premise and C’s document.
For P’s `OPEN` after discharge, the certificate rules out derivations
of either sign in P’s restored context.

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

Would the pooled answer change if P already denied suffering in the
Godhead? In a fresh `python3.12 -B dialogue.py` session this hypothetical
control repeats P’s three grants and C’s private choice of `451`.
P adds one local denial drawn from [Mason’s commentary](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
on `oration-30` §1. Gregory’s wording names the sufferer. The exclusion
is Mason’s reading of the respect in which he suffered.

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

The two answers on the same line locate the conflict. P faces
`OPPOSED` before committing. The interpreter then reports `BOTH`
automatically, even before P asks again. Discharging the affirmation
leaves P’s denial in place. The count of two natures remains `OPEN`
for P in this fragment.

In both trials the pool moves from `OPPOSED` to `BOTH` and back to
`OPPOSED`. Only in the first trial does the conflict require pooling.
Comparing the speakers’ separate conclusions at all three stages gives
neither sign of divine suffering in common in the first trial and only
the denial in this control. C never shares P’s temporary affirmation.

## Ask the same question twice

Two hypothetical readers, V for Vincent and C for Chalcedon, accept
the full mappings. A third, Trial, isolates the disputed step. With just
`union` and `!fusion`, both `changed` and its signed denial `!changed`
remain `OPEN`. V and C both oppose the
affirmation and support the denial. The identical verdicts conceal
the difference in scope. An `OPEN` answer means neither sign follows
in the selected fragment under these rules.

Division provides a second test. The [rule for `united`](../../casaubon/corpus.py#L74-L75)
reads “one nature” weakly as union without fusion or division.
Only C has the third premise, `!divided`. Adding two natures to V leaves
the gap intact. Adding just the denial of division closes it while
leaving the count open. Neither `!changed` nor `!separated` is required.
The gap tells us nothing about whether Vincent accepted division.

C’s other two readings of “one nature” both meet opposition. The
[exact count rule](../../casaubon/corpus.py#L94-L101) excludes
`count(natures,one)` given two natures. Counting one subject poses no
conflict. The fusion reading meets a direct denial. Only the question
changes across these three readings.

### Reproduction

From the repository root, `python3.12 -B -m casaubon catalog --case 05`
lists the two passages. The following [dialogue](../dialogues/README.md)
runs in a fresh `python3.12 -B dialogue.py` session without documents,
commitments or readings. V and C select private fragments. “One nature”
is a trial question in the [interpreter’s vocabulary](../../casaubon/dialogue.py#L43-L59).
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
intersects the separate closures, yielding just `!changed`, `!fusion`
and `union`. A pooled query `V&C ? united` returns `SUPPORTED` because
C supplies the missing premise.

## Return to the canonical exchange

The [original transcript](../../sources/05-chalcedon/dialogue.txt)
runs with `python3.12 -B -m casaubon run 05`. Its line 6 asks
`A ? changed`. In [answer 39](../../agda/Sessions.agda#L561-L569),
`proof-11` derives the denial from `451`. A separate proof, `absent-10`,
maps any derivation of the affirmation to the empty type. This is
constructive negation of derivability.

Keeping only lines 2 and 6 gives `use 451` followed by `A ? changed`.
From a fresh session without grants or readings, the same shared
document gives the same `OPPOSED` answer. No prior count or denial
of fusion is needed as a dialogue move.

Lines 2 and 7 isolate division in a fresh session.

```text
use 451
A ? divided
```

Here `451` is shared. The affirmation is `OPPOSED`, matching C’s
`SUPPORTED` for the denial. [Answer 40](../../agda/Sessions.agda#L571-L579)
pairs `absent-12` with `proof-13` in the same way.
[Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes).
The expanded dialogue runs in Python. Its historical readings remain
editorial judgments.
