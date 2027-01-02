# Who endorses prior absence?

[Investigations](README.md) · [Case 01 · Nicaea and Arius](../studies/01-nicaea.md) · [Check the nine assignments](../../tests/test_research_attribution.py)

“Before he was begotten he was not.” Can we cite both Arius and
the bishops at Nicaea for this claim about the Son of God? The Greek
words οὐκ ἦν close a clause in Arius’s letter to Eusebius of
Nicomedia and another in the creed of Nicaea. Yet a writer can
quote the very claim he condemns.

Suppose a reader noted that one witness affirmed the Son’s prior
absence and the other denied it, but left out the names. If we
learn that Arius affirmed it, the denial must belong to the
bishops. **One named answer suffices because we already know there
was a disagreement.** What would we need to record to tell
whether they disagreed in the first place?

We first ask what entitles us to attribute a position to each
witness and how much of that evidence survives if we record only
their answers. Even a correct record of who denies a claim can
leave us unaware that the speaker quoted it.
In [Athanasius’s reading of Peter](#does-athanasius-adopt-peters-premise)
we face the converse difficulty. We can see whom Athanasius quotes,
but does he adopt Peter’s words as a premise of his own?

## What the words supply

Whose claim is it that the Son did not exist before he was begotten?
I take the Greek and the editorial glosses from the
[local catalog](../../sources/catalog.json).
The names `Arius` and `325` identify Arius’s letter to Eusebius and
the creed of Nicaea respectively. The links identify the editions
behind those entries. I consulted neither the external editions
nor the variant Greek column mentioned in the catalog.

**`Arius` · §4, opening clause** · [arius-before](https://www.fourthcentury.com/urkunde-1/)

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

Theodoret preserves the letter in his *Church History* I.4. According
to the [case notes](../../sources/01-nicaea/README.md), Arius first
reports an opponent’s teaching and gives his own account in the
last two paragraphs. If the report continued into §4, we would
lose our reason for crediting Arius with this claim.

Taking the first alternative, begetting, I read Arius as saying that
the Son lacked existence before he was begotten. Casaubon calls the
Son the Word and records the claim as `priorabsence(word)`. Since the
negative in οὐκ ἦν belongs to the claim, Arius **affirms** prior absence.

**`325` · Closing anathemas, second reported proposition** · [nicaea-before](https://www.fourthcentury.com/urkunde-24/)

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

The infinitive γεννηθῆναι stands alone where the letter has γεννηθῇ
followed by alternatives. The common ending cannot establish verbatim
borrowing. If the bishops spoke here in their own voice, they would
agree with Arius. If they merely reported the claim, only Arius would
be committed.

The catalog supplies the missing context. The proposition appears
among the anathemas, the formal condemnations in §2 of the creed.
We take the bishops’ condemnation to mean that they deny the claim
they quote. In `!priorabsence(word)` the absence belongs to the
quoted speaker’s claim and the `!` to the bishops’ response.

## Can the conflict be assigned from the verdicts?

Suppose we know that Arius’s letter and the creed of Nicaea
between them supply both an affirmation and a denial of the Son’s
prior absence. Can we be sure Arius and the bishops disagreed?
The letter alone might supply both while the council remained
silent. We would find both positions in the two texts and neither
in common, just as we would if the witnesses took opposite sides.

To rule out that possibility we assign each witness **at most one
sign** on the question of prior absence. A witness may affirm (+),
deny (-), or do neither (0). Now if we find both signs among the
premises, one witness must supply the affirmation and the other
the denial. We still need a way to put the names back.

The [comparison guide](../compare/README.md) holds Arius’s affirmation
fixed while varying the reading of the council’s words.
[Hidden bridges](hidden-bridges.md) locates the original clash, and
[Witnesses](witnesses.md) seeks the fewest documents that distinguish
fixed readings. Here we keep the two documents and ask how few
answers would identify each witness’s position if **both** readings
could vary.

We call the premises we take directly from a text its *grants*.
We vary only the grants about prior absence. All the
[other grants](../../sources/01-nicaea/case.json) stay fixed. Both
witnesses grant `begotten(word,father)`. The letter also grants
`beforeages(word)`, while the council adds `!created(word)`,
`sameessence(word,father)`, and `god(word)`. Placing the Son before
the ages leaves open whether he existed before his generation.
Indeed, no [rule](../../casaubon/corpus.py) uses or concludes either
sign of prior absence. So even when we combine the premises, an
affirmation or a denial can come only from a direct grant.
We ask about the claim directly, so no phrase readings enter the
comparison.

The table puts the letter first and the council second, so `+-`
represents the documented reading. The other eight assignments are
hypothetical. We count one observation per verdict on
`priorabsence(word)`. A gives the letter’s answer and C the council’s.
**Shared** keeps the conclusions both witnesses reach independently.
**Pool** combines their premises before drawing conclusions. Here a
sign survives in Shared if both grant it and in Pool if either does.
An affirmation alone gives SUPPORTED, a denial alone OPPOSED,
neither sign OPEN, and both signs BOTH. OPEN tells us only what
these premises and rules leave undecided.

| Assignment | A | C | Shared | Pool |
| --- | --- | --- | --- | --- |
| `++` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `+-` | SUPPORTED | OPPOSED | OPEN | BOTH |
| `+0` | SUPPORTED | OPEN | OPEN | SUPPORTED |
| `-+` | OPPOSED | SUPPORTED | OPEN | BOTH |
| `--` | OPPOSED | OPPOSED | OPPOSED | OPPOSED |
| `-0` | OPPOSED | OPEN | OPEN | OPPOSED |
| `0+` | OPEN | SUPPORTED | OPEN | SUPPORTED |
| `0-` | OPEN | OPPOSED | OPEN | OPPOSED |
| `00` | OPEN | OPEN | OPEN | OPEN |

In `+-` the letter affirms what the council denies. **Reversing the
names changes neither Shared nor Pool.** In both `+-` and `-+`
the witnesses have neither sign in common (OPEN),
but the pool contains both signs (BOTH). Once we know the choice
lies between these two rows, either named answer settles who affirms
and who denies.

When Pool gives just one sign, Shared tells us whether it has a
second witness. For instance, Pool gives SUPPORTED in both `++`
and `+0`, but only in `++` does Shared give SUPPORTED too. The
same reasoning applies to a denial. If Pool gives OPEN, neither
witness supplies either sign. Shared and Pool thus distinguish
exactly the six pairs we get by ignoring order.

Which **two columns chosen in advance** would identify each
witness’s position in all nine cases? If we keep A and Pool,
we could mistake a bare report by the bishops for assent. Both
columns give SUPPORTED in `+0` and `++`. Would keeping
Shared in place of Pool solve the problem? It would distinguish
those two rows, but now `+0` and `+-` look alike. Whether the bishops
merely report the claim or condemn it, Arius affirms it and the
bishops do not. A gives SUPPORTED and Shared gives OPEN either way.

Exchanging the witnesses shows why C paired with either Shared
or Pool fails in turn. That leaves **A and C as the unique smallest
set** that identifies all nine assignments. Each named verdict
gives one witness’s position, and no single column has more than
four values. Counting the distinct pairs of answers down the table
gives the same result. AC, A–Shared, A–Pool, C–Shared, C–Pool, and
Shared–Pool distinguish 9, 5, 7, 5, 7, and 6 classes respectively.

## What the reader can recover

In the [original dialogue](../../sources/01-nicaea/dialogue.txt)
we pool the premises of Arius’s letter and the creed of Nicaea.
The two proofs behind the verdict BOTH tell us who affirms the
Son’s prior absence (Arius) and who denies it (the bishops).
If we save only verdicts, four moves suffice to recover the
attribution. Two invented readers start without documents,
commitments, or phrase readings. Each accepts one document and
answers the same question (`?`) from that document alone.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
```

Reader answers SUPPORTED and Defender OPPOSED. But can we tell
from those answers that the bishops quoted the claim they rejected?
We can isolate the effect of quotation by asking a speaker with no
documents, commitments, or readings to report the claim (`~`) before
answering.

```text
Voice ~ priorabsence(word)
Voice ? priorabsence(word)
```

The first move records REPORTED without adding a grant. With or
without that move, the answer is OPEN because neither sign follows
in this fragment. Even all four columns together would miss the
difference between a bare report and silence.

Nor would the full proof of Nicaea’s OPPOSED tell us that οὐκ ἦν
occurs in the creed. It supplies the council’s denial and a separate
constructive proof that no affirmation can be derived in that context.
We owe our knowledge of the quotation to the framing of the passage.

## Does Athanasius adopt Peter’s premise?

In [*Against the Arians* II §12](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L577-L594)
Athanasius quotes the apostle Peter on the lordship of Jesus.
The edition’s marginal note points to Acts 2:36. For Athanasius,
Jesus is the Word of God, the Son. How then could Peter say that
God **made** Jesus Lord and Christ without implying that the Word
was a creature? Athanasius asks his readers to follow Peter’s
words to the end.

> τοῦτον τὸν Ἰησοῦν, ὃν ὑμεῖς ἐσταυρώσατε
>
> This Jesus, whom you crucified.

Peter accuses his hearers of crucifying Jesus. With the shift from
“you” to a question about the body, we hear Athanasius himself.
**Τί γάρ ἐστι τὸ σταυρούμενον ἢ τὸ σῶμα;** “For what is crucified except the body?”
For Athanasius, Peter’s reference to crucifixion directs attention
to Jesus’s body. That is why he takes Peter’s “made” to apply to
the Word in his human condition, leaving his divine essence out of view.

Because Athanasius relies on the crucifixion to explain “made”,
I take him to affirm that the Word was crucified in his humanity.
Call this claim **K**, `crucified(word,human)`. A more cautious reader
could take “the body” as specifying just what underwent crucifixion.
On that reading Peter alone says of Jesus himself that he was
crucified. Both readings identify Peter’s Jesus with the Word,
and neither takes “made” to imply that the Word was created
(`created(word)`). They differ over whether Athanasius himself
affirms K in §12.

### What could Athanasius and Cyril prove together?

Could we cite Athanasius alongside Cyril of Alexandria for the claim
that the Word suffered in his humanity? Call that claim **P**,
`suffered(word,human)`. Cyril’s [Anathema XII](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
requires confession of both suffering and crucifixion in the flesh.
On the reading of flesh as humanity in the
[catalog entry `cyril-cross`](../../sources/catalog.json#L125-L140),
we credit Cyril (`Cyril12`) with P and with the claim that the Word
was crucified in his humanity (K).

The [two records of Cyril](theory.md#what-if-the-inference-itself-is-in-dispute)
illustrate how we can cite suffering directly or infer it from
crucifixion by the rule `cross`. The inference is ours. In
*Against the Arians* II §12 Athanasius was explaining Peter’s use
of “made”. If we take him to affirm K there, we can infer P.
Would we then have the same grounds for citing both writers?

The Shared column in the first table records what both witnesses
can establish independently. They might reach the same conclusion
by different routes. An argument is **common** if the readers of
both texts accept every direct premise and permit every rule it uses.
It is minimal if removing any one of those inputs breaks the argument.

Since Cyril supplies K, readers who both accept the rule need only
find K in Athanasius to share the argument from crucifixion.
This is an instance of the [criterion for shared proofs](agreement-topology.md#which-proofs-travel-together)
with [rule permissions included](../studies/04-ephesus.md#reproducing-the-comparison).
For a fixed partner and vocabulary, adding K makes a minimal argument
common precisely when the partner has every input and the first
reader lacks K alone. Adding K cannot supply a missing permission
or change an argument that does without K.

Does §12 supply the only grounds we have for attributing K to
Athanasius? In [II §13](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L621-L639)
the opening conditional entertains an opponent’s account of when
the Saviour became Lord. Later, in his own explanation of the Word’s
lordship over us, Athanasius describes him as **σταυρῷ πάντας
λυτρωσάμενος** (“having redeemed all through the cross”). I take the
incarnate Word to have undergone that crucifixion. A reader who
takes the phrase to specify only the means of redemption could
withhold K here, leaving §12 decisive.

We could instead read §12 alongside [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
and leave §13 aside. In §18.1 Athanasius explains why it is fitting
to speak of the Word in terms of what happened to the body. The body
that suffered was his own. On the [personal reading of that
explanation](../studies/04-ephesus.md#athanasius--why-speak-of-the-words-birth-if-the-body-was-born)
this gives us P directly, without mentioning crucifixion. The table
shows the minimal arguments for P shared with `Cyril12` when both
readers accept all the rules.

| Selection for Athanasius | Only Peter grants K in §12 | Athanasius also grants K in §12 |
| --- | --- | --- |
| II §12 alone | None | K via `cross` |
| II §12 with *On the Incarnation* §18.1 | P | P and K via `cross` |
| II §§12–13 | K via `cross` | K via `cross` |

With §12 alone, crediting Athanasius with K changes the verdict on
common grounds from OPEN to SUPPORTED. Both readers can now infer
P from K, where previously they had no common argument for P.
Both longer selections give SUPPORTED either way. With §18.1 we can
already cite both writers directly for P, so adopting Peter’s claim
adds a **second argument** for suffering. On my reading of §13,
Athanasius already supplies K. Crediting him with K in §12 as well
gives us a **second passage** for the same premise. Even a complete
list of minimal arguments for these two sections together cannot
tell us whether he adopted Peter’s claim in §12.

If we compare Athanasius with Gregory of Nazianzus instead of Cyril,
the two witnesses can agree on P without sharing either argument.
The [catalog’s `gregory-passion`](../../sources/catalog.json#L175-L190)
gives us two adjectives from [Letter 101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml).
They contrast the capacity to suffer in the flesh
with impassibility in divinity. The
[reading of the letter](../studies/12-gregory.md) in `Gregory101`
goes further. We take Gregory to say that the Word did suffer in
his humanity (P), but leave out K. A reader who takes Athanasius
to affirm K in §12 alone can infer P by `cross`, while the reader
of Gregory has only the direct grant of P.
Adding §18.1 gives the two readers just one common argument,
the direct appeal to P, on either reading of §12.

Even with Cyril, the argument from K is lost if the reader of
Athanasius withholds permission to use `cross`. Pooling the premises
would conceal the loss. In every trial Cyril or Gregory supplies P
directly to the pool, even when neither P nor its denial follows
from the grounds both readers accept (OPEN in this fragment).

To decide whether Athanasius himself attributes crucifixion to the
Word *here*, we still have to judge what he means by “the body” in §12.

These selections are hypothetical. The [reader keys](../../sources/_texts/first1k/README.md)
`arians-2` and `incarnation` identify editions outside the registered
documents. I consulted the local catalog and Open Greek and Latin’s
First1KGreek XML for [William Bright’s 1884 edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg131/tlg2035.tlg131.1st1K-grc1.xml#L577-L639)
and [Archibald Robertson’s 1893 edition](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The Greek excerpts from II §§12–13 retain Bright’s wording with
line breaks adjusted. The English renderings are tentative local
glosses. The external editions and an independent text of Acts
remain unconsulted.

## Offline reproduction

Run these commands from the repository root to replay case 01,
check the attribution table, and [compare the readings of Athanasius](../../tests/test_grounds_scope.py).
The table check replays the four moves that give the separate
answers of Arius and the council. It varies their grants about
prior absence in private copies. It compares predictions from those
grants with separate and pooled forward closure for all nine assignments,
checks all 16 subsets of the four columns (including the empty set),
and tests the inconsistent letter and deletion of the report.

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_research_attribution
python3.12 -B -m unittest tests.test_grounds_scope
```

In a fresh `python3.12 -B dialogue.py` session, Q represents the
claim we attribute to Peter about the crucifixion. A represents a
reader of *Against the Arians* II §12 who first reports that claim
(`~`) and later adopts it (`+`). Both begin without documents, grants,
or phrase readings. We ask (`?`) whether suffering follows for A
alone and for the two speakers pooled (`A&Q`).

```dialogue
Q + crucified(word,human)
A ~ crucified(word,human)
A ? suffered(word,human)
A&Q ? suffered(word,human)
A + crucified(word,human)
A ? suffered(word,human)
```

The three questions give OPEN, SUPPORTED, and SUPPORTED. The pooled
proof at turn 4 cites Q’s grant from turn 1. A’s final proof cites
A’s own grant from turn 5. Each `+` shows OPEN before commitment.
Keeping only moves 3, 5, and 6 preserves the change in A’s answer.
The separate comparison tests whether both readers supply the same
grounds.

Forward closure and backward certificate search use the same premises
and rules. [Agda](../../agda/README.md) checks the original judgments
in their [emitted contexts](../../agda/Sessions.agda). Only Python
checks the counterfactuals here.
