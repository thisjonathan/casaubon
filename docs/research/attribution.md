# Who endorses prior absence?

[Investigations](README.md) · [Case 01](../studies/01-nicaea.md) · [Executable check](../../tests/test_research_attribution.py)

Arius’s letter to Eusebius of Nicomedia and the anathemas of Nicaea both
give us οὐκ ἦν in a clause about the Son before his begetting. Even a
reader who knows that the two witnesses disagree may still wonder whose
assertion this is. How much could we recover if we lost the names
attached to the proofs?

On the reading examined here, Arius affirms that the Son lacked
existence before his generation and the council denies it. The two
witnesses have neither affirmation nor denial in common, yet together
they supply both. **Reversing the attributions leaves both verdicts
unchanged.** Once we know the signs are divided between the witnesses,
one answer tied to either name will tell us who endorses the claim. Even
then we would need the setting of the words to see why they occur in the
anathemas.

## What the words supply

I take the Greek and the editorial glosses from the
[local catalog](../../sources/catalog.json). The edition links give
their provenance. I consulted neither the external editions nor the
variant Greek column mentioned in the catalog.

**`Arius` · §4, opening clause** · [arius-before](https://www.fourthcentury.com/urkunde-1/)

> καὶ πρὶν γεννηθῇ ἤτοι κτισθῇ ἢ ὁρισθῇ ἢ θεμελιωθῇ, οὐκ ἦν
>
> And before he was begotten or created or appointed or established, he was not.

Earlier in the letter Arius reports an opponent’s teaching. By the
close, according to the [case notes](../../sources/01-nicaea/README.md)
on Theodoret’s *Church History* I.4, he is speaking for himself.
That change of voice matters as much as the negative in οὐκ ἦν.
Taking the first alternative, begetting, we have a proposition about
the Son’s absence before he was begotten. Since the absence already
belongs to the content of `priorabsence(word)`, Arius’s assent gives us
a direct affirmation. If he were still reporting his opponent, we
would lose that grant.

**`325` · Closing anathemas, second reported proposition** · [nicaea-before](https://www.fourthcentury.com/urkunde-24/)

> πρὶν γεννηθῆναι οὐκ ἦν
>
> Before he was begotten he was not.

The ending is the same, though here we have the infinitive γεννηθῆναι
where the letter has γεννηθῇ, and the alternatives are missing.
The parallel cannot establish verbatim borrowing. Read as the council’s
own assertion, the shorter clause would put Nicaea in agreement with
Arius. Even identifying it as a quotation would leave us a choice.
If the council merely reported the view, only Arius would be committed.
What warrants the direct denial `!priorabsence(word)` in Closing
anathemas §2 is the frame the catalog describes and the excerpt omits.
The council condemns the view it quotes.

## Can the conflict be assigned from the verdicts?

The [comparison guide](../compare/README.md) varies the reading of
the council, while [Hidden bridges](hidden-bridges.md) locates the
original clash and [Witnesses](witnesses.md) seeks the fewest documents
that distinguish fixed readings. Here both attributions can vary.
Suppose all that survives of the dispute is a record of answers to
`priorabsence(word)`. Which answers would let us put the names back?

Each observation costs one verdict. A gives the letter’s answer and C
the council’s. Shared retains the signed conclusions that follow
independently from each witness, whereas Pool brings the premises
together before drawing conclusions. The difference is particularly
clear when one witness affirms what the other denies. Neither sign is
common to them, so Shared returns OPEN even though Pool has grounds for
both signs and returns BOTH.

The first place in each assignment belongs to A and the second to C.
Each witness may affirm (+), deny (-) or omit (0) the proposition.
Only `+-` represents the documented reading. The eight alternatives
are hypothetical changes to the disputed grants. No phrase readings
enter the question, and the [other grants](../../sources/01-nicaea/case.json)
stay fixed. Both witnesses grant `begotten(word,father)`. A also grants
`beforeages(word)`, and C adds `!created(word)`, `sameessence(word,father)`
and `god(word)`.

Could the rest of the letter give Arius away? Even his claim that
the Son existed before the ages leaves the question of existence
before generation undecided on its own. No [rule](../../casaubon/corpus.py)
uses or concludes either sign of prior absence. For this question,
then, we can predict Shared by intersecting the signs granted directly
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

The rows `+-` and `-+` agree in the last two columns. Since each witness
can supply at most one sign, BOTH in the pool tells us that one witness
affirms and the other denies. Neither union nor intersection changes
when we exchange the witnesses. We know there is a dispute, yet either
party could be the one endorsing prior absence. One named verdict
settles which, and without one the two rows remain indistinguishable.

Elsewhere the difficulty is telling agreement from silence. In `++` and
`+0` the letter affirms prior absence and the pool supports it either
way. Only in `++` does the council independently supply the same
affirmation. Shared thus tells us whether a sign present in Pool occurs
twice. Together the two columns recover exactly the six unordered pairs.
Even that much depends on the restriction to one sign at most per
witness. If the letter alone supplied both signs and the council were
silent, Shared and Pool would again give OPEN and BOTH.

Once we know there is a dispute, we need only decide which way round
to read the pair. What if we have to choose our observations before
we know whether the witnesses disagree? As `++` and `+0` show, choosing
A and Pool can leave the council’s position in doubt.

For all nine ordered assignments the **unique smallest set is A and C**.
Each named verdict has three possible values and identifies its
witness’s sign or omission. No single column has more than four
values, and only one pair separates all nine rows. In column order
the pairs AC, A–Shared, A–Pool, C–Shared, C–Pool and Shared–Pool
distinguish 9, 5, 7, 5, 7 and 6 classes respectively.

## What the reader can recover

In the [original dialogue](../../sources/01-nicaea/dialogue.txt) two
invented readers begin without commitments or readings. The proof of
BOTH in their pool already names the source of each sign. If those
labels disappear, the separate answers still carry the attribution
because we know which document each reader accepts. The exchange reduces
to four moves without losing that information.

```text
Reader uses Arius
Defender uses 325
Reader ? priorabsence(word)
Defender ? priorabsence(word)
```

Reader’s SUPPORTED and Defender’s OPPOSED recover the documented
order. What in either answer could tell us that the council actually
quoted the proposition it rejected? Even all four columns together
cannot distinguish a bare report from silence. The difficulty
appears already in this hypothetical exchange with an initially
uncommitted speaker.

```text
Voice ~ priorabsence(word)
Voice ? priorabsence(word)
```

The first move records REPORTED. With or without that move, the
answer is OPEN. A report adds no grant, so every context built from
the same commitments has the same consequences. OPEN tells us only
that neither sign follows in this fragment.

The same limit applies even to the evidence for Nicaea’s OPPOSED.
Alongside the council’s signed denial we have a constructive proof that
no affirmation can be derived in that context. Yet we could know
both facts and still have no idea that the words οὐκ ἦν occur in
the anathemas. Only the framing of the passage lets us read those
words as the very assertion the council condemns.

## Offline reproduction

From the repository root, the first command replays the original
dialogue. The second checks the reduction above and varies the
disputed grants in private copies. It compares the predictions from
direct grants with separate and pooled forward closure for all nine
assignments and checks all 16 subsets of the four columns, including
the empty set. Outside this grid it checks only the single inconsistent
letter example and the deletion of the report in a fresh empty session.

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_research_attribution
```

Forward closure and backward certificate search share their inputs.
[Agda](../../agda/README.md) checks the [emitted contexts](../../agda/Sessions.agda)
for the original judgments. The counterfactuals are checked only in
Python. The historical attribution still depends on the framing of
each passage.
