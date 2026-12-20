# Florence · Does “from the Father” mean “from the Father alone”?

What would make “from the Father” exclusive? Everything turns on whether
the creed names **every** contributor to the Spirit’s procession. I read
the clause as naming the Father without settling the Son’s part. Adding
“alone” rules out the Son, yet even then the count of principles stays
open. Florence can name both and count one.

The transcriptions and English glosses below come from the local catalog.
The external links identify the editions and council pages recorded in
the repository. I did not consult those pages.

## 381 · Where does the Son enter the sentence?

[constantinople-spirit](../../sources/catalog.json#L79-L94) · Creed attributed to
Constantinople I · [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/) · **381 column, Spirit clause**

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**Catalog gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The comma marks a change of relation. The creed names the Father with
ἐκ in the clause on procession. It names Father and Son together with
σὺν in the clause on worship. The mapping of
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
([council page](https://www.papalencyclicals.net/councils/ecum02.htm))
gives each clause a direct positive grant, `proceeds(spirit,father)` and
`coworship(spirit)` respectively.

The contrast makes an exclusive reading tempting. If the creed can name
both together in worship, why name only the Father in procession? A reader
who takes the first list as exhaustive can supply “alone”. On the inclusive
reading, the second clause tells us whom the Spirit is worshipped with.
It gives no grounds for deciding `proceeds(spirit,word)`, where `word`
names the Son.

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
clause. That clause lies outside the excerpt. In the mapping of
[Laetentur caeli, procession](../../sources/09-florence/case.json#L8-L11),
*utroque* and *uno* do different work. Each supports a direct positive grant.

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

Only `proceeds(spirit,father)` survives comparison of the two fragments’
separate conclusions. The creed grants it directly and Florence entails
it. Even the exclusive reading yields it by `solefather`. The question
that distinguishes the readings concerns the Son.

With the creed fixed, the **hypothetical** addition of “alone” supplies
`soleorigin(spirit,father)`. Procession from the Son changes from `OPEN`
to `OPPOSED` by `solenotson`. Joint origin likewise meets a denial by
`solejoint`. Pooling the two readers’ premises for one question (`&`)
keeps Florence’s affirmation of joint origin alongside that denial.
Hence `BOTH` during the trial and `SUPPORTED` on either side of it.
The reverse trial grants `!soleorigin(spirit,father)`. Joint origin
stays `OPEN` for the creed reader because `jointnotsole` has no converse.

What if GreekText denies only procession from the Son? This **hypothetical**
denial, `!proceeds(spirit,word)`, leaves both exclusive and joint origin
`OPEN` for GreekText. Even with procession from the Father granted,
the rules do not run `solenotson` backwards to infer “alone”. In the pool,
Florence’s `jointson` inference meets the denial, so procession from the
Son is `BOTH`. Joint origin stays `SUPPORTED` because the rules allow
no contraposition from the denial to a denial of joint origin.
After `pop`, procession from the Son is `OPEN` again for GreekText.

Does the contrast depend on the adjacent worship clause?
[Case 13’s trial with John](13-procession.md#withhold-one-premise-at-a-time)
isolates *a Patre* in the [Nova Vulgata relative clause at John 15:26](../../sources/catalog.json#L206-L220).
The local reading of `John1526` grants only procession from the Father.
Adding the same “alone” again changes the Son’s participation from
`OPEN` to `OPPOSED`. In both trials one principle remains `OPEN`.
The exclusion comes from the added premise even where the comparison
with worship is absent.

Two **hypothetical** readings of Florence separate the grounds further.
With joint origin alone, Trial can affirm the Son’s participation but
can establish neither one principle nor two. With one principle alone,
CountOnly can exclude two but cannot identify the contributors.
Throughout, `OPEN` means neither sign follows from the selected grants
and rules. It leaves historical positions beyond the fragment undecided.

## Reproduction

These commands run offline from the repository root. Case 09 borrows
the creed from case 03, so the searches use document keys.

```sh
python3.12 -B -m casaubon catalog --document 381 'ἐκ τοῦ πατρὸς'
python3.12 -B -m casaubon catalog --document 1439 'ex utroque'
python3.12 -B dialogue.py --common 381 1439
python3.12 -B -m casaubon run 09
python3.12 -B dialogue.py
```

The last command opens a [fresh session](../dialogues/README.md) with
no shared sources, commitments or lexical readings. The speakers are
hypothetical readers. Each `uses` selects a whole fragment for one voice.
Comments give expected answers. On `+` and `-` the answer concerns the
signed claim **before** commitment. Each `pop` restores the context
saved by `push`.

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

# Hypothetical denial of procession from the Son
push
GreekText - proceeds(spirit,word)                # OPEN
GreekText ? proceeds(spirit,word)                # OPPOSED
GreekText ? soleorigin(spirit,father)            # OPEN
GreekText ? jointorigin(spirit,father,word)      # OPEN
GreekText&UnionText ? proceeds(spirit,word)      # BOTH
GreekText&UnionText ? jointorigin(spirit,father,word)  # SUPPORTED
pop
GreekText ? proceeds(spirit,word)                # OPEN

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

## Replay and proof scope

The [original dialogue](../../sources/09-florence/dialogue.txt) gives ten
judgments. A shorter legal replay in a fresh session retains just lines
2–3 and 10–15. The pooled answers remain `SUPPORTED`, `BOTH`, `SUPPORTED`.

[Answer 81](../../agda/Sessions.agda#L1021-L1032) derives the signed denial
of two principles and separately maps any derivation of two to the empty
type. Only the latter is constructive negation of derivability.
[Answers 82 and 85](../../agda/Sessions.agda#L1034-L1055) share proofs
because the restored grants coincide. [Answer 84](../../agda/Sessions.agda#L1057-L1074)
uses the temporary premise. Forward closure and backward certificate
search share grants and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes).
The [extended replay](../../tests/test_study_09.py) checks the printed
example in Python. Neither check decides how to translate “from”.
