# Who endorses prior absence?

[Investigations](README.md) · [Case 01](../studies/01-nicaea.md) · [Executable check](../../tests/test_research_attribution.py)

In Arius’s letter to Eusebius of Nicomedia and again in the anathemas
of Nicaea, a clause about the Son before his begetting ends with
οὐκ ἦν. Whose assertion is it? On the reading examined here, Arius
affirms that the Son lacked existence before his generation. The
council quotes the proposition to condemn it.

Suppose we lost the names attached to the proofs and kept only two
answers about prior absence. From the shared verdict we would learn
that the witnesses have neither affirmation nor denial in common.
From the pooled verdict we would learn that between them they supply
both. **Reversing the attributions leaves the shared and pooled answers
unchanged.** Once we know that one witness affirms and the other denies,
a single answer tied to either name tells us who endorses the claim.
Even then, only the setting of the words can explain their place in
the anathemas.

What if a writer reasons from the very words he quotes? In
[Athanasius’s reading of Peter](#does-athanasius-adopt-peters-premise),
the answer can give him a second argument in common with Cyril
even when both already affirm that the Word suffered.

## What the words supply

I take the Greek and the editorial glosses from the
[local catalog](../../sources/catalog.json). The links identify the
editions behind those entries. I consulted neither the external
editions nor the variant Greek column mentioned in the catalog.

**`Arius` · §4, opening clause** · [arius-before](https://www.fourthcentury.com/urkunde-1/)

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

Earlier in the letter Arius reports an opponent’s teaching, but by
the close, according to the [case notes](../../sources/01-nicaea/README.md)
on Theodoret’s *Church History* I.4, he is speaking for himself.
If he were still reporting his opponent here, we would lose the
grounds for attributing the assertion to Arius.

Taking the first alternative, begetting, I read the clause as saying
that the Son lacked existence before he was begotten. Casaubon calls
that proposition `priorabsence(word)`. The negative in οὐκ ἦν already
belongs to the proposition, so Arius’s assent gives us a direct
affirmation of it.

**`325` · Closing anathemas, second reported proposition** · [nicaea-before](https://www.fourthcentury.com/urkunde-24/)

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

Where the letter has γεννηθῇ followed by a series of alternatives,
the anathema has the infinitive γεννηθῆναι alone. The common ending
cannot establish verbatim borrowing.

If the shorter clause expressed the council’s own view, Nicaea would
agree with Arius. Recognizing a quotation removes the presumption of
assent but leaves the council’s position undecided. If the council
merely reported the view, only Arius would be committed. The grounds
for a direct denial, `!priorabsence(word)`, lie in the part of Closing
anathemas §2 that the catalog describes and the excerpt omits.
The council condemns the view it quotes.

## Can the conflict be assigned from the verdicts?

The [comparison guide](../compare/README.md) varies the reading of
the council’s words. [Hidden bridges](hidden-bridges.md) locates the
original clash, and [Witnesses](witnesses.md) seeks the fewest documents
that distinguish fixed readings. Here we can vary the attribution on
either side. How much of the record of answers to `priorabsence(word)`
would we need to put the names back?

Each observation costs one verdict. A gives the letter’s answer and C
the council’s. For Shared we keep only the signed conclusions that
each witness can reach independently. For Pool we combine the premises
before drawing conclusions. When one witness affirms prior absence and
the other denies it, Shared returns OPEN because neither sign is common
to both. Pool returns BOTH because the combined premises supply grounds
for each sign.

The first place in each assignment belongs to the letter and the second
to the council. Each witness may affirm (+), deny (-) or omit (0) the
proposition. Only `+-` represents the documented reading. The eight
hypothetical alternatives vary the disputed grants alone, leaving the
[other grants](../../sources/01-nicaea/case.json) fixed. Both witnesses
grant `begotten(word,father)`. A also grants `beforeages(word)`, while C
adds `!created(word)`, `sameessence(word,father)` and `god(word)`.
No phrase readings enter the question.

Could the rest of the letter give Arius away? His claim that the Son
existed before the ages leaves open, on its own, whether the Son existed
before his generation. Indeed, no [rule](../../casaubon/corpus.py)
uses or concludes either sign of prior absence. On this question we
can therefore predict Shared by intersecting the signs granted directly
and Pool by taking their union.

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

The documented reading `+-` and its reversal `-+` both give OPEN under
Shared and BOTH under Pool. Since each witness can supply at most one
sign, BOTH tells us that the witnesses disagree. We cannot tell which
of them endorses prior absence, for exchanging the witnesses changes
neither the union nor the intersection. A verdict from either named
witness breaks the tie.

Why keep Shared if Pool already reveals the dispute? In `++` and `+0`
the letter affirms prior absence and Pool returns SUPPORTED. Only in
`++` does the council concur. Shared tells us whether the affirmation
in the pool has a second witness, and the same reasoning holds for a
denial. Together Shared and Pool recover exactly the six unordered
pairs. The limit of one sign per witness matters here. If the letter
alone supplied both signs and the council were silent, we would again
see OPEN under Shared and BOTH under Pool.

If we have to choose our observations before we know whether the
witnesses disagree, one named answer may tell us too little. Even
with the letter’s own verdict alongside Pool we could still mistake
the council’s silence in `+0` for agreement in `++`.

For all nine ordered assignments the **unique smallest set is A and C**.
Each named verdict has three possible values, identifying that witness’s
affirmation, denial or omission. No single column has more than four
values, and only one pair separates all nine rows. The pairs AC,
A–Shared, A–Pool, C–Shared, C–Pool and Shared–Pool distinguish 9, 5,
7, 5, 7 and 6 classes respectively.

## What the reader can recover

In the [original dialogue](../../sources/01-nicaea/dialogue.txt) two
invented readers begin without commitments or readings. When they
pool their premises, the proofs behind BOTH name the source of each
sign. Even if those labels disappear, we can still connect each
reader’s answer to the document that reader accepts. Four moves
preserve the connection.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
```

Since Reader accepts the letter and Defender the creed, their answers
of SUPPORTED and OPPOSED recover the documented order. Yet nothing in
either answer tells us that the council quoted the proposition it
rejected. Even all four columns together cannot distinguish a bare
report from silence, as we can see in this hypothetical exchange with
an initially uncommitted speaker.

```text
Voice ~ priorabsence(word)
Voice ? priorabsence(word)
```

The first move records REPORTED but adds no grant. Since the same
commitments yield the same consequences, the answer is OPEN with
or without the report. All we learn from OPEN is that neither sign
follows in this fragment.

Even the proof of Nicaea’s OPPOSED leaves us with this difficulty.
It gives us the council’s signed denial and, separately, a constructive
proof that no affirmation can be derived in that context. We could
know both facts without ever learning that οὐκ ἦν occurs in the
anathemas. Only the framing of the passage lets us hear in those
words the very assertion the council condemns.

## Does Athanasius adopt Peter’s premise?

At Nicaea the condemnation tells us how the council stands towards
the words it quotes. In [*Against the Arians* II §12](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L577-L594)
Athanasius has a different reason for attending to the limits of a
quotation. How could Peter say that God **made** Jesus Lord and Christ
without implying that the Word was a creature? Much depends, he argues,
on the words Peter added immediately afterwards.

> τοῦτον τὸν Ἰησοῦν, ὃν ὑμεῖς ἐσταυρώσατε
>
> This Jesus, whom you crucified.

The edition’s marginal note points to Acts 2:36. Peter addresses the
“you” of the accusation, but Athanasius asks the question that follows
in his exposition. **Τί γάρ ἐστι τὸ σταυρούμενον ἢ τὸ σῶμα;** “For what
is crucified except the body?” The body gives him a way to explain
“made”. Peter spoke of the Word in his human condition, leaving the
Word’s divine essence outside the scope of the verb.

Since the crucifixion does this explanatory work for Athanasius,
I take him to accept that the Word was crucified in the human
respect. Call this claim **K**, `crucified(word,human)`. A reader
could object that the answer “the body” specifies just what underwent
crucifixion, leaving the personal predication to Peter. Both readings
identify Peter’s Jesus with the Word. They differ over whether to
credit Athanasius himself with K in §12. Neither takes “made” to
grant `created(word)`.

### What could Athanasius and Cyril prove together?

The [two records of Cyril](theory.md#what-if-the-inference-itself-is-in-dispute)
already give us the relevant arguments. In [Anathema XII](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
the Word’s suffering and crucifixion in the flesh both belong to the
required confession. Reading flesh as the human respect, the
[catalog entry `cyril-cross`](../../sources/catalog.json#L125-L140)
gives `Cyril12` both K and **P**, `suffered(word,human)`. A reader can
start with P itself or infer P from K by the rule `cross`. The inference
is ours. Athanasius was explaining “made”. We are asking what his
explanation commits him to on the question of suffering.

Shared in the first table asks whether each witness can reach the
conclusion. A **common argument** requires the same direct premises
and permission to use the same rules. It is minimal if removing any
one of those inputs breaks the argument. The [criterion for shared
proofs](agreement-topology.md#which-proofs-travel-together), with
[rule permissions included](../studies/04-ephesus.md#reproducing-the-comparison),
explains when a change of attribution matters. For a fixed partner
and vocabulary, a minimal argument becomes common on adding K
precisely if the partner has every input and the first reader lacks
K alone. Adding K leaves every argument that does without it
unchanged and cannot supply a missing permission.

Whether Peter’s words fill such a gap depends on how much else we
read. In [II §13](../../sources/_texts/first1k/tlg2035.tlg131.1st1K-grc1.xml#L621-L639)
the opening conditional entertains an opponent’s account of when
the Saviour became Lord. Later, in his own explanation of the Word’s
lordship over us, Athanasius describes him as **σταυρῷ πάντας
λυτρωσάμενος** (“having redeemed all through the cross”). I take the
incarnate Word to have undergone that crucifixion. A reader who
takes the phrase to specify only the means of redemption could
withhold K here, leaving §12 decisive.

A different enlargement brings in [*On the Incarnation* §18.1](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L331-L333)
while leaving §13 aside. There Athanasius explains why it is fitting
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

Only in the first row does adoption change the answer on common
grounds from OPEN to SUPPORTED. Both longer selections give SUPPORTED
either way, for quite different reasons. With §18.1 the witnesses
already share the conclusion as a direct premise. A display that
stopped at that proof would hide the second argument they gain if
Athanasius adopts Peter’s claim. With §13 even a complete list of
minimal arguments cannot recover the attribution in §12. Two passages
can warrant K, but the argument from K needs it only once.

Changing partners brings out the role of the inference. The
[catalog’s `gregory-passion`](../../sources/catalog.json#L175-L190)
records a contrast of flesh and divinity in [Letter 101](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml).
The adjectives express capacity, while the [reading of the letter](../studies/12-gregory.md)
in `Gregory101` goes further and grants the event P. Since the
selected grants omit K, a reader who adopts K in §12 alone and
accepts `cross` can agree with Gregory about P without sharing an
argument for it. Adding §18.1 gives them the direct argument alone
on either reading. Even with Cyril, withholding `cross` on Athanasius’s
side removes the argument from K. In every trial pooling supplies P
directly from the partner. OPEN on common grounds means neither sign
follows from the shared inputs in this fragment.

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
without documents, grants or phrase readings.

```dialogue
Q + crucified(word,human)
A ~ crucified(word,human)
A ? suffered(word,human)
A&Q ? suffered(word,human)
A + crucified(word,human)
A ? suffered(word,human)
```

The three questions give OPEN, SUPPORTED and SUPPORTED. The pooled
proof at turn 4 cites Q’s grant from turn 1. A’s final proof cites
A’s own grant from turn 5. Each `+` shows OPEN before commitment. Keeping only
moves 3, 5 and 6 preserves the change in A’s answer. The separate
comparison above tests whether both readers supply the same grounds.

Forward closure and backward certificate search use the same premises
and rules. [Agda](../../agda/README.md) checks the original judgments
in their [emitted contexts](../../agda/Sessions.agda). Only Python
checks the counterfactuals here. Where Nicaea condemns the words
it quotes, Athanasius puts Peter’s words to work. How much of the
claim he makes his own remains a question for the reader of §12.
