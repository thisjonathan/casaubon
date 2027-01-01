# Who endorses prior absence?

[Investigations](README.md) · [Case 01](../studies/01-nicaea.md) · [Executable check](../../tests/test_research_attribution.py)

“Before he was begotten he was not.” Can we cite both Arius and
the bishops at Nicaea for this claim about the Son of God? The last
two Greek words, οὐκ ἦν, occur both in Arius’s letter to Eusebius
of Nicomedia and in the creed. Yet a writer can quote the very
claim he condemns.

Suppose a reader noted that one witness affirmed the Son’s prior
absence and the other denied it, but left out the names. If we
learn that Arius affirmed it, the denial must belong to the
bishops. **One named answer suffices because we already know there
was a disagreement.** What should the reader record if even that
is in doubt?

We first trace the disagreement to the way we read each passage.
Then we ask how much of that reading we can recover from a record
of who affirmed or denied the claim. Even a complete record of
those answers leaves out the act of quotation. With Athanasius
we face the converse difficulty. We can see him quoting Peter,
but does he adopt Peter’s words as a premise of his own?

## What the words supply

I take the Greek and the editorial glosses from the
[local catalog](../../sources/catalog.json). The links identify the
editions behind those entries. I consulted neither the external
editions nor the variant Greek column mentioned in the catalog.

