# Chalcedon · How far does “without confusion” take us?

In his twenty-ninth oration Gregory of Nazianzus says that Christ
is nailed to a tree, yet by the tree of life he restores. Suppose
we call the suffering human and the act of restoration divine. What
would we lose if we gave the suffering to one subject and the
restoring to another?

We would still distinguish humanity from divinity. We would have
avoided **fusion**, the blending of the two that erases the
distinction. But we would have **divided** Christ where Gregory
keeps one subject for both verbs.

For Cyril of Alexandria, the identity of the sufferer determines
what we can say of God. The child born of Mary is the Word, the
divine Son. If the child suffered in the flesh, then the Word
suffered in the flesh. Cyril can name the sufferer as God and still
deny that he suffered in his divinity.

What entitles us to call the sufferings of the flesh the Word’s
own? Vincent of Lérins says that the Word united himself to humanity
“without confusion”. In their Definition of 451 the bishops at
Chalcedon also reject confusion and add *ἀδιαιρέτως*, without
division. Does Vincent already say as much in his verb for uniting?

On a more modest reading of Vincent’s verb, even lending him
Chalcedon’s count of two natures leaves division open. Gregory’s
sentence lets us ask the converse question. If we know that one
Son both suffers and restores, what grounds have we for counting
two natures?

## Vincent14 · Who remains unchanged?

