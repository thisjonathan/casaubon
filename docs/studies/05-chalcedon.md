# Chalcedon · How far does “without confusion” take us?

When Vincent of Lérins says that the Word united himself to humanity
“without confusion”, has he also excluded division? A reader might
hear indivisibility in the word *union* itself. Yet the Definition of
Chalcedon, having refused confusion, goes on to say *ἀδιαιρέτως*.
What work does that further adverb do?

On the reading examined here, Vincent and Chalcedon agree in rejecting
fusion. Even if we lend Vincent the council’s count of two natures,
we still have to ask whether the union excludes division. Chalcedon
answers that question in *ἀδιαιρέτως*. The reason for attending so
closely to a single adverb emerges from Vincent’s own account of
change.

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
the reflexive *sui* (“of himself”) limits the denial of change to the Word,
whereas *non confundendo* tells us how he unites himself to humanity. The
refusal of confusion alone settles no question of change. Neither
*non imitando* nor the analogy named in the locator supplies a count
of natures.

Casaubon calls the premises an editor draws from a passage *grants*.
In Vincent’s [three direct grants](../../sources/05-chalcedon/case.json#L28-L37),
*uniendo se homini* supplies `union` and *non confundendo* supplies
`!fusion`, where `!` marks an explicit denial.

The difficulty lies in the third grant. So long as we are asking about
the Word himself, `!changed` can stand for *absque ulla sui conversione*.
But the [predicate](../../casaubon/corpus.py#L45) has no argument for
who changes. A [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
therefore keeps the qualification in the gloss and withholds the grant.
On neither reading does the denial of confusion do duty as a denial
of division.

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

The numeral belongs with *φύσεσιν*, while all four adverbs qualify
*γνωριζόμενον* (“Recognized”). Counting two natures
alone leaves the manner of their union unspecified. In the very
confession that distinguishes them, *ἀσυγχύτως* answers to Vincent’s
*non confundendo* and *ἀδιαιρέτως* excludes division.

The two apparent agreements in the table differ in kind. Both
readings deny fusion, but the shared sign `!changed` conceals a
question about what *ἀτρέπτως* excludes. According to the
[case notes](../../sources/05-chalcedon/README.md#L3-L12), the two
natures retain their properties. Vincent’s assurance about the Word
would guarantee as much only if a loss of properties by either nature
in the union would itself constitute a change in the Word. Neither
the count nor the refusal of confusion supplies that premise.

The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25)
records all five grants under **Definition, final confession** and
draws `union` and `count(subjects,one)` from the fuller account of the
union and the one Son. A further denial, `!suffered(word,divine)`,
comes separately from **Definition, exclusions**.

The notation for suffering brings out what `changed` leaves implicit.
In the [Ephesus study](04-ephesus.md), for example, the model derives
`suffered(word,human)` under `431` while the mapping grants
`!suffered(word,divine)`. We can see at a glance whose suffering is
in question and in what respect it is affirmed or denied. With
`changed` we have to recover those distinctions from the text.

The [case’s link to the Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
differs from the catalog’s Greek source. Only local records were consulted,
so the external links serve here to identify the recorded attributions.

### How much agreement depends on the count?

If we retain only one subject and two natures, we can already rule out
two subjects and one nature. The [counting rules](../../casaubon/corpus.py#L94-L101)
exclude competing numbers on the same axis. They leave even the bare
affirmation of union undecided, along with fusion, change, division and
separation. Neither sign of any of these claims follows in this fragment.
To derive `united`, the editor’s weak reading of “one nature”, we need
union together with the denials of fusion and division. A reader who
takes the one Son to guarantee indivisibility would supply a further
inference precisely where the confession gives us *ἀδιαιρέτως*.

Why, then, does so much agreement depend on a numeral? Consider the
fourteen direct grants of the whole Definition mapping, including the
exclusion about suffering. Could we leave any one of them to inference?
The [least basis argument](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable)
has a particularly simple application here. None of the fourteen occurs
as the conclusion of any registered rule. Withholding one always costs
Chalcedon at least that conclusion, even if no other witness shares it.

To see which agreements depend on each grant, we can ask first
what both readers can establish separately and then what they can
establish from premises both grant directly. The second test
restricts inference to the intersection of the two records.
Pooling would allow a premise from either. Across the other 21 witnesses,
the [comparison](../../tests/test_warrant_warrant_451.py) starts with
67 agreements by the first test and 61 by the second, counting each
affirmation or denial once per partner.

Withholding the Word’s divinity affects the most partners, eight on
separate proofs and seven on shared premises. But the largest loss of
signed conclusions comes from withholding **one subject**. Each of five
partners loses agreement on one subject and on the exclusion of both
two and three subjects, giving fifteen losses by either test. The same
arithmetic gives six losses with two partners for **two natures**.
The size of the loss reflects how many rival numbers the editor records.
It gives the numeral no greater force over the manner of union.

### When can the proof change while the answer stands?

The child’s human birth makes the difference between the tests especially
clear. Withholding it costs five partners an agreement on separate proofs,
but only Ephesus (`431`) loses anything on shared premises. In
[Cyril II, union and birth](../../sources/04-ephesus/case.json#L7-L14)
the editor records both the child’s birth and the identity of the child
with the Word. From those same premises in the Chalcedon mapping,
the editor attributes the human birth to the Word. Given his divinity, the
[title rule](../../casaubon/corpus.py#L68-L78) then licenses *Theotokos*.
Withholding the child’s birth thus removes three agreements with
Ephesus at once, the two birth claims and the title.

By contrast, the [1994 declaration, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L49)
grants the Word’s human birth directly. Try recording that conclusion
as an extra premise for Chalcedon too. When we erase the extra entry,
everything each witness could establish separately still follows.
With Ephesus the shared proof also survives. With `1994` the readers
still share the Word’s divinity, but their common premises now yield
neither his human birth nor the title. The declaration grants the title
directly too, while Chalcedon has to infer it.

This trial changes only the editor’s record. It illustrates the
[comparison theorem](../research/theory.md#when-is-a-particular-comparison-safe)
by asking whether the grounds for a conclusion survive alongside it.
Even when two records share the very same premise, as Vincent and
Chalcedon seem to do about change, we still have to establish whether
they answer the same question.

## Can one denial answer both questions?

Withholding Vincent’s denial of change leaves the answers to all
[three readings of “one nature”](../research/observations.md#what-wording-would-distinguish-all-three-readings-for-vincent)
intact. Asking directly about change might seem a better way to recover
the editor’s meaning. Yet `OPPOSED` beside `changed` tells us only that
the denial follows and the affirmation does not. The editor might
have had either of two questions in mind.

* **W** asks whether the Word himself undergoes conversion in becoming
  human. The force of *sui* survives the affirmation in *factus est homo*
  that he became human.
* **N** asks whether either nature loses its own properties in the union.
  On this reading *ἀτρέπτως* bears the sense given in the
  [case note on retention](../../sources/05-chalcedon/README.md#L3-L12).
  The excerpt describes how the one confessed is recognized in two
  natures, with no separate grammatical subject “each nature” for the
  adverb. The move to loss of properties is editorial.

Neither question presupposes a general definition of change. Each of
the first two verdict columns holds the meaning of `changed` fixed
across both witnesses. At W we retain the Latin denial and withhold
the Greek one, while at N we do the reverse. A qualification withheld as a grant
remains in the gloss, and all other grants of each **whole document**
stay fixed. Where neither sign follows from the selected fragment
under these rules, the answer is `OPEN`. The merged column keeps
every sign supplied at either scope but discards the distinction
between the questions.

| Assignment | W | N | Merged |
| --- | --- | --- | --- |
| Vincent14 | OPPOSED | OPEN | OPPOSED |
| 451 | OPEN | OPPOSED | OPPOSED |
| Across scopes | OPPOSED | SUPPORTED | BOTH |
| Within W | BOTH | OPEN | BOTH |

The first two entries in the merged column reproduce the registered
answers. Only when we read across the rows do we see how little
those identical verdicts establish. Vincent denies conversion of the
Word, while Chalcedon on this reading denies the loss of a nature’s
properties.

Erasing scope can just as easily give the appearance of a clash.
The last two rows both start with Vincent’s three grants, taking his
denial at W. In the third row a hypothetical reader affirms a loss
of properties at N, leaving the denial at W unchallenged. Only in the
fourth does the reader affirm the very conversion denied at W.
Neither affirmation is attributed to Vincent.

Once we erase scope within each hypothetical assignment, the grants
are identical. So are their closures, the full sets of signed
consequences. No speakers or alternative readings have been pooled.

There is a good grammatical objection to the second row. Since
*ἀτρέπτως* qualifies the recognition of the one confessed, a reader
may take his remaining unchanged to mean the Word’s freedom from
conversion. Both registered denials can then answer W. The restriction
in *sui* survives either reading of the Greek. To pass from a denial
at W to one at N we would still have to assume that any such loss of
properties counts as conversion of the Word. The reverse inference
needs the converse assumption. Neither direction is a registered rule.

### What survives the loss of scope?

The first two rows illustrate the [exact presentation bound](../../agda/Manifestation.agda#L28-L42).
Here an assignment is the origin, and a question at a particular
scope is the context. If we can recover the answer in every context
from a report, two assignments that give the same report must agree
in every context. On a finite family the converse holds too. When all
assignments giving the same report agree on every requested answer,
any one of them can serve as representative. Its answers define a
decoder for that report.

A single verdict answers both questions **verbatim** exactly when
their sign sets agree in every admissible assignment.
Allowing the decoder to give different answers to different questions
weakens the requirement, but the merged verdict still fails it. Given
`OPPOSED`, how could the decoder know whether to return `OPPOSED` or
`OPEN` for W? A document key or a gloss would give it more to go on.

The last two rows pose a different problem. For any number of scopes,
let P index those with an affirmation and D those with a denial.
Merging gives `BOTH` exactly when P and D are both nonempty. For a
clash at a single scope, their intersection must be nonempty. Only
the fourth row meets that test. Yet by
[contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
adding the same unscoped grants to both rows can never recover their
different answers to “is there a clash?”

Why did withholding the denial of change leave all three readings
unaffected in the first place? Neither sign of `changed` or `separated`
occurs in a [rule premise or conclusion](../../casaubon/corpus.py#L64-L101).
If we set aside any collection of such isolated signs, every rule
still sees the same premises at each round and can add only signs
outside that collection. We therefore recover the full closure by
closing the remaining grants and restoring just the isolated grants.
The argument explains both the [unchanged phrase answers](../research/error-correction.md#what-does-one-latin-clause-contribute)
and why the denial of separation makes no difference to the union
test below, even with arbitrary common additions.

Division marks the limit of that argument. Removing just `!divided`
from `451` takes `united` from `SUPPORTED` to `OPEN` because the rule
for this reading of union requires the denial. The difference depends
on the chosen rules and observations. The Agda
bound establishes the necessary condition for exact reporting without
selecting a reading of either passage.

The [offline test](../../tests/test_foundations_change.py) compares
complete assignments with [`assess`](../../casaubon/observations.py),
checks the rule vocabulary and replays the original exchange and its
reduction.

Chalcedon gives us the count and the qualifications side by side.
Although the number of natures does not specify the manner of
their union, might we arrive at the count from the way a writer
distinguishes what is said of the same Son in different respects?

## Does Gregory count natures when he pairs predicates?

Who acts on the tree? In [`oration-29` §20](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2324-L2326)
Gregory of Nazianzus says of the Son “προσπήγνυται” (he is nailed fast),
then “ἀλλὰ τῷ ξύλῳ τῆς ζωῆς ἀποκαθίστησιν” (but by the tree of life
he restores). The turn from passive to active leaves the subject
unchanged. The Son who suffers on the tree acts through the tree of
life.

If the pair suggests a count of two natures, Gregory’s own way of
distributing the predicates gives us pause. In [`oration-29` §18](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2047-L2049)
he answers the objections he has invited his interlocutor to list,
assigning the higher sayings “τῇ θεότητι” (to the Godhead) and the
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
distinguishes the bearer from the respect. On Mason’s account the
divine person suffered by virtue of the nature he assumed, and Gregory
would exclude suffering in the Godhead. That exclusion belongs to the
editor’s explanation. Gregory’s adjective describes a capacity to
suffer, while the nailing in §20 of the preceding oration supplies
the event.

The stronger case for a count comes from Gregory’s discussion of
the names God and Father. In
[`oration-30` §8](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L941-L951)
he calls the Son “διπλοῦς” (twofold) and speaks of “αἱ φύσεις”
(the natures) as he explains how the names are distinguished. With
“Παύλου λέγοντος ἄκουσον” (hear Paul speaking) the voice changes.
The words about God and Father that follow are Paul’s.

It is Gregory, however, who supplies the language of twofoldness and
natures and goes on to locate the oneness of the two in their coming
together. From that argument a reader could infer two natures. The
contrast of high and low alone gives a rule for attributing sayings,
whereas Chalcedon’s *ἐν δύο φύσεσιν* supplies the number and the noun
together. The comparison establishes no borrowing.

### What would the stronger reading change?

Suppose a reader P explicitly grants that the two verbs have one
subject, taking the nailing as human crucifixion of the Word and the
restoring act as divine. Since the
[vocabulary](../../casaubon/corpus.py#L22-L50) has no predicate for
restoring, `god(word)` expresses P’s judgment about the agent alone.
Neither reader key supplies a document or a grant.

In this hypothetical dialogue P starts without documents, prior
grants or lexical choices. Each `+` shows the verdict before commitment.
Between `push` and `pop` P tries the further inference from §8, then
withdraws the proposed count. C reads Chalcedon independently.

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
crucifixion to suffering in the human respect, leaving both counts of
natures open. Although P grants one subject throughout, the claim of
one nature meets opposition only while P grants the proposed count
from §8. P’s `OPEN` concerns this fragment alone. C, by contrast,
receives the count of two natures directly from Chalcedon, as
[Answer 37](../../agda/Sessions.agda#L533-L549) certifies for line 4
of the canonical exchange.

### Does the Word suffer in the divine respect?

With `god(word)` and `suffered(word,human)`, P can go as far as Mason
in identifying the sufferer as God and locating the suffering in his
humanity. But a reader might take the adjective attached to *θεῷ* to
specify the respect as well as the bearer. P has yet to exclude
suffering in the divine respect, whereas C has a direct denial from
[`451`, Definition, exclusions](../../sources/05-chalcedon/case.json#L8-L10).

P now tries that rival reading of the suffering on the tree while
C retains `451` privately.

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
Only by pooling their premises can the readers obtain a verdict
of `BOTH` on divine suffering. P’s hypothetical affirmation and C’s
signed denial then enter a single argument. A comparison
of their separate conclusions would find neither sign in common.
Once `pop` withdraws the affirmation, P’s question is open again and
C’s denial determines the pooled answer.

The checked-in certificates cover the canonical exchange. For the
two Gregory blocks the [dialogue emitter](../dialogues/README.md#produce-and-verify-proofs)
produces 19 judgments for a separate Agda check. The two derivations
behind the pooled `BOTH` draw on different sources, P’s local premise
and C’s document. For P’s `OPEN` after discharge the certificate rules
out derivations of either sign in P’s restored context. How much of
that difference between the readers could we recover from the pooled
verdict alone?

### Texts and references

The XML headers give *De Filio (Orat. 29)* under Gregory of Nazianzus
and *De Filio (Orat. 30)* under Gregorius Nazianzenus. The dates in
those headers refer to Arthur James Mason’s print edition (1899) and Leipzig’s
electronic publication (2014). The speeches remain undated here.

The short Greek excerpts retain the XML wording, with a single space
joining the text across the notes and page break in the §1 continuation.
The English renderings are tentative local glosses.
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

Suppose P already shares C’s denial. In a fresh hypothetical exchange
P keeps the three starting grants and C again takes `451` privately.
This time P also adopts the exclusion in
[Mason’s commentary](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
on `oration-30` §1. Where Gregory names the sufferer, the added denial
expresses Mason’s judgment that the Son did not suffer in the Godhead.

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
C ? suffered(word,divine)    # OPPOSED
P&C ? suffered(word,divine)  # BOTH
P ? count(natures,two)       # OPEN
pop
P ? suffered(word,divine)    # OPPOSED
P&C ? suffered(word,divine)  # OPPOSED
```

The pooled answer runs from `OPPOSED` to `BOTH` and back to `OPPOSED`
in both trials. The difference shows up on the line where P commits
to the affirmation. This time P’s own denial already warrants
`OPPOSED`. Commitment brings an immediate second verdict, `BOTH`,
which the interpreter reports before P asks again. Discharging the
affirmation leaves P’s denial in place. The count of two natures
remains `OPEN` for P in this fragment.

Why, then, does the pooled proof still cite Chalcedon for the denial?
During the supposition P can point to two personal commitments, one
on each side of the question. C can point only to the Definition’s
exclusions. When the readers pool their premises, the
[interpreter](../../casaubon/dialogue.py#L113-L125) keeps one proof
per sign and considers documents first. Its citation of `451` tells
us where it found a denial. Only in the first trial would the clash
disappear if P had to argue alone.

Even the full set of pooled conclusions is identical across the two
trials at each stage. Since C already supplies the denial, P’s adoption
of Mason’s reading adds no new signed premise to the pool. By
[contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
giving both pools the same further premises can never distinguish them
by their verdicts. Comparing what the readers can establish separately
recovers the difference. In the first trial they have neither sign of
divine suffering in common at any stage. In the control they share the
denial throughout, even while P also affirms what C denies.

The same difficulty arises even when there is no clash. If Chalcedon
supplies a premise, a pooled answer alone cannot tell us whether
Vincent supplies it too.

The same caution applies within a single document. What does
Chalcedon share with [Nestorius](../../sources/04-ephesus/case.json)?
The [Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
excludes those who make the divinity of the Only-begotten passible.
Then the bishops speak in their own voice of the one Son as truly
God. Both statements matter to the comparison with Nestorius. A
reader citing the council’s judgment as a whole has warrant for
both, since the exclusions lead straight into the confession.
A reader citing only what the bishops say in the final formula
would have to explain how confessing divinity there excludes divine
suffering. Our rules supply no such inference. The need for two
citations thus depends on what the citation promises to show.

Vincent’s *non confundendo* qualifies his *uniendo se homini*.
Could a reader keep the qualification and still hear the affirmation
of union? The [three separate grants](../../tests/test_warrant_warrant_Vincent14.py)
give a precise limit to our answer. None follows from a rule and
together they trigger none. Consequently each of the 63 comparisons
obtained by withdrawing one grant and choosing one of 21 partners
gives exactly the same losses on common grounds as on independent
conclusions. Withholding union leaves Vincent with no agreement at
all with Cyril’s letter, Constantinople III or the declaration of
1994. Any recovery of union from the force of the Latin qualification
would have to enter through the reading of the sentence itself.

## Ask the same question twice

What can each reader establish independently? V accepts the full
mapping for Vincent and C the full mapping for Chalcedon. Asked first
about change and then about its denial, both hypothetical readers
oppose the affirmation and support the denial. Those matching answers
can conceal a difference of scope. A third reader, Trial,
keeps only `union` and `!fusion`. For Trial both `changed` and its signed
denial `!changed` remain `OPEN`. In each passage the denial of change
rests on a separate expression.

Does division likewise need a denial of its own? The
[rule for `united`](../../casaubon/corpus.py#L74-L75) reads “one nature”
weakly as union without fusion or division. V and C can both affirm
the union and reject fusion. Only C can also point to *ἀδιαιρέτως*
for the third premise, `!divided`.

V also lacks the count of two natures. If that omission explained
why C alone can establish `united`, lending V the count should suffice.
Yet `united` remains open.
When V returns to the original grants and adds only the denial of
division, `united` follows while the count stays open. Neither `!changed`
nor `!separated` is required. The absence of the decisive premise in
Vincent’s fragment tells us nothing about whether he accepted division.

The count does decide one of C’s other two readings of “one nature”.
Given two natures, the [exact count rule](../../casaubon/corpus.py#L94-L101)
excludes `count(natures,one)` without disturbing the count of one
subject. The fusion reading meets the same opposition on quite
different grounds, since the confession denies fusion directly.
Across the three readings C has changed only the question.

### Reproduction

From the repository root, `python3.12 -B -m casaubon catalog --case 05`
lists the two passages and `python3.12 -B -m unittest tests.test_foundations_change`
checks the scope comparison.

For the Gregory trial the two dialogue blocks run in order in one
file with `python3.12 -B dialogue.py`. The Mason control runs in a
fresh `python3.12 -B dialogue.py` session.
The canonical exchange runs with `python3.12 -B -m casaubon run 05`.

The following [dialogue](../dialogues/README.md) begins in another
fresh `python3.12 -B dialogue.py` session without documents, commitments
or readings. V and C select private fragments. “One nature” is a trial
question in the [interpreter’s vocabulary](../../casaubon/dialogue.py#L43-L59).
The comments give expected answers, with the verdict on each `+` line
taken before commitment. Each `pop` restores V’s original grants.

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
because C’s denial of division is available to the joint argument.

## Return to the canonical exchange

In the [original transcript](../../sources/05-chalcedon/dialogue.txt)
the readers deliberately share `451`. By the time A asks `A ? changed`
on line 6, the count and fusion have already come up. Does the answer
depend on those earlier questions? Keeping only lines 2 and 6 gives
`use 451` followed by `A ? changed`. Even in a fresh session
without grants or readings, the shared document yields `OPPOSED`.
Neither the count nor the denial of fusion has to be elicited first.

The two parts of [answer 39](../../agda/Sessions.agda#L561-L569)
show what the verdict certifies. While `proof-11` derives the signed
denial directly from `451`, `absent-10` maps any derivation of the affirmation
to the empty type. This second proof establishes constructive negation of
derivability. The denial itself has its own textual premise.

Lines 2 and 7 isolate division in a fresh session.

```text
use 451
A ? divided
```

Here too the shared `451` suffices. A’s `OPPOSED` for the affirmation
and C’s `SUPPORTED` for the denial express the same finding from
opposite sides. In [Answer 40](../../agda/Sessions.agda#L571-L579),
`absent-12` rules out a derivation of division while `proof-13` draws
the denial directly from the Definition.

[Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes).
The expanded dialogue runs in Python, and the historical readings
remain editorial judgments.

A reader who hears indivisibility in the very word *union* has
already excluded division on the strength of *uniendo se homini*.
On the more modest reading examined here, *non confundendo* takes us
as far as Chalcedon’s *ἀσυγχύτως*. To say that the natures are united
without division, we still need what Chalcedon says in *ἀδιαιρέτως*.
