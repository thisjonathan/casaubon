# Florence · Does “from the Father” mean “from the Father alone”?

The creed attributed to Constantinople I names the Father when it speaks
of the Spirit’s procession and adds the Son in the very next breath,
when it speaks of worship. Why name the Son in worship and pass him
over in procession? I read “from the Father” as affirming the Father’s
part while leaving the Son’s undecided. To infer “from the Father alone”
I would have to take the first clause as naming **every** contributor.

Even if I grant “alone”, I still have no count of principles. The force
of the addition is to exclude the Son. Florence makes the distinction especially
clear by expressly including the Son while counting one principle. The
grounds for the two claims lie in different words of the same sentence.

I use the local catalog’s transcriptions and glosses of the creed and
decree. The external links identify the editions and council pages
recorded in the repository. I did not consult those pages.

## 381 · Where does the Son enter the sentence?

[constantinople-spirit](../../sources/catalog.json#L79-L94) · Creed attributed to
Constantinople I · [Fourth Century Christianity · parallel creeds](https://www.fourthcentury.com/nicaea-325-constantinople-381-creed-greek/) · **381 column, Spirit clause**

> τὸ ἐκ τοῦ πατρὸς ἐκπορευόμενον, τὸ σὺν πατρὶ καὶ υἱῷ συμπροσκυνούμενον

**Catalog gloss**

> Who proceeds from the Father, who is worshipped together with Father and Son.

The case for exclusion draws its strength from the proximity of the
two clauses. The reader has scarcely heard ἐκ with the Father before
σὺν brings Father and Son together. If the second clause shows how the
creed names a pair, the solitary name in the first might seem deliberate
enough to warrant “alone”.

What gives me pause is the change of relation at the comma. The second
clause tells us with whom the Spirit is worshipped. Why should its list
tell us whether the first exhausts the sources of procession? On the
inclusive reading adopted in the mapping of
[Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
([council page](https://www.papalencyclicals.net/councils/ecum02.htm)),
each clause supplies a premise directly. The first gives
`proceeds(spirit,father)` and the second `coworship(spirit)`. Neither
decides `proceeds(spirit,word)`, where `word` names the Son. Florence
lets us see what happens when both names belong to the account of
procession itself.

## 1439 · What does “one” count?

[florence-principle](../../sources/catalog.json#L254-L269) · Florence,
*Laetentur caeli* · [Clerus.org · Denzinger 1300](https://www.clerus.org/bibliaclerusonline/en/dvr.htm) ·
**Definition on the procession of the Holy Spirit, concluding clause of §1300**

> et ex utroque aeternaliter tamquam ab uno principio et unica spiratione procedit

**Catalog gloss**

> And he proceeds eternally from both as from one principle and by a single spiration.

The [case notes](../../sources/09-florence/README.md#L5-L14) locate the
definition in [session 6, 6 July 1439](https://www.papalencyclicals.net/councils/ecum17.htm).
For the reference of “both” I rely on the catalog note, which identifies
Father and Son from the preceding clause, outside this excerpt. In the
words before us, *utroque* refers back to that pair while *uno* modifies
*principio*. The mapping of
[Laetentur caeli, procession](../../sources/09-florence/case.json#L8-L11)
accordingly gives each phrase its own direct positive grant.

| Phrase | Typed grant | What to count |
| --- | --- | --- |
| *ex utroque* | `jointorigin(spirit,father,word)` | The Spirit is the recipient. Two contributor terms follow, Father and Son. |
| *tamquam ab uno principio* | `count(principles,one)` | One principle of procession. This count has its own premise. |

The first row suffices to answer the question left open by the creed.
On the inclusive reading of the [rules](../../casaubon/corpus.py#L78-L101),
`jointfather` and `jointson` give procession from each of the two,
and `jointnotsole` denies that the Father is the sole source. Yet nothing
in that argument tells us how many principles to count. It takes the
second row to exclude two by `principlesOneExcludesTwo`. The manner of
spiration and the meaning of “through the Son” lie outside this test.

There is a danger, then, in going back to an earlier occurrence of
“from the Father” with Florence’s question already in mind. In Oration 31
Gregory of Nazianzus invokes the Father to answer a quite different
objection.

## Oration 31 · If the Spirit comes from the Father, why isn't he a second Son?

In [§7](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L663-L672)
Gregory gives his opponent the first move. If the alternatives for the
Spirit are *ἢ ἀγέννητον πάντως, ἢ γεννητόν* (“necessarily either
unbegotten or begotten”), then on the second branch generation from
the Father would give two sons. The objection about brothers depends on
the dilemma being exhaustive.

Gregory breaks the dilemma in
[§8](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L730-L802)
by appealing to the Saviour’s words *ὃ παρὰ τοῦ πατρὸς ἐκπορεύεται*
(“who proceeds from the Father”), identified as John 15:26 in the
[edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L786-L787).
Procession gives him a third possibility. In Gregory’s argument,
proceeding from the Father excludes creaturehood, while
*οὐ γεννητόν, οὐχ υἱός* (“not begotten, not a son”) disposes of the
supposed brother. Gregory calls the Spirit who stands between the terms
of the dilemma God, though he leaves the manner of both generation and
procession mysterious at the close of §8.

The objection returns in [§9](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L805-L872)
as a question about what the Spirit lacks. Gregory’s comparison with
the Son turns the question back on itself. If the Son lacks nothing by
being other than the Father, why suppose a deficiency in the Spirit
because he is other than the Son? In *τὸ γεγεννῆσθαι, καὶ τὸ ἐκπορεύεσθαι*
(“having been begotten, and proceeding”) Gregory distinguishes the Son
and Spirit by their relations within one divine nature. It is this
appeal to unity amid distinction that might invite a comparison with
Florence.

### Does Gregory count principles?

The comparison looks promising in
[§14](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L1257-L1320).
When Gregory considers the Godhead, *τὴν πρώτην αἰτίαν, καὶ τὴν μοναρχίαν*
(“the first cause and the monarchy”), he sees one. A reader might
identify that first cause with the one principle. Yet Gregory is explaining how three can be
worshipped while God is one. Florence counts Father and Son together as one
principle **of the Spirit’s procession**. To identify the first cause
with that joint principle would take a further argument. The analogy
alone supplies neither that count nor an exclusion of the Son.

A stronger case can be made from
[§30](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2922-L2930),
where a numeral qualifies the very word for principles. Gregory refers
language about the Spirit being given or sent to the first cause so
that the source may be clear and *μὴ τρεῖς ἀρχαὶ μεμερισμέναι πολυθέως παραδεχθῶσιν*
(“three divided principles may not be admitted in polytheistic fashion”,
my tentative local gloss). The [edition’s note](../../sources/_texts/first1k/tlg2022.tlg011.1st1K-grc1.xml#L2959-L2967)
takes the question of source to be from whom the Spirit proceeds. Read
that way, the singular first cause lends weight to the case for one
source.

But “divided” matters. Gregory guards against splitting the Godhead
even as he warns against collapsing personal distinctions. Neither
warning identifies Father and Son together as the one principle named
at Florence. Even to extract a bare denial of three principles of
procession we would have to decide what to do with the qualification
and what Gregory is counting.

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

The distance between Gregory’s argument and the premises available for
the creed is easiest to see where he answers his opponent. The
[creed mapping](../../sources/03-constantinople/case.json#L8-L18)
gives generation of the Word and procession of the Spirit from the same
Father. Where Gregory explicitly rejects generation of the Spirit,
the creed fragment leaves it `OPEN`. In Casaubon this means that neither
the claim nor its denial follows from the selected premises and rules.

The [382 letter’s express count of one essence](../../sources/03-constantinople/case.json#L25-L30)
offers a useful check. Here we have the numeral we were looking for,
but we have changed what it counts. One principle remains `OPEN` in
both `381` and `382`. Of the three fragments only `1439` grants it.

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

Suppose I concede both steps in the stronger reading of §30. For this
**hypothetical** trial I drop “divided” and take “principles” to count
principles of the Spirit’s procession. Both choices go beyond the Greek.
Would even that concession yield Florence’s count?

In a fresh session without documents, commitments or readings, the
first answer concerns the denial before the reader adopts it as the
sole premise.

```dialogue
Reader - count(principles,three)  # OPEN
Reader ? count(principles,three)  # OPPOSED
Reader ? count(principles,one)  # OPEN
Reader ? count(principles,two)  # OPEN
Reader ? jointorigin(spirit,father,word)  # OPEN
```

One and two would each exclude three under the
[count rules](../../casaubon/corpus.py#L94-L101). The rules give us no way
back from the denial recorded as `OPPOSED` to a choice between them.
Neither count follows, nor does its denial, and the premise names no
contributors. The [Python test](../../tests/test_context_09.py) checks
this trial separately from the certified case.

The converse difficulty arises in the creed. There we have a name.
How far can we get by taking it to exhaust the list?

## Try the rival readings

Procession from the Father is a poor test of the rival readings.
It is the only signed conclusion common to `381` and `1439` when each
is read on its own. The creed grants `proceeds(spirit,father)` directly,
Florence entails it by `jointfather`, and even the exclusive reading
yields it by `solefather`. The difference shows up when we ask about
the Son.

For the reader called GreekText, the **hypothetical** addition of
“alone” to the creed supplies `soleorigin(spirit,father)`. Procession
from the Son moves from `OPEN` to `OPPOSED` because `solenotson` now
gives a denial. The same premise also excludes joint origin by
`solejoint`. We can see the reach of that second denial by allowing
the two readers to pool their premises for one question (`&`).
Florence still supplies UnionText with an affirmation of joint origin.
Before and after the trial the pool yields only the affirmation
(`SUPPORTED`). During the trial it yields both signs (`BOTH`).

It matters which claim the reader denies. In the reverse trial,
denying exclusivity with `!soleorigin(spirit,father)` leaves joint
origin `OPEN` for GreekText. Joint origin would exclude a sole source,
but `jointnotsole` has no converse. A reader can resist “alone” without
subscribing to the formulation at Florence.

There is a subtler difference on the exclusive side. Suppose GreekText
offers only the **hypothetical** denial `!proceeds(spirit,word)`.
Together with the creed this gives us procession from the Father and
a denial of procession from the Son. It might seem that we have said
all that “alone” could mean. Yet the rules do not run `solenotson`
backwards, so both exclusive and joint origin remain `OPEN` for
GreekText. In the pool the denial meets Florence’s inference by
`jointson`, making procession from the Son `BOTH`. Joint origin
remains `SUPPORTED` because no rule permits contraposition from the
denial to a denial of joint origin. After `pop`, procession from the
Son is `OPEN` again for GreekText.

The worship clause gave us a reason to consider “alone”. We can tell
whether it also did any work in the inference by turning to
[case 13’s trial with John](13-procession.md#withhold-one-premise-at-a-time).
The local reading of `John1526` isolates *a Patre* in the
[Nova Vulgata relative clause at John 15:26](../../sources/catalog.json#L206-L220)
and grants only procession from the Father. Here too the addition of
“alone” changes the Son’s participation from `OPEN` to `OPPOSED`.
In both trials one principle remains `OPEN`. The exclusion follows from
the added premise even where there is no contrast with worship.

Florence allows a complementary test because we can withhold either
of its two premises. In one **hypothetical** reading, Trial retains
joint origin alone. The Son’s participation follows, but neither one
principle nor two can be established. In the other, CountOnly retains
one principle alone and can exclude two without identifying the
contributors. These results concern what the selected fragments and
rules settle. An `OPEN` answer leaves the wider historical question
undecided.

## Can one policy make joint origin and one principle agree?

The two premises can be separated in a trial. A reader working with
whole passages might never notice the difference. On the registered
readings the creed leaves joint origin and one principle equally open,
while Florence supports both. In each passage the two questions receive
the same verdict. I shall call that coincidence a tie.

A tie within a passage says little about agreement between witnesses.
Across all four ways of pairing the readings below, procession from
the Father remains their only common signed conclusion. The
[question about local ties](../research/observations.md#when-do-local-ties-combine)
is whether an editor can preserve the coincidence within each passage
while applying one policy to both.

The first two rows give readings of the creed and the last two of
Florence. Each starts with the whole document, subject only to the
changes described below. The [assessment](../../casaubon/observations.py)
derives the consequences of each row separately. Father and Son ask
about procession from each, Sole about the Father alone, Joint about
joint origin, and One and Two about principles.

| Mapping | Father | Son | Sole | Joint | One | Two |
| --- | --- | --- | --- | --- | --- | --- |
| Named | SUPPORTED | OPEN | OPEN | OPEN | OPEN | OPEN |
| Exhaustive | SUPPORTED | OPPOSED | SUPPORTED | OPPOSED | OPEN | OPEN |
| Participants | SUPPORTED | SUPPORTED | OPEN | OPEN | SUPPORTED | OPPOSED |
| Joint | SUPPORTED | SUPPORTED | OPPOSED | SUPPORTED | SUPPORTED | OPPOSED |

In the creed the decisive change lies in the Joint column. **Named**
keeps `381`, while **Exhaustive** adds only `soleorigin(spirit,father)`.
The conspicuous omission beside the worship clause now counts as
exclusion despite the change of relation. Joint becomes opposed while
One stays open. A direct denial of procession from the Son would leave
Joint open too, as we saw above.

The last two rows agree about the Father, the Son and the count.
They differ over what *ex utroque* says about the pair. **Joint** keeps
`1439`. A cautious editor might instead distribute the phrase over
the two contributors, accepting the catalog’s identification of both
while reserving judgment on the stronger relation. **Participants**
therefore replaces `jointorigin(spirit,father,word)` with two direct
grants, `proceeds(spirit,father)` and `proceeds(spirit,word)`.
Even with the explicit count retained, no rule assembles joint origin
from those individual grants.

The [distinction also arises for Augustine](13-procession.md#can-both-persons-participate-without-a-grant-of-joint-origin).
What weighs with me here is the presence of *ab uno principio* and
*unica spiratione* in the very clause that refers to the pair. They give
an editor particular reason to read *ex utroque* collectively. The
question is whether that judgment commits the same editor to treating
the creed’s silence as exclusion.

### How much does silence decide?

Even an editor who treats **every list as exhaustive** within the
Father–Son comparison has only one omission to interpret. In `381`,
*ἐκ τοῦ πατρὸς* would exclude the Son. At Florence *utroque* already
includes both candidates, leaving no third candidate to exclude.
With Florence fixed at Joint, moving from Named to Exhaustive thus
breaks the tie only in the creed. The verdicts on both counts stay
fixed. To equate one named contributor with one principle would take
a further
[criterion of counting](../research/theory.md#what-does-the-numeral-count).

A stronger **hypothetical stress test** binds the two editorial
decisions together. An editor who always records just individual
contributions pairs Named with Participants. Only Florence then
distinguishes joint origin from one principle (OPEN against SUPPORTED).
An editor who always takes the list as a complete description of the
source pairs Exhaustive with Joint. Only the creed distinguishes them
(OPPOSED against OPEN).

The second policy bundles exclusion for a singleton with collective
action for a pair. Neither choice entails the other. Indeed, the
registered pairing of Named with Joint makes good sense if we give weight to the decree’s explicit language of unity
while declining to supply a word the creed omits. Since both passages
then yield ties, this pairing is a counterexample to the suggestion
that editorial consistency alone forces a distinction.

### When does the distinction survive?

Under the two bundled policies each passage admits a tie, but the
policy that produces it in one passage loses it in the other. This
is an instance of [`Correlated`](../../agda/Observations.agda),
as in the [Augustine and Quicumque comparison](../research/theory.md#when-a-convention-must-travel-between-texts).
The example turns on which pairings we allow. It also turns on how
much of an answer we keep.

For any chosen observation let $T_d$ contain the local mappings on
which the two observed answers coincide for document $d$, and let $R$
be the allowed tuples of mappings. A simultaneous tie exists exactly
when $R \cap \prod_d T_d$ is nonempty. A tying tuple must have its
entry for each document in that document’s tie set. Conversely, any
allowed tuple with those entries supplies all the equalities at once.
When choices are independent we can simply collect the local witnesses.
Under a shared policy the same convention must work everywhere.

With the full verdicts the creed’s only tie occurs under Named and
Florence’s only tie under Joint. **Any restriction guarantees a
distinction exactly when it excludes that pair.** If we keep only
affirmations, however, OPPOSED and OPEN look alike. Exhaustive with
Joint then ties throughout. If we keep only denials, OPEN and SUPPORTED
look alike, so Named with Participants ties throughout. We need both
signs to see why neither bundled policy can preserve both ties.

The [offline test](../../tests/test_foundations_origin.py) compares
`assess` with independent rounds of rule application for the four
pairings and checks the two projections and the denial control. These
Python trials lie outside the emitted sessions. The Agda example
checks the abstract obstruction. It supplies no historical reason to
couple the two editorial decisions.

That limit matters for the opening question. A reader can take the
creed’s silence seriously enough to supply “alone” and still lack
grounds for counting one principle. At Florence the numeral has its
own warrant even for a reader reluctant to grant joint origin.
Coinciding verdicts establish neither equivalence of the propositions
nor agreement about the Son.

```sh
python3.12 -B -m unittest tests.test_foundations_origin
```

## Reproduction

The searches below use document keys because case 09 borrows the creed
from case 03. From the repository root, the first two commands locate
the excerpts, the third compares the separate conclusions and the fourth
replays the original dialogue. All run offline.

```sh
python3.12 -B -m casaubon catalog --document 381 'ἐκ τοῦ πατρὸς'
python3.12 -B -m casaubon catalog --document 1439 'ex utroque'
python3.12 -B dialogue.py --common 381 1439
python3.12 -B -m casaubon run 09
python3.12 -B dialogue.py
```

The last command, `python3.12 -B dialogue.py`, opens a [fresh session](../dialogues/README.md)
with no shared sources, commitments or lexical readings. In the
extended dialogue below, each hypothetical reader selects a whole
fragment with `uses`. The comments give the expected answers. For
`+` and `-` the answer describes the standing of the signed claim
**before** commitment. Each `pop` restores the context saved by `push`.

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
three ask the same pooled question about joint origin. A shorter legal
replay keeps the two readers’ initial selections and the entire exchange
around “alone”. With just lines 2–3 and 10–15 in a fresh session, the
pooled answers remain `SUPPORTED`, `BOTH`, `SUPPORTED`.

The certificates show why the count and the conflict have different
grounds. In [Answer 81](../../agda/Sessions.agda#L1021-L1032) the grant of
one principle yields a signed denial of two. A separate argument maps
any derivation of two in that context to the empty type. Only this
second argument is constructive negation of derivability.

For joint origin, [Answers 82 and 85](../../agda/Sessions.agda#L1034-L1055)
share proofs because the grants after withdrawal are identical to
those at the first pooled question. In [Answer 84](../../agda/Sessions.agda#L1057-L1074)
the affirmation from Florence still stands. It is the temporary premise
of exclusivity that supplies the ground for the opposing derivation.

Forward closure and backward certificate search use the same grants
and rules. [Agda checks the emitted contexts](../../agda/README.md#what-the-check-establishes),
while the [extended replay](../../tests/test_study_09.py) checks
the printed example in Python. Neither check decides how to translate
“from”. The point of tracing the two derivations is to see exactly
where a different translation would matter. Adding “alone” changes
the answer about the Son. Florence’s count still rests on *uno*.
