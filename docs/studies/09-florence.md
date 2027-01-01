# Florence · Does “from the Father” mean “from the Father alone”?

The creed attributed to Constantinople I names the Father when it
speaks of the Holy Spirit’s procession, his eternal origin. A few
words later it names Father and Son together in worship. If the
writers meant to include the Son in both places, why name him
only in the second?

I read “from the Father” as leaving the Son’s part undecided.
To supply “alone” is to assume that the creed names **everyone**
from whom the Spirit proceeds. Even if we accept that assumption,
why should counting persons tell us how many principles, or sources
of procession, there are? The decree of Florence speaks of two
persons as one principle.

I use the local catalog’s transcriptions and glosses. The external
links identify editions and council pages recorded in the catalog
and case files. I did not consult those pages.

## 381 · Where does the Son enter the sentence?

[constantinople-spirit](../../sources/catalog.json#L79-L94) · Creed attributed to
Constantinople I · [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/) · **381 column, Spirit clause**

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**Catalog gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The case for “alone” is strongest when we hear the clauses together.
The writers who so readily name a pair after *σὺν* (“with”) may
have meant to exclude the Son by naming only the Father after
*ἐκ* (“from”). Yet the two Greek participles, each introduced by
*τὸ*, describe the Spirit in different respects. At the second “who” in
the catalog gloss, the creed turns from procession to worship.
The writers could deliberately have named the Father alone in the
first clause without claiming that the Spirit proceeds from the
Father alone.

The inclusive reading in
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
([council page](https://www.papalencyclicals.net/councils/ecum02.htm))
keeps the two relations separate. Casaubon records what the editor
takes each clause to affirm as a premise, or *grant*. The first
gives `proceeds(spirit,father)`, the second `coworship(spirit)`.
In Casaubon `word` names the Son. On this reading,
`proceeds(spirit,word)` is `OPEN`. The selected premises and rules
yield neither the claim nor its denial. If we supply “alone”, the
rules let us deny procession from the Son. Where, then, would we
find grounds for counting principles?

## 1439 · What does “one” count?

[florence-principle](../../sources/catalog.json#L254-L269) · Florence,
*Laetentur caeli* · [Clerus.org · Denzinger 1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm) ·
**Definition on the procession of the Holy Spirit, concluding clause of §1300**

> et ex utroque aeternaliter tamquam ab uno principio et unica spiratione procedit

**Catalog gloss**

> And he proceeds eternally from both as from one principle and by a single spiration.

The [case notes](../../sources/09-florence/README.md#L5-L14) locate the
definition in [session 6, 6 July 1439](https://www.papalencyclicals.net/councils/ecum17.htm).
The excerpt says “both” without naming either person. To identify
them as Father and Son I rely on the catalog note about the
preceding clause. What the decree counts is visible in the excerpt
itself. While *utroque* refers back to the pair, *uno* modifies
*principio* and *unica* modifies *spiratione*.

Does “from both” say more than that the Spirit proceeds from each?
I read it collectively because the decree goes on in the same
sentence to speak of one principle and a single spiration.
An editor who reserves judgment about how the two act together
can still accept the count on the strength of *uno*. The reading
recorded for
[Laetentur caeli, procession](../../sources/09-florence/case.json#L8-L11)
gives joint origin and the count separate grants.

| Phrase | Typed grant | What to count |
| --- | --- | --- |
| *ex utroque* | `jointorigin(spirit,father,word)` | The Spirit is the recipient. Two contributor terms follow, Father and Son. |
| *tamquam ab uno principio* | `count(principles,one)` | One principle of procession. This count has its own premise. |

Although the language of unity helps me interpret *ex utroque*,
we can test what follows from each grant on its own. Keep only
joint origin. Under the inclusive
[rules](../../casaubon/corpus.py#L78-L101), the Spirit proceeds from
the Father (`jointfather`) and from the Son (`jointson`). Joint origin
also excludes “from the Father alone” (`jointnotsole`), yet leaves
us without grounds for choosing between one principle and two.

Keep only the count warranted by *ab uno principio* and we can
rule out two principles (`principlesOneExcludesTwo`), though the
numeral gives us no names. It takes both grants to express the
reading that Father and Son together constitute one principle of
the Spirit’s procession. This comparison leaves aside the manner
of spiration and the meaning of “through the Son”.

In Oration 31 Gregory of Nazianzus has a different reason to
single out the Father. He needs to explain how the Son and the
Spirit can both come from the Father and yet differ.

## Oration 31 · If the Spirit comes from the Father, why isn't he a second Son?

In [§7](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L663-L672)
Gregory gives his opponent the first move. The Spirit must be
*ἢ ἀγέννητον πάντως, ἢ γεννητόν* (“necessarily either unbegotten
or begotten”). If the Father begets the Spirit as he begets the
Son, the Son has a brother. The objection depends on leaving no
room between the two alternatives.

Gregory breaks the dilemma in
[§8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L802)
by appealing to the Saviour’s words *ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται*
(“who proceeds from the Father”), identified as John 15:26 in the
[edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L787).
The verb gives Gregory a third possibility. The Spirit can come
from the Father by procession. For Gregory that origin rules out
creaturehood, while *οὐ γεννητόν, οὐχ υἱός* (“not begotten, not a son”)
disposes of the supposed brother. The Spirit who stands between the
terms of the dilemma is God. How either generation or procession
takes place remains a mystery at the close of §8.

In [§9](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L805-L872)
the opponent shifts from a dilemma about generation to a question
about deficiency. If the Spirit is no son, what does he lack?
Gregory turns the comparison around. If the Son lacks nothing by being
other than the Father, why suppose a deficiency in the Spirit because
he is other than the Son? In *τὸ γεγεννῆσθαι, καὶ τὸ ἐκπορεύεσθαι*
(“having been begotten, and proceeding”) Gregory distinguishes Son and
Spirit by their relations within one divine nature. That unity amid
distinction invites comparison with Florence.

### Does Gregory count principles?

In [§14](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1257-L1320)
Gregory sees one when he considers the Godhead, *τὴν πρώτην αἰτίαν, καὶ τὴν μοναρχίαν*
(“the first cause and the monarchy”). Could this first cause be Florence’s
one principle? Gregory is explaining how three can be worshipped
while God is one. Florence counts Father and Son together as one
principle **of the Spirit’s procession**. Until we can show why the
first cause should be identified with that joint principle, the
analogy supplies neither Florence’s count nor an exclusion of the Son.

The case for finding a count in Gregory is stronger in
[§30](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2922-L2930),
where a numeral qualifies the very word for principles. Gregory traces
the language of giving or sending the Spirit back to the first cause so
that the source may be clear and *μὴ τρεῖς ἀρχαὶ μεμερισμέναι πολυθέως παραδεχθῶσιν*
(“three divided principles may not be admitted in polytheistic fashion”,
my tentative local gloss). The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2959-L2967)
understands Gregory to be asking from whom the Spirit proceeds. On
that reading, his use of the singular for the first cause lends weight
to the case for one source.

Yet Gregory qualifies “principles” with “divided”. His warning
against splitting the Godhead stands alongside a warning against
collapsing personal distinctions. Neither identifies Father and Son
together as the one principle of procession. Even to credit Gregory
with a bare denial of three such principles we must decide what he
is counting and justify dropping “divided”.

The [reader guide](../../sources/_texts/first1k/README.md) lists
`oration-31` as an edition key. The key adds no document or grant
to the calculus. The Greek in this section comes from
Open Greek and Latin’s [First1KGreek XML](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg011/tlg2022.tlg011.1st1K-grc1.xml)
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).
The [header](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L6-L80)
dates Arthur James Mason’s print source to 1899 and the digital publication
to 2014. Neither date belongs to the oration. I omit markup and intervening notes,
collapse whitespace and retain the Greek spelling. English renderings
here are my tentative local glosses.

### How much of the distinction survives in the grants?

The [creed mapping](../../sources/03-constantinople/case.json#L8-L18)
gives us the starting point of Gregory’s difficulty. The Father
who begets the Word is also the Father from whom the Spirit proceeds.
Does the Father beget the Spirit? Gregory explicitly says no.
The selected clauses of `381` leave that question `OPEN`.

The [382 letter’s express count of one essence](../../sources/03-constantinople/case.json#L25-L30)
settles how many divine essences to count. Since the letter counts
something different, one principle of procession remains `OPEN` in
`382` just as in `381`. Of the three fragments only `1439` grants it.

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

For a **hypothetical** trial I concede both disputed steps in §30.
I drop “divided” and take “principles” to mean principles of the
Spirit’s procession. Both choices go beyond the Greek. Even so,
how close does the denial of three bring us to Florence?

The reader starts without documents, commitments or readings.
The first line shows where the denial stands (`OPEN`) just before
the reader adopts it as the sole premise. The questions that follow
show what changes.

```dialogue
Reader - count(principles,three)  # OPEN
Reader ? count(principles,three)  # OPPOSED
Reader ? count(principles,one)  # OPEN
Reader ? count(principles,two)  # OPEN
Reader ? jointorigin(spirit,father,word)  # OPEN
```

Three is now `OPPOSED`, which means we have grounds only for denial.
Under the [count rules](../../casaubon/corpus.py#L94-L101), one and two
would each exclude three. A consequence they share cannot tell us
which to choose. Both counts remain `OPEN`, as does joint origin,
since the denial names no contributors. The
[Python test](../../tests/test_context_09.py) checks this trial separately
from the certified case.

The creed gives us a name instead. What changes if we take it to
exhaust the list?

## Try the rival readings

The creed (`381`) affirms procession from the Father directly.
Florence (`1439`) reaches the same conclusion by `jointfather`.
It is the only affirmation or denial the fragments share when read
separately. Even “from the Father alone” would yield it by
`solefather`, so we need to ask about the Son.

In the dialogue GreekText reads the creed and UnionText reads
Florence. Suppose GreekText adds “alone” as a **hypothetical**
premise, `soleorigin(spirit,father)`. Procession from the Son goes
from `OPEN` to `OPPOSED` by `solenotson`. The same premise also
rules out joint origin by `solejoint`.

We can see the force of that second denial by pooling the readers’
premises for one question (`&`). Florence supplies an affirmation
of joint origin throughout. Before the addition and after its
withdrawal, only that affirmation follows (`SUPPORTED`). While
“alone” stands, the pool yields both affirmation and denial (`BOTH`).

How much of Florence must GreekText accept to resist “alone”?
In a fresh trial GreekText expressly denies exclusivity
(`!soleorigin(spirit,father)`). Joint origin remains `OPEN`.
The rule `jointnotsole` lets us reason from joint origin to that
denial, but it gives us no way back.

Suppose instead that GreekText adds only a denial of procession
from the Son (`!proceeds(spirit,word)`). GreekText now affirms
procession from the Father and denies it from the Son, just as
with “alone”. Yet `solenotson` cannot run backwards, so both
exclusive and joint origin remain `OPEN` for GreekText.

This time the pooled readers clash over the Son (`BOTH`), since
Florence affirms his part by `jointson`. Joint origin remains
`SUPPORTED`. To oppose it we would have to reason by contraposition,
taking a denial of the Son’s part as a denial of the joint origin
that implies it. The rules make no such move. Withdrawing the denial
at `pop` leaves procession from the Son `OPEN` again for GreekText.

The worship clause gave us a reason to consider “alone”. Does it do
any work once we supply that word?
[Case 13’s trial with John](13-procession.md#withhold-one-premise-at-a-time)
isolates *a Patre* in the
[Nova Vulgata relative clause at John 15:26](../../sources/catalog.json#L206-L220).
With only procession from the Father granted in `John1526`, adding
“alone” still changes the answer about the Son from `OPEN` to
`OPPOSED`. In John as in the creed, one principle remains `OPEN`.

The two **hypothetical** readers at the end of the dialogue each
withhold one of Florence’s premises without denying it. Trial keeps
joint origin and can include the Son without settling either count.
CountOnly keeps one principle and can exclude two without identifying
the contributors.

## Can one policy make joint origin and one principle agree?

Reading each passage whole can hide the difference. On the registered
readings, the creed leaves joint origin and one principle equally open,
while Florence supports both. I call a match between the two verdicts
**within one passage** a tie. The
[question about local ties](../research/observations.md#when-do-local-ties-combine)
is whether an editor can keep both ties while following one policy
across the passages.

The [assessment](../../casaubon/observations.py) works out what
follows from each reading separately. The first two rows vary the
reading of the creed, the last two that of Florence. Each keeps the
whole fragment except for the changes described below. Father and
Son ask whether the Spirit proceeds from each, Sole whether he
proceeds from the Father alone, Joint whether he proceeds jointly
from Father and Son. To check for a tie, compare Joint with One,
the claim that there is one principle of procession. Two gives the
rival count.

| Mapping | Father | Son | Sole | Joint | One | Two |
| --- | --- | --- | --- | --- | --- | --- |
| Named | SUPPORTED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Exhaustive | SUPPORTED | OPPOSED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Participants | SUPPORTED | SUPPORTED | OPEN | OPEN | SUPPORTED | OPPOSED |
| Joint | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |

Only the Father column shows agreement across the whole table.
Even if we compare every affirmation and denial, procession from
the Father is all the witnesses share in any of the four pairings.
Within the creed, however, **Named** keeps the tie by leaving
`381` as it stands. **Exhaustive** adds only
`soleorigin(spirit,father)`, taking the omission beside the worship
clause as exclusion. Joint now meets opposition while One stays
open. A direct denial of procession from the Son would have left
Joint open too.

The last two rows agree about the Father, the Son and the count.
Why, then, does only one of them support joint origin? **Joint** keeps
the collective reading of *ex utroque* registered in `1439`. A cautious
editor might instead distribute the phrase over the two contributors,
accepting the catalog’s identification of both while reserving judgment
on their joint role. **Participants** accordingly replaces
`jointorigin(spirit,father,word)` with two direct grants,
`proceeds(spirit,father)` and `proceeds(spirit,word)`. Even with the
explicit count retained, no rule assembles joint origin from those
individual grants.

The [distinction also arises for Augustine](13-procession.md#can-both-persons-participate-without-a-grant-of-joint-origin).
What weighs with me at Florence is that *ab uno principio* and
*unica spiratione* occur in the very clause that refers to the pair.
That language of unity gives me reason to read *ex utroque*
collectively. Does it also commit me to reading the creed’s silence
as exclusion?

### How much does silence decide?

Suppose an editor treats **every list as exhaustive**. Among the
two candidates, Father and Son, only the creed omits a name.
Reading *ἐκ τοῦ πατρὸς* as exclusive breaks the tie there. At
Florence *utroque* already includes both. Holding Joint fixed at
Florence, we can move from Named to Exhaustive without changing
either count in either text. To infer one principle from one named
contributor would require a further
[criterion of counting](../research/theory.md#what-does-the-numeral-count).

Now suppose we bind the two decisions together and allow only
two **hypothetical** policies. An editor who records only individual
contributions pairs Named with Participants. Only Florence then
separates joint origin from one principle (OPEN against SUPPORTED).
An editor who takes
each list as a complete description of the source pairs Exhaustive
with Joint. Now only the creed separates them (OPPOSED against OPEN).

The latter policy takes a single name to imply exclusion and a
pair to imply collective action. Neither choice requires the other.
We can consistently give weight to Florence’s explicit language
of unity while declining to supply a word the creed omits. The
registered pairing of Named with Joint does just that and preserves
both ties.

### When does the distinction survive?

If we insist on the two pairings Named with Participants and
Exhaustive with Joint, the creed needs the first to keep its tie
and Florence needs the second. This is an instance of
[`Correlated`](../../agda/Observations.agda),
as in the [Augustine and Quicumque comparison](../research/theory.md#when-a-convention-must-travel-between-texts).

More generally, can we choose one reading from each document’s
list of ties and still satisfy the policy? For a given way of
observing the answers, let $T_d$ be the set of readings that give
a tie in document $d$ and $R$ the set of allowed combinations.
A simultaneous tie exists exactly when $R \cap \prod_d T_d$ is
nonempty. Any combination that ties throughout must draw each entry
from the corresponding set. Conversely, any allowed combination
drawn that way supplies all the ties at once. If every document
permits a tie, independent choices let us keep them all. A shared
policy can forbid the combination we need.

Here the full verdicts leave just Named on the creed’s list and
Joint on Florence’s. **A restriction guarantees a distinction
exactly when it excludes that pair.** What we keep of each answer
matters, though. If we record only affirmations, the creed’s
OPPOSED and OPEN look alike, so Exhaustive with Joint ties throughout.
If we record only denials, Florence’s OPEN and SUPPORTED look alike,
so Named with Participants ties throughout. We need both signs
to see why neither policy preserves both ties.

The [offline test](../../tests/test_foundations_origin.py) compares
`assess` with independent rounds of rule application for the four
pairings. It also checks what happens when we keep only one sign
and when we deny the Son’s part directly. These Python trials lie
outside the emitted sessions. The Agda example proves the abstract
result. It gives us no historical reason to bind the two decisions
together.

Back at the comma in the creed, a reader might still hear an
exclusion in the move from one name to two. That would settle
the Son’s part without giving us Florence’s numeral. At Florence
even a reader hesitant about the collective force of *ex utroque*
can point to *uno* for the count. The matching verdicts establish
neither equivalence of the claims nor agreement about the Son.

```sh
python3.12 -B -m unittest tests.test_foundations_origin
```

## Reproduction

Because case 09 borrows the creed from case 03, the searches use
document keys. From the repository root, the first two commands locate
the excerpts, the third compares the conclusions each fragment yields
on its own and the fourth replays the original dialogue. All run offline.

```sh
python3.12 -B -m casaubon catalog --document 381 'ἐκ τοῦ πατρὸς'
python3.12 -B -m casaubon catalog --document 1439 'ex utroque'
python3.12 -B dialogue.py --common 381 1439
python3.12 -B -m casaubon run 09
python3.12 -B dialogue.py
```

The last command, `python3.12 -B dialogue.py`, opens a [fresh session](../dialogues/README.md)
with no shared sources, commitments or lexical readings. In the extended
dialogue below, GreekText and UnionText each select a whole fragment
with `uses`. Trial and CountOnly work without documents. The comments
give the expected answers, which for `+` and `-` describe the standing
of the signed claim **before** commitment. Each `pop` restores the
context saved by `push`.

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

Of the ten judgments in the [original dialogue](../../sources/09-florence/dialogue.txt),
three answer the same pooled question about joint origin. A shorter
legal replay retains the readers’ initial selections and the exchange
around “alone”. Replaying just lines 2–3 and 10–15 in a fresh session
gives the same pooled answers in order, `SUPPORTED`, `BOTH`, `SUPPORTED`.

Why do we need two proofs for one verdict? In
[Answer 81](../../agda/Sessions.agda#L1021-L1032) the grant of one
principle yields a signed denial of two. As the pooled clash shows,
a denial can coexist with an affirmation. To establish `OPPOSED`
we also need to show that no proof of two can be built from these
premises. This second argument maps any such proof to the empty
type, a type with no inhabitants. It establishes constructive
negation of derivability.

For joint origin, [Answers 82 and 85](../../agda/Sessions.agda#L1034-L1055)
share proofs because withdrawal restores exactly the grants available
at the first pooled question. In [Answer 84](../../agda/Sessions.agda#L1057-L1074)
Florence still supplies the affirmation, while the temporary premise
of exclusivity grounds the denial.

Casaubon works forward from the grants to find all their consequences
and searches backward from each claim to build a certificate. Both
searches use the same grants and rules.
[Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes),
while the [extended replay](../../tests/test_study_09.py) checks the
printed example in Python. Neither check decides how to translate
“from”. Adding “alone” changes the answer about the Son. Florence’s
count still rests on *uno*.
