# Constantinople II · What does “one” rule out?

A speaker who confesses “one incarnate nature” might mean to exclude
the division of Christ. Why, then, should the phrase itself come under
suspicion at Constantinople II in 553? The difficulty lies in what
becomes of the distinction between divinity and humanity once the
speaker has affirmed their union.

In [two successive exchanges](../../sources/06-one-nature/dialogue.txt#L4-L7)
the same denial of fusion helps establish A’s reading of the phrase
and defeats B’s. For A the phrase describes a union that admits
neither fusion nor division. For B it means fusion itself. A third
reader, C, can dispense with fusion altogether and still meet an
objection. If the numeral counts the distinguishable natures of the
incarnate Christ, it conflicts with the count of two. Only on A’s
weak reading can the two formulas stand together in the selected
evidence from 553.

<a id="start-with-the-evidence"></a>

## What the anathemas distinguish

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
brings out the symmetry of [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
In **7** a speaker distinguishes the natures and goes on to divide
Christ into separate subsistences. In **8** a speaker appeals to
“one incarnate nature” to introduce a substance compounded from
divinity and humanity. If the objection in each case concerns the
inference, there is room both to distinguish the natures without
dividing Christ and to affirm their union without compounding them.

How much of that reading can we check against the words themselves?
The [catalog](../../sources/catalog.json) preserves neither transcription
nor gloss for Constantinople II, known in the dialogue as `553`.
The English questions belong to the dialogue. Only local records
were consulted here, and the external links identify the recorded sources.

For Chalcedon we can see how a count and restrictions on its sense
fit into a single Greek clause. The entry [chalcedon-natures](../../sources/catalog.json#L156-L174)
records **451**, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

In the [Chalcedon reading](05-chalcedon.md), *ἐν δύο φύσεσιν* gives
`count(natures,two)`. Two of the adverbs tell us what such recognition
excludes, *ἀσυγχύτως* giving `!fusion` and *ἀδιαιρέτως* giving
`!divided`. The exclamation mark records a denial. To see whether the
count can stand alongside both exclusions in `553`, we need to find
grounds for each there. The dialogue leaves `451` out.

<a id="locate-the-disputed-step"></a>

## Three readings of one phrase

The [editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
assigns premises to groups of anathemas. A direct grant is a claim
the editors take from a passage before any rule of inference applies.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

A’s proof needs both rows. The account of 7 raises the danger of
division, but the denial that rules it out comes from 4–5, along with
the affirmation of union. The denial of fusion comes from the joint
entry for 7–8, as does the count of two. Although
[case 11](../../sources/11-counterpositions/README.md#L13-L14) associates
fusion with 8, the mapping gives no separate lists for 7 and 8.

A, B and C share all these grants. What each chooses privately is the
question to be answered when the phrase occurs. The line numbers
refer to their original exchange.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

Why do B and C both meet with **OPPOSED**? A reader might agree with
A that union excludes fusion and still insist with C that “one”
counts distinguishable natures. Accepting the very denial that defeats
B would leave that reader’s difficulty untouched. One nature so counted
is incompatible with two. A alone can affirm both “one nature” and
“two natures” here because the weak union rule leaves the number
unspecified.

The same care about what is counted explains why the distinction of
natures need not lead to the division feared in anathema 7. Nothing
in the rules carries a count of two natures over to two subjects.
Indeed, the same principle of exact counting that excludes C’s one
nature rules out two subjects on the strength of `count(subjects,one)`.
The editors also grant `!divided` independently.

A’s success leaves much of miaphysite Christology unspecified.
The checker can neither determine which sense a historical speaker
intended nor pronounce an anathema on the speaker. Even where a
writer explicitly counts **one nature**, as in
[Athanasius’s example](#what-does-athanasius-count), we still need to
know whose nature he counts. In the dialogue we can isolate a narrower
issue first. How much of the difference between A, B and C depends
on the denial of fusion?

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

The catalog search returns no excerpts. The source listing shows
the grants of `553` and their consequences. The two replays give the
original exchanges in [case 06](../../sources/06-one-nature/dialogue.txt)
and [case 11](../../sources/11-counterpositions/dialogue.txt).
The last command starts a [dialogue](../dialogues/README.md).
Each block begins in a fresh session without documents, commitments
or readings. Comments give the expected results.

The first ten moves retain lines 2–11 of case 06. The trial readers
share `553` throughout. The last four moves are hypothetical checks
on the wording of their questions and on division.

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

At A’s first question the program reports `AMBIGUOUS` before making
any typed judgment. Once a reader chooses a sense, both
[English forms](../../casaubon/dialogue.py#L43-L59) use that reader’s
`nature` setting. Adding or dropping *incarnate* therefore leaves each
answer intact. Even B’s choice of the fusion reading commits B to
nothing about whether fusion occurred.

### What changes if B’s question becomes a commitment?

In the [counterpositions study](11-counterpositions.md#index-by-signed-objection)
a hypothetical speaker called Mixture asserts what B merely asks about.
The first three moves retain [line 8](../../sources/11-counterpositions/dialogue.txt#L8)
and [lines 33 and 35](../../sources/11-counterpositions/dialogue.txt#L33-L35)
of case 11. The additional question tests whether A’s proof survives
once the contrary assertion is available alongside the denial.

```dialogue
Second uses 553
Mixture + fusion             # OPEN before commitment
Second&Mixture ? fusion      # BOTH
Second&Mixture ? united      # SUPPORTED
```

The initial `OPEN` belongs to Mixture alone, for whom neither sign
follows before the commitment. Second already has `!fusion` from
`553`, so the answer under that document alone is `OPPOSED`. Pooling
the two speakers’ premises gives `BOTH` for fusion. Since the denial
remains available, it can still do its part in the proof of `united`.
The pooled verdict tells us nothing about independent agreement
between the speakers.

### What changes when T denies fusion?

To see what the denial contributes, we need a case in which it is
initially missing. Using `553` would supply it at once. In a fresh
session T makes three hypothetical local commitments and asks all
three questions before adding `!fusion`.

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

At first neither sign of `united` or `fusion` follows from T’s
premises under these rules. The one addition supplies A’s missing
premise and directly opposes B’s claim. C’s answer stays fixed because
the count of two has ruled out one all along. The experiment thus
separates the two grounds for opposition even though the full
document gives the same verdict on both questions.

## Does the minimum depend on crucifixion?

A witness can give the same answer to two questions for quite
different reasons. For a reader trying to tell the senses apart,
however, the answers have to differ. This is why the value of `553`
to the collection depends on a passage about the passion even though
we have been following its account of union.

With the registered readings, two witnesses suffice to distinguish
all eleven pairs of senses within seven phrases. Each pair of senses
must receive different answers from at least one of the witnesses
read on its own. The [single omissions study](../research/observations.md#the-clause-that-changes-the-minimum)
finds that withholding crucifixion alone raises the minimum from two
witnesses to three. The distinction lost is between suffering in the
flesh and suffering in divinity.

Could an editor decline **both** grants from anathema 10 and still
distinguish the readings of “God suffered”? Yes, if the editor has
independent grounds for suffering in the flesh and leaves suffering
in divinity open. Whether the local evidence affords those grounds
is a harder question.

### What survives for 553?

For [Constantinople II, anathema 10](https://www.papalencyclicals.net/councils/ecum05.htm),
the [case file](../../sources/06-one-nature/case.json#L31-L34) assigns
`crucified(word,human)` and `god(word)`. To check that assignment
against the wording we would need to see whether the Word himself is
the subject of crucifixion, whether a qualification locates the event
in his humanity and whether the same subject is called God.

The [source note](../../sources/06-one-nature/README.md#try-changing-the-subject)
connects the passion in the flesh to the Word **jointly** under 3 and 10.
It gives no wording by which to allocate that description between them.
Even an editor prepared to take only human suffering from 10 would
therefore be locating the claim more precisely than the summary allows.

There is no second local witness to settle the matter. None of the 24
[catalog records](../../sources/catalog.json) belongs to `553`, and
neither the [two texts of John](../../sources/_texts/README.md) nor the
titles in the 13 [First1KGreek editions](../../sources/_texts/first1k/editions.json)
supply an edition of the council. The external links here identify
unconsulted sources. We can see what evidence would bear on the
choice by turning to a confession for which the wording does survive
in the catalog.

### A separate control from Cyril

The entry [cyril-cross](../../sources/catalog.json#L125-L140)
belongs to `Cyril12`, Cyril of Alexandria, *Twelve Anathemas*,
Anathema 12, object of the required confession
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)).

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

My tentative gloss is “the Word of God, having suffered in flesh and
having been crucified in flesh.” The two accusative participles agree
with Λόγον, and each has its own σαρκὶ. We can thus identify the bearer
of both events and see the qualification repeated. The genitive
τοῦ Θεοῦ qualifies “Word”. To take “of God” as the further predication
`god(word)` would require another step.

Even here the grammar leaves a choice. The [Cyril mapping](04-ephesus.md#cyril12--cyril-of-alexandria-twelve-anathemas)
takes the required content as asserted, identifies the bearer as
`word` and renders each dative as the human respect. A reader who
understands flesh strictly as bodily tissue could suspend both
translations because the vocabulary lacks that distinction.

On the registered reading each event supplies a direct grant. The
dependence runs only one way if we retain just one grant at a time.
The first alone gives `suffered(word,human)` and leaves crucifixion
OPEN, whereas the second recovers suffering by [`cross`](../../casaubon/corpus.py#L70-L73).
The Greek gives both participles, and neither supplies a denial of
suffering in divinity. Cyril’s confession serves only as a control.
It shows how a reader might have independent grounds for suffering
without supplying a word of the missing text of Constantinople II.

### Which difference must a witness preserve?

In the [original exchange](../../sources/06-one-nature/dialogue.txt#L2-L15)
the route to suffering runs through crucifixion. Lines 12–14 give
SUPPORTED for the Word’s crucifixion, SUPPORTED for his suffering by
`cross` and OPEN for the Father’s suffering. The middle result survives
a reduction to lines 2 and 13. Starting with no grants or readings,
A needs only the shared document, which supplies all 15 grants.
A’s private reading of nature plays no part.

```dialogue
use 553
A by cross
```

The trials vary the two grants assigned to anathema 10 while keeping
the other 13 grants of `553` and all 21 other documents fixed.
**Withheld** leaves 10 unassigned. **Narrow** adds only
`suffered(word,human)` to that remainder, taking the joint summary at
its least specific about the event without deciding which anathema
supplies it.

Two hypothetical stress tests start again from Withheld. **Child**
adds only `suffered(child,human)`. The rule `passion` can then attribute
that suffering to the Word because 2–3 already identify the child with
the Word. Without `sameperson(child,word)` this route leaves the Word’s
suffering OPEN. **Both respects** attributes suffering to the Word in
humanity and divinity. Neither extra attribution has a local warrant
in 10.

All four predicates in the table concern the Word. The two readings
of [“God suffered”](../../casaubon/dialogue.py#L47-L61) vary only the
respect in which he suffered. Neither requires a separate proof of
`god(word)`. The last two columns give the smallest number of witnesses
that distinguish all eleven pairs and the number of selections of
that size that succeed.

| Assignment | Crucified in flesh | God | Suffered in humanity | Suffered in divinity | Minimum | Selections at minimum |
| --- | --- | --- | --- | --- | ---: | ---: |
| Registered | SUPPORTED | SUPPORTED | SUPPORTED | OPEN | 2 | 2 |
| Withheld | OPEN | OPEN | OPEN | OPEN | 3 | 33 |
| Narrow | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Child | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Both respects | OPEN | OPEN | SUPPORTED | SUPPORTED | 3 | 33 |

Narrow and Child recover exactly what matters about the registered
answer. In each, the Word’s suffering in humanity is supported while
his suffering in divinity remains OPEN. That silence concerns only
the selected fragment and rules. Withheld and Both respects lose the
distinction for opposite reasons. Withheld leaves both questions
unanswered, while Both respects supplies support for each. Either
tie raises the minimum by one. Even where the loss of `god(word)`
deprives the rule for the Marian title of a premise, anathema 6
still grants the title directly.

Why should different proofs preserve even the same selections?
The [union of distinctions](../research/observations.md#what-does-a-collection-let-us-observe)
gives the general reason. Suppose one document changes on just one
comparison. A selection’s coverage changes exactly when it contains
that document and no other selected witness separates the pair.
If another witness already separates it, the pair remains in the
union either way. Otherwise its presence depends entirely on the
changed document, provided that document was selected.

More generally, if at least *k* witnesses must separate the pair, the
change crosses the threshold precisely when the document is selected
alongside *k* − 1 other witnesses that separate it. All other
comparisons stay fixed. This counting consequence of
[coverage](../../agda/Observations.agda) is independent of the
[theorem on pooled closure](../research/theory.md#one-theorem-about-all-selections).
Here we compare the answers of individual witnesses without pooling
their premises.

Only the suffering comparison can change in these trials. Narrow and
Child therefore preserve **every** selection’s coverage. The
[only baseline pairs](../research/witnesses.md#why-two-become-five)
join `553` to `681` or `2014`, and neither companion separates suffering.
A tie in `553` defeats both pairs and can create no new one. Since
`362`, `451`, `681` still work, three suffice. The 33 triples answer
the question for each tied assignment separately. The earlier 28 had
to survive the registered mapping and every single omission from
`553` before the editor’s choice was known.

The [offline test](../../tests/test_foundations_cross.py) compares
complete assignments separately with `assess` and `distinctions`,
checks both signs by independent rule saturation and tries all subsets
of the 22 keys from size zero through the first successful size (at most
three). [Answers 57–58](../../agda/Sessions.agda#L758-L784) certify
the registered inference from crucifixion through `cross`. The
alternatives and counts are Python checks. Neither the certificate
nor the recovery of the original minimum can establish a translation.

```sh
python3.12 -B -m unittest tests.test_foundations_cross
```

## What does Athanasius count?

For anathema 10 we know the editors’ choice but lack the words
needed to assess it. With Athanasius we have the words, down to
an explicit count of one nature. The difficulty for C is to show
that Athanasius is counting the same thing.

In *Against the Arians* III,
[`arians-3` §3](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L211-L214),
the Son speaks in a quotation marked John 10:30 in the margin.
“ἐγὼ καὶ ὁ Πατὴρ ἕν ἐσμεν” (“I and the Father are one”) leaves the
plural verb in place. Athanasius reads the saying alongside the
language of each being in the other (John 14:10). Taken together,
the sayings show, on his reading, identity of divinity and
“ἑνότητα τῆς οὐσίας” (“unity of essence”).

If the same things can be said of Father and Son, could one individual
simply bear two names? In
[`arians-3` §4](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L218-L243)
Athanasius rejects that inference. His own explanation pairs
“δύο μέν εἰσιν” (“they are two”) with “Μία δὲ ἡ φύσις” (“yet the nature
is one”). The distinction between the Father who begets and the Son
who is begotten explains a telling exception among the predicates
they share. The Son cannot be called Father. Yet Athanasius denies
that the Son is another God. In his analogy one can count sun and
radiance as two while the light from the sun shining in the radiance
is one.

Of the three readers, C has the strongest verbal claim here. The
numeral really does qualify *nature*. But the nature Athanasius calls
one is the divine nature shared by Father and Son. To substitute C’s
count of the distinguishable natures of the incarnate Christ would
change the question. A’s `union` also preserves distinction, though
it requires premises about the union of divinity and humanity, while
B’s `fusion` would require their mixture. Neither follows from the
relation of begetter to begotten. All three readings belong to the
modern dialogue about `553`. The analogy establishes no historical
influence on the council.

### Which extra premise would exclude two?

In a fresh [dialogue](../dialogues/README.md), trial reader R begins
without documents, commitments or readings. The [reader key](../../sources/_texts/first1k/README.md)
supplies no document or grant. To isolate the step C would have to
take, R tentatively renders the relation in §3 as
`sameessence(word,father)`. This retains both names while leaving
the manner of generation unspecified.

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

The relation alone supplies neither sign of any of the three readings
in this fragment. Only when R hypothetically transfers “one” to
Christ’s natures does the count rule exclude two. Discharging the
supposition restores `OPEN`. Under `553` the same rule runs in the
other direction because the editors grant two.

### Would one essence also exclude two natures?

Perhaps the first rendering lost something by leaving the unity of
essence in §3 without an explicit count. In a fresh session R borrows
`count(essences,one)` from the [`553` mapping of Anathema 1](../../sources/06-one-nature/case.json#L8-L11).
This hypothetical selection leaves aside the count of three hypostases.
Using all of `553` would settle the very question at issue by supplying
two natures from Anathemas 7–8.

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

The numeral stays fixed as R changes what it counts. One essence
excludes two essences, yet leaves both signs of `count(natures,two)`
underivable in this fragment. Only the supposition of one nature
yields `!count(natures,two)`. Each `pop` leaves R with the relation
alone. Giving the unity of essence a number thus preserves the
distinction on which the reading of Athanasius depends.

### Edition and wording

The XML attributes *Oratio III contra Arianos* to Athanasius. The dates
1884 and 2018 belong respectively to William Bright’s printed edition
and the digital publication. The short Greek excerpts above retain the
wording and accents unchanged, with surrounding punctuation omitted.
The English renderings are tentative local glosses.

Open Greek and Latin, [First1KGreek upstream XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

```sh
python3.12 -B -m casaubon.patristics arians-3 3
python3.12 -B -m casaubon.patristics arians-3 4
```

<a id="check-the-proof-boundary"></a>

## What the certificates establish

A, B and C ask different questions of the same evidence. That is why
[Answers 52–54](../../agda/Sessions.agda#L691-L732) share a single
emitted context containing `553` alone. We can follow one piece of
evidence from A’s proof into B’s. Answer 52 uses `proof-2`, the signed
denial of fusion, to derive `united`. Answer 53 pairs `proof-2` with
`absent-6`, which maps any derivation of fusion in that context to the
empty type. Only the latter is constructive negation of derivability.
Answer 54 needs a different denial, derived by excluding a rival count.

[Forward closure and backward certificate search](../../agda/README.md#what-the-check-establishes)
share grants and rules. Agda checks the emitted contexts. The extra
questions above run in Python. In the full exchange
[answer 59](../../agda/Sessions.agda#L792-L794) is `OPEN` for
`suffered(father,human)` because neither sign follows in this fragment
under these rules.

The apparent conflict between one nature and two natures becomes
a contradiction on C’s reading because both formulas give exact
counts of the same thing. On A’s reading the denial of fusion helps
establish how divinity and humanity are united while leaving the
count of natures to a separate premise. The proof shows how that
reading can stand with the count of two. It cannot tell us which
sense a speaker at Constantinople intended.
