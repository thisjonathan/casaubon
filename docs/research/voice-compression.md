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
assigns the words to the addressees. The [comparison with §20](../history/countervoice.md)
shows why the verb matters. There Athanasius argues that if the Son
once did not exist, God once lacked truth. He does not tell us whether
his opponents conceded that consequence. In §11 he tells us what
they wrote.

On the strength of that report I give the addressees a voice of
their own on the question of the Son’s existence before his begetting.
Recording only Athanasius’s act of reporting would add no affirmation.
Neither reading identifies the addressees with Arius or establishes
independent transmission.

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
without books, local premises, or phrase readings. On prior absence
the letter alone gives SUPPORTED and the council alone OPPOSED.
Pooling their premises (`&`) gives BOTH even after we cut every
other question.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

Two speakers are enough to show a disagreement, and we cannot do
it with fewer. If we also want to know whether the disagreement
survives without the letter, we need to decide what to record
about the opponents in §11.

In a fresh, empty session, A grants the letter’s affirmation (`+`)
and B the council’s denial (`-`). A third invented reader, C, speaks
for the opponents in §11, deliberately sharing A’s affirmation without
adding a document to the collection. We pool all three readers’ premises,
then leave out each reader in turn.

```text
A + priorabsence(word)
B - priorabsence(word)
C + priorabsence(word)
A&B&C ? priorabsence(word)
B&C ? priorabsence(word)
A&C ? priorabsence(word)
A&B ? priorabsence(word)
```

The answers are BOTH, BOTH, SUPPORTED, and BOTH. For the second
answer we have set aside the letter. B still denies prior absence,
and C still affirms it on Athanasius’s testimony.

In [recovering attributions](attribution.md) we ask who took which
side. Here we know the names. We choose one supplier for each sign
**before anyone withdraws** and use that same shortened record for
every question. Suppose we keep A’s affirmation and B’s denial.
We can still mention the claim under C’s name by changing C’s `+`
to a bare report (`~`). What disappears is the entry crediting the
opponents with affirming the claim.

The first three moves and the B&C question suffice to see the loss.
Without A, the shortened record gives us B’s denial and C’s report.
No [rule](../../casaubon/corpus.py) mentions either sign of prior
absence, so we cannot recover the affirmation from the remaining
premises. Only the second answer changes, from BOTH to OPPOSED.
Keeping C’s affirmation instead moves the failure to the last
question, when C leaves.

Why does the first answer survive? As long as A remains, we can
replace every appeal to C’s affirmation with an appeal to A’s.
This is the reasoning of the two-voice proof
[RepeatedGrant.sameVerdict](../../agda/Attribution.agda#L300-L318).
The [supplier theorem](theory.md#one-theorem-about-all-selections)
gives conditions under which pooling whole documents simply combines
their conclusions. For prior absence we can see directly why this
works even for individual grants. Each sign must come from someone
who grants it, so we need only ask which suppliers remain.

## Which speakers are indispensable?

In the full record A and B disagree, and so do C and B. Either
affirmer can leave and the other will still disagree with B.
Only B belongs to both pairs, so only B’s departure ends the dispute.
By keeping A as the sole affirmer we have made A indispensable too.

To see how far this reasoning goes, suppose each speaker in a finite
group may supply either sign, both, or neither. We keep one supplier
for each sign present, possibly the same person twice. A speaker
whose denial we keep may therefore lose an affirmation. When someone
withdraws, we remove all that speaker’s grants from both records
and leave everyone else’s entries as they stood in each.

One speaker who grants both signs suffices for a pooled verdict of
BOTH. To detect a dispute we compare what each speaker can establish
separately. We need an affirmer and a **different** denier, even if
either also supplies the other sign. And if we want the exact pooled
verdict, we must ask about each sign separately. A pool that falls
short of BOTH might give SUPPORTED, OPPOSED, or OPEN, the last when
neither sign follows in this fragment.

For each of these yes-or-no questions, call a set of speakers
sufficient for a yes a *witness*. The two opposing pairs in the
dialogue are witnesses to a dispute. If even one witness omits the
departing speaker, it survives intact. Conversely, any set that
suffices after the withdrawal already sufficed before it, since
the remaining speakers keep exactly the same grants. So a yes
turns into a no precisely for the speakers common to every witness.

Those speakers form the *intersection* of the witnesses. **Two
records agree initially and after every single withdrawal precisely
when both lack witnesses or both have witnesses with the same
intersection.** The initial answer matters here. With no witnesses
the answer starts and stays no. With witnesses but no one common
to them all, it starts and stays yes.

For one sign, each supplier alone suffices. If two speakers supply
it, at least one remains whoever leaves. The same reasoning appears
in [Separation](../../agda/Separation.agda#L103-L117) a little further
down, in `Deletion.delete` (lines 141–146). Keeping just one supplier
makes that sign vulnerable. The exact verdict survives the edit
throughout precisely when neither sign has multiple suppliers.

For BOTH, take one supplier of each sign. A single speaker may suffice.
When both signs occur, the shortened record depends on everyone chosen.
It therefore works exactly when every witness includes all the chosen
names. Since those names themselves form a witness, they then give
the intersection.

For a dispute we count only pairs of distinct speakers. If there
are none, the edit cannot create one. If there is a dispute, choosing
one person twice hides it immediately. Choosing two leaves just one
opposing pair in the shortened record. Each member is now indispensable,
so every opposing pair in the full record must include them both
for the answers to agree. That leaves room for only one pair, even
if its members can exchange roles. Conversely, if we keep that sole
pair, precisely the same withdrawals end the dispute in both records.
So **when speakers disagree, the edit works throughout exactly when
the chosen names form the only unordered opposing pair.**

## Why do two different tests pass equally often?

Three speakers with four possible positions each give 64 assignments.
For each sign there is one empty record. Otherwise we can keep any
of three names, with four possibilities for who else supplies the
sign (neither, either, or both). That gives 13 choices per sign and
169 together. The middle column counts each choice once if it works
initially and after every single withdrawal. The last counts individual
errors across the 507 withdrawals alone.

| Observation | Choices preserving it | Wrong answers after a withdrawal |
| --- | ---: | ---: |
| Exact pooled verdict | 16 | 207 |
| Pooled BOTH | 52 | 171 |
| Distinct speakers | 52 | 213 |

Of the 52 choices that preserve pooled BOTH, only 34 also preserve
opposition between speakers. Let A hold both signs, B also affirm,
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
With $m$ speakers, choosing the person, the unshared sign, and a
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
unchanged apart from excerpting. I consulted the local XML, catalog,
and notes only. The external editions and variant Greek column remain
unconsulted.
