# Constantinople II · What does “one” rule out?

In the local account of the Second Council of Constantinople (553),
a speaker in Anathema 8 starts from “one incarnate nature” and
concludes that Christ’s divinity and humanity form a compound
substance. Does the council condemn the formula itself? A speaker
might use those words simply to rule out a division of Christ into two
individuals, one who acts as God and another who acts as man,
while still distinguishing Christ’s divinity from his humanity.

Two readers in a modern dialogue, A and B, put the same words
to the council in [two successive exchanges](../../sources/06-one-nature/dialogue.txt#L4-L7).
A hears in “one” a union without division or loss of
distinction. B hears [fusion](../glossary/theology.md#fusion), a
blending that effaces the distinction. On the editors’ reading,
the council rules out fusion. That answers B’s question outright.
A still needs evidence that the council affirms the union and
rules out division.

A third reader, C, could grant A all three premises and still
object to the wording. If *one* tells us how many natures we can
distinguish in Christ, **one nature excludes two**. To answer C
we need to know what the council counts.

<a id="start-with-the-evidence"></a>

## What the anathemas distinguish

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
pairs two condemnations, [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
Do they tell us whether we may speak of one nature in Christ or
of two? The speaker in **8** appeals to “one incarnate nature” to
justify compounding Christ’s divinity and humanity. The speaker
in **7** uses the distinction of natures to divide Christ into
separate subsistences, each a subject in its own right.
If the council objects in each case to the inference,
we can stop short of both conclusions. We can distinguish the
natures without dividing Christ and affirm their union without
compounding them.

That leaves a question of attribution. The council could report
a speaker’s formula in order to condemn the use made of it.
To cite 8 as the council’s own affirmation of union we would
need to see how it introduces and qualifies the formula. For 7–8
we have only the summary. The [catalog](../../sources/catalog.json)
gives neither transcription nor gloss for Constantinople II, called
`553` in the dialogue. The English questions belong to the
modern readers. We consulted only the local records. The external
links identify the editions they cite.

For comparison, the earlier Council of Chalcedon addresses both
dangers in the very clause that tells us how many natures to
distinguish. The catalog entry [chalcedon-natures](../../sources/catalog.json#L156-L174)
gives the Greek of Chalcedon’s Definition (**451**), **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

In the [Chalcedon reading](05-chalcedon.md), *ἐν δύο φύσεσιν* gives
`count(natures,two)`. The four adverbs qualify how Christ is
recognized in those two natures. Two bear directly on the dangers
described in the anathemas. The editors render *ἀσυγχύτως* as
`!fusion` and *ἀδιαιρέτως* as `!divided`, using the exclamation
mark for denial. A speaker can thus count two natures without
either blending them or dividing Christ. Since the dialogue leaves
`451` out, we must look within `553` for both exclusions and the count.

<a id="locate-the-disputed-step"></a>

## Three readings of one phrase

In Casaubon a *direct grant* is a claim the editors take from a
passage before drawing any further conclusions. The
[editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
of `553` assigns the denial of division and the denial of fusion
to different groups of anathemas. Each group also supplies a count.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

The first group gives us one subject, the bearer of Christ’s
actions. The second counts the natures we distinguish in that
subject, his divinity and his humanity. No rule turns two natures
into two subjects. An exact count excludes other numbers only for
the kind of thing counted, here called its *axis*. By that rule,
one subject in 4–5 excludes a second subject, while two natures
in 7–8 exclude C’s single nature.

A needs neither count. The distinction that matters for A is
between affirming a union (`union`) and saying that it preserves
the natures without dividing Christ (`united`). For the latter
claim A needs both exclusions. Although 7 describes a speaker
dividing Christ, the editors grant `!divided` in 4–5 alongside
`union`, independently of the count of subjects. For the denial
of fusion A must turn to 7–8. The mapping groups these anathemas
together, so it cannot tell us whether 8 alone warrants the denial,
even though [case 11](../../sources/11-counterpositions/README.md#L13-L14)
associates fusion with 8.

All three readers have both rows before them. What each chooses
privately is the question to put to that evidence. The middle
column gives the precise claim Casaubon tests at each line.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

Only A can affirm both “one nature” and “two natures” here.
A uses the first formula to say how divinity and humanity are
united and leaves the counting to the second.

A’s weak reading leaves much of miaphysite Christology unspecified.
The checker cannot decide what a historical speaker meant or
pronounce an anathema on anyone. Even when a writer plainly
counts one nature, as in [Athanasius’s example](#what-does-athanasius-count),
we still need to know whose nature it is. In the dialogue we can
tell why the two objections differ by varying just one premise,
the denial of fusion.

<a id="replay-the-change-of-sense"></a>

## Reproduction

These commands run offline from the repository root.

```sh
python3.12 -B -m casaubon catalog --case 06
python3.12 -B -m casaubon source 553
python3.12 -B -m casaubon run 06
python3.12 -B -m casaubon run 11
python3.12 -B dialogue.py
```

The catalog search finds no excerpts. The source listing gives
the grants of `553` and their consequences. After the replays of
[case 06](../../sources/06-one-nature/dialogue.txt) and
[case 11](../../sources/11-counterpositions/dialogue.txt), the last
command starts a [dialogue](../dialogues/README.md). Each block
begins without documents, commitments, or readings. Comments give
the expected results.

The first ten moves reproduce lines 2–11 of case 06. The last
four ask whether adding or dropping *incarnate* changes any
answer and whether the council rules out division. All three
readers keep `553` throughout.

```text
use 553
A ? one nature              # AMBIGUOUS
A read nature union
A ? one incarnate nature    # SUPPORTED
B read nature fusion
B ? one incarnate nature    # OPPOSED
C read nature number
C ? one nature              # OPPOSED
A ? count(natures,two)      # SUPPORTED
A ? count(subjects,two)     # OPPOSED

A ? one nature              # SUPPORTED
B ? one nature              # OPPOSED
C ? one incarnate nature    # OPPOSED
A ? divided                 # OPPOSED
```

At `AMBIGUOUS` Casaubon still needs A to choose a question.
Thereafter adding or dropping *incarnate* makes no difference.
Both [English forms](../../casaubon/dialogue.py#L43-L59) use the
speaker’s `nature` setting. Choosing a question leaves the speaker
free to reject the claim it tests. B has yet to assert fusion.

### What changes if B’s question becomes a commitment?

In the [counterpositions study](11-counterpositions.md#index-by-signed-objection)
a hypothetical speaker called Mixture asserts the fusion that
B merely asks about. The speaker called Second takes the council’s
premises from `553`. The first three moves retain [line 8](../../sources/11-counterpositions/dialogue.txt#L8)
and [lines 33 and 35](../../sources/11-counterpositions/dialogue.txt#L33-L35)
of case 11. A fourth move asks whether A’s proof survives when the
pool contains both the assertion and the denial of fusion.

```dialogue
Second uses 553
Mixture + fusion             # OPEN before commitment
Second&Mixture ? fusion      # BOTH
Second&Mixture ? united      # SUPPORTED
```

Before committing, Mixture has grounds for neither fusion nor
its denial (`OPEN`). Second already has `!fusion` from `553`, so
Second alone gets `OPPOSED`. Pooling their premises gives `BOTH`
because each contributes a different side of the dispute. A’s
proof survives because the assertion leaves the denial available
to use. We cannot infer that the two speakers independently agree.

### What changes when T denies fusion?

To see which answers depend on the denial of fusion, we give a
new reader, T, just three commitments. T affirms union, denies
division, and counts two natures. We leave out `553`, which would
supply the denial of fusion at once. T asks each reader’s question
before and after adding `!fusion`.

```dialogue
T + union
T - divided
T + count(natures,two)
T ? united                  # OPEN
T ? fusion                  # OPEN
T ? count(natures,one)      # OPPOSED

T - fusion
T ? united                  # SUPPORTED
T ? fusion                  # OPPOSED
T ? count(natures,one)      # OPPOSED
```

T affirms union from the start, yet whether it meets A’s conditions
remains OPEN. Denying fusion supplies the last condition A needs
and directly opposes B’s claim, which was also OPEN. C’s answer
never changes because T has counted two natures all along. In the
council’s case the denial that changes two answers comes from 7–8,
while the affirmation it qualifies comes from 4–5.

## Which argument can the council share?

Can A cite a single passage of Constantinople II for union
without fusion or division? The [final confession at Chalcedon](../../sources/05-chalcedon/case.json)
(`451`) and the Anglican–Oriental Orthodox statement at
[Cairo, §§4–5](../../sources/07-wills/case.json) (`2014`)
each supply all three premises in one place. If we require
the same of `553`, neither comparison yields agreement on `united`. Only by combining 4–5 with 7–8 can A give
the same proof from the council as from each partner.

The [supplier theorem](../research/theory.md#one-theorem-about-all-selections)
explains why the unit of reading matters. For each rule we look
for a premise such that every witness supplying it can also
establish the conclusion. A’s rule fails this test when we take each passage
as a witness. Anathemas 4–5 supply union and the denial of division,
and 7–8 supply the denial of fusion. Neither passage establishes
`united` alone.

But if the [account of 7](../../sources/06-one-nature/README.md)
describes the council rejecting division, why look elsewhere for
`!divided`? The first row follows the mapping. The others try two
stronger readings of 7–8 while leaving 4–5 intact.

| Added to 7–8 | A’s answer from 7–8 alone | Partners sharing that proof with 7–8 |
| --- | --- | --- |
| None | OPEN | None |
| `!divided` | OPEN | None |
| `!divided`, `union` | SUPPORTED | 2014, 451 |

Suppose we take the warning in 7 as sufficient grounds to deny
division. We can now cite 7–8 for both exclusions, yet A’s question
remains OPEN. If 8 merely reports what the speaker says, we still
lack the council’s own affirmation of union. If the council itself
affirms union there, the same two anathemas would give A the
entire argument shared with Chalcedon and Cairo.

The summary cannot decide between those readings. What turns on
the missing wording is **where the argument can begin and end**.
Even on the more cautious reading, 4–5 supply both disputed
premises, so the answer from the whole fragment stays the same.

### Who can still give the argument for Mary’s title?

A needed two passages to establish union on the weak reading.
When [A asks whether Mary is *Theotokos*](../../sources/06-one-nature/dialogue.txt#L15),
Mother of God, a single passage suffices. The
[proof](../../agda/Sessions.agda#L796-L804)
cites [Anathema 6](../../sources/06-one-nature/case.json#L22-L24)
directly. Reading passages together gives A a second way to
establish the title. The editors take 2–3 to say that Mary bore
the Word, the Son of God, in his humanity. Taking the Word’s
divinity from 10, A can use the [rule for the title](../../casaubon/corpus.py#L76-L77)
to explain the name by identifying the person Mary bore.

Two witnesses agree on the title if each reaches it independently.
They share a proof if the same minimal set of direct grants
suffices in each. The [Catholic–Assyrian declaration of 1994, “Union and Marian titles”](../../sources/04-ephesus/case.json#L37-L49)
supplies both reasons as well as the title itself. A list of the
[largest groups sharing a proof](../research/agreement-topology.md#which-proofs-travel-together)
would hide the argument from birth and divinity because the pair
already belongs to a larger group that grants the title directly.

The [comparison of passages](../../tests/test_warrant_scope_553.py) keeps the
other 21 documents separate. We first read each of the six passages
of `553` on its own, then ask what we gain by reading them together.
In the second row we omit 6 from both readings.

| Passages of 553 | New agreements on the title | Partners sharing a new proof |
| --- | --- | --- |
| All six | None | 1994 |
| Without 6 | 1994, 431, 451, 681, Gregory101 | 1994 |

Without 6 the council needs both 2–3 and 10 to establish the
title. Of the five witnesses who agree on the title, only `1994`
grants both premises directly. [Ephesus](../../sources/04-ephesus/case.json)
(`431`) and Chalcedon, for instance, start from the birth of
Mary’s child. To infer that Mary bore the Word, they must first
identify her child with the Word. They reach the same last step
from different starting points.

With the passages together, we can now ask which witnesses lose
a shared proof when we withdraw the title at 6. Of the
[fifteen direct grants](../../tests/test_warrant_warrant_553.py)
in `553`, only this one can be withdrawn on its own while leaving
every affirmation and denial derivable as before. All 21 comparisons
of conclusions therefore stay fixed. To see who loses a shared
argument, the [test for a fixed witness](../research/theory.md#when-is-a-particular-comparison-safe)
directs us to the three witnesses that grant the title directly.
Can Gregory of Nazianzus’s Letter 101 (`Gregory101`), Constantinople III
(`681`), and the declaration of 1994 recover it from the
premises they still share with `553`?

| Witness | Mary bore the Word in his humanity | The Word is God | Title from remaining common premises |
| --- | --- | --- | --- |
| Gregory101 | No | No | OPEN |
| 681 | No | Yes | OPEN |
| 1994 | Yes | Yes | SUPPORTED |

[Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16)
and [Constantinople III, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
still call Mary *Theotokos*. Neither grants directly that Mary
bore the Word in his humanity, so neither can give the council’s
second argument from common premises.

Did the council itself argue from birth and divinity? The registry guide reads
[Anathema 6](https://www.papalencyclicals.net/councils/ecum05.htm)
as giving reasons for the title. The mapping records only the
title there. To locate the argument shared with `1994` within 6
itself, we would need to check whether the council expressly
appeals to the human birth and divinity of the one born or simply
requires confession of the title. The catalog gives no wording
for 6 and the linked edition remains unconsulted.

On the registered reading we can recover the title without 6.
The denial of fusion has no such alternative proof. Without it
in 7–8, even the rest of `553` together leaves A’s and B’s
questions OPEN, while the count of two still opposes C.

Anathema 10 supplies the Word’s divinity for the argument about
Mary. Its other grant, the Word’s crucifixion in the flesh, gives
the council a proof it shares with [Leo’s Letter 28, V](../../sources/04-ephesus/README.md#god-suffered).
From crucifixion alone each can infer suffering in the flesh.
No other passage in `553` supplies the crucifixion. Could another
passage still establish the suffering?

## Does the minimum depend on crucifixion?

One reason to look for independent evidence of suffering comes
from the two readings of *God suffered*. The crucifixion in the
flesh gives us grounds to affirm that the Word suffered in his
humanity. The council’s fragment leaves open whether he suffered
in his divinity.

How few witnesses would let us tell all the rival readings apart?
Across seven disputed phrases there are eleven pairs of senses.
For each pair we need at least one witness that gives different
answers to the two readings when we consult it on its own. Only
two pairs of witnesses suffice on the registered readings. Both
rely on `553` to distinguish the two readings of suffering.

When we [withhold one grant at a time](../research/observations.md#the-clause-that-changes-the-minimum)
from `553`, only the loss of the crucifixion costs us that distinction
and raises the minimum from two witnesses to three. Yet an editor
could withhold **both** grants from Anathema 10 and preserve the
distinction if another passage supported human suffering while
leaving divine suffering open.

### What survives for 553?

For [Constantinople II, anathema 10](https://www.papalencyclicals.net/councils/ecum05.htm),
the [case file](../../sources/06-one-nature/case.json#L31-L34) assigns
the Word both crucifixion in the flesh (`crucified(word,human)`)
and divinity (`god(word)`). In the parallel edition’s English
extract E11 from New Advent, the relative clause places the
crucifixion in the flesh and the main clause calls Jesus Christ
true God.
To credit the council with both claims about the Word, we must
identify Jesus Christ with the Word and take the confession as
the council’s own. The accompanying note says that the council
condemns a refusal to make that confession.

The [source note](../../sources/06-one-nature/README.md#try-changing-the-subject)
connects the passion in the flesh to the Word **jointly** under
3 and 10. The summary alone cannot tell us which anathema warrants
even the narrower claim that the Word suffered in his humanity.

A fuller reading appears in *The geometry of agreement*, under
“What did the council itself say?” The clause quoted there from
3 describes sufferings willingly endured in the flesh. The author
takes the subject of the verb to be the Word. On that reading,
the council presupposes that the Word suffered when it rejects
a division between the worker of miracles and the sufferer.
Counting that presupposition as an affirmation would give us
independent grounds for suffering. The registered mapping leaves
it out so we can see what depends on 10 alone.

The extract from 10 gives us only part of the canon. None of the
24 [catalog records](../../sources/catalog.json) belongs to `553`,
and neither the [two texts of John](../../sources/_texts/README.md)
nor the 13 [First1KGreek editions](../../sources/_texts/first1k/editions.json)
supply an edition of the council.

### A separate control from Cyril

What would independent evidence for suffering look like?
In the confession Cyril of Alexandria requires, we can inspect
the grammar of the claims about suffering and crucifixion side
by side. The entry [cyril-cross](../../sources/catalog.json#L125-L140)
belongs to `Cyril12`, Cyril of Alexandria, *Twelve Anathemas*,
Anathema 12, object of the required confession
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)).

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

My tentative gloss is “the Word of God, having suffered in flesh and
having been crucified in flesh.” Both accusative participles agree
with Λόγον, and each has its own σαρκὶ. The agreement identifies the
bearer of both events, while the repetition makes the qualification
explicit for each. The genitive τοῦ Θεοῦ qualifies “Word”. To take
“of God” as the further predication `god(word)` would require another
step.

Even here the grammar leaves a choice. The [Cyril mapping](04-ephesus.md#cyril12--cyril-of-alexandria-twelve-anathemas)
takes the required content as asserted, identifies the bearer as
`word`, and renders each dative as the human respect. A reader who
understands flesh strictly as bodily tissue could suspend both
translations, since the vocabulary cannot express that distinction.

The editors grant both events directly, though the inference
runs only one way. Keeping just `suffered(word,human)` leaves
crucifixion OPEN, whereas keeping just the crucifixion recovers
suffering by [`cross`](../../casaubon/corpus.py#L70-L73). Neither
participle denies suffering in divinity. Cyril gives us independent
grounds for suffering. Whether the council does so in 3 still
turns on whom we take to have endured the sufferings.

### Which difference must a witness preserve?

To distinguish suffering in humanity from suffering in divinity
we must keep the Word as subject. The [original exchange](../../sources/06-one-nature/dialogue.txt#L2-L15)
changes the subject instead. In lines 12–14 A asks about the
Word’s crucifixion in the flesh (SUPPORTED), infers his suffering
in the flesh by `cross` (SUPPORTED), and asks whether the Father
suffered in the flesh (OPEN).
The middle result survives a reduction to lines 2 and 13. Starting
with no grants or readings, A needs only the shared document with
all 15 grants. A’s private reading of nature plays no part.

```dialogue
use 553
A by cross
```

The trials vary the two grants assigned to anathema 10, keeping
the other 13 grants of `553` and all 21 other documents fixed.
**Withheld** removes both grants. **Narrow** adds back only a claim
of suffering, `suffered(word,human)`, taking the joint summary to
warrant the event without specifying crucifixion or assigning
the claim to either anathema.

Two hypothetical readings also start from Withheld. **Child**
adds only `suffered(child,human)`. Because 2–3 identify Mary’s
child with the Word, the rule `passion` attributes the suffering
to the Word. Without `sameperson(child,word)` his suffering would
remain OPEN. **Both respects** attributes suffering to the Word
in humanity and divinity. Neither the attribution to the child
nor suffering in divinity has a local warrant in 10.

In all four alternatives the loss of `god(word)` blocks one proof
of Mary’s title, though 6 still supplies the title itself. Does
that loss also affect the readings of [“God suffered”](../../casaubon/dialogue.py#L47-L61)?
Both take the Word as subject and vary only the respect in which
he suffered. Neither requires a separate proof of `god(word)`.

All four claims in the table concern the Word. The two suffering
columns show whether `553` distinguishes the readings. The last
two columns give the minimum number of witnesses needed to tell
all eleven pairs apart and the number of selections of that size
that succeed.

| Assignment | Crucified in flesh | God | Suffered in humanity | Suffered in divinity | Minimum | Selections at minimum |
| --- | --- | --- | --- | --- | ---: | ---: |
| Registered | SUPPORTED | SUPPORTED | SUPPORTED | OPEN | 2 | 2 |
| Withheld | OPEN | OPEN | OPEN | OPEN | 3 | 33 |
| Narrow | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Child | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Both respects | OPEN | OPEN | SUPPORTED | SUPPORTED | 3 | 33 |

Two unanswered questions tell us as little about which sense a
reader chose as two affirmations do. Either tie costs us both
[original pairs of witnesses](../research/witnesses.md#why-two-become-five).
The only partners for `553` are `681` and `2014`. Neither can
distinguish the readings of suffering. Since no witness gains a distinction,
no new pair can take their place. Three witnesses still suffice,
as we see from the Alexandrian synod (`362`), Chalcedon (`451`),
and Constantinople III (`681`).

Narrow and Child preserve the distinction by different routes,
one directly and one through the identity of the child. In both,
divine suffering remains OPEN. Since suffering was the only
comparison at risk, **every** selection retains its coverage.
Each covers the [union of distinctions](../research/observations.md#what-does-a-collection-let-us-observe)
its members make independently. If a document gains or loses
one distinction, a selection’s coverage changes exactly when it
includes that document and no other witness to the distinction.

More generally, if we require at least *k* witnesses to distinguish
a pair, the change crosses that threshold precisely when the
document is selected alongside *k* − 1 others that distinguish it.
This counting consequence of [coverage](../../agda/Observations.agda)
is independent of the [theorem on pooled closure](../research/theory.md#one-theorem-about-all-selections).
We never combine the witnesses’ premises here.

We counted the 33 successful triples for each tied row separately.
The earlier study of single omissions asks more of its 28 triples.
Each must work for the registered mapping and for every single
omission from `553`.

The [offline test](../../tests/test_foundations_cross.py) compares
complete assignments separately with `assess` and `distinctions`.
It checks both signs by independent rule saturation and tries all
subsets of the 22 keys from size zero through the first successful
size (at most three). [Answers 57–58](../../agda/Sessions.agda#L758-L784)
certify the registered inference from crucifixion through `cross`,
while the alternatives and counts are Python checks.

The minimum cannot tell us whether to start with the Word’s
suffering or the child’s. Both readings restore it to two.
Neither that result nor the certificate can establish a translation.

```sh
python3.12 -B -m unittest tests.test_foundations_cross
```

## What does Athanasius count?

In our dialogue about Constantinople II, the reader C takes
*one nature* to count the natures distinguishable in the incarnate
Christ. On that reading one excludes two. What evidence would
justify attributing such a count to a writer?

In *Against the Arians* III we can follow *one* from a saying
Athanasius quotes to an explicit count of one nature in his own
explanation. The question is whose nature he counts.

In [`arians-3` §3](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L211-L214)
the Son speaks in a quotation marked John 10:30 in the margin.
In “ἐγὼ καὶ ὁ Πατὴρ ἕν ἐσμεν” (“I and the Father are one”)
the verb *ἐσμεν* is plural. To explain in what sense the two are
one, Athanasius reads the saying alongside the language of each
being in the other (John 14:10). Together the sayings show, on
his reading, identity of divinity and “ἑνότητα τῆς οὐσίας”
(“unity of essence”).

Could one individual simply bear two names? In
[`arians-3` §4](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L218-L243)
Athanasius rejects that inference, pairing “δύο μέν εἰσιν” (“they are two”)
with “Μία δὲ ἡ φύσις” (“yet the nature is one”). Here, in
Athanasius’s own explanation, the feminine *Μία* agrees with
*φύσις*. C has good reason to insist that the numeral really
does qualify *nature*.

The difficulty for C lies in what Athanasius counts as two.
The Father begets and the Son is begotten. For all that can be
said of both, the Son cannot be called Father. Yet Athanasius
denies that the Son is another God. He compares the sun and its
radiance. We can count them as two even though the light from
the sun shining in the radiance is one. The one nature, then, is
the divine nature Father and Son share. C would need a count of
the distinguishable natures of the incarnate Christ.

The other two readers in the dialogue, A and B, ask how Christ’s
divinity and humanity are related. The relation of begetter to
begotten tells us neither that the natures are united without loss
of distinction (A’s reading, `union`) nor that they are mixed
(B’s reading, `fusion`). All three readings belong to the modern
dialogue about `553`. The analogy establishes no historical influence
on the council.

### Which extra premise would exclude two?

To see whether sharing an essence excludes two natures in Christ,
a trial reader R takes the Son to be the Word and tentatively
renders the relation in §3 as `sameessence(word,father)`.
The rendering retains both names while leaving the manner of
generation unspecified. R begins a fresh [dialogue](../dialogues/README.md)
without documents, commitments, or readings. The
[reader key](../../sources/_texts/first1k/README.md) itself supplies
no document or grant.

```dialogue
R + sameessence(word,father)
R ? united                   # OPEN
R ? fusion                   # OPEN
R read nature number
R ? one nature               # OPEN
R ? count(natures,two)       # OPEN
push
R + count(natures,one)
R ? count(natures,two)       # OPPOSED
pop
R ? count(natures,two)       # OPEN
```

Sharing an essence leaves all three readers’ questions OPEN in
this fragment. Between `push` and `pop`, R tries the extra assumption
that “one” counts Christ’s natures. Only then does the count rule
exclude two. Withdrawing the assumption restores `OPEN`. Under
`553` the same rule excludes one because the editors grant two.

### Would one essence also exclude two natures?

R’s first rendering tells us that Father and Son share an essence
but gives no number. Perhaps that omission alone explains why the
count of two natures remains OPEN. To try an explicit count while
keeping the subject of §3 in view, R borrows `count(essences,one)`
from the [`553` mapping of Anathema 1](../../sources/06-one-nature/case.json#L8-L11)
in a fresh session, leaving aside the count of three hypostases.
The selection is hypothetical. Taking all of `553` would settle
the very question at issue, since Anathemas 7–8 already supply
two natures.

```dialogue
R + sameessence(word,father)
push
R + count(essences,one)
R ? count(natures,two)       # OPEN
pop
push
R + count(natures,one)
R ? count(natures,two)       # OPPOSED
pop
R ? count(natures,two)       # OPEN
```

R keeps the numeral and changes what it counts. One essence
excludes two essences but leaves `count(natures,two)` OPEN.
Only the supposition of one nature gives `!count(natures,two)`.
Each `pop` leaves R with the relation alone. Even an explicit
count of the essence Father and Son share leaves C’s question
about the incarnate Christ unanswered.

### Edition and wording

The XML attributes *Oratio III contra Arianos* to Athanasius. William
Bright’s printed edition dates from 1884, the digital publication
from 2018. The short Greek excerpts above retain the wording and
accents unchanged, with surrounding punctuation omitted. The English
renderings are tentative local glosses.

Open Greek and Latin, [First1KGreek upstream XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

```sh
python3.12 -B -m casaubon.patristics arians-3 3
python3.12 -B -m casaubon.patristics arians-3 4
```

<a id="check-the-proof-boundary"></a>

## What the certificates establish

With Constantinople II (`553`) as their only source, B and C
both receive OPPOSED. B asks about fusion, C about a count of
one nature. The [certificates for Answers 52–54](../../agda/Sessions.agda#L691-L732)
let us see which of the two objections depends on the very
evidence A needs. In Answer 52, `proof-2` supplies the denial of
fusion needed to derive `united`. In Answer 53 it directly opposes
B’s reading. Answer 54 derives a different denial, that of C’s
claim, from the count of two.

As Mixture showed, a denial can coexist with an affirmation.
To establish OPPOSED for B, Answer 53 also needs `absent-6`.
It shows that any derivation of fusion from these premises would
lead to an impossibility, expressed in Agda by the empty type.
This map gives a constructive negation of derivability. The signed
denial `proof-2` alone could never do that work.

[Forward closure and backward certificate search](../../agda/README.md#what-the-check-establishes)
start from the same grants and rules. The first works out what
follows, while the second works back from a question to its grounds.
Agda checks the proofs in the emitted contexts. Where Answer 53
pairs a denial with a proof of absence, [Answer 59](../../agda/Sessions.agda#L792-L794)
pairs two proofs of absence, one for each sign of
`suffered(father,human)`. The Father’s suffering remains `OPEN`
in this fragment. The additional trials above run in Python.

A can confess “one incarnate nature” and still distinguish two
natures because the first formula describes their union. Only
on C’s reading do the formulas give incompatible counts of the
same thing. To decide what a speaker at Constantinople meant,
we would still need to hear what the speaker went on to infer.