[vincent-union](../../sources/catalog.json#L285-L301) records Vincent of
Lérins, *Commonitorium*, **XIV, analogy of soul and flesh**. The catalog
credits [The Latin Library](https://thelatinlibrary.com/vicentius.html).

> Verbum Deus, absque ulla sui conversione, uniendo se homini, non confundendo, non imitando factus est homo, sed subsistendo

Local English gloss

> God the Word became human without any change of himself, uniting himself to humanity, without confusion or imitation, by subsisting.

Twice the English gloss says *himself*. In *uniendo se homini*,
*se* points back to the Word. The very one who became human
(*factus est homo*) united himself to humanity. If that union
makes the sufferings of the flesh the Word’s own, we cannot give
the crucifixion that Gregory describes to someone else.

On this stronger reading the argument against division turns on
*uniendo se homini*. The qualification *non confundendo* rules out
a blending of humanity and divinity, but it leaves us to argue
from the nature of the union to the identity of the sufferer.
Neither *non imitando* nor the analogy named in the locator
supplies a count of natures.

Casaubon calls the premises an editor draws from a passage *grants*.
In Vincent’s [three direct grants](../../sources/05-chalcedon/case.json#L28-L37),
the editor takes *uniendo se homini* to affirm union (`union`) and
*non confundendo* to deny fusion (`!fusion`). The mark `!` signals
an explicit denial. On this more modest reading we have grounds
neither to affirm division nor to deny it.

The other *himself* tells us who remains unchanged. In
*absque ulla sui conversione* the reflexive *sui* (“of himself”)
limits the denial of change to the Word. We need this phrase
because *non confundendo* by itself settles no question of change.
The third grant, `!changed`, can stand for Vincent’s denial as long
as we keep the Word himself in view. Since the
[predicate](../../casaubon/corpus.py#L45) has no place to say who
changes, a [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
keeps the qualification in the gloss and withholds the grant. When
we turn to Chalcedon, we need to ask whose change the bishops
exclude.

## 451 · Count first, then read each adverb

[chalcedon-natures](../../sources/catalog.json#L156-L174) records the
Definition of Chalcedon, **Final confession, four adverbs**, from
[Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml).
The [case’s link to the Definition](https://www.papalencyclicals.net/councils/ecum04.htm)
differs from the catalog’s Greek source. Only local records were consulted,
so the external links serve here to identify the recorded attributions.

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

The numeral goes with *φύσεσιν*. All four adverbs qualify
*γνωριζόμενον* (“Recognized”). To see whom the bishops ask us to
recognize in two natures, we need the fuller confession of the one
Son. The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25)
draws `union` and `count(subjects,one)` from that account and records
them alongside the five grants in the table under **Definition, final confession**.

Why distinguish the first adverb from the third? In Gregory’s
account of the crucifixion, the one nailed to the tree also
restores by the tree of life. On our reading, *ἀσυγχύτως*, like Vincent’s
*non confundendo*, guards the distinction between the natures.
Someone who assigned the suffering to one subject and the restoring
to another could still insist on that distinction. It is
*ἀδιαιρέτως* that forbids dividing the Son in the very act of
distinguishing the natures.

The apparent agreement about change is less secure. Both records say
`!changed`, but the [case notes](../../sources/05-chalcedon/README.md#L3-L12)
read *ἀτρέπτως* as an assurance that the two natures retain their
properties. Vincent’s words would guarantee as much only if a loss
of properties by either nature in the union would itself constitute
a change in the Word. Neither the count nor the refusal of confusion
supplies that premise.

For suffering we can say exactly what the denial concerns.
Chalcedon’s `!suffered(word,divine)` comes separately from
**Definition, exclusions**. The [Ephesus study](04-ephesus.md)
shows why the last word of that denial matters. From Cyril’s
letter under `431` we derive `suffered(word,human)` alongside
the direct denial `!suffered(word,divine)`. The Word suffered
in his humanity, and the denial concerns his divinity. With `changed`
we have to recover both the subject and the respect from the text.

### How much agreement depends on the count?

The Definition of Chalcedon counts one subject, the Son, and two
natures, human and divine. How much of what the bishops say about
the union follows from those numbers alone?

The [counting rules](../../casaubon/corpus.py#L94-L101)
exclude rival numbers for the same thing. One subject rules out
two subjects, and two natures rule out one nature. With just those
counts, we can neither affirm nor deny union, fusion, change,
division, or separation. A reader who takes the one Son to guarantee
indivisibility supplies a further inference where the council gives
us *ἀδιαιρέτως*, without division.

Suppose we read “one nature” weakly, as a claim about how the
natures are united without specifying their number. For this
reading, called `united`, the editor requires union without fusion
or division. Even if we grant union and rule out fusion, neither
count rules out division.

Counts do carry considerable weight if we measure agreement by
the number of conclusions two witnesses share. To see why, we
withhold in turn each of the fourteen premises the editor draws
directly from the Definition. These *grants* include the denial
that the Son suffered in his divinity. None of the rules yields
any of the fourteen as its conclusion. Chalcedon therefore
always loses at least the grant itself, a simple instance of the
[least basis argument](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable).

How many agreements disappear with each grant? For each of the other
21 witnesses the [comparison](../../tests/test_warrant_warrant_451.py)
first counts the conclusions that Chalcedon and its partner can
each establish independently. We then count only what follows
from premises they both grant directly. Pooling would allow either
witness to supply a premise. Before any withdrawal the two comparisons
give 67 and 61 agreements respectively, counting each affirmation or
denial once per partner.

Withholding the claim that the Son is God affects the most
partners, eight on separate proofs and seven on shared premises.
But the largest loss of signed conclusions comes from withholding
**one subject**. With each of five partners, Chalcedon loses three agreements. It can no longer
affirm one subject, deny two, or deny three. That gives fifteen losses
by either test. Withholding **two natures** costs three agreements
with each of two partners, giving six losses.
The size of the loss reflects how many rival numbers the editor
records. It gives the numeral no greater force over the manner of
union.

### When can the proof change while the answer stands?

For the counts at Chalcedon we lost the same agreements whether
each witness argued independently or both had to reason from
shared premises. The two comparisons come apart over Mary’s title.
Two witnesses may call her Mother of God. Can they give the same
reason for doing so?

When we withhold the human birth of Mary’s child from Chalcedon,
we lose agreements with five partners on independent proofs.
On shared premises we lose agreements only with Ephesus (`431`).
What makes Ephesus different?

The record for Ephesus draws on Cyril of Alexandria’s second letter
to Nestorius. In [Cyril II, union and birth](../../sources/04-ephesus/case.json#L7-L14)
as in Chalcedon, Mary bore the child, and that child is the Word.
Both witnesses can therefore attribute human birth to the Word.
Since both also call him divine, the
[title rule](../../casaubon/corpus.py#L68-L78) gives Mary the title
*Theotokos*, Mother of God. When we withhold the child’s birth
from Chalcedon, we lose three agreements with Ephesus, the two birth
claims and the title.

By contrast, the Catholic–Assyrian [1994 declaration, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L49)
grants the Word’s human birth and the title directly. The local
record lacks the premises about Mary’s child from which Chalcedon
derives the Word’s birth. Could we give the two witnesses a
common argument for the title without changing either answer?

We restore the premise about Mary’s child and add the Word’s
human birth to Chalcedon’s record as a direct grant. Now
Chalcedon and `1994` can start from that birth
and the Word’s divinity to establish the title on shared grounds.
If we erase the extra entry, they still share the Word’s divinity,
which by itself establishes neither his birth nor the title.
Both retain all their independent conclusions, and Chalcedon still
shares the proof with Ephesus.

The title survives the loss of the shared argument for it, an
instance of the [comparison theorem](../research/theory.md#when-is-a-particular-comparison-safe).
We can tell what Chalcedon and the declaration agree about because
the birth claim names the Word and specifies his humanity. The
qualification survives the change of name from Mary’s child to the
Word, just as *in the flesh* survives when Cyril attributes the
child’s suffering to the Word.

Vincent and Chalcedon pose a harder question. Can we tell whether
they agree about change when the claim leaves out even the name
of the one said to be unchanged?

## Can one denial answer both questions?

We use `!changed` for two denials of change in the union of
humanity and divinity. Vincent of Lérins and the bishops at
Chalcedon may be answering different questions.

* **W** asks whether the Word himself undergoes conversion in becoming
  human. In Vincent’s Latin, *sui* limits the denial to the Word
  himself, the very one who became human (*factus est homo*).
* **N** asks whether either nature loses its own properties in the union.
  We read Chalcedon’s *ἀτρέπτως*, without change, in the sense given in the
  [case note on retention](../../sources/05-chalcedon/README.md#L3-L12).
  The excerpt describes how the one confessed is recognized in two
  natures, with no separate grammatical subject “each nature” for the
  adverb. The move to loss of properties is editorial.

For this comparison we grant only the Latin denial for W and
only the Greek for N. We assume no general definition of change.
We keep both glosses and all other grants of each **whole document**
fixed.

The first two rows compare the witnesses. Could a reader appear
to contradict himself merely by answering different questions?
In the last two rows a hypothetical reader keeps Vincent’s three
grants, including the denial at W, and affirms a change at N or,
in a separate trial, at W. We attribute neither affirmation to Vincent.

For each question, `SUPPORTED` means that only the affirmation
follows, `OPPOSED` that only the denial follows, and `BOTH` that
both follow. If neither follows from the selected fragment under
these rules, the answer is `OPEN`. The last column keeps every
affirmation and denial but forgets which question each answered.

| Assignment | W | N | Merged |
| --- | --- | --- | --- |
| Vincent14 | OPPOSED | OPEN | OPPOSED |
| 451 | OPEN | OPPOSED | OPPOSED |
| Across scopes | OPPOSED | SUPPORTED | BOTH |
| Within W | BOTH | OPEN | BOTH |

Only the last column gives `OPPOSED` for both witnesses. But
there is a good grammatical objection to the second row. Since
*ἀτρέπτως* qualifies the recognition of the one confessed, a reader
may take his remaining unchanged to mean the Word’s freedom from
conversion. Both registered denials can then answer W. The restriction
in *sui* survives either reading of the Greek. To pass from a denial
at W to one at N we would still have to assume that any such loss of
properties counts as conversion of the Word. The reverse inference
would require us to assume that conversion of the Word entails
a loss of properties by at least one nature. Neither direction is
a registered rule.

### What survives the loss of scope?

Suppose a report tells us only that a passage denies change
(`OPPOSED`). Does it deny conversion of the Word himself (W), or
loss of a nature’s properties in the union (N)? On the reading
in the table, Vincent denies conversion (`OPPOSED`), while
Chalcedon leaves that question `OPEN`. A document key or a gloss
could distinguish the two cases.

This is an instance of the [exact presentation bound](../../agda/Manifestation.agda#L28-L42).
Here each assignment of grants is an origin, and each question
at a given scope is a context. If two assignments give the same
report, a reader who has only that report and the question must
give the same answer for both. An exact report therefore requires
the assignments to agree in every context. On a finite family this
also suffices. For each report that occurs, we can choose any
assignment giving it and use that assignment’s answers to decode
the report.

A single verdict answers both questions **verbatim** exactly when
the same signs follow for both in every admissible assignment.
Even if we allow a decoder to answer W and N differently, the
first two rows require different answers to W alone for the same report.

The same omission can make a clash appear where there was none.
In the third row the reader denies conversion of the Word
and affirms a loss of properties by a nature. Only in the fourth
does the reader affirm the very conversion denied at W. Once we
drop the scope, the two rows have identical grants and hence
identical *closures*, the full sets of affirmations and denials
that follow. Both yield `BOTH` without pooling speakers or rival
readings.

For any number of scopes, we can keep two lists of questions,
P for those with an affirmation and D for those with a denial.
Merging gives `BOTH` exactly when neither list is empty. To answer
“is there a clash?” at a single scope, we need to know whether the
same question occurs on both lists. Only the fourth row meets
that test. By [contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
equal closures stay equal when we add the same premises to both.
Once we have merged the questions, no such addition of unscoped
grants can recover the difference.

Does the loss of scope matter when we ask about union? Withholding
Vincent’s denial of change leaves all
[three readings of “one nature”](../research/observations.md#what-wording-would-distinguish-all-three-readings-for-vincent)
unaffected, whether we ask about union without fusion or division,
a count of one nature, or fusion.

Neither sign of `changed` or `separated` occurs in a
[rule premise or conclusion](../../casaubon/corpus.py#L64-L101).
If we set aside any collection of these signs, every rule still
sees the same premises at each round and can add only signs
outside that collection. We therefore recover the full closure by
closing the remaining grants and restoring just the isolated grants.
The argument explains both the [unchanged phrase answers](../research/error-correction.md#what-does-one-latin-clause-contribute)
and why the denial of separation makes no difference to the union
test below, even with arbitrary common additions.

The rule for `united` requires union without fusion or division.
If we remove only `!divided` from Chalcedon’s grants (`451`),
the record still affirms union, rejects fusion, and counts two
natures, yet `united` falls from `SUPPORTED` to `OPEN`.
Which distinctions we must preserve depends
on the rules and the questions asked. The Agda bound gives a
necessary condition for exact reporting without deciding how
to read either passage.

The [test of the scope distinction](../../tests/test_foundations_change.py) compares
complete assignments with [`assess`](../../casaubon/observations.py),
checks the rule vocabulary, and replays the original exchange and its
reduction.

Chalcedon gives us the number of natures and then guards against
dividing the Son as we distinguish them. Gregory’s sentence about
the tree invites us to work in the other direction, starting with
what the same Son suffers and does.

## Does Gregory count natures when he pairs predicates?

In [`oration-29` §20](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2324-L2326)
Gregory of Nazianzus says of the Son “προσπήγνυται” (he is nailed fast),
then “ἀλλὰ τῷ ξύλῳ τῆς ζωῆς ἀποκαθίστησιν” (but by the tree of life
he restores). Gregory changes from the passive to the active without
changing the subject.

We might call the suffering human and the act of restoration
divine. How does Gregory himself distinguish what is said of the
Son? In [`oration-29` §18](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L2047-L2049)
he answers the objections he has invited his interlocutor to list,
assigning the higher sayings “τῇ θεότητι” (to the Godhead) and the
lower “τῷ συνθέτῳ” (to the composite). Where a reader expecting two
parallel labels might supply “humanity”, Gregory names the incarnate
bearer of the suffering.

Gregory makes the identity of that bearer more explicit in
[`oration-30` §1](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L116-L118).
He recalls assigning the lower sayings “τῷ νέῳ δι’ ἡμᾶς Ἀδὰμ”
(to the new Adam for our sake). The sentence continues across the
[page break](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L160)
with “καὶ θεῷ παθητῷ κατὰ τῆς ἁμαρτίας” (and to God capable of suffering
against sin). The adjective *παθητῷ* agrees with *θεῷ*. Does naming
God as the one capable of suffering also tell us in what respect he suffers?

Arthur James Mason, the editor of the Greek text, offers an answer.
[Mason’s note](../../sources/_texts/first1k/tlg2022.tlg010.1st1K-grc1.xml#L152-L157)
distinguishes the bearer from the respect. On Mason’s account the
divine person suffered by virtue of the nature he assumed, and Gregory
would exclude suffering in the Godhead. That exclusion belongs to the
editor’s explanation. Gregory’s adjective describes a capacity to
suffer, while the nailing in §20 of the preceding oration supplies
the event.

Naming the sufferer still leaves the number of natures open.
A stronger case for a count comes from Gregory’s discussion of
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

Would a reader of Gregory’s account of the crucifixion in Oration
29 §20 have grounds to count two natures without the argument
from the twofold Son in Oration 30 §8?

A hypothetical reader P takes the nailing to the tree as human
crucifixion of the Word and the act of restoration as divine,
with one subject for both verbs. The [vocabulary](../../casaubon/corpus.py#L22-L50) has no
predicate for restoring, so `god(word)` records only P’s judgment
about the agent.

A second reader, C, reads Chalcedon independently. Neither reader’s
name supplies a document or grant. P starts without documents,
prior grants, or lexical choices. A `?` asks what follows, while
each `+` here shows the verdict just before P accepts a premise.
Between `push` and `pop` P tries the count suggested by §8, then
withdraws it.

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

In Oration 30 §1 Gregory of Nazianzus describes the Word, the
divine Son, as God capable of suffering. Does the adjective
*παθητῷ* (capable of suffering) tell us only who can suffer,
or does its agreement with *θεῷ* (God) mean that the Son can
suffer in his divinity?

Gregory’s editor, Arthur James Mason, holds that the divine person
suffered in his humanity alone. Reading Gregory’s account of the
crucifixion in Oration 29 §20, our hypothetical reader P identifies
the sufferer as God (`god(word)`) and attributes the suffering to
his humanity (`suffered(word,human)`). P has yet to adopt
Mason’s exclusion. C, reading Chalcedon privately, has a direct
denial from [`451`, Definition, exclusions](../../sources/05-chalcedon/case.json#L8-L10).

To try the rival reading, P supposes between `push` and `pop` that
the Son actually suffered in his divinity on the tree. Would that
give P grounds to count two natures? On divine suffering we ask
both what each reader can establish alone and what follows if we
pool their premises (`P&C`).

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

Even attributing suffering in both respects leaves the number of
natures open for P. Only the pooled question yields `BOTH` on divine suffering.
P supplies the affirmation and C the denial, so a comparison of
their separate conclusions finds neither sign in common. Once
`pop` withdraws the affirmation, P’s question is open again and
C’s denial determines the pooled answer.

The certificates in the repository cover the original Chalcedon
exchange. For the two parts of the dialogue about Gregory, the
[dialogue emitter](../dialogues/README.md#produce-and-verify-proofs)
produces 19 judgments for a separate Agda check. The pooled proofs
cite P’s local premise and C’s document. For P’s final `OPEN` the
certificate rules out both signs in P’s restored context. Could the
pooled verdict `BOTH` alone tell us who held which view?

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

When one reader affirms that the Son suffered in his divinity
and another denies it, their pooled answer is `BOTH`. Would it
change if the first reader also held the denial?

As before, P reads Gregory’s account of the crucifixion as giving
one subject, God the Word, who was crucified in his humanity.
C reads the Definition of Chalcedon (`451`) privately and denies
suffering in the Godhead. This time P also adopts the exclusion in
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

In the first trial C supplied the only denial before P affirmed
divine suffering. Now both readers supply it. Either way the pooled
answer goes from `OPPOSED` to `BOTH` and back.

For P alone, the new denial warrants `OPPOSED` before the move.
Accepting the affirmation brings an immediate second verdict,
`BOTH`, before P asks again. Withdrawing it leaves P’s denial in
place. The count of two natures remains `OPEN` for P.

Why does the pooled proof still cite Chalcedon for the denial?
P now has personal commitments on both sides, while C has only the
Definition’s exclusion. The [interpreter](../../casaubon/dialogue.py#L113-L125)
keeps one proof per sign and considers documents first. Its citation
of `451` tells us where it found a denial. Only in the first trial
would the clash disappear if P had to argue alone.

Since C already supplies the denial, P’s adoption of Mason’s
reading adds no new signed premise to the pool. The full set of
pooled conclusions is identical at each corresponding stage. By
[contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
giving both pools the same further premises can never distinguish them
by their verdicts. Comparing what the readers can establish separately
recovers the difference. In the first trial they have neither sign of
divine suffering in common at any stage. In the control they share the
denial throughout, even while P also affirms what C denies.

Citing the Definition still leaves us to locate the denial within
it. That choice matters even where two witnesses agree. In the
local records both Chalcedon and
[Nestorius](../../sources/04-ephesus/case.json) affirm the Word’s
divinity and deny that he suffered in his divinity. Can we cite
the final confession for both points?

In the local reading of the
[Definition](https://www.papalencyclicals.net/councils/ecum04.htm),
the bishops exclude those who make the divinity of the Only-begotten
passible, or capable of suffering. They then confess the one Son as
truly God. A citation of the whole judgment covers both points of
agreement, since the exclusions lead straight into the confession.
A citation limited to the final formula would leave us to explain
why affirming divinity excludes divine suffering. Our rules supply
no such inference. Whether we need two citations depends on what
we promise to show.

The same difficulty arises within a single sentence of Vincent’s.
If we cite only *non confundendo*, can we still claim the union
Vincent affirms in *uniendo se homini*? None of Vincent’s
[three separate grants](../../tests/test_warrant_warrant_Vincent14.py)
follows from a rule, and together they trigger none. Whatever
Vincent shares with a partner must therefore be a direct grant
of both.

When we withdraw each grant in turn and compare Vincent with
each of 21 partners, the losses on shared grounds match those
on independent conclusions in all 63 comparisons. Withholding
union leaves no agreement with Cyril’s letter, Constantinople III,
or the declaration of 1994.
Recovering union from the qualification alone would require an
argument from the Latin itself.

## Ask the same question twice

Vincent of Lérins says that the Word united himself to humanity
without confusion. Would those words alone rule out change?
Suppose a reader called Trial sets aside *absque ulla sui conversione*,
without any change of himself. Trial affirms union (`union`) and
denies a blending of humanity and divinity (`!fusion`).

Whether we ask Trial about change (`changed`) or its denial
(`!changed`), the answer is `OPEN`. Neither follows from those
two premises. With the full editorial records, V reads Vincent
and C reads the Definition of Chalcedon. Each can deny change,
though they may mean different things by it.

Does division need words of its own too? Suppose we take
“one nature” to describe how humanity and divinity are united
without saying how many natures there are. For this weak reading,
the [rule for `united`](../../casaubon/corpus.py#L74-L75)
requires union without fusion or division. V and C both affirm union
and reject fusion. Only C can point to *ἀδιαιρέτως*, without
division, for `!divided`.

C can therefore establish `united` where V cannot. But V also
lacks the council’s count of two natures. To find out which
omission matters, we lend V one premise at a time. **With two
natures** V still cannot establish `united`. **With the denial
of division alone** added to the original grants, V can establish
`united` while the count stays open. Neither `!changed` nor
`!separated` is required.

The second trial shows what a reader gains by taking Vincent’s
words for uniting himself to humanity, *uniendo se homini*, to
exclude division. Since we supplied the denial ourselves,
the result cannot tell us whether Vincent meant
so much by the phrase. Once we withdraw the denial, the excerpt
as read here gives us grounds neither to attribute division to
Vincent nor to credit him with denying it.

With C we can keep the premises fixed and vary the meaning of
“one nature”. The count that made no difference to `united`
decides the numerical reading. Given two natures, the
[exact count rule](../../casaubon/corpus.py#L94-L101)
excludes `count(natures,one)` without disturbing the count of one
subject. The fusion reading meets the same opposition on quite
different grounds, since the confession denies fusion directly.

### Reproduction

From the repository root, `python3.12 -B -m casaubon catalog --case 05`
lists the two passages and `python3.12 -B -m unittest tests.test_foundations_change`
checks the scope comparison. To replay the canonical exchange,
use `python3.12 -B -m casaubon run 05`.

Start each [dialogue session](../dialogues/README.md) without documents,
commitments, or readings. For Gregory, run both blocks in order in
one file with `python3.12 -B dialogue.py` so P keeps the three
starting grants. The Mason control repeats those grants and runs
separately with `python3.12 -B dialogue.py`.

In the exchange below, V and C select their documents privately.
“One nature” is a trial question in the [interpreter’s vocabulary](../../casaubon/dialogue.py#L43-L59).
Use one `python3.12 -B dialogue.py` session for the block and the
six questions that follow it. The comments give expected answers,
with each `+` verdict taken before commitment. Each `pop` restores
V’s original grants so the two additions can be tried independently.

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

Asking about both signs distinguishes a reader who denies change
from one who has no grounds to decide.

| Move | Expected answer |
| --- | --- |
| `V ? changed` | `OPPOSED` |
| `V ? !changed` | `SUPPORTED` |
| `C ? changed` | `OPPOSED` |
| `C ? !changed` | `SUPPORTED` |
| `Trial ? changed` | `OPEN` |
| `Trial ? !changed` | `OPEN` |

The command `python3.12 -B dialogue.py --common Vincent14 451`
intersects the separate closures. Only `!changed`, `!fusion`, and `union`
are common to both. The pooled query `V&C ? united` returns `SUPPORTED`
because C’s denial of division is available to the joint argument.

## Return to the canonical exchange

V read Vincent and C read Chalcedon privately so we could tell
what each could establish alone. In the [original transcript](../../sources/05-chalcedon/dialogue.txt)
both speakers, A and B, deliberately share the Definition (`451`).
Does A need any of the earlier questions to deny change or division?

By the time A asks `A ? changed` on line 6, the count and fusion
have already come up. We can omit both topics. Starting without
grants or readings, we keep just lines 2 and 6, `use 451` followed
by `A ? changed`. The answer is still `OPPOSED`.

The two parts of [answer 39](../../agda/Sessions.agda#L561-L569)
explain why silence would not suffice for this verdict. The proof
`absent-10` shows that any derivation of the affirmation would lead
to an impossibility (the empty type). This is constructive negation
of derivability. To oppose the claim we also need grounds for denying
it. The separate proof `proof-11` draws that denial directly from `451`.

Starting again with only lines 2 and 7 isolates division.

```text
use 451
A ? divided
```

With the same `451`, A asks whether the Son is divided and gets
`OPPOSED`. In the private comparison C asked for the denial and
got `SUPPORTED`.
The two answers express the same judgment because we have
reversed the sign of the question. In [Answer 40](../../agda/Sessions.agda#L571-L579),
`absent-12` rules out a derivation of division while `proof-13` draws
the denial directly from the Definition.

[Agda checks emitted contexts](../../agda/README.md#what-the-check-establishes).
The expanded dialogue runs in Python, and the historical readings
remain editorial judgments.

For Cyril the Word whom Mary bore suffered in the flesh. In Gregory’s
sentence the very one who suffers also restores. We could keep the
human suffering distinct from the divine act of restoration even
if we assigned them to different subjects.

A reader who hears indivisibility in *uniendo se homini* finds a
reason in Vincent’s verb to keep one subject for both. On the more
modest reading, *non confundendo* takes us as far as Chalcedon’s
*ἀσυγχύτως*. We have no grounds here for saying that Vincent
divides the Son. To credit him with ruling out division, we still
need an argument from his words for what Chalcedon says in
*ἀδιαιρέτως*.
