# Does one supplier per sign preserve disagreement?

[Investigations](README.md) · [Executable comparison](../../tests/test_inquiry_voice_compression.py)

Arius writes that the Son did not exist before he was begotten.
The bishops at Nicaea condemn that claim. The letter and the creed
seem to give us both sides of the dispute.

Athanasius attributes the same claim to his opponents. Why give
them a separate entry in our notes? If we set the letter aside,
their entry may be all that remains of one side of the dispute.

## Whose affirmation would remain?

Does Athanasius tell us what his opponents wrote or what he thinks
they must admit? In [*Against the Arians* I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
the plural *γράφοντες εἰρήκατε* (my tentative gloss, “you said in writing”)
assigns the words about the Son’s absence to the addressees.
The [comparison with §20](../history/countervoice.md) shows why
the verb matters. There Athanasius argues that if the Son
once did not exist, God once lacked truth. He does not tell us whether
his opponents conceded that consequence. In §11 he tells us what
they wrote.

On the strength of that report I give the addressees a voice of
their own on the question of the Son’s existence before his begetting.
If we recorded only Athanasius’s act of reporting, we would have
no further affirmation to set beside the letter.
Neither reading identifies the addressees with Arius or establishes
independent transmission.

How do we know that Arius affirms what the bishops deny? The
[catalog](../../sources/catalog.json) gives us both passages.
In his letter to Eusebius of Nicomedia,
[Arius](https://www.fourthcentury.com/urkunde-1/) writes
*καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*
(§4, opening clause, Urkunde 1, Theodoret column).
Following the [case notes](../../sources/01-nicaea/README.md), I isolate
the first alternative, begetting, and take Arius to speak for himself.
If he were still reporting an opponent, we would lose that attribution.

I call the claim that the Son did not exist before he was begotten
*prior absence*. The negative belongs to the claim itself, so Arius
**affirms** prior absence. Casaubon calls the Son the Word and
records the affirmation as `priorabsence(word)`.

The bishops quote the same claim in the creed of
[325](https://www.fourthcentury.com/urkunde-24/) (Closing anathemas, second reported proposition,
Urkunde 24, Greek after Dossetti). Their words are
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
it with fewer. Here one reader affirms what the other denies.
But can we discard the entry for the opponents in §11 and still
tell whether a dispute remains when either reader withdraws?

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
every question. Can we still give all four answers?

Suppose we keep A’s affirmation and B’s denial.
We can still mention the claim under C’s name by changing C’s `+`
to a bare report (`~`). What disappears is the entry crediting the
opponents with affirming the claim.

With all three readers present the answer is still BOTH. We can
replace every appeal to C’s affirmation with an appeal to A’s.
This is the reasoning of the two-voice proof
[RepeatedGrant.sameVerdict](../../agda/Attribution.agda#L300-L318).

Once A leaves, that substitution fails. The first three moves and
the B&C question suffice to see the loss. In the shortened record
we have B’s denial and C’s report.
No [rule](../../casaubon/corpus.py) mentions either sign of prior
absence, so we cannot recover the affirmation from the remaining
premises. Only the second answer changes, from BOTH to OPPOSED.
Keeping C’s affirmation instead moves the failure to the last
question, when C leaves.

For any selection of these readers, then, we need only ask which
suppliers remain. The [supplier theorem](theory.md#one-theorem-about-all-selections)
gives conditions under which pooling whole documents simply combines
their conclusions. Here the same shortcut works for individual
grants because neither sign can follow from other premises.

## Which speakers are indispensable?

In the full record A and B disagree, and so do C and B. Either
affirmer can leave and the other will still disagree with B.
Only B belongs to both pairs, so only B’s departure ends the dispute.
By keeping A as the sole affirmer we have made A indispensable too.

How far does this reasoning go? Suppose each speaker in a finite
group may supply either sign, both, or neither. As before, each
sign requires a supplier. We keep one supplier for each sign
present, possibly the same person twice. A speaker whose denial
we keep may therefore lose an affirmation. When someone withdraws,
we remove all that speaker’s grants from both records and leave
everyone else’s entries as they stood in each.

One speaker who grants both signs suffices for a pooled verdict of
BOTH. To detect a dispute we compare what each speaker can establish
separately. We need an affirmer and a **different** denier, even if
either also supplies the other sign.

If the pool falls short of BOTH, three verdicts remain possible.
We get SUPPORTED for the affirmation alone, OPPOSED for the denial
alone, and OPEN when neither sign follows in this fragment. To
recover the exact verdict we ask separately whether each sign follows.

For any of these yes-or-no questions, a *witness* is a set of
speakers whose grants suffice for a yes. The two opposing pairs
in the dialogue are witnesses to a dispute. If even one witness
omits the departing speaker, it survives intact. Conversely, any
set that suffices after the withdrawal already sufficed before it,
since the remaining speakers keep exactly the same grants.
So when the answer starts at yes, it turns to no precisely when
the departing speaker belongs to every witness.

Those indispensable speakers form the *intersection* of the witnesses.
**Two records agree initially and after every single withdrawal precisely
when both lack witnesses or both have witnesses with the same
intersection.** The initial answer matters here. With no witnesses
the answer starts and stays no. With witnesses but no one common
to them all, it starts and stays yes.

For one sign, each supplier alone suffices. If two speakers supply
it, at least one remains whoever leaves. The same reasoning appears
in [Separation](../../agda/Separation.agda#L103-L117), a little further
down in `Deletion.delete` (lines 141–146). Keeping just one supplier
makes that sign vulnerable. If the sign had at most one supplier
to begin with, the edit changes nothing. Since the exact verdict
records both answers, it survives the edit throughout precisely
when neither sign has multiple suppliers.

For pooled BOTH we need one supplier of each sign. A single speaker
may suffice. If either sign is absent, neither record can give BOTH.
When both signs occur, the shortened record depends on everyone
chosen. It therefore preserves the answer exactly when every witness
in the full record includes all the chosen names. Since those names
themselves form a witness, they then give the intersection.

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

How often does the edit preserve pooled BOTH, and how often does
it preserve disagreement between speakers? Three speakers with
four possible positions each give 64 assignments. Some give us
more ways to shorten the record than others.

For each sign we count the original suppliers together with our
choice of whom to keep. If no one supplies it, there is just one
possibility. Otherwise we can keep any of three names. For each
name there are four possibilities for who else supplied the sign
(neither of the others, either one, or both). That gives 13 choices
per sign and 169 together. The middle column counts each choice
once if it works initially and after every single withdrawal.
The last counts individual errors across the 507 withdrawals alone.

| Observation | Choices preserving it | Wrong answers after a withdrawal |
| --- | ---: | ---: |
| Exact pooled verdict | 16 | 207 |
| Pooled BOTH | 52 | 171 |
| Distinct speakers | 52 | 213 |

Of the 52 choices that preserve pooled BOTH, only 34 also preserve
opposition between speakers. Even with the speakers’ positions
fixed, we can pass either test and fail the other. Suppose A holds
both signs, B also affirms, and C remains silent.

If we keep A twice, the pool gives BOTH in each record as long
as A remains. Once A leaves, neither record has a denier. Yet
we hide B’s dispute with A from the outset.
If we keep B’s affirmation and A’s denial, we preserve the only
opposing pair. Now when B leaves, A alone still supplies both signs
in the full record. The shortened record shows only A’s denial.

To explain the tie we need count only choices that pass one test
and fail the other. Choices that pass both contribute equally to
the two totals. That includes every record missing a sign, since
neither BOTH nor a dispute is then possible.

Suppose first that we preserve pooled BOTH but lose the dispute.
If we had chosen two distinct suppliers, both would belong to
every witness for BOTH, including every opposing pair. They would
then form the only opposing pair, preserving the dispute too.
So we must have chosen one person twice, as we did with A.

That person must be the sole supplier of one sign, or both signs
would survive their departure in the full record. Someone else must
share the other sign for there to be a dispute to hide. These
conditions suffice too. The chosen person alone can supply both
signs together, and without that person the unshared sign is gone.

With $m$ speakers we can choose that person in $m$ ways and the
unshared sign in two ways. Any nonempty subset of the other
$m-1$ speakers can share the remaining sign, giving
$2m(2^{m-1}-1)$ choices.

To preserve opposition while failing the BOTH test, we must choose
two different people. Any third supplier could oppose one of them,
so all grants lie on the chosen pair. The shortened record loses
BOTH whichever partner leaves. For the full record to give a
different answer, the remaining partner must supply both signs.
The affirmer may also deny, the denier may also affirm, or both
may do so. These three possibilities for each ordered choice of
affirmer and denier give $3m(m-1)$ choices. At three speakers each
formula gives 18. Adding the 34 choices that pass both tests
explains the tie at 52. At four speakers the formulas give
**56 and 36**, so the tie disappears.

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
