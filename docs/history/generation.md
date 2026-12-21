# When was the Son begotten?

Gregory of Nazianzus invites his interlocutor to ask again a question
he has just declared out of place. In
[*Oration* 29 §3](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L307-L370)
he says *ὑπὲρ τὸ πότε ταῦτα* (“these things are beyond ‘when’”).
The footnote to line 11 in Mason’s edition takes “these things” to
refer to what is begotten and what proceeds. Even if we suspend that
editorial judgment, Gregory himself names the Son when he stages
both parts of the exchange after *πάλιν ἐρώτα με* (“ask me again”).

> *πότε ὁ υἱὸς γεγέννηται;* When has the Son been begotten?
>
> *ὅτε ὁ πατὴρ οὐ γεγέννηται* When the Father has not been begotten.

The answer sounds as though it will date one event by another. Yet
the negative denies that the Father was begotten, leaving no second
event by which to date the first. In the next exchange, about the
Spirit, Gregory returns to the Son’s begetting and qualifies it with
*ἀχρόνως* (“timelessly”). He concedes how hard it is to rid even
“when,” “before” and “after” of their temporal associations. His
example of the sun and its light explains why he takes the trouble.
If a cause need be no older than its effect, the Son can be from the
Father without coming after him.

## A question about sunlight

In [*Against the Arians* I §25](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1131-L1148)
Athanasius imagines someone looking at the sun and asking about its
radiance. By the time this observer *ἐρωτᾷ, πότε, καὶ ποῦ* (“asks when
and where”), he has already made a choice. Of the very radiance that
comes from the light, Athanasius says *ἔξωθεν ἐπινοεῖ* (“he conceives
of it as coming from outside”).
The list even includes *καὶ εἰ πεποίηται* (“and whether it has been
made”). One might reasonably hear an open inquiry in that last
alternative. Yet for Athanasius the mistake precedes any answer about
making. The observer has imagined that the light could acquire its
radiance from elsewhere.

Only now does Athanasius turn from the observer to someone who treats
the Father’s natural offspring as a work and says *Οὐκ ἦν πρὶν γεννηθῇ*
(“he was not before he was begotten”). The “when” belonged to the
analogy. Where Gregory uses sunlight to explain how a cause can be
as old as its effect, Athanasius asks what we would have to believe
about light before we could ask when it acquired its radiance.

The appeal to human birth gives the question a different force in
[I §22](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1015-L1032).
Athanasius depicts his opponents asking a woman
*Εἰ εἶχες υἱὸν πρὶν τέκῃς ;* (“Did you have a son before you gave
birth?”). They supply the answer themselves. From *ὥσπερ δὲ οὐκ εἶχες*
(“just as you did not have one”) they pass to
*οὕτω καὶ ὁ τοῦ Θεοῦ Υἱὸς οὐκ ἦν, πρὶν γεννηθῇ* (“so too the Son of
God did not exist before he was begotten”). A claim about what a
mother **had** has become a claim about whether the Son **existed**.
It takes the analogy with human birth to carry the answer across.
This is Athanasius’s polemical account of the exchange. We have no
independent reply from the woman here.

## What would count as an answer?

Reading “When was the Son begotten?” as “When did the Son first
exist?” makes generation the onset of existence. Gregory’s reply
challenges that assumption. The speakers in §22 go further by supplying
a “before” in which the Son was absent. The disputed question in
[case 01](../studies/01-nicaea.md) concerns just that absence,
`priorabsence(word)`, where `word` names the Son.
The [vocabulary](../../casaubon/corpus.py#L12-L27) has no place
for a date or for the difference between a temporal interval and an
order of origin.

Both [registered witnesses](../../sources/01-nicaea/case.json) grant
`begotten(word,father)`. At the close of Arius’s letter to Eusebius of
Nicomedia, the reading of [§4, arius-before](../../sources/catalog.json#L18-L31)
selects begetting from a list of alternatives in Arius’s own account.
That gives `Arius` a direct affirmation of prior absence (`SUPPORTED`).
For Nicaea the [note on nicaea-before](../../sources/catalog.json#L65-L77)
identifies the condemnation framing the reported words in the closing
anathemas §2. Hence `325` supplies `!priorabsence(word)` (`OPPOSED`).
As with [Athanasius’s reports elsewhere](countervoice.md), the words
inside the quotation cannot settle who accepts them.

Suppose we grant even the disputed description of the Son as a work,
taking making to mean creation. Would that suffice? In a hypothetical
reading with begetting alone the answer about prior absence is `OPEN`
because neither affirmation nor denial follows in this fragment.
Adding creation leaves it `OPEN` again. Only the separate affirmation
in the last pair of moves yields `SUPPORTED`. Neither sign occurs in
the [rules](../../casaubon/corpus.py#L65-L101), so this is an instance
of the [case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply).
To enter prior absence on the strength of “when” alone would give
the questioner the very conclusion that the speakers in §22 needed
an analogy to reach.

## Reading the passages offline

From the repository root the first three commands open the numbered
sections. The reader keys supply no case grants. The fourth replays
the registered comparison. The last opens a fresh session for the
trial below, with no documents, commitments or chosen readings.

```sh
python3.12 -B -m casaubon.patristics oration-29 3
python3.12 -B -m casaubon.patristics arians-1 25
python3.12 -B -m casaubon.patristics arians-1 22
python3.12 -B -m casaubon run 01
python3.12 -B dialogue.py
```

Here `+` displays the verdict before adding a premise and `?` asks
what follows without adding anything.

```text
R + begotten(word,father)
R ? priorabsence(word)
R + created(word)
R ? priorabsence(word)
R + priorabsence(word)
R ? priorabsence(word)
```

Greek excerpts follow Open Greek and Latin, First1KGreek,
[Arthur James Mason, *Oration* 29 §3](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg009/tlg2022.tlg009.1st1K-grc1.xml)
and [William Bright, *Against the Arians* I §§22, 25](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
([local editions and reuse](../../sources/_texts/first1k/README.md#editions-and-reuse)).
The wording is unchanged, with surrounding punctuation omitted.
English renderings are my tentative local glosses. I consulted the
local XML and case materials only. The external editions and manuscripts
remain unconsulted. The shared solar image establishes neither order
of composition nor borrowing.