**`Arius` · §4, opening clause** · [arius-before](https://www.fourthcentury.com/urkunde-1/)

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

According to the [case notes](../../sources/01-nicaea/README.md)
on Theodoret’s *Church History* I.4, Arius has finished reporting an
opponent’s teaching by the close of the letter. If the report continued
into §4, we would lose our reason for crediting Arius with this claim.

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

If we knew only that the two texts between them supplied an
affirmation and a denial, could we be sure the witnesses disagreed?
Suppose the letter alone supplied both and the council remained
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

We vary only what we take directly from each text about prior
absence. We call such direct premises *grants*. All the
[other grants](../../sources/01-nicaea/case.json) stay fixed. Both
witnesses grant `begotten(word,father)`. The letter also grants
`beforeages(word)`, while the council adds `!created(word)`,
`sameessence(word,father)`, and `god(word)`. Placing the Son before
the ages leaves open whether he existed before his generation.
Indeed, no [rule](../../casaubon/corpus.py) uses or concludes either
sign of prior absence. So even when we combine the premises, an
affirmation or a denial can come only from a direct grant.
No phrase readings enter the comparison.

The table puts the letter first and the council second, so `+-`
represents the documented reading. The other eight assignments are
hypothetical. We count one observation per verdict on
`priorabsence(word)`. A gives the letter’s answer and C the council’s.
**Shared** keeps the conclusions both witnesses reach independently.
**Pool** combines their premises before drawing conclusions. Here a
sign survives in Shared if both grant it and in Pool if either does.
An affirmation alone gives SUPPORTED, a denial alone OPPOSED,
neither sign OPEN, and both signs BOTH.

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

In `+-` the letter’s affirmation and the council’s denial give
BOTH in Pool. Neither witness can supply the other’s answer, so
Shared gives OPEN. **Reversing the names changes neither answer.**
From Shared and Pool alone we cannot tell `+-` from `-+`. Once
we have narrowed the choice to those two rows, either named answer
settles which row we have.

When Pool gives just one sign, Shared tells us whether it has a
second witness. In `++` and `+0` the letter’s affirmation suffices
for SUPPORTED in Pool. Only in `++` does the council concur, so
only there does Shared give SUPPORTED. The same reasoning applies
to a denial. If Pool gives OPEN, neither witness supplies either
sign. Together Shared and Pool thus recover exactly the six pairs
we get by ignoring order.

Suppose instead that we choose **two columns in advance**. If we
keep A and Pool, we could mistake a bare report by the bishops for
assent. Both columns give SUPPORTED in `+0` and `++`. Would keeping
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

The two named answers are worth saving if we keep only verdicts.
In the [original dialogue](../../sources/01-nicaea/dialogue.txt) two
invented readers begin without commitments or phrase readings.
When they pool their premises, the proofs behind BOTH already name
the source of each sign. Even without those labels, four moves
suffice to recover the attribution. Each reader accepts one document
and then answers the same question (`?`) from that document alone.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
```

Reader answers SUPPORTED and Defender OPPOSED. That puts the letter
and the creed back in the documented order. But where in these answers
could we hear the bishops quoting the very claim they reject? Consider
a speaker who begins with no documents, commitments, or readings and
uses `~` to report the claim.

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

In [Athanasius’s reading of Peter](#does-athanasius-adopt-peters-premise)
the quotation is plain to see. The difficulty is deciding how much
of it Athanasius needs for his own argument.

## Does Athanasius adopt Peter’s premise?

In [*Against the Arians* II §12](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L577-L594)
Athanasius asks his readers to follow Peter’s words to the end.
How could Peter say that God **made** Jesus Lord and Christ without
implying that the Word was a creature? For Athanasius the clue lies
in what Peter added immediately afterwards.

> τοῦτον τὸν Ἰησοῦν, ὃν ὑμεῖς ἐσταυρώσατε
>
> This Jesus, whom you crucified.

The edition’s marginal note points to Acts 2:36. Peter addresses
the “you” of the accusation, but Athanasius asks the next question.
**Τί γάρ ἐστι τὸ σταυρούμενον ἢ τὸ σῶμα;** “For what is crucified except the body?”
The reference to crucifixion directs attention to Jesus’s body.
For Athanasius this explains why Peter’s “made” applies to the Word
in his human condition and leaves his divine essence out of view.

Because Athanasius relies on the crucifixion to explain “made”,
I take him to affirm that the Word was crucified in his humanity.
Call this claim **K**, `crucified(word,human)`. A more cautious reader
could take “the body” as specifying just what underwent crucifixion.
On that reading Peter alone says of Jesus himself that he was
crucified. Both readings identify Peter’s Jesus with the Word and
neither takes “made” to grant `created(word)`. They differ over
whether Athanasius himself grants K in §12.

### What could Athanasius and Cyril prove together?

Could we cite Athanasius alongside Cyril of Alexandria for the claim
that the Word suffered in his humanity? Call that claim **P**,
`suffered(word,human)`. Cyril’s [Anathema XII](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
requires confession of both suffering and crucifixion in the flesh.
On the reading of flesh as humanity in the
[catalog entry `cyril-cross`](../../sources/catalog.json#L125-L140),
`Cyril12` grants both P and K.

As the [two records of Cyril](theory.md#what-if-the-inference-itself-is-in-dispute)
illustrate, we can cite suffering directly or infer it from crucifixion
by the rule `cross`. The inference is ours. Athanasius was explaining
“made”, and we are asking what his explanation commits him to about
suffering.

Shared in the first table asked whether each witness could reach
the conclusion independently. A **common argument** requires the
same direct premises and permission to use the same rules. It is
minimal if removing any one of those inputs breaks the argument.

The [criterion for shared
proofs](agreement-topology.md#which-proofs-travel-together), with
[rule permissions included](../studies/04-ephesus.md#reproducing-the-comparison),
explains when adding K makes a minimal argument common. For a fixed
partner and vocabulary this happens precisely when the partner has
every input and the first reader lacks K alone. Adding K leaves
arguments that do without it unchanged and cannot supply a missing
permission.

Whether Peter’s words fill such a gap depends on how much else we
read. In [II §13](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L621-L639)
the opening conditional entertains an opponent’s account of when
the Saviour became Lord. Later, in his own explanation of the Word’s
lordship over us, Athanasius describes him as **σταυρῷ πάντας
λυτρωσάμενος** (“having redeemed all through the cross”). I take the
incarnate Word to have undergone that crucifixion. A reader who
takes the phrase to specify only the means of redemption could
withhold K here, leaving §12 decisive.

We could instead read §12 alongside [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
and leave §13 aside. There Athanasius explains why it is fitting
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
common grounds from OPEN to SUPPORTED. In both longer selections the
verdict stays SUPPORTED either way, but only one of them gives us
a way to tell the readings apart.

With §18.1 we can already cite both writers directly for P. If we
stopped at that proof, we would miss the second argument they gain
when Athanasius adopts Peter’s claim. With §13 even a complete list
of minimal arguments cannot recover the attribution in §12. Two
passages can warrant K, but the argument from K needs it only once.

Gregory of Nazianzus shows how two witnesses can agree on P without
sharing either argument. The [catalog’s `gregory-passion`](../../sources/catalog.json#L175-L190)
records a contrast of flesh and divinity in [Letter 101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml).
The adjectives concern capacity. The
[reading of the letter](../studies/12-gregory.md) in `Gregory101`
goes further by granting the event P, but omits K. So where a reader
of §12 alone reaches P from K by `cross`, Gregory supplies P directly.
Adding §18.1 gives them the direct argument alone on either reading.

Even with Cyril, withholding `cross` on Athanasius’s side removes the
argument from K. In every trial the partner supplies P directly to
the pool. An OPEN verdict on common grounds means that neither sign
follows from the inputs both readers accept in this fragment.

Reading on into §13 can thus help us decide whether to attribute
crucifixion to the Word on Athanasius’s authority. To decide whether
he takes that step *here*, we still have to judge what he means by
“the body” in §12.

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

From the repository root, the first command replays the original
dialogue. The second checks the four-move reduction and varies the
disputed grants in private copies. For all nine assignments it
compares predictions from the direct grants with the results of
separate and pooled forward closure. It checks all 16 subsets of
the four columns, including the empty set. It also checks the
inconsistent letter and deletion of the report. The third command
checks the [comparison with Athanasius](../../tests/test_grounds_scope.py).

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_research_attribution
python3.12 -B -m unittest tests.test_grounds_scope
```

In a fresh `python3.12 -B dialogue.py` session, Q represents the
quotation as interpreted above and A the reader of §12. Both begin
without documents, grants, or phrase readings.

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
