# Does one supplier per sign preserve disagreement?

[Investigations](README.md) · [Executable comparison](../../tests/test_inquiry_voice_compression.py)

Arius writes that the Son did not exist before he was begotten.
Athanasius says his opponents wrote as much. Why give them a separate
entry in our notes when the letter of Arius already shows us what
Nicaea condemned? Set the letter aside and the second entry may be
all that remains of one side of the dispute.

## Whose affirmation would remain?

In [*Against the Arians* I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
the plural *γράφοντες εἰρήκατε* (my tentative gloss, “you said in writing”)
assigns the words to the addressees. That attribution matters because,
as the [comparison with §20](../history/countervoice.md) shows, Athanasius
also draws consequences his opponents never concede. I give the
addressees a voice of their own here. Recording only Athanasius’s
act of reporting would add no affirmation. Neither reading identifies
the addressees with Arius or establishes independent transmission.

The [catalog](../../sources/catalog.json) helps explain why the same
claim carries opposite signs. In his letter to Eusebius of Nicomedia,
[Arius](https://www.fourthcentury.com/urkunde-1/) writes
*καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*
(§4, opening clause, Urkunde 1, Theodoret column).
Following the [case notes](../../sources/01-nicaea/README.md), I isolate
the first alternative, begetting, and take Arius to speak for himself.
If he were still reporting an opponent, we would lose that attribution.
Since the negative belongs to the claim about the Son, whom Casaubon
calls the Word, Arius **affirms** prior absence, `priorabsence(word)`.

In [325](https://www.fourthcentury.com/urkunde-24/), Closing anathemas, second reported proposition
(Urkunde 24, Greek after Dossetti), the bishops quote
*πρὶν γεννηθῆναι οὐκ ἦν*. The [mapping of §2](../../sources/01-nicaea/case.json)
takes the denial `!priorabsence(word)` from the condemnation surrounding
those words. Mere quotation would leave us without a denier.
A signed denial is a premise. It supplies no constructive proof
that an affirmation is impossible.

## What can an editor safely discard?

The [original dialogue](../../sources/01-nicaea/dialogue.txt) starts
without books, local premises or phrase readings. On prior absence
the letter alone gives SUPPORTED and the council alone OPPOSED.
Pooling their premises (`&`) gives BOTH even after we cut every
other question.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

In a fresh, empty session, A grants the letter’s affirmation (`+`)
and B the council’s denial (`-`). A third invented reader, C, speaks
for the opponents in §11, deliberately sharing A’s affirmation without
adding a document to the collection. We ask all three together,
then leave out each in turn.

```text
A + priorabsence(word)
B - priorabsence(word)
C + priorabsence(word)
A&B&C ? priorabsence(word)
B&C ? priorabsence(word)
A&C ? priorabsence(word)
A&B ? priorabsence(word)
```

The answers are BOTH, BOTH, SUPPORTED, BOTH. Keep A for the affirmation
and B for the denial by changing C’s `+` to a bare report (`~`).
Only the second answer changes, from BOTH to OPPOSED. The first three
moves and the B&C question suffice to show why. Once A leaves, we
have erased the only affirmation left to set against B’s denial.
Keeping C instead moves the failure to the last question, when C leaves.

The two-voice proof [RepeatedGrant.sameVerdict](../../agda/Attribution.agda#L300-L318)
explains why the first answer survives. We can replace every appeal
to C’s premise with an appeal to A’s so long as A remains.
The [supplier theorem](theory.md#one-theorem-about-all-selections)
explains when pooling whole documents simply combines their conclusions.
Here we can read both signs straight from the grants because no
[rule](../../casaubon/corpus.py) mentions either.

In [recovering attributions](attribution.md) we ask who took which
side. Here we know the names and must decide which to keep **before**
anyone leaves. A and B suffice if we want the fewest speakers who
disagree. Keeping one name per sign can erase a grant even from
a speaker we retain. And if A leaves, we cannot substitute C without
the entry we discarded.

## Which speakers are indispensable?

A speaker may supply either sign, both or neither. For each sign
present we keep one supplier, possibly the same person twice. When
someone leaves, we remove all their grants from both records.

The exact pooled verdict tells us which signs remain, including OPEN
when neither follows in this fragment. Asking only whether the pool
gives BOTH lets us ignore which sign went missing. To detect a dispute
we compare what each speaker can establish separately. We need an
affirmer and a **different** denier, even if either also supplies
the other sign.

In the dialogue A and B can witness a dispute, as can C and B.
Only B belongs to both pairs, so only B’s departure ends the dispute.
Keeping just A and B makes A indispensable too.

In any finite group, call a set of speakers sufficient for a yes
a *witness*. A withdrawal turns yes into no exactly when the departing
speaker belongs to every witness. So **two records agree initially
and after every single withdrawal precisely when both lack witnesses
or both have witnesses with the same intersection.** If witnesses
exist but have no one in common, the answer stays yes whoever leaves.

For one sign, each supplier alone suffices. Two suppliers therefore
protect it against one loss, as in the `Deletion.delete` argument in
[Separation](../../agda/Separation.agda#L103-L117). Keeping one makes
that sign vulnerable. The exact verdict survives the edit throughout
precisely when neither sign has multiple suppliers.

For BOTH, take one supplier of each sign. A single speaker may suffice.
When both signs occur, the shortened record depends on everyone chosen.
It therefore works exactly when every witness includes all the chosen
names. Since those names themselves form a witness, they then give
the intersection.

For a dispute we count only pairs of distinct speakers. If there
are none, the edit cannot create one. Otherwise choosing one person
twice fails immediately, and the chosen pair must lie in every
opposing pair. A pair can contain another pair only if they coincide.
So **when speakers disagree, the edit works throughout exactly when
the chosen names form the only unordered opposing pair.**

## Why do two different tests pass equally often?

Three speakers with four possible positions each give 64 assignments.
For each sign there is one empty record. Otherwise we can keep any
of three names, with four possibilities for who else supplies the
sign (neither, either or both). That gives 13 choices per sign and
169 together. The middle column counts each choice once if it works
initially and after every single withdrawal. The last counts individual
errors across the 507 withdrawals alone.

| Observation | Choices preserving it | Wrong answers after a withdrawal |
| --- | ---: | ---: |
| Exact pooled verdict | 16 | 207 |
| Pooled BOTH | 52 | 171 |
| Distinct speakers | 52 | 213 |

Of the 52 choices that preserve pooled BOTH, only 34 also preserve
opposition between speakers. Let A hold both signs, B also affirm
and C remain silent. Keeping A twice preserves every answer to the
BOTH question while hiding B’s dispute with A from the outset.
Keeping B’s affirmation and A’s denial preserves the dispute, yet
when B leaves, A alone still supplies both signs in the full record.
The shortened record shows only A’s denial.

The tie in the middle column depends on group size. If two distinct
chosen suppliers preserve BOTH, their pair lies in every witness,
including every opposing pair. So to preserve only the BOTH test
we must choose one person twice. That person must be the sole
supplier of one sign, or both signs would survive their departure.
Someone else must share the other sign for there to be a dispute to hide.
With $m$ speakers, choosing the person, the unshared sign and a
nonempty group to share the other
gives $2m(2^{m-1}-1)$ choices.

To preserve only opposition we must choose two different people.
Any third supplier could oppose one of them, so all grants lie on
the chosen pair. For BOTH to survive a partner’s loss in the full
record, one or both must also hold the other sign. These three
possibilities for each ordered choice of affirmer and denier give
$3m(m-1)$ choices. The counts are 18 apiece at three speakers but
**56 and 36** at four.

The [test](../../tests/test_inquiry_voice_compression.py) recomputes
what follows for every three-speaker choice and checks it against
the intersection criterion. It checks the formulas by enumerating
supplier sets for one through five speakers. The argument assumes
fixed suppliers and leaves aside proofs that need several speakers’
premises together.

Back in §11, the plural still assigns the words to the addressees.
It cannot tell us how many independent witnesses we have. If we
give the opponents their own entry, we can set aside the letter
and still say who, on Athanasius’s testimony, affirms what Nicaea
condemns.

```sh
python3.12 -B -m unittest tests.test_inquiry_voice_compression
```

The oration excerpt follows William Bright (1884), I §11, reader key
`arians-1`, [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)),
unchanged apart from excerpting. I consulted the local XML, catalog
and notes only. The external editions and variant Greek column remain
unconsulted.
