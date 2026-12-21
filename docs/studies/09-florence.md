# Florence · Does “from the Father” mean “from the Father alone”?

What would make “from the Father” exclusive? Everything turns on whether
the creed names **every** contributor to the Spirit’s procession. I read
the clause as naming the Father without settling the Son’s part. Adding
“alone” rules out the Son, yet even then the count of principles stays
open. Florence can name both and count one.

The creed and decree transcriptions and glosses come from the local catalog.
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

## Oration 31 · If the Spirit comes from the Father, why isn't he a second Son?

Gregory of Nazianzus gives his opponent the first move in
[§7](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L663-L672).
The dilemma is *ἢ ἀγέννητον πάντως, ἢ γεννητόν* (“necessarily either
unbegotten or begotten”). On the second branch, generation from the Father would
give two sons. Gregory rejects the division itself in
[§8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L802).
He endorses the Saviour’s words *ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται*
(“who proceeds from the Father”), identified as John 15:26 in the
[edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L787).
Procession gives Gregory a third possibility. In his own argument,
proceeding from there excludes
creaturehood. *οὐ γεννητόν, οὐχ υἱός* (“not begotten, not a son”)
answers the objection about brothers. He calls the Spirit who stands
between the terms of the dilemma God.

What, then, does the Spirit lack?
[§9](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L805-L872)
answers that question with a comparison. The Son lacks nothing by
being other than the Father. Likewise *τὸ γεγεννῆσθαι, καὶ τὸ ἐκπορεύεσθαι*
(“having been begotten, and proceeding”) distinguish the Son and Spirit
by their relations within one divine nature. Gregory leaves the manner
of both mysterious at the close of §8.

### Does Gregory count principles?

In [§14](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1257-L1320)
Gregory sees one when he considers the Godhead, *τὴν πρώτην αἰτίαν, καὶ τὴν μοναρχίαν*
(“the first cause and the monarchy”). A reader might count that first
cause as the one principle. But Gregory is explaining how three can be
worshipped while God is one. Florence counts Father and Son together
as one principle **of the Spirit’s procession**. Identifying the
first cause with that joint principle would require a further argument.
The analogy between unity and distinction supplies neither that count
nor an exclusion of the Son.

[§30](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2922-L2930)
puts a number beside the word for principles. How can the Spirit be
spoken of as given or sent? Gregory refers such language to the first
cause so that the source may be clear and *μὴ τρεῖς ἀρχαὶ μεμερισμέναι πολυθέως παραδεχθῶσιν*
(“three divided principles may not be admitted in polytheistic fashion”,
my tentative local gloss). The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2959-L2967)
reads the question of source as asking from whom the Spirit proceeds.
On that reading, the singular first cause gives a reader reason to
argue for one source. Yet “divided” matters. Gregory guards against
splitting the Godhead while also warning against collapsing personal
distinctions. Neither warning identifies Father and Son together
as the one principle that Florence names.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`oration-31` as an edition key. It adds no document or grant. The Greek
above comes from Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The [header](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L6-L80)
dates Arthur James Mason’s print source to 1899 and the digital publication
to 2014. Neither dates the oration. I omit markup and intervening notes,
collapse whitespace and retain the Greek spelling. English renderings
here are my tentative local glosses.

### How much of the distinction survives in the grants?

