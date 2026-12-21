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

## Offline reproduction

From the repository root, the first command replays the original
dialogue. The second checks the four-move reduction and varies the
disputed grants in private copies. For all nine assignments it
compares predictions from the direct grants with the results of
separate and pooled forward closure. It checks all 16 subsets of
the four columns, including the empty set. Outside the table the
only checks are the single inconsistent letter example and the
deletion of the report in a fresh empty session.

```sh
python3.12 -B -m casaubon run 01
python3.12 -B -m unittest tests.test_research_attribution
```

Forward closure and backward certificate search use the same premises
and rules. [Agda](../../agda/README.md) checks the original judgments
in their [emitted contexts](../../agda/Sessions.agda). Only Python
checks the counterfactuals here. The historical attribution depends
on how each passage frames the words οὐκ ἦν.
