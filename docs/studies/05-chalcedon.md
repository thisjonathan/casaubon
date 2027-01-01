# Chalcedon · How far does “without confusion” take us?

In a sentence of Gregory of Nazianzus, Christ is nailed to a tree,
yet by the tree of life he restores. Suppose we call the suffering
human and the act of restoration divine. We could keep that distinction
even if we gave the suffering to one subject and the restoring to
another. We would have avoided **fusion**, the blending of humanity
and divinity that erases the distinction, yet **divided** Christ
where Gregory keeps one subject for both verbs.

For Cyril of Alexandria the child born of Mary is the Word, the
divine Son. If the child suffered in the flesh, then the Word
suffered in the flesh. Cyril can name the sufferer as God and still
deny that he suffered in his divinity.

What keeps the distinction between humanity and divinity from
becoming a division between two subjects? Vincent of Lérins says
that the Word united himself to humanity “without confusion”.
The Definition of Chalcedon also rejects confusion and adds
*ἀδιαιρέτως*, without division. A reader might already hear
indivisibility in Vincent’s verb for uniting. On a more modest
reading, even lending Vincent the council’s count of two natures
leaves the question of division open.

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
the nailing in Gregory’s sentence to someone else.

On this stronger reading the argument against division turns on
*uniendo se homini*. The qualification *non confundendo* rules out
a blending of humanity and divinity, but it leaves us to argue
from the nature of the union to the identity of the sufferer.
Neither *non imitando* nor the analogy named in the locator
supplies a count of natures.