The [creed mapping](../../sources/03-constantinople/case.json#L8-L18)
gives generation of the Word and procession of the Spirit from the
same Father. It leaves generation of the Spirit `OPEN` where Gregory
explicitly rejects it. Even the [382 letter’s express count of one
essence](../../sources/03-constantinople/case.json#L25-L30) leaves the
count of principles `OPEN`. This control changes what is counted.
Only `1439` among these three fragments grants one principle.

```sh
python3.12 -B -m casaubon.patristics oration-31 7
python3.12 -B -m casaubon.patristics oration-31 8
python3.12 -B -m casaubon.patristics oration-31 9
python3.12 -B -m casaubon.patristics oration-31 14
python3.12 -B -m casaubon.patristics oration-31 30
python3.12 -B -m casaubon source 381 'begotten(word,father)'  # SUPPORTED
python3.12 -B -m casaubon source 381 'begotten(spirit,father)'  # OPEN
python3.12 -B -m casaubon source 381 'count(principles,one)'  # OPEN
python3.12 -B -m casaubon source 382 'count(essences,one)'  # SUPPORTED
python3.12 -B -m casaubon source 382 'count(principles,one)'  # OPEN
python3.12 -B -m casaubon source 1439 'count(principles,one)'  # SUPPORTED
```

### What follows from denying three?

For a **hypothetical** trial, I drop “divided” and take “principles”
to count principles of the Spirit’s procession. Both choices go beyond
the Greek. In a fresh `python3.12 -B dialogue.py` session with no
documents, commitments or readings, the first line checks the denial
before adding it as the sole premise.

```dialogue
Reader - count(principles,three)  # OPEN
Reader ? count(principles,three)  # OPPOSED
Reader ? count(principles,one)  # OPEN
Reader ? count(principles,two)  # OPEN
Reader ? jointorigin(spirit,father,word)  # OPEN
```

The [count rules](../../casaubon/corpus.py#L94-L101) let either one
or two exclude three. The signed denial alone selects neither count
and names no contributors. Here `OPEN` means that neither sign follows
in this trial. The [Python test](../../tests/test_context_09.py) checks
the trial separately from the certified case.

## Try the rival readings

Only `proceeds(spirit,father)` survives comparison of the separate
conclusions of `381` and `1439`. The creed grants it directly and Florence entails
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

## Can one policy make joint origin and one principle agree?

Two kinds of agreement are easy to confuse. **What do the witnesses
both affirm?** Across the four pairings below their only common signed
conclusion is procession from the Father. **Does each witness give the
same answer to two different questions?** On the registered readings,
yes. Joint origin and one principle are both open in the creed and both
supported at Florence. That coincidence can disappear at either passage.

The trials above change one premise at a time. The
[question about local ties](../research/observations.md#when-do-local-ties-combine)
is which changes can travel together. Each row below starts from the
whole indicated document with just the edits specified. The
[assessment](../../casaubon/observations.py) closes each row separately.
Father and Son ask about procession from each, Sole about the Father
alone, Joint about joint origin, One and Two about principles.

| Mapping | Father | Son | Sole | Joint | One | Two |
| --- | --- | --- | --- | --- | --- | --- |
| Named | SUPPORTED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Exhaustive | SUPPORTED | OPPOSED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Participants | SUPPORTED | SUPPORTED | OPEN | OPEN | SUPPORTED | OPPOSED |
| Joint | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |

* **Named** keeps `381`. **Exhaustive** adds only
  `soleorigin(spirit,father)`. The adjacent worship clause makes the
  omission of the Son conspicuous. Taking that contrast as deliberate
  exclusion gives the rival its force. The change of predicate gives
  reason to resist it. Even a direct denial of procession from the Son
  in place of “alone” leaves Joint open, as the trial above shows.
* **Joint** keeps `1439`. **Participants** replaces
  `jointorigin(spirit,father,word)` with two direct grants,
  `proceeds(spirit,father)` and `proceeds(spirit,word)`. Both readings
  accept the catalog’s identification of the pair and retain the
  explicit count. A cautious editor might distribute *ex utroque*
  over the two contributors while reserving the stronger relation.
  This [distinction also arises for Augustine](13-procession.md#can-both-persons-participate-without-a-grant-of-joint-origin).
  Here *ab uno principio* and *unica spiratione* in the very same
  clause give particular weight to the collective reading. No rule
  assembles Joint from the two individual grants even with One present.

### How much does silence decide?

Suppose the editor treats **every list as exhaustive** within the
Father–Son comparison. In `381`, *ἐκ τοῦ πατρὸς* then excludes the Son.
At Florence *utroque* already includes both candidates. There is no
third candidate to exclude. Exhaustion alone adds nothing there.
Keeping the decree fixed at Joint, the move from a naming convention
to an exhaustive one breaks the tie only in the creed. Both conventions
leave the count untouched. Equating one named contributor with one
principle would require a further [criterion of counting](../research/theory.md#what-does-the-numeral-count).

A stronger **hypothetical stress test** asks whether the editor always
records just individual contributions or always treats the list as a
complete description of the source. The first policy pairs Named with
Participants. Only Florence distinguishes the questions (OPEN against
SUPPORTED). The second pairs Exhaustive with Joint. Only the creed
distinguishes them (OPPOSED against OPEN). This second policy bundles
exclusion for a singleton with collective action for a pair. Neither
choice entails the other. In particular, the registered pair Named
with Joint is a serious counterexample to the claim that consistency
alone forces a distinction. It allows silence about an omitted person
while giving weight to the decree’s explicit unity language.

### When does the distinction survive?

The two bundled policies instantiate
[`Correlated`](../../agda/Observations.agda) with opposite local ties,
as in the [Augustine and Quicumque comparison](../research/theory.md#when-a-convention-must-travel-between-texts).
There is a useful criterion for **any** restriction on assignments and
any chosen observation. For each document let $T_d$ contain the local
mappings on which the two observed answers coincide. Let $R$ be the
allowed tuples of mappings. A simultaneous tie exists exactly when
$R \cap \prod_d T_d$ is nonempty. Indeed, a tying tuple belongs to
each local tie set in its corresponding coordinate. Conversely such
a tuple supplies all the equalities at once. For unrestricted choices
this is the independent combination of local witnesses. For a shared
policy it requires one policy satisfying every local test.

Here the full verdicts give singleton tie sets, Named and Joint.
**Any restriction guarantees a distinction exactly when it excludes
that pair.** Changing the observation also matters. With affirmative
evidence alone OPPOSED and OPEN look alike, so Exhaustive with Joint
now ties throughout. With denials alone OPEN and SUPPORTED look alike,
so Named with Participants ties throughout. The obstruction needs both
signs. None of these ties establishes equivalence of the propositions
or agreement about the Son.

The [offline test](../../tests/test_foundations_origin.py) compares
`assess` with independent rounds of rule application and checks the
four pairings, the two projections and the denial control. These are
Python trials outside the emitted sessions. The Agda example checks
the abstract obstruction. It gives no historical warrant for coupling
the two decisions.

```sh
python3.12 -B -m unittest tests.test_foundations_origin
```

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
