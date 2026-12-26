# Does one supplier per sign preserve disagreement?

[Investigations](README.md) · [Executable comparison](../../tests/test_inquiry_voice_compression.py)

When Athanasius says that his opponents wrote of the Son’s absence
before his generation, does a reader of the letter of Arius need to
record the claim twice? For a dispute with Nicaea, one affirmation
seems enough. But suppose the reader sets the letter aside. Whether
the dispute survives now depends on whose words the reader heard in
the oration and whether the record kept a place for them.

**One name per sign preserves opposition between speakers through
every single withdrawal exactly when there is no opposing pair or
the chosen names exhibit the only unordered opposing pair.** A pool
can still contain both signs when that opposition disappears.

## Whose affirmation would remain?

In [*Against the Arians* I §11](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L518-L525)
the plural *γράφοντες εἰρήκατε* (my tentative gloss, “you said in writing”)
assigns the claim to the addressees. As the [comparison with §20](../history/countervoice.md)
shows, Athanasius can also draw consequences that his opponents never
concede. Here I allow a reader to represent the reported position in
its own right. A reader recording only Athanasius’s act of reporting
would contribute no affirmation. Neither decision identifies the
addressees with Arius or establishes independent transmission.

The [catalog](../../sources/catalog.json) gives two different grounds for
signing the proposition. In his letter to Eusebius of Nicomedia,
[Arius](https://www.fourthcentury.com/urkunde-1/) writes
*καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν*
(§4, opening clause, Urkunde 1, Theodoret column).
Following the [case notes](../../sources/01-nicaea/README.md), I take
the writer to be speaking for himself and isolate begetting, the first
alternative. The absence belongs to the proposition, so the letter
affirms `priorabsence(word)`. Continuing the earlier report of an
opponent here would remove the warrant for that attribution.

In [325](https://www.fourthcentury.com/urkunde-24/), Closing anathemas, second reported proposition
(Urkunde 24, Greek after Dossetti), *πρὶν γεννηθῆναι οὐκ ἦν* gives
the words under censure. The [mapping of §2](../../sources/01-nicaea/case.json)
draws `!priorabsence(word)` from the condemnation outside the excerpt.
Mere quotation would leave the council uncommitted, eliminating the
only denial in the example. A signed denial is a premise. It supplies
no constructive proof that an affirmation is impossible.

## What can an editor safely discard?

The [original dialogue](../../sources/01-nicaea/dialogue.txt) starts
without books, local grants or phrase readings. On prior absence the
letter gives SUPPORTED and the council OPPOSED. Deleting all the
other questions leaves their pooled BOTH intact.

```text
Reader uses Arius
Defender uses 325
Reader&Defender ? priorabsence(word)
```

For the next trial A takes only the letter’s affirmation and B only
the council’s denial. C deliberately shares A’s grant by speaking for
the reported opponents. These are invented readers in a fresh empty
session. C adds no document to the corpus.

```text
A + priorabsence(word)
B - priorabsence(word)
C + priorabsence(word)
A&B&C ? priorabsence(word)
B&C ? priorabsence(word)
A&C ? priorabsence(word)
A&B ? priorabsence(word)
```

The full answers are BOTH, BOTH, SUPPORTED, BOTH. If an editor keeps
A for the affirmation and B for the denial, the first answer survives.
The second falls to OPPOSED. The first three moves and the B&C question
alone exhibit the loss. Replacing C’s `+` with a report (`~`) gives
exactly that abbreviated record’s answers. Keeping C instead merely
moves the failure to the last question.

[RepeatedGrant.sameVerdict](../../agda/Attribution.agda#L300-L318)
explains the initial agreement in the two-voice case. Its reverse
proof uses the earlier supplier at every appeal to the added grant.
After A leaves, that substitution has lost its premise. The
[supplier theorem](theory.md#one-theorem-about-all-selections) explains
when pooling whole documents amounts to taking the union of their
conclusions. Here union works directly because no [rule](../../casaubon/corpus.py)
mentions either sign. The extra question beyond [recovering attributions](attribution.md)
is whether a choice made **before** the withdrawal still works for
every surviving group. Selecting a fresh proof from the surviving
grants would already require access to the discarded information.

## Which speakers are indispensable?

Each speaker may hold neither sign, either alone or both. For each
nonempty supplier set the editor retains exactly one member, possibly
the same person for both signs. A withdrawal removes all that person’s
grants from each record. The exact pooled verdict distinguishes the
four combinations of signs, including OPEN when neither follows in
this fragment. A coarser test asks only whether the pool gives BOTH.
To detect opposition between speakers we instead compare individual
closures, seeking an affirmer and a different denier. Either may also
hold the other sign.

In any finite group, each way of answering yes has a witness, the
set of speakers it needs. A yes survives while at least one such set
remains intact. **Two records agree initially and after each single
withdrawal precisely when both lack witnesses, or both have witnesses
and the intersections of their witness sets coincide.** Indeed, an
initial yes becomes no exactly when the departing speaker belongs to
every witness. An empty intersection therefore means a resilient yes
if witnesses exist. It must be distinguished from an initial no.

For a single sign the witnesses are singleton suppliers. Thus two
different suppliers already ensure survival, the same reasoning as
[deletion in Separation](../../agda/Separation.agda#L103-L117).
Keeping just one preserves the exact verdict if and only if neither
sign has multiple suppliers. For BOTH the witnesses are all sets formed
by taking one supplier of each sign. A speaker supplying both can
witness BOTH alone. When both signs occur, the chosen set must be
contained in every witness, since it is itself a witness and must
equal their intersection. That condition also suffices. For opposition
we discard singleton witnesses. If any pair remains, choosing the same
person twice fails immediately. Choosing two people works only when
their pair lies inside every other pair, which forces equality.

## Why do two different tests pass equally often?

For three named speakers there are 64 assignments. Each sign has
one empty record and twelve ways to choose a supplier and specify
which of the other two also supply it. The following counts weight
each of the resulting 169 choices once. Success includes the initial
answer. The last column counts errors among the 507 withdrawals alone.

| Observation | Choices preserving it | Wrong answers after a withdrawal |
| --- | ---: | ---: |
| Exact pooled verdict | 16 | 207 |
| Pooled BOTH | 52 | 171 |
| Distinct speakers | 52 | 213 |

Only 34 choices pass both of the last two tests. The difference
appears even on one assignment where A holds both signs, B also
affirms and C is silent. Keeping A twice preserves
BOTH whenever it should survive but conceals the dispute with B.
Keeping B’s affirmation and A’s denial preserves that dispute yet
loses BOTH when B leaves.

The tie depends on the size of the group. If two distinct chosen
suppliers preserve BOTH, their pair lies in every witness, including
every opposing pair. So with $m$ speakers, a choice that preserves
only the BOTH test must select one person twice.
That person must be the sole supplier of one sign and share the other
with a nonempty subset of the rest. This gives $2m(2^{m-1}-1)$ choices.
Conversely, a choice preserving only opposition must select two
different people. Any third supplier could oppose one of them, so
all grants lie on the selected pair. At least one must also hold the
other sign to make BOTH survive the partner’s loss. Either or both
may do so, giving $3m(m-1)$ choices. The counts are 18 apiece at
three speakers but **56 and 36** at four.

The [test](../../tests/test_inquiry_voice_compression.py) compares
recomputed closures with the intersection criterion for every
three-speaker choice, then checks the two formulas by enumerating
supplier sets for one through five speakers. It stops there. The
argument concerns a fixed record of suppliers. It decides neither
how to count independent historical witnesses nor how to reconstruct
proofs that need premises from several speakers. The plural in §11
still assigns the words to the addressees even if an editor declines
to count their position separately.

```sh
python3.12 -B -m unittest tests.test_inquiry_voice_compression
```

The oration excerpt follows William Bright (1884), I §11, reader key
`arians-1`, [Open Greek and Latin, First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)),
unchanged apart from excerpting. I consulted the local XML, catalog
and notes only. The external editions and variant Greek column remain
unconsulted.