Casaubon calls the premises an editor draws from a passage *grants*.
In Vincent’s [three direct grants](../../sources/05-chalcedon/case.json#L28-L37),
*uniendo se homini* supplies `union` and *non confundendo* supplies
`!fusion`, where `!` marks an explicit denial. On this more modest
reading the editor leaves division undecided.

The other *himself* tells us who remains unchanged. In
*absque ulla sui conversione* the reflexive *sui* (“of himself”)
limits the denial of change to the Word. We need this phrase
because *non confundendo* by itself settles no question of change.
The third grant, `!changed`, can stand for Vincent’s denial as long
as we keep the Word himself in view. Since the
[predicate](../../casaubon/corpus.py#L45) has no place to say who
changes, a [narrower reading](../../sources/05-chalcedon/README.md#L21-L30)
keeps the qualification in the gloss and withholds the grant. The
difference matters as soon as we compare Vincent’s denial with the
council’s.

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
recognize in two natures we need the fuller confession of the one
Son. The [wider mapping](../../sources/05-chalcedon/case.json#L4-L25)
draws `union` and `count(subjects,one)` from that account and records
them alongside the five grants in the table under **Definition, final confession**.

Why does the table give the first and third adverbs separate
entries? On this reading *ἀσυγχύτως*, like Vincent’s
*non confundendo*, guards the distinction between the natures.
Someone who assigned Gregory’s two verbs to different subjects
could still insist that humanity and divinity remain distinct.
It is *ἀδιαιρέτως* that forbids dividing the Son in the very act
of distinguishing the natures.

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
letter under `431` we derive
`suffered(word,human)` alongside the direct denial `!suffered(word,divine)`.
The Word suffered in his humanity, and the denial concerns his
divinity. With `changed` we have to recover both who and in what
respect from the text. It is tempting to think that once we have
counted one Son and two natures we have already said how the two
remain distinct in the one.

### How much agreement depends on the count?

One subject rules out two subjects, and two natures rule out one
nature. The [counting rules](../../casaubon/corpus.py#L94-L101)
exclude rival numbers for the same thing. With just those counts,
we can neither affirm nor deny union, fusion, change, division or
separation.

Suppose we read “one nature” weakly, as a claim about how the natures
are united without specifying their number. For this reading, called
`united`, the editor requires union without fusion or division.
A reader who takes the one Son to guarantee indivisibility would
supply a further inference where the council gives us *ἀδιαιρέτως*.

Yet counts carry considerable weight when we measure agreement by
the number of conclusions two witnesses share. Consider withholding
each of the Definition’s fourteen direct grants in turn, including
the exclusion about suffering. Chalcedon always loses at least the
grant itself, a simple instance of the
[least basis argument](../research/alternative-grants.md#when-is-a-shortest-record-unavoidable).
No registered rule has any of the fourteen as its conclusion.

How many agreements disappear with each grant? For each of the other
21 witnesses the [comparison](../../tests/test_warrant_warrant_451.py)
counts first what both can establish independently, then what follows
from premises they both grant directly. Pooling would allow either
witness to supply a premise. Before any withdrawal the two comparisons
give 67 and 61 agreements respectively, counting each affirmation or
denial once per partner.

Withholding the Word’s divinity affects the most partners, eight on
separate proofs and seven on shared premises. But the largest loss of
signed conclusions comes from withholding **one subject**. Each of five
partners loses agreement on one subject and on the exclusion of both
two and three subjects, giving fifteen losses by either test. The same
arithmetic gives six losses with two partners for **two natures**.
The size of the loss reflects how many rival numbers the editor records.
It gives the numeral no greater force over the manner of union.

### When can the proof change while the answer stands?

Withholding the human birth of Mary’s child also costs Chalcedon
agreements with five partners on separate proofs. This time only
Ephesus (`431`) loses anything on shared premises.

In [Cyril II, union and birth](../../sources/04-ephesus/case.json#L7-L14)
as in Chalcedon, Mary bore the child, and that child is the Word.
Both witnesses can therefore attribute human birth to the Word.
Since both also call him divine, the
[title rule](../../casaubon/corpus.py#L68-L78) gives Mary the title
*Theotokos*, Mother of God. Withholding the first premise costs
three agreements with Ephesus, the two birth claims and the title.

The [1994 declaration, Union and Marian titles](../../sources/04-ephesus/case.json#L37-L49)
grants the Word’s human birth and the title directly. Suppose the
editor adds the Word’s human birth to Chalcedon’s record as a direct
grant too. Now Chalcedon and `1994` can start from that birth and
the Word’s divinity to establish the title on shared grounds. Erasing
the extra entry leaves them with the Word’s divinity as a shared
premise, insufficient to establish either his birth or the title.
Both retain all their independent conclusions, and Chalcedon still
shares the proof with Ephesus.

The title survives the loss of the shared argument for it, an
instance of the [comparison theorem](../research/theory.md#when-is-a-particular-comparison-safe).
We can still tell that Chalcedon and the declaration agree about
the birth itself. Whether we start with Mary’s child and identify
him as the Word or name the Word from the outset, the birth is
human. Likewise, when Cyril attributes the child’s suffering to
the Word, he keeps the qualification *in the flesh*.

When we write `!changed` for both Vincent and Chalcedon, we lose
even the name of the one said to be unchanged. The same denial
could concern the Word who became human or the properties of the
two natures in the union.

## Can one denial answer both questions?

We can test the apparent agreement by recording the answers separately.

* **W** asks whether the Word himself undergoes conversion in becoming
  human. The force of *sui* survives the affirmation in *factus est homo*
  that he became human.
* **N** asks whether either nature loses its own properties in the union.
  On this reading *ἀτρέπτως* bears the sense given in the
  [case note on retention](../../sources/05-chalcedon/README.md#L3-L12).
  The excerpt describes how the one confessed is recognized in two
  natures, with no separate grammatical subject “each nature” for the
  adverb. The move to loss of properties is editorial.

To compare like with like, we ask W of both passages, then N of
both. At W we keep only the Latin denial of change, at N only the
Greek. Each qualification remains in the gloss even where we withhold
it as a grant. All other grants of each **whole document** stay fixed.
Neither question assumes a general definition of change.

With Vincent’s denial in place, asking about `changed` gives
`OPPOSED`. The denial follows and the affirmation does not.
Where neither affirmation nor denial follows from the selected
fragment under these rules, the answer is `OPEN`. The last column
keeps every affirmation and denial in the row but drops the record
of which question each answered.

| Assignment | W | N | Merged |
| --- | --- | --- | --- |
| Vincent14 | OPPOSED | OPEN | OPPOSED |
| 451 | OPEN | OPPOSED | OPPOSED |
| Across scopes | OPPOSED | SUPPORTED | BOTH |
| Within W | BOTH | OPEN | BOTH |

Read down the last column and Vincent and Chalcedon give the same
answer, `OPPOSED`, just as in the registered comparison. Read across
and the agreement disappears. On this interpretation Vincent denies
conversion of the Word and Chalcedon denies loss of a nature’s
properties.

The same omission can make a clash appear where there was none.
In both remaining rows a hypothetical reader starts with Vincent’s
three grants, taking his denial at W. In the third the reader affirms
a loss of properties at N. Only in the fourth does the reader affirm
the very conversion denied at W. Neither affirmation is attributed
to Vincent. Yet dropping the distinction within each row gives
identical grants, hence identical *closures*, the full sets of
affirmations and denials that follow. Both rows yield `BOTH` without
pooling speakers or rival readings.

There is a good grammatical objection to the second row. Since
*ἀτρέπτως* qualifies the recognition of the one confessed, a reader
may take his remaining unchanged to mean the Word’s freedom from
conversion. Both registered denials can then answer W. The restriction
in *sui* survives either reading of the Greek. To pass from a denial
at W to one at N we would still have to assume that any such loss of
properties counts as conversion of the Word. The reverse inference
needs the converse assumption. Neither direction is a registered rule.

### What survives the loss of scope?

Given only `OPPOSED`, could we recover the answer to W? The first
row requires `OPPOSED` and the second `OPEN`. We would need more
information, perhaps a document key or a gloss.

This is an instance of the [exact presentation bound](../../agda/Manifestation.agda#L28-L42).
Each assignment of grants is an origin and each question at a given
scope a context. For a report to let us recover every answer,
assignments giving the same report must agree in every context.
On a finite family this also suffices. For each report we can choose
any assignment giving it and use that assignment’s answers to decode
the report.

A single verdict answers both questions **verbatim** exactly when
their sign sets agree in every admissible assignment. Even allowing
the decoder to answer the two questions differently cannot rescue
the merged verdict here.

For the last two rows, picture two lists of questions, P for those
with an affirmation and D for those with a denial. However many
scopes we allow, merging gives `BOTH` exactly when neither list is
empty. A clash at one scope requires the same question on both
lists. Only the fourth row meets that test. Yet by
[contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
adding the same unscoped grants to both rows can never recover their
different answers to “is there a clash?”

The distinction between W and N matters if we ask about change
itself. Yet withholding Vincent’s denial of change leaves all
[three readings of “one nature”](../research/observations.md#what-wording-would-distinguish-all-three-readings-for-vincent)
unaffected. Neither sign of `changed` or `separated`
occurs in a [rule premise or conclusion](../../casaubon/corpus.py#L64-L101).
If we set aside any collection of such isolated signs, every rule
still sees the same premises at each round and can add only signs
outside that collection. We therefore recover the full closure by
closing the remaining grants and restoring just the isolated grants.
The argument explains both the [unchanged phrase answers](../research/error-correction.md#what-does-one-latin-clause-contribute)
and why the denial of separation makes no difference to the union
test below, even with arbitrary common additions.

If we remove only `!divided` from `451`, the record still affirms
union, rejects fusion and counts two natures, yet `united` falls
from `SUPPORTED` to `OPEN`. The rule for this reading needs the very
denial we removed. Which distinctions matter thus depends on the
rules and the questions asked. The Agda bound gives a necessary
condition for exact reporting without deciding how to read either
passage.

The [offline test](../../tests/test_foundations_change.py) compares
complete assignments with [`assess`](../../casaubon/observations.py),
checks the rule vocabulary and replays the original exchange and its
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

A hypothetical reader P takes the nailing as human crucifixion
of the Word and the restoring act as divine, with one subject for
both verbs. The [vocabulary](../../casaubon/corpus.py#L22-L50) has no
predicate for restoring, so `god(word)` records only P’s judgment
about the agent. Neither reader’s name supplies a document or grant.

P starts without documents, prior grants or lexical choices.
A `?` asks what follows, while each `+` here shows the verdict just
before P accepts a premise. Between `push` and `pop` P tries the count
suggested by §8, then withdraws it. C reads Chalcedon independently.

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
Only the pooled question (`P&C`) yields `BOTH` on divine suffering.
P supplies the affirmation and C the denial, so a comparison of
their separate conclusions finds neither sign in common. Once
`pop` withdraws the affirmation, P’s question is open again and
C’s denial determines the pooled answer.

The checked-in certificates cover the canonical exchange. For these
two blocks the [dialogue emitter](../dialogues/README.md#produce-and-verify-proofs)
produces 19 judgments for a separate Agda check. The pooled proofs
cite P’s local premise and C’s document. For P’s final `OPEN` the
certificate rules out both signs in P’s restored context. Could the
pooled verdict alone tell us who held which view?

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

In both trials the pooled answer goes from `OPPOSED` to `BOTH` and
back. The difference appears when P commits. P’s own denial now
warrants `OPPOSED` before the move. Accepting the affirmation brings
an immediate second verdict, `BOTH`, before P asks again. Withdrawing
it leaves P’s denial in place. Two natures remain `OPEN` for P here.

Why does the pooled proof still cite Chalcedon for the denial?
P now has personal commitments on both sides, while C has only the
Definition’s exclusion. The [interpreter](../../casaubon/dialogue.py#L113-L125)
keeps one proof per sign and considers documents first. Its citation
of `451` tells us where it found a denial. Only in the first trial
would the clash disappear if P had to argue alone.

Even the full set of pooled conclusions is identical across the two
trials at each stage. Since C already supplies the denial, P’s adoption
of Mason’s reading adds no new signed premise to the pool. By
[contextual equivalence](../research/theory.md#the-smallest-report-for-arbitrary-pooling),
giving both pools the same further premises can never distinguish them
by their verdicts. Comparing what the readers can establish separately
recovers the difference. In the first trial they have neither sign of
divine suffering in common at any stage. In the control they share the
denial throughout, even while P also affirms what C denies.

Naming the Definition still leaves us to locate the denial
within it. That matters even in the absence of a clash,
as we can see from Chalcedon’s agreement with [Nestorius](../../sources/04-ephesus/case.json).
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
follows from a rule, and together they trigger none. Whatever Vincent
shares with a partner must therefore be a direct grant of both.
Each of the three withdrawals against each of 21 partners gives
the same losses on shared grounds as on independent conclusions,
63 comparisons in all. Withholding union leaves no agreement with
Cyril’s letter, Constantinople III or the declaration of 1994.
Recovering union from the qualification alone would require an
argument from the Latin itself.

## Ask the same question twice

A pooled answer cannot tell us whether Vincent also supplies a
premise available from Chalcedon. We therefore ask two readers
separately, V with the full mapping for Vincent and C with the full
mapping for Chalcedon. Both oppose `changed` and support its denial
`!changed`, despite the possible difference of scope. A third reader,
Trial, keeps only `union` and `!fusion`. For Trial both questions
remain `OPEN`. In each passage the denial of change has words of
its own.

Does division need words of its own too? On the weak reading of
“one nature” the [rule for `united`](../../casaubon/corpus.py#L74-L75)
requires union without fusion or division. V and C both affirm union
and reject fusion. Only C can point to *ἀδιαιρέτως* for `!divided`.

V also lacks the council’s count. We can tell which omission matters
by lending V one premise at a time. **With two natures** V still
cannot establish `united`. **With the denial of division alone**
added to the original grants, V can establish `united` while the
count stays open. Neither `!changed` nor `!separated` is required.

The second trial shows what a reader gains by taking
*uniendo se homini* to exclude division. Since we supplied the
denial ourselves, the result cannot tell us whether Vincent meant
so much by the phrase. Once we withdraw the denial, the excerpt
as read here gives us grounds neither to attribute division to
Vincent nor to credit him with denying it.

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
explain why silence would not suffice for this verdict. The proof
`absent-10` shows that any derivation of the affirmation would lead
to an impossibility (the empty type). This is constructive negation
of derivability. To oppose the claim we also need grounds for denying
it. The separate proof `proof-11` draws that denial directly from `451`.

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

For Cyril the Word whom Mary bore suffered in the flesh. In Gregory’s
sentence the very one who suffers also restores. A reader who hears
indivisibility in *uniendo se homini* finds a reason for that unity
in Vincent’s verb. On the more modest reading, *non confundendo*
takes us as far as Chalcedon’s *ἀσυγχύτως*. To exclude division as well,
we still need what Chalcedon says in *ἀδιαιρέτως*.
