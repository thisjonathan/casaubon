# Constantinople II · What does “one” rule out?

A speaker who confesses “one incarnate nature” may mean to exclude
the division of Christ. Must the speaker also give up the distinction
between Christ’s divinity and his humanity? In the local account of
Constantinople II (553), much depends on what the speaker infers
from the confession.

In [two successive exchanges](../../sources/06-one-nature/dialogue.txt#L4-L7)
the very denial of [fusion](../glossary/theology.md#fusion) that helps establish A’s reading defeats
B’s. Where A understands the phrase to mean union without fusion or
division, B takes it to mean fusion itself. A third reader, C,
encounters a difficulty even if we set fusion aside. For C the
numeral counts the distinguishable natures of the incarnate Christ,
and on that reckoning one excludes two. Only on A’s weak reading
can the confession of one nature stand alongside the count of two
in the selected evidence from 553.

<a id="start-with-the-evidence"></a>

## What the anathemas distinguish

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
brings out a symmetry between [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
The speaker in **7** goes from distinguishing the natures to dividing
Christ into separate subsistences. The speaker in **8** goes from
“one incarnate nature” to a substance compounded from divinity and
humanity. If each objection concerns the inference, a speaker can
distinguish the natures without dividing Christ and affirm their
union without compounding them.

How far can we check this reading against the wording of the council?
For Constantinople II, called `553` in the dialogue, the
[catalog](../../sources/catalog.json) preserves neither transcription
nor gloss. The English questions belong to the dialogue.
The external links identify the sources cited in the local records,
which alone were consulted here.

At Chalcedon the count and the restrictions on its sense appear
together in a single Greek clause. The catalog entry
[chalcedon-natures](../../sources/catalog.json#L156-L174) records
**451**, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

In the [Chalcedon reading](05-chalcedon.md), *ἐν δύο φύσεσιν* gives
`count(natures,two)`. Two of the adverbs specify what such recognition
excludes. The editors render *ἀσυγχύτως* as `!fusion` and
*ἀδιαιρέτως* as `!divided`, using the exclamation mark for denial.
The grounds for holding the count together with both exclusions
must come from `553` itself, since the dialogue leaves `451` out.

<a id="locate-the-disputed-step"></a>

## Three readings of one phrase

The [editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
assigns premises to groups of anathemas. Each claim the editors
take from a passage before applying any rule of inference is a
*direct grant*.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

A’s proof needs both rows. Although the danger of division arises
in the account of 7, the editors take the denial of division from
4–5, where they also find the affirmation of union. For the denial
of fusion they turn to 7–8, the same entry that supplies the count
of two. Even though [case 11](../../sources/11-counterpositions/README.md#L13-L14)
associates fusion with 8, the mapping gives no separate lists for
7 and 8.

A, B and C share all these grants. Each reader privately chooses
which question to put to that common evidence when the phrase
occurs. The line numbers refer to the original exchange.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

The two **OPPOSED** verdicts conceal a difference. A reader could
agree with A that union excludes fusion and still insist with C that
“one” counts distinguishable natures. Denying fusion answers
B’s claim but does nothing to reconcile one nature so counted with
two. A alone can affirm both “one nature” and “two natures”
here because the weak union rule specifies no number of natures.

The danger of division in anathema 7 arises if we carry the count
of two natures over to two subjects. No rule licenses that step.
Indeed, the same principle of exact counting that excludes C’s one
nature rules out two subjects on the strength of `count(subjects,one)`.
The editors also grant `!divided` independently.

A’s modest claim leaves much of miaphysite Christology unspecified.
The checker can neither determine which sense a historical speaker
intended nor pronounce an anathema on the speaker. Even when a writer
expressly counts **one nature**, as in
[Athanasius’s example](#what-does-athanasius-count), we still need
to know whose nature he counts. The dialogue lets us isolate a
narrower issue first by varying the evidence for fusion while
keeping the count of two fixed.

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

The catalog search returns no excerpts, while the source listing
shows the grants of `553` and their consequences. The next two commands
replay the original exchanges in [case 06](../../sources/06-one-nature/dialogue.txt)
and [case 11](../../sources/11-counterpositions/dialogue.txt).
The last starts a [dialogue](../dialogues/README.md). Each dialogue
block begins in a fresh session without documents, commitments or
readings. Comments give the expected results.

The first ten moves retain lines 2–11 of case 06. With `553` still
shared by all three readers, the last four moves test hypothetical
changes of wording and ask about division directly.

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

A’s first question returns `AMBIGUOUS` before the program makes any
typed judgment. Once a reader chooses a sense, adding or dropping
*incarnate* leaves the answer intact because both
[English forms](../../casaubon/dialogue.py#L43-L59) use that reader’s
`nature` setting. Even B, in choosing the fusion reading, has yet to
say whether fusion occurred.

### What changes if B’s question becomes a commitment?

In the [counterpositions study](11-counterpositions.md#index-by-signed-objection)
a hypothetical speaker called Mixture asserts what B merely asks about.
The first three moves retain [line 8](../../sources/11-counterpositions/dialogue.txt#L8)
and [lines 33 and 35](../../sources/11-counterpositions/dialogue.txt#L33-L35)
of case 11. A fourth move asks whether A’s proof survives when the
pool contains both the assertion and the denial of fusion.

```dialogue
Second uses 553
Mixture + fusion             # OPEN before commitment
Second&Mixture ? fusion      # BOTH
Second&Mixture ? united      # SUPPORTED
```

The initial `OPEN` belongs to Mixture alone, since neither sign
follows for Mixture before the commitment. Second already has
`!fusion` from `553` and so gets `OPPOSED` on that document alone.
When the two speakers pool their premises, fusion receives `BOTH`.
The denial remains available for the proof of `united` even alongside
the assertion it opposes. The pooled verdict tells us nothing about
independent agreement between the speakers.

### What changes when T denies fusion?

Since `553` would supply the denial at once, T begins a fresh
session without the document. Three hypothetical local commitments
let T ask all three questions before adding `!fusion`.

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

At first T can derive neither sign of `united` or of `fusion` under
these rules. Denying fusion completes A’s proof and directly opposes
B’s claim, while C’s answer stays fixed. The count of two has ruled
out one all along.

## Which argument can the council share?

Where in the anathemas could A point to the whole of the argument
for union? The answer matters when we compare the council with
[Chalcedon, final confession](../../sources/05-chalcedon/case.json)
(`451`) or [Cairo, §§4–5](../../sources/07-wills/case.json) (`2014`).
Each of those passages supplies all three premises of A’s proof.
In the mapping of `553`, only by reading 4–5 together with 7–8
can we affirm union and exclude both division and fusion. If we
require one passage to supply a complete argument, neither comparison
yields agreement on `united`. Reading the council as a whole gives
us both the conclusion and the same grounds for it as each partner.

This is an instance of the [supplier theorem](../research/theory.md#one-theorem-about-all-selections).
For each premise we can point to a passage that supplies it without
establishing the conclusion. Reading those passages together lets
us apply the rule. But the [account of 7](../../sources/06-one-nature/README.md)
already describes the danger of dividing Christ. If the council
rejects that inference, why go back to 4–5 for the denial of division?

We can grant the objection and ask what A could then prove from
7–8 alone. The first row keeps the registered mapping. The next two
try successively stronger readings of 7–8, leaving 4–5 intact.

| Added to 7–8 | A’s answer from 7–8 alone | Partners sharing that proof with 7–8 |
| --- | --- | --- |
| None | OPEN | None |
| `!divided` | OPEN | None |
| `!divided`, `union` | SUPPORTED | 2014, 451 |

In the middle row A can exclude both division and fusion. What A
still lacks is the affirmation that the natures are united. Only
if 7–8 also supply `union` can A dispense with 4–5 in both comparisons.
The council as a whole gives exactly the same answer throughout,
since 4–5 already supply both grants. What turns on the missing
wording is **where the argument can begin and end**. We would need
to see whether the council itself affirms union in 7–8 or merely
reports the formula from which another speaker infers composition.

### Who can still give the argument for Mary’s title?

When [A asks whether Mary is *Theotokos*](../../sources/06-one-nature/dialogue.txt#L15),
the [proof](../../agda/Sessions.agda#L796-L804) goes straight to
[Anathema 6](../../sources/06-one-nature/case.json#L22-L24).
The editors take both this passage and the
[Catholic–Assyrian declaration of 1994, “Union and Marian titles”](../../sources/04-ephesus/case.json#L37-L49)
to affirm the title directly. The declaration also grants that Mary bore the Word in his
humanity and that the Word is God. The [rule for the title](../../casaubon/corpus.py#L76-L77)
therefore gives the two documents a second common argument as soon
as we take the birth from 2–3 and the divinity of the same subject
from 10. The answer to A’s question stays fixed. Even a list of
the [largest groups sharing a proof](../research/agreement-topology.md#L2196)
would hide the change, since everyone in this pair already belongs
to the larger group that grants the title directly.

The [comparison](../../tests/test_warrant_scope_553.py) keeps the other
21 documents separate. Two witnesses share a proof if the same
minimal set of direct grants suffices in each. Each row shows what we gain for *Theotokos*
by combining the indicated passages of `553` after first reading
them singly. In the second trial we withhold 6 on both sides.

| Passages of 553 | New agreements on the title | Partners sharing a new proof |
| --- | --- | --- |
| All six | None | 1994 |
| Without 6 | 1994, 431, 451, 681, Gregory101 | 1994 |

The declaration stands alone in the last column twice because
only `1994` directly supplies both premises of the new argument.
[Ephesus](../../sources/04-ephesus/case.json) and Chalcedon reach
the Word’s human birth by identifying Mary’s child with the Word.
They can thus use the same final rule while starting from different
premises. Withholding 6 makes agreement with all five depend on
combining passages. Which of them lose an argument they once shared
with the council?

To isolate the effect of omission, keep the council’s passages
together throughout. Of the [fifteen direct grants](../../tests/test_warrant_warrant_553.py)
in `553`, only the title can be withdrawn on its own while leaving
every affirmation and denial derivable as before. It follows that
all 21 comparisons of independently reached conclusions stay fixed.
The [test for a fixed witness](../research/theory.md#when-is-a-particular-comparison-safe)
explains where to look for a loss. Only a witness that grants the
title directly can lose it from the common premises. For each such
witness, we take just the premises it still shares with `553` and
ask whether they suffice for the title.

| Witness | Mary bore the Word in his humanity | The Word is God | Title from remaining common premises |
| --- | --- | --- | --- |
| Gregory101 | No | No | OPEN |
| 681 | No | Yes | OPEN |
| 1994 | Yes | Yes | SUPPORTED |

The two silences differ. Where [Gregory’s Letter 101](../../sources/12-gregory/case.json#L12-L16)
shares neither premise of the inference, [Constantinople III, Exposition following the five synods](../../sources/07-wills/case.json#L8-L15)
shares the divinity of the Word. Even so, the common premises leave
out the birth that connects him to Mary. Both witnesses still call
her *Theotokos* in their own right. Only the declaration shares
enough to recover the title once the direct argument is gone.

The council might itself have grounded the title in the identity
of the one Mary bore. To attribute that step to the council we
would need to see whether [Anathema 6](https://www.papalencyclicals.net/councils/ecum05.htm)
expressly gives his human birth and divinity as reasons for the
title or simply requires its confession. The local mapping supplies
only the title, and the catalog gives no wording for `553`. The
linked edition remains unconsulted. On the stronger reading the
argument shared with `1994` could already lie within 6 itself.

Withholding the denial of fusion from 7–8 shows why recovery matters.
Even with every other grant of `553` in place, A loses a premise for
union without fusion and B loses the very objection to fusion.
Both questions become OPEN in this fragment, while C’s numerical
reading remains OPPOSED by the count of two. Here the omission
changes what the council fragment can establish on its own.

Although Anathema 10 helps recover the title, no other passage
in the fragment can restore the crucifixion if we withhold it
from 10. Yet 10 alone shares with
[Leo’s Letter 28, V](../../sources/04-ephesus/README.md#god-suffered)
the premise from which each can infer suffering in the flesh.
Combining passages adds nothing to this independent comparison.
The crucifixion matters for a different reason when we return to
the problem of distinguishing readings.

## Does the minimum depend on crucifixion?

The proofs explain why B and C meet with different objections.
From the verdict OPPOSED alone, however, we could never tell which
question a reader had asked. For that we would need a witness that
answered the two questions differently.

How many witnesses would let us tell the readings apart throughout
the collection? With the registered readings, two suffice for all
eleven pairs of senses within seven phrases. For each pair at least
one of the two witnesses, read on its own, must give different
answers.

The value of `553` here turns on a passage about the passion. As
the [single omissions study](../research/observations.md#the-clause-that-changes-the-minimum)
shows, only one omission from the fragment raises the minimum from
two witnesses to three. Without the premise that the Word was
crucified in the flesh, the fragment ceases to distinguish suffering
in the flesh from suffering in divinity.

An editor could decline **both** grants from anathema 10 and still
distinguish the readings of “God suffered” by finding independent
grounds for suffering in the flesh while leaving suffering in
divinity open. Does the local evidence afford those grounds?

### What survives for 553?

For [Constantinople II, anathema 10](https://www.papalencyclicals.net/councils/ecum05.htm),
the [case file](../../sources/06-one-nature/case.json#L31-L34) assigns
`crucified(word,human)` and `god(word)`. To assess the first grant
we would need to know whether the Word himself is the subject of
crucifixion and whether a qualification locates the event in his
humanity. The second turns on whether that same subject is called God.

The [source note](../../sources/06-one-nature/README.md#try-changing-the-subject)
connects the passion in the flesh to the Word **jointly** under 3 and 10.
Since it gives no wording by which to divide the account between
them, even an editor who took only human suffering from 10 would
locate the claim more precisely than the summary allows.

No second local witness settles the matter. None of the 24
[catalog records](../../sources/catalog.json) belongs to `553`, and
neither the [two texts of John](../../sources/_texts/README.md) nor the
titles in the 13 [First1KGreek editions](../../sources/_texts/first1k/editions.json)
supply an edition of the council. The external links here identify
unconsulted sources. A confession whose wording the catalog does
preserve shows what we could learn from the grammar.

### A separate control from Cyril

The entry [cyril-cross](../../sources/catalog.json#L125-L140)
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
`word` and renders each dative as the human respect. A reader who
understands flesh strictly as bodily tissue could suspend both
translations, since the vocabulary cannot express that distinction.

On the registered reading each event supplies a direct grant, but
the inference from one event to the other runs only one way.
Retaining the first grant alone gives `suffered(word,human)`
and leaves crucifixion OPEN. Retaining the second grant alone recovers
suffering by [`cross`](../../casaubon/corpus.py#L70-L73). The Greek
gives both participles, and neither supplies a denial of suffering
in divinity.

Cyril’s confession serves only as a control. It shows what
independent grounds for suffering might look like, but supplies
no part of the missing text of Constantinople II.

### Which difference must a witness preserve?

In the [original exchange](../../sources/06-one-nature/dialogue.txt#L2-L15)
the proof of suffering depends on crucifixion. Lines 12–14 give
SUPPORTED for the Word’s crucifixion and hence, by `cross`, SUPPORTED
for his suffering, while the Father’s suffering remains OPEN.
The middle result survives a reduction to lines 2 and 13. Starting
with no grants or readings, A needs only the shared document with
all 15 grants. A’s private reading of nature plays no part.

```dialogue
use 553
A by cross
```

The trials vary the two grants assigned to anathema 10 while keeping
the other 13 grants of `553` and all 21 other documents fixed.
**Withheld** leaves 10 unassigned. To those remaining grants
**Narrow** adds only `suffered(word,human)`. It takes the joint
summary to warrant suffering in the flesh without specifying the
event further or deciding which anathema supplies it.

Two hypothetical alternatives start again from Withheld. **Child**
adds only `suffered(child,human)`. Since 2–3 already identify the
child with the Word, the rule `passion` can attribute that suffering
to the Word. Without `sameperson(child,word)` this route leaves the
Word’s suffering OPEN. **Both respects** attributes suffering to
the Word in humanity and divinity. Neither the attribution to the
child nor the addition of suffering in divinity has a local warrant
in 10.

All four predicates in the table concern the Word. The two readings
of [“God suffered”](../../casaubon/dialogue.py#L47-L61) vary only the
respect in which he suffered, so we can compare their answers in
the two columns on suffering. Neither reading requires a separate
proof of `god(word)`. The last two columns give the smallest number
of witnesses that distinguish all eleven pairs and the number of
selections of that size that succeed.

| Assignment | Crucified in flesh | God | Suffered in humanity | Suffered in divinity | Minimum | Selections at minimum |
| --- | --- | --- | --- | --- | ---: | ---: |
| Registered | SUPPORTED | SUPPORTED | SUPPORTED | OPEN | 2 | 2 |
| Withheld | OPEN | OPEN | OPEN | OPEN | 3 | 33 |
| Narrow | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Child | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Both respects | OPEN | OPEN | SUPPORTED | SUPPORTED | 3 | 33 |

Narrow and Child reach the same verdict by different routes.
Whether granted directly or attributed to the Word through his
identity with the child, suffering in humanity has support while
suffering in divinity remains OPEN. That silence concerns only the
selected fragment and rules. Withheld and Both respects lose the
distinction for opposite reasons. Where Withheld leaves both
questions unanswered, Both respects supplies support for each.
Either tie raises the minimum by one.

The loss of `god(word)` might seem to put the Marian title at risk
as well. Although the rule for the title loses a premise, anathema
6 still grants the title directly.

Why do exactly the same selections succeed under Narrow and Child
as under the registered reading? Each selection covers the [union of distinctions](../research/observations.md#what-does-a-collection-let-us-observe)
made by its witnesses. Suppose one document changes on just one
comparison. The change affects a selection’s coverage exactly when
the selection includes that document and no other selected witness
separates the pair. A second witness that separates the pair would
keep it in the union either way.

More generally, if at least *k* witnesses must separate the pair,
the change crosses the threshold precisely when the document is
selected alongside *k* − 1 others that separate it. All other
comparisons stay fixed. This counting consequence of
[coverage](../../agda/Observations.agda) is independent of the
[theorem on pooled closure](../research/theory.md#one-theorem-about-all-selections).
Here we compare the answers each witness gives on its own.

Since only the suffering comparison can change in these trials,
Narrow and Child preserve **every** selection’s coverage. The
[only baseline pairs](../research/witnesses.md#why-two-become-five)
join `553` to `681` or `2014`. Neither companion separates the two
readings of suffering, so a tie in `553` defeats both pairs and
can create no new one. Three witnesses still suffice, as the
selection `362`, `451`, `681` shows.

The 33 successful triples in each tied row need satisfy only the
assignment chosen for that row. The single omissions
study asks more of its 28 triples. Each must work both for the
registered mapping and for every single omission from `553`.

The [offline test](../../tests/test_foundations_cross.py) compares
complete assignments separately with `assess` and `distinctions`.
It checks both signs by independent rule saturation and tries all
subsets of the 22 keys from size zero through the first successful
size (at most three). [Answers 57–58](../../agda/Sessions.agda#L758-L784)
certify the registered inference from crucifixion through `cross`,
while the alternatives and counts are Python checks. Neither the
certificate nor the recovery of the original minimum can establish
a translation.

```sh
python3.12 -B -m unittest tests.test_foundations_cross
```

## What does Athanasius count?

For anathema 10 the local record gives us the editors’ choice
without the words we would need to assess it. With Athanasius we
have the words, even an explicit count of one nature. For that
count to help C, Athanasius would have to be counting the
distinguishable natures of the incarnate Christ.

In *Against the Arians* III,
[`arians-3` §3](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L211-L214),
the Son speaks in a quotation marked John 10:30 in the margin.
In “ἐγὼ καὶ ὁ Πατὴρ ἕν ἐσμεν” (“I and the Father are one”) the verb
remains plural. Athanasius reads the saying alongside the language
of each being in the other (John 14:10). Together the sayings show,
on his reading, identity of divinity and “ἑνότητα τῆς οὐσίας”
(“unity of essence”).

If the same things can be said of Father and Son, could one individual
simply bear two names? In
[`arians-3` §4](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L218-L243)
Athanasius rejects that inference, pairing “δύο μέν εἰσιν” (“they are two”)
with “Μία δὲ ἡ φύσις” (“yet the nature
is one”). Among the predicates they share there is a telling
exception. The Son cannot be called Father, for the Father begets
and the Son is begotten. Yet Athanasius denies that the Son is
another God. In his analogy one can count sun and radiance as two
even though the light from the sun shining in the radiance is one.

Of the three readers, C has the strongest verbal claim here. The
numeral really does qualify *nature*. Yet the nature Athanasius calls
one is the divine nature shared by Father and Son. To substitute
C’s count of Christ’s natures would change the question.

A’s `union` likewise preserves a distinction, though it requires
premises about the union of divinity and humanity. B’s `fusion`
would require their mixture. Neither follows from the relation of
begetter to begotten. All three readings belong to the modern
dialogue about `553`, and the analogy establishes no historical
influence on the council.

### Which extra premise would exclude two?

To isolate the step C would have to take, a trial reader R
tentatively renders the relation in §3 as `sameessence(word,father)`.
The rendering retains both names while leaving the manner of
generation unspecified. R begins a fresh [dialogue](../dialogues/README.md)
without documents, commitments or readings. The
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

The relation alone supplies neither sign of any of the three readings
in this fragment. Only when R hypothetically transfers “one” to
Christ’s natures does the count rule exclude two. Discharging that
supposition restores `OPEN`. Under `553` the same rule works in the
other direction, excluding one because the editors grant two.

### Would one essence also exclude two natures?

Perhaps the first rendering lost something by leaving the unity of
essence in §3 without an explicit count. In a fresh session R borrows
`count(essences,one)` from the [`553` mapping of Anathema 1](../../sources/06-one-nature/case.json#L8-L11),
leaving aside the count of three hypostases. The selection is
hypothetical. Taking all of `553` would settle the very question
at issue, since Anathemas 7–8 already supply two natures.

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

The numeral stays fixed as R changes what it counts. Although one
essence excludes two essences, neither sign of `count(natures,two)`
follows in this fragment. Only the supposition of one nature yields
`!count(natures,two)`, and each `pop` leaves R with the relation
alone. Giving the unity of essence a number thus preserves the
distinction on which the reading of Athanasius depends.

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

Since A, B and C differ only in the questions they ask of the evidence,
[Answers 52–54](../../agda/Sessions.agda#L691-L732) share a single
emitted context containing `553` alone. The signed denial of
fusion serves two purposes. In Answer 52, `proof-2` supplies a
premise for deriving `united`. In Answer 53, `proof-2` stands
alongside `absent-6`, which maps any derivation of fusion in that
context to the empty type. Only this map is a constructive negation
of derivability. Answer 54 requires a different denial, derived by
excluding a rival count.

[Forward closure and backward certificate search](../../agda/README.md#what-the-check-establishes)
share grants and rules. Agda checks the emitted contexts, while
the extra questions above run in Python. In the full exchange
[answer 59](../../agda/Sessions.agda#L792-L794) is `OPEN` for
`suffered(father,human)` because neither sign follows in this fragment
under these rules.

On A’s reading, then, a speaker can confess one nature while still
distinguishing Christ’s divinity from his humanity. The denial of
fusion that defeats B helps establish how the two are united,
leaving the count of natures to a separate premise. Only on C’s
reading do the formulas contradict one another, for only then do
both give exact counts of the same thing. The proof shows how
one nature and two natures can stand together on the selected
evidence. It cannot tell us which sense a speaker at Constantinople
intended.
