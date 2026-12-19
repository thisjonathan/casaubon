# Florence · Does “from the Father” mean “from the Father alone”?

Start with the words for **from the Father** and **from both**. Find the
two passages offline from the repository root. Case 09 borrows the creed
from case 03, so search by document key.

```sh
python3.12 -B -m casaubon catalog --document 381 'ἐκ τοῦ πατρὸς'
python3.12 -B -m casaubon catalog --document 1439 'ex utroque'
```

The transcriptions and English glosses below come from the local catalog.
The external links identify the editions and council pages recorded in
the repository. I did not consult those pages.

## 381 · Where does the Son enter the sentence?

[constantinople-spirit](../../sources/catalog.json#L79-L94) · Creed attributed to
Constantinople I · [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/) · **381 column, Spirit clause**

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**Catalog gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

Pause at the comma. The first clause supplies `proceeds(spirit,father)`.
The second names the Son in connection with worship and supplies
`coworship(spirit)`. Both are direct positive grants under
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
([council page](https://www.papalencyclicals.net/councils/ecum02.htm)).

The inclusive reading lets “from the Father” stand whether or not the
Son contributes. It leaves `proceeds(spirit,word)` undecided. A reader
who takes the first clause to exclude the Son adds a premise,
`soleorigin(spirit,father)`. We will try that reading hypothetically.

## 1439 · What does “one” count?

[florence-principle](../../sources/catalog.json#L254-L269) · Florence,
*Laetentur caeli* · [Clerus.org · Denzinger 1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm) ·
**Definition on the procession of the Holy Spirit, concluding clause of §1300**

> et ex utroque aeternaliter tamquam ab uno principio et unica spiratione procedit

**Catalog gloss**

> And he proceeds eternally from both as from one principle and by a single spiration.

The [case notes](../../sources/09-florence/README.md#L5-L14) locate the
definition in [session 6, 6 July 1439](https://www.papalencyclicals.net/councils/ecum17.htm).
The catalog note identifies “both” as Father and Son from the preceding
clause. That clause lies outside the excerpt. Follow the two direct
positive grants in [Laetentur caeli, procession](../../sources/09-florence/case.json#L8-L11).

| Phrase | Typed grant | What to count |
| --- | --- | --- |
| *ex utroque* | `jointorigin(spirit,father,word)` | The Spirit is the recipient. Two contributor terms follow, Father and Son. |
| *tamquam ab uno principio* | `count(principles,one)` | One principle of procession. This count has its own premise. |

The [rules](../../casaubon/corpus.py#L78-L101) read joint origin inclusively.
`jointfather` and `jointson` give the two individual procession claims.
`jointnotsole` denies exclusivity. The separate exact count rules out
two principles by `principlesOneExcludesTwo`. The mapping leaves the
manner of spiration and the meaning of “through the Son” outside the test.

## Try the rival readings

Run `python3.12 -B dialogue.py` at the root and paste this block into a
[fresh session](../dialogues/README.md). Start with no shared sources,
commitments or lexical readings. The speakers are hypothetical readers.
Each `uses` selects a whole fragment for one speaker. Comments give
expected answers. On `+` and `-` the answer concerns the signed claim
**before** commitment.

```text
GreekText uses 381
UnionText uses 1439
GreekText ? proceeds(spirit,father)              # SUPPORTED
UnionText ? proceeds(spirit,father)              # SUPPORTED
GreekText ? soleorigin(spirit,father)            # OPEN
GreekText ? proceeds(spirit,word)                # OPEN
UnionText ? proceeds(spirit,word)                # SUPPORTED
UnionText ? soleorigin(spirit,father)            # OPPOSED
UnionText ? jointorigin(spirit,father,word)      # SUPPORTED
UnionText ? count(principles,one)                # SUPPORTED
UnionText ? count(principles,two)                # OPPOSED

GreekText&UnionText ? jointorigin(spirit,father,word)  # SUPPORTED
push
GreekText + soleorigin(spirit,father)            # OPEN
GreekText ? proceeds(spirit,word)                # OPPOSED
GreekText ? jointorigin(spirit,father,word)      # OPPOSED
GreekText&UnionText ? jointorigin(spirit,father,word)  # BOTH
pop
GreekText&UnionText ? jointorigin(spirit,father,word)  # SUPPORTED

# Hypothetical denial of exclusivity
push
GreekText - soleorigin(spirit,father)            # OPEN
GreekText ? jointorigin(spirit,father,word)      # OPEN
pop

# Hypothetical joint origin alone, with no document
Trial + jointorigin(spirit,father,word)          # OPEN
Trial ? proceeds(spirit,word)                    # SUPPORTED
Trial ? count(principles,one)                    # OPEN
Trial ? count(principles,two)                    # OPEN

# Hypothetical one principle alone, with no document
CountOnly + count(principles,one)                # OPEN
CountOnly ? jointorigin(spirit,father,word)      # OPEN
CountOnly ? count(principles,two)                # OPPOSED
```

**Compare first.** Run `python3.12 -B dialogue.py --common 381 1439`.
Only `proceeds(spirit,father)` survives intersection of the separate
closures. It is direct in the creed and inferred at Florence. Even the
exclusive hypothesis yields it by `solefather`, so that question alone
cannot distinguish the readings.

**Pool for one turn.** The `&` question can use Florence’s grant even
when GreekText lacks it. Adding “alone” to GreekText gives denials of
procession from the Son by `solenotson` and of joint origin by `solejoint`.
The pool retains Florence’s affirmation alongside the latter denial.
That explains `BOTH`. The first `pop` restores the original pool.

**Reverse the sign.** The second trial grants `!soleorigin(spirit,father)`.
There is no converse of `jointnotsole` to recover Florence’s joint origin.
Every `OPEN` means neither sign follows in this fragment with these grants
and rules. It leaves historical positions beyond the fragment undecided.

**Remove the count.** Trial keeps both contributor terms. The Son’s
participation still follows, yet both count questions stay open. Counting
the names would predict two. Assuming joint origin automatically fixes
one principle would predict one. Neither inference is available.

**Keep only the count.** CountOnly starts fresh, so the claim of one
principle is `OPEN` before commitment. Once granted, it rules out two
principles on the same axis. It leaves joint origin `OPEN` because the
count alone does not identify the contributors. Florence supplies that
information separately through *ex utroque*.

## Replay and proof scope

Run `python3.12 -B -m casaubon run 09` for the ten judgments in the
[original dialogue](../../sources/09-florence/dialogue.txt). For a shorter
legal replay keep just lines 2–3 and 10–15 in a fresh session. The pooled
answers remain `SUPPORTED`, `BOTH`, `SUPPORTED`.

[Answer 81](../../agda/Sessions.agda#L1021-L1032) derives the signed denial
of two principles and separately maps any derivation of two to the empty
type. Only the latter is constructive negation of derivability.
[Answers 82 and 85](../../agda/Sessions.agda#L1034-L1055) share proofs
because the restored grants coincide. [Answer 84](../../agda/Sessions.agda#L1057-L1074)
uses the temporary premise. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The [extended replay](../../tests/test_study_09.py) checks the printed
example in Python. Neither check decides how to translate “from”.
