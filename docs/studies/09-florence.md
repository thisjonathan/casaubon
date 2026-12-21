# Florence · Does “from the Father” mean “from the Father alone”?

The creed attributed to Constantinople I names the Father when it speaks
of the Spirit’s procession. In the very next breath, when it speaks of
worship, it names Father and Son together. How much weight can the
omission of the Son in the first clause bear? I read “from the Father”
as affirming the Father’s part while leaving the Son’s undecided. To
infer “from the Father alone” I would have to take the creed to name
**every** contributor to the Spirit’s procession.

Even if I grant “alone”, I have excluded the Son without saying how
many principles of procession there are. Florence makes the distinction
especially clear. The decree expressly includes the Son yet counts one
principle, and the warrant for each claim lies in a different phrase
of the same sentence.

For both creed and decree I use the local catalog’s transcriptions
and glosses. The external links identify the editions and council
pages recorded there and in the case files. I did not consult those
pages.

## 381 · Where does the Son enter the sentence?

[constantinople-spirit](../../sources/catalog.json#L79-L94) · Creed attributed to
Constantinople I · [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/) · **381 column, Spirit clause**

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**Catalog gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The strongest case for exclusion rests on how little separates the
two clauses. Scarcely has the reader heard ἐκ with the Father before
σὺν brings Father and Son together. If the second clause shows how
readily the creed can name a pair, the choice of a single name in the
first might seem deliberate enough to warrant “alone”.

What gives me pause is the change of relation at the comma. A list of
those with whom the Spirit is worshipped tells us little about whether
the creed has named everyone from whom he proceeds. On the inclusive
reading adopted in the mapping of
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
([council page](https://www.papalencyclicals.net/councils/ecum02.htm)),
the two clauses supply separate premises. The first gives
`proceeds(spirit,father)` and the second `coworship(spirit)`. Neither
decides `proceeds(spirit,word)`, where `word` names the Son. At Florence
both names enter the account of procession itself.

## 1439 · What does “one” count?

[florence-principle](../../sources/catalog.json#L254-L269) · Florence,
*Laetentur caeli* · [Clerus.org · Denzinger 1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm) ·
**Definition on the procession of the Holy Spirit, concluding clause of §1300**

> et ex utroque aeternaliter tamquam ab uno principio et unica spiratione procedit

**Catalog gloss**

> And he proceeds eternally from both as from one principle and by a single spiration.

The [case notes](../../sources/09-florence/README.md#L5-L14) locate the
definition in [session 6, 6 July 1439](https://www.papalencyclicals.net/councils/ecum17.htm).
The excerpt begins too late to tell us whom “both” designates. I rely
here on the catalog note, which identifies Father and Son from the
preceding clause. In the words before us, *utroque* refers back to
that pair, whereas *uno* modifies *principio*. The mapping of
[Laetentur caeli, procession](../../sources/09-florence/case.json#L8-L11)
accordingly records two direct positive grants, one for each phrase.

| Phrase | Typed grant | What to count |
| --- | --- | --- |
| *ex utroque* | `jointorigin(spirit,father,word)` | The Spirit is the recipient. Two contributor terms follow, Father and Son. |
| *tamquam ab uno principio* | `count(principles,one)` | One principle of procession. This count has its own premise. |

The first row alone answers the question the creed left open. Under
the inclusive [rules](../../casaubon/corpus.py#L78-L101), `jointfather`
and `jointson` give procession from Father and Son respectively, while
`jointnotsole` denies that the Father is the sole source. None of these
inferences yields a count of principles. To exclude two we need the
second row, which gives us the premise for
`principlesOneExcludesTwo`. The manner of spiration and the meaning
of “through the Son” lie outside this test.

To read an earlier occurrence of “from the Father” in the light of
Florence is to risk mistaking the question at issue. In Oration 31
Gregory of Nazianzus invokes the Father to explain how the Spirit
differs from the Son.

## Oration 31 · If the Spirit comes from the Father, why isn't he a second Son?

In [§7](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L663-L672)
Gregory gives his opponent the first move. The proposed alternatives
for the Spirit are *ἢ ἀγέννητον πάντως, ἢ γεννητόν* (“necessarily either
unbegotten or begotten”). On the second alternative, generation from
the Father would give two sons. The objection about brothers has force
only if the alternatives exhaust the possibilities.

Gregory breaks the dilemma in
[§8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L802)
by appealing to the Saviour’s words *ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται*
(“who proceeds from the Father”), identified as John 15:26 in the
[edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L787).
Procession gives him a third possibility. In his argument, procession
from the Father excludes creaturehood, while *οὐ γεννητόν, οὐχ υἱός*
(“not begotten, not a son”) disposes of the supposed brother. For Gregory,
the Spirit who stands between the terms of the dilemma is God, though
at the close of §8 the manner of both generation and procession
remains mysterious.

In [§9](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L805-L872)
the opponent shifts from a dilemma about generation to a question
about deficiency. If the Spirit is no son, what does he lack?
Gregory turns the comparison around. If the Son lacks nothing by being
other than the Father, why suppose a deficiency in the Spirit because
he is other than the Son? In *τὸ γεγεννῆσθαι, καὶ τὸ ἐκπορεύεσθαι*
(“having been begotten, and proceeding”) Gregory distinguishes Son and
Spirit by their relations within one divine nature. His insistence on
unity amid distinction might invite comparison with Florence.

### Does Gregory count principles?

In [§14](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1257-L1320)
Gregory sees one when he considers the Godhead, *τὴν πρώτην αἰτίαν, καὶ τὴν μοναρχίαν*
(“the first cause and the monarchy”). It is tempting to identify that
first cause with Florence’s one principle. Yet Gregory is explaining
how three can be worshipped while God is one, whereas Florence counts
Father and Son together as one principle **of the Spirit’s procession**.
To identify the first cause with that joint principle would take a
further argument. The analogy alone supplies neither that count nor
an exclusion of the Son.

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

But “divided” matters. Gregory guards against splitting the Godhead
even as he warns against collapsing personal distinctions. Neither
warning identifies Father and Son together as the one principle named
at Florence. To extract even a bare denial of three principles of
procession, we would have to decide both what Gregory is counting
and whether we can set his qualification aside.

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

Gregory’s answer to the dilemma brings out a limit of the
[creed mapping](../../sources/03-constantinople/case.json#L8-L18).
The Father from whom the Word is begotten is also the Father from
whom the Spirit proceeds. Where Gregory explicitly denies that the
Father begets the Spirit, however, the creed fragment leaves that
question `OPEN`. Casaubon gives this verdict when neither a claim
nor its denial follows from the selected premises and rules.

The [382 letter’s express count of one essence](../../sources/03-constantinople/case.json#L25-L30)
gives us the numeral we were looking for. But a count of essences
cannot settle how many principles of procession there are. One
principle remains `OPEN` in both `381` and `382`. Of the three fragments
only `1439` grants it.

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

Suppose I concede both steps required by the stronger reading of §30.
In this **hypothetical** trial I drop “divided” and take “principles”
to mean principles of the Spirit’s procession. Both choices go beyond
the Greek. Would they suffice to give me Florence’s count?

The reader begins without documents, commitments or readings. The
first verdict records the standing of the denial before the reader
adopts it as the sole premise.

```dialogue
Reader - count(principles,three)  # OPEN
Reader ? count(principles,three)  # OPPOSED
Reader ? count(principles,one)  # OPEN
Reader ? count(principles,two)  # OPEN
Reader ? jointorigin(spirit,father,word)  # OPEN
```

Under the [count rules](../../casaubon/corpus.py#L94-L101), one and two
would each exclude three. The rules give us no way back from that shared
consequence to a choice between them. Although three is now `OPPOSED`,
the rules yield neither an affirmation nor a denial of either remaining
count, and the premise names no contributors. The
[Python test](../../tests/test_context_09.py) checks this trial separately
from the certified case.

In the creed we start at the other end of the argument, with the name
of a contributor. How far can we get by taking that name to exhaust
the list?

## Try the rival readings

Procession from the Father is a poor test of the rival readings.
It is the only signed conclusion common to `381` and `1439` when each
is read on its own. Where the creed grants `proceeds(spirit,father)`
directly, Florence entails it by `jointfather`. Even the exclusive
reading yields it by `solefather`. The difference emerges when we
ask about the Son.

Suppose GreekText, the reader of the creed, makes the **hypothetical**
addition of “alone”. The resulting premise, `soleorigin(spirit,father)`,
allows `solenotson` to derive a denial of procession from the Son.
The verdict changes from `OPEN` to `OPPOSED`. By `solejoint` the
same premise also excludes joint origin.

That second denial brings GreekText into direct conflict with UnionText,
the reader of Florence. When the two pool their premises for a single
question (`&`), Florence supplies an affirmation of joint origin
throughout. Before the trial and after withdrawal, only the affirmation
is derivable (`SUPPORTED`). While the added premise stands, the pool
yields both signs (`BOTH`).

How much does a reader concede by resisting “alone”? In the reverse
trial GreekText denies exclusivity with `!soleorigin(spirit,father)`,
yet joint origin remains `OPEN`. Although joint origin would exclude
a sole source, `jointnotsole` has no converse. GreekText can therefore
reject exclusivity without subscribing to the formulation at Florence.

A closer question is whether GreekText could obtain the full force of
“alone” simply by denying procession from the Son. With the **hypothetical**
denial `!proceeds(spirit,word)` added to the creed, GreekText can now
affirm procession from the Father and deny it from the Son. Yet
`solenotson` cannot be read backwards, so both exclusive and joint
origin remain `OPEN` for GreekText.

Pooling makes the difference visible. The denial now meets Florence’s
inference by `jointson`, so procession from the Son is `BOTH`. Joint
origin remains `SUPPORTED` because no rule permits us to infer by
contraposition that the Spirit does not proceed jointly from Father
and Son. After `pop`, procession from the Son is `OPEN` again for
GreekText.

The contrast with worship gave us a reason to consider “alone”.
[Case 13’s trial with John](13-procession.md#withhold-one-premise-at-a-time)
shows whether the inference needs that contrast. The local reading
of `John1526` isolates *a Patre* in the
[Nova Vulgata relative clause at John 15:26](../../sources/catalog.json#L206-L220)
and grants only procession from the Father. Even here, adding “alone”
changes the verdict on the Son’s participation from `OPEN` to `OPPOSED`.
The exclusion follows from the added premise. In both trials one
principle remains `OPEN`.

At Florence we can separate the two questions by withholding each
premise in turn. In one **hypothetical** reading, Trial retains only
joint origin and can establish the Son’s participation without settling
whether to count one principle or two. In the other, CountOnly retains
only one principle and can exclude two without identifying the
contributors. As throughout, `OPEN` marks the limits of the selected
fragments and rules. It leaves the wider historical question undecided.

## Can one policy make joint origin and one principle agree?

A reader who took each passage as a whole might easily miss the
difference between the two questions. On the registered readings
the creed leaves joint origin and one principle equally open, while
Florence supports both. I shall call this coincidence of verdicts
within a passage a tie.

A tie within a passage says little about agreement between witnesses. Across
all four ways of pairing the readings below, procession from the
Father remains their only common signed conclusion. The
[question about local ties](../research/observations.md#when-do-local-ties-combine)
is whether an editor can preserve the tie in each passage while
applying one policy to both.

Each row starts from the whole registered fragment, with only the
changes described below. The [assessment](../../casaubon/observations.py)
derives the consequences of each reading separately, first for the
creed and then for Florence. The Father and Son columns ask whether
the Spirit proceeds from each. Sole asks whether he proceeds from the
Father alone, Joint whether he proceeds jointly from Father and Son.
One and Two give the verdicts on the rival counts of principles.

| Mapping | Father | Son | Sole | Joint | One | Two |
| --- | --- | --- | --- | --- | --- | --- |
| Named | SUPPORTED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Exhaustive | SUPPORTED | OPPOSED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Participants | SUPPORTED | SUPPORTED | OPEN | OPEN | SUPPORTED | OPPOSED |
| Joint | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |

In the first two rows the question is how to read the omission of
the Son beside the worship clause. **Named** keeps `381` as it stands.
**Exhaustive** treats the omission as exclusion despite the change of
relation, adding only `soleorigin(spirit,father)`. That addition
breaks the tie because Joint becomes opposed while One stays open.
A direct denial of procession from the Son would have left Joint
open too.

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

Even an editor who treats **every list as exhaustive** has only one
omission to interpret within the Father–Son comparison. In `381`,
*ἐκ τοῦ πατρὸς* would exclude the Son. At Florence *utroque* already
includes both candidates. With Florence fixed at Joint, a move from
Named to Exhaustive therefore breaks the tie only in the creed and
leaves the verdicts on both counts unchanged. To equate one named
contributor with one principle would take a further
[criterion of counting](../research/theory.md#what-does-the-numeral-count).

A stronger **hypothetical stress test** binds the two editorial
decisions together. An editor who records only individual contributions
pairs Named with Participants. On that policy Florence alone
distinguishes joint origin from one principle (OPEN against SUPPORTED).
If instead the editor takes each list as a complete description of
the source, Exhaustive goes with Joint and the distinction appears
only in the creed (OPPOSED against OPEN).

The second policy takes a single name to imply exclusion and a pair
to imply collective action. Neither choice entails the other. The
registered pairing of Named with Joint makes good sense if we give
weight to the decree’s explicit language of unity while declining
to supply a word the creed omits. Since this pairing preserves both
ties, it is a counterexample to the suggestion that editorial
consistency alone forces a distinction.

### When does the distinction survive?

If we admit only the two bundled policies, each passage still permits
a tie, but the policy that produces it in one passage loses it in the
other. This is an instance of [`Correlated`](../../agda/Observations.agda),
as in the [Augustine and Quicumque comparison](../research/theory.md#when-a-convention-must-travel-between-texts).
Whether we can detect the loss depends in turn on how much of each
verdict we keep.

For any chosen observation let $T_d$ contain the local mappings on
which the two observed answers coincide for document $d$, and let $R$
be the allowed tuples of mappings. A simultaneous tie exists exactly
when $R \cap \prod_d T_d$ is nonempty. For a tuple to give a tie
everywhere, its entry for each document must belong to that document’s
tie set. Conversely, any allowed tuple with those entries supplies
all the equalities at once. Independent choices let us collect the
local witnesses directly. A shared policy requires the same convention
to work everywhere.

With the full verdicts, only Named gives a tie in the creed and only
Joint gives one at Florence. **Any restriction guarantees a distinction
exactly when it excludes that pair.**

Keeping only affirmations makes OPPOSED indistinguishable from OPEN,
so Exhaustive with Joint now ties throughout. Keeping only denials
instead erases the difference between OPEN and SUPPORTED, allowing
Named with Participants to tie throughout. We need both signs to see
why neither bundled policy can preserve both ties.

The [offline test](../../tests/test_foundations_origin.py) compares
`assess` with independent rounds of rule application for the four
pairings and checks the two projections and the denial control. These
Python trials lie outside the emitted sessions. The Agda example
checks the abstract obstruction without supplying a historical reason
to couple the two editorial decisions.

The freedom to judge each clause on its own terms matters for the
opening question. A reader can take the creed’s silence seriously
enough to supply “alone” and still lack grounds for counting one
principle. At Florence the numeral has its own warrant even for a
reader reluctant to grant joint origin. Coinciding verdicts establish
neither equivalence of the propositions nor agreement about the Son.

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

The certificates let us trace the count and the conflict to their
respective premises. In [Answer 81](../../agda/Sessions.agda#L1021-L1032)
the grant of one principle yields a signed denial of two. To show
that two cannot be derived in that context takes a separate argument
mapping any such derivation to the empty type. Only the latter is
constructive negation of derivability.

For joint origin, [Answers 82 and 85](../../agda/Sessions.agda#L1034-L1055)
share proofs because withdrawal restores exactly the grants available
at the first pooled question. In [Answer 84](../../agda/Sessions.agda#L1057-L1074)
Florence still supplies the affirmation, while the temporary premise
of exclusivity grounds the denial.

Forward closure and backward certificate search use the same grants
and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes),
while the [extended replay](../../tests/test_study_09.py) checks the
printed example in Python. Neither check decides how to translate
“from”. The proofs let us see where that choice matters. Adding
“alone” changes the answer about the Son. Florence’s count still
rests on *uno*.
