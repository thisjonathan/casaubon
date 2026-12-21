# Constantinople II · What does “one” rule out?

How can a denial of fusion help establish “one incarnate nature”?
In [two successive exchanges](../../sources/06-one-nature/dialogue.txt#L4-L7)
A takes the phrase to mean union without fusion or division. B takes it
to mean fusion itself. The same denial in `553` supplies one of A’s
premises and directly opposes B’s claim.

<a id="start-with-the-evidence"></a>

## What the anathemas distinguish

The [local account of Constantinople II, 553](../../sources/06-one-nature/README.md#L3-L11)
summarizes [anathemas 7 and 8](https://www.papalencyclicals.net/councils/ecum05.htm).
In **7** a speaker passes from distinguishing natures to dividing Christ
into separate subsistences. In **8** a speaker uses “one incarnate nature”
to introduce a substance compounded from divinity and humanity. In each
case the dispute turns on what the speaker infers from the phrase.

The [catalog](../../sources/catalog.json) has no transcription or gloss
for `553`. The English questions belong to the dialogue language. Only
local records were consulted. External links identify the recorded sources.

For a Greek comparison, [chalcedon-natures](../../sources/catalog.json#L156-L174)
records **451**, Chalcedon, Definition, **Final confession, four adverbs**
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/chalcedon/chalcedonian_definition.shtml)).

> ἐν δύο φύσεσιν ἀσυγχύτως ἀτρέπτως, ἀδιαιρέτως, ἀχωρίστως γνωριζόμενον

Local gloss

> Recognized in two natures without confusion, change, division or separation.

The [Chalcedon reading](05-chalcedon.md) assigns *ἐν δύο φύσεσιν* to
`count(natures,two)`, *ἀσυγχύτως* to `!fusion` and *ἀδιαιρέτως* to
`!divided`. Can the count stand alongside both exclusions in `553` too?
The comparison leaves `451` outside the dialogue.

<a id="locate-the-disputed-step"></a>

## Three readings of one phrase

The [editorial mapping](../../sources/06-one-nature/case.json#L4-L34)
groups the grants by passage.

| Locator | Direct grants used here |
| --- | --- |
| [Anathemas 4–5](../../sources/06-one-nature/case.json#L16-L21) | `union`, `!divided`, `count(subjects,one)` |
| [Anathemas 7–8](../../sources/06-one-nature/case.json#L25-L30) | `count(natures,two)`, `!fusion` |

The denial of division relevant to 7 comes from 4–5. Although
[case 11](../../sources/11-counterpositions/README.md#L13-L14) associates
fusion with 8, the mapping gives no separate lists for 7 and 8.
Their joint entry supplies both the count and the denial of fusion.

| Original line and sense | Typed question | Why the answer changes |
| --- | --- | --- |
| 5 · A · `union` | `united` | **SUPPORTED** by the [weak union rule](../../casaubon/corpus.py#L74-L75) from `union`, `!fusion` and `!divided`. The rule requires no count. |
| 7 · B · `fusion` | `fusion` | **OPPOSED** directly by `!fusion`. The very denial that helped A now defeats B. |
| 9 · C · `number` | `count(natures,one)` | **OPPOSED** by `!count(natures,one)`. The [exact count rule](../../casaubon/corpus.py#L94-L101) derives it from `count(natures,two)` on the same axis. |

B and C reach the same verdict on different grounds. Even a reader
who agrees with A that union excludes fusion could insist that “one”
counts distinguishable natures. That reading still conflicts with two.
A alone can affirm both “one nature” and “two natures” here because
the weak union rule leaves the number unspecified.
What if a writer explicitly counts **one nature**? [Athanasius’s example](#what-does-athanasius-count)
turns on whose nature he counts.

The distinction also matters for anathema 7. Two natures are supported,
but two subjects are opposed. The count rule excludes two subjects
on the strength of `count(subjects,one)`. No rule carries the count of
natures over to subjects. The direct denial `!divided` stands separately.

The weak reading leaves much of miaphysite Christology unspecified.
The checker cannot decide which sense a historical speaker intended
or pronounce an anathema on the speaker.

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

The first two show the empty catalog result and the grants and
consequences of `553`. The next two replay the original exchanges in
[case 06](../../sources/06-one-nature/dialogue.txt) and
[case 11](../../sources/11-counterpositions/dialogue.txt).
The last command starts a [dialogue](../dialogues/README.md).
Each block begins in a fresh session with no documents, commitments
or readings. Comments give the expected results.

The first ten moves retain lines 2–11 of case 06. The last four are
hypothetical checks. A, B and C are trial readers. They share all of
`553` and choose senses privately.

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

The first question produces a diagnostic before any typed judgment.
Both [English forms](../../casaubon/dialogue.py#L43-L59) use the same
`nature` setting. Switching the wording alone leaves each answer intact.

### What changes if B’s question becomes a commitment?

The [counterpositions study](11-counterpositions.md#index-by-signed-objection)
offers a test. B merely asks about fusion. In this hypothetical exchange
Mixture asserts it. Does the added premise undo A’s proof? The first
three moves retain [line 8](../../sources/11-counterpositions/dialogue.txt#L8)
and [lines 33 and 35](../../sources/11-counterpositions/dialogue.txt#L33-L35)
of case 11. The last question is an additional control.

```dialogue
Second uses 553
Mixture + fusion             # OPEN before commitment
Second&Mixture ? fusion      # BOTH
Second&Mixture ? united      # SUPPORTED
```

Before commitment neither sign follows for Mixture alone. Pooling
Mixture’s `fusion` with Second’s `!fusion` changes the verdict on fusion
from `OPPOSED` under `553` alone to `BOTH`. The denial remains available
to prove `united`. The pooled result gives no evidence that the speakers
independently agree.

### What changes when T denies fusion?

In a fresh session, T makes three hypothetical local commitments.
Using `553` would supply `!fusion` from the outset. Here T adds it only
after asking all three questions once.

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

At first neither sign of `united` or `fusion` follows from these grants
and rules. The denial supplies the missing premise for `united` and
directly opposes `fusion`. The count of two rules out one throughout.

## Does the minimum depend on crucifixion?

The [single omissions study](../research/observations.md#the-clause-that-changes-the-minimum)
finds that withholding crucifixion alone raises the minimum from two
witnesses to three. Could an editor decline **both** grants from
anathema 10 and still distinguish the readings of “God suffered”?
Yes, if the editor can independently warrant suffering in the flesh.
The local evidence leaves that historical question unresolved.

### What survives for 553?

For [Constantinople II, anathema 10](https://www.papalencyclicals.net/councils/ecum05.htm),
the [case file](../../sources/06-one-nature/case.json#L31-L34) assigns
`crucified(word,human)` and `god(word)`. The [source note](../../sources/06-one-nature/README.md#try-changing-the-subject)
connects the passion in the flesh to the Word **jointly** under 3 and 10.
It gives no wording by which to allocate that description between them.
None of the 24 [catalog records](../../sources/catalog.json) belongs to
`553`. The [two texts of John](../../sources/_texts/README.md) and the
titles in the 13 [First1KGreek editions](../../sources/_texts/first1k/editions.json)
supply no edition of this council. The external links here identify
unconsulted sources.

So we cannot tell from the wording of 10 whether the Word himself
is the subject of crucifixion, whether a qualification locates that
event in his humanity, or whether the same subject is called God. Even the
weaker reading that takes human suffering alone from 10 goes beyond
what the joint summary locates. Neither reading settles what the
missing original says.

### A separate control from Cyril

For `Cyril12`, Cyril of Alexandria, *Twelve Anathemas*,
[cyril-cross](../../sources/catalog.json#L125-L140),
Anathema 12, object of the required confession
([Early Church Texts · Greek text](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)),
the catalog does preserve the words.

> τὸν τοῦ Θεοῦ Λόγον παθόντα σαρκὶ, καὶ ἐσταυρωμένον σαρκὶ

My tentative gloss is “the Word of God, having suffered in flesh and
having been crucified in flesh.” The two accusative participles agree
with Λόγον. Each has its own σαρκὶ. The genitive τοῦ Θεοῦ qualifies
“Word”. Turning “of God” into the further predication `god(word)`
would require another step. This is Cyril’s confession, quoted here
only as a control. It supplies no words for Constantinople II.

The [Cyril mapping](04-ephesus.md#cyril12--cyril-of-alexandria-twelve-anathemas)
takes the required content as asserted, identifies the bearer as
`word` and renders each dative as the human respect. A reader taking
flesh strictly as bodily tissue could suspend both translations because
the vocabulary lacks that distinction. On the registered reading each
event supplies a direct grant. Retaining only the first still gives
`suffered(word,human)` but leaves crucifixion OPEN. Retaining only the
second recovers suffering by [`cross`](../../casaubon/corpus.py#L70-L73).
These partial selections test dependence. The Greek gives both participles.
Neither supplies a denial of suffering in divinity.

### Which difference must a witness preserve?

In the [original exchange](../../sources/06-one-nature/dialogue.txt#L2-L15)
lines 12–14 give SUPPORTED for crucifixion, SUPPORTED for suffering by
`cross` and OPEN for the Father’s suffering. Lines 2 and 13 suffice
for the middle result in a fresh session with no grants or readings.
The shared document supplies all 15 grants. A’s private nature reading
does no work here.

```dialogue
use 553
A by cross
```

The following trials keep the other 13 grants of `553` and all 21 other
documents fixed. **Withheld** leaves 10 unassigned. **Narrow** adds
only `suffered(word,human)` to that remainder, testing the joint
summary at its least specific about the event. It makes no claim
about which anathema supplies it. Two stress tests start again from
Withheld. **Child** adds only `suffered(child,human)`, allowing
`passion` to use the identity already granted under 2–3. Without
`sameperson(child,word)` that route leaves the Word’s suffering OPEN.
**Both respects**
adds suffering of the Word in humanity and divinity. Neither extra
attribution has a local warrant in 10.

| Assignment | Crucified in flesh | God | Suffered in humanity | Suffered in divinity | Minimum | Selections at minimum |
| --- | --- | --- | --- | --- | ---: | ---: |
| Registered | SUPPORTED | SUPPORTED | SUPPORTED | OPEN | 2 | 2 |
| Withheld | OPEN | OPEN | OPEN | OPEN | 3 | 33 |
| Narrow | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Child | OPEN | OPEN | SUPPORTED | OPEN | 2 | 2 |
| Both respects | OPEN | OPEN | SUPPORTED | SUPPORTED | 3 | 33 |

All four predicates concern the Word. [“God suffered”](../../casaubon/dialogue.py#L47-L61)
asks only about the respect. Neither reading requires a separate proof
of `god(word)`. The Marian title remains a direct grant under 6 even
where the rule for the title loses a premise. OPEN concerns only the
chosen fragment and rules.

The [union of distinctions](../research/observations.md#what-does-a-collection-let-us-observe)
explains more than the minimum. Suppose one document changes on just
one comparison. A selection changes its coverage exactly when it contains
that document and no other selected witness separates that pair.
Indeed, the union of all other rows either already contains the pair
or leaves its presence entirely to that document. More generally, for
a requirement of at least *k* witnesses on that comparison, the threshold
changes precisely with the document selected and *k* − 1 other witnesses.
All other comparisons stay fixed. This is a counting consequence of
[coverage](../../agda/Observations.agda), independent of the
[theorem on pooled closure](../research/theory.md#one-theorem-about-all-selections).

Here the only possible change is the suffering comparison. Thus Narrow
and Child preserve **every** selection’s coverage despite different
proofs. Both respects fails even with human suffering supported, since
the two answers coincide. The [only baseline pairs](../research/witnesses.md#why-two-become-five)
join `553` to `681` or `2014`. Neither companion separates suffering.
Losing that distinction can create no new pair, and `362`, `451`, `681`
still work. The 33 triples solve each tied assignment separately.
The earlier 28 must survive a different family of editorial choices.

The [offline test](../../tests/test_foundations_cross.py) compares
complete assignments separately with `assess` and `distinctions`,
checks both signs by independent rule saturation and tries all subsets
of the 22 keys from size zero through the first successful size (at most
three). The target stays all eleven within-phrase comparisons across
seven phrases. No premises are pooled. [Answers 57–58](../../agda/Sessions.agda#L758-L784)
certify the registered route from a grant through `cross`. The alternatives
and counts are Python checks. The certificate cannot establish a translation.

```sh
python3.12 -B -m unittest tests.test_foundations_cross
```

## What does Athanasius count?

In *Against the Arians* III,
[`arians-3` §3](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L211-L214),
the Son speaks in a quotation marked John 10:30 in the margin.
“ἐγὼ καὶ ὁ Πατὴρ ἕν ἐσμεν” (“I and the Father are one”) leaves the
plural verb in place. Athanasius reads this saying alongside the language
of each being in the other (John 14:10). He takes the pair to show
identity of divinity and “ἑνότητα τῆς οὐσίας” (“unity of essence”).

If the same things can be said of Father and Son, could one individual
simply bear two names? In
[`arians-3` §4](../../sources/_texts/first1k/tlg2035.tlg132.1st1K-grc1.xml#L218-L243)
Athanasius rejects that inference. He makes a telling exception among
the predicates the Son shares with the Father. The Son cannot be called
Father. Athanasius’s own explanation pairs
“δύο μέν εἰσιν” (“they are two”) with “Μία δὲ ἡ φύσις” (“yet the nature
is one”). The Father begets and the Son is begotten. The distinction
persists even as Athanasius denies that the Son is another God.
Sun and radiance are two in his analogy, yet the light shining in the
radiance is one.

C’s `number` reading has the strongest verbal claim here. The numeral
really does qualify *nature*. But C counts the distinguishable natures
of the incarnate Christ. Substituting that count for the divine nature
shared by Father and Son changes the question. A’s `union` preserves
distinction too, though A needs premises about the union of divinity
and humanity. B’s `fusion` would require their mixture. Neither follows
from the relation of begetter to begotten. These three readings belong
to the modern dialogue about `553`. The analogy establishes no historical
influence on the council.

### Which extra premise would exclude two?

In a fresh [dialogue](../dialogues/README.md), trial reader R uses
`sameessence(word,father)` as a tentative rendering of the relation in §3.
It retains both names and leaves the manner of generation unspecified.
The [reader key](../../sources/_texts/first1k/README.md) supplies no
document or grant. R starts without documents, commitments or readings.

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

Neither sign of any of the three readings follows from the relation
alone in this fragment. Only the hypothetical transfer of “one” to
Christ’s natures triggers the count rule against two. Discharging that
premise restores `OPEN`. Under `553` the rule runs in the other direction
because the editors grant two.

### Would one essence also exclude two natures?

What if R gives the unity of essence in §3 an explicit count? In a
fresh session R makes a hypothetical selection from the existing
[`553` mapping of Anathema 1](../../sources/06-one-nature/case.json#L8-L11).
R borrows only `count(essences,one)`, leaving aside the count of three
hypostases. Using all of `553` would already supply two natures from
Anathemas 7–8.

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

The numeral stays fixed. One essence excludes two essences. Neither
sign of `count(natures,two)` follows in this fragment until R counts
one nature instead. That premise yields `!count(natures,two)`.
Each `pop` leaves R with the relation alone.

### Edition and wording

The XML attributes *Oratio III contra Arianos* to Athanasius. William
Bright’s printed edition dates to 1884 and the digital publication to
2018. Both dates concern editions. The short Greek excerpts above retain
the wording and accents unchanged, with surrounding punctuation omitted.
The English renderings are tentative local glosses.
Open Greek and Latin, [First1KGreek upstream XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg132/tlg2035.tlg132.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

```sh
python3.12 -B -m casaubon.patristics arians-3 3
python3.12 -B -m casaubon.patristics arians-3 4
```

<a id="check-the-proof-boundary"></a>

## What the certificates establish

[Answers 52–54](../../agda/Sessions.agda#L691-L732) share one emitted
context because all three readers rely on `553` alone. Answer 52 uses
`proof-2` to derive `united`. Answer 53 pairs that same proof of the
signed denial of fusion with `absent-6`, which maps any derivation of
fusion to the empty type. Only the latter is constructive negation of
derivability. Answer 54 derives its denial by excluding a rival count.

[Forward closure and backward certificate search](../../agda/README.md#what-the-check-establishes)
share grants and rules. Agda checks the emitted contexts. The extra
questions above run in Python. In the full exchange
[answer 59](../../agda/Sessions.agda#L792-L794) is `OPEN` for
`suffered(father,human)`. Neither sign follows in this fragment under
these rules.
