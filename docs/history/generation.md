# When was the Son begotten?

Gregory of Nazianzus rules out a question and then invites his
listener to ask it again. In
[*Oration* 29 §3](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L307-L370)
he says *ὑπὲρ τὸ πότε ταῦτα* (“these things are beyond ‘when’”).
Mason’s footnote to line 11 takes “these things” to mean what is
begotten and what proceeds. Whatever the reach of that phrase,
Gregory names the Son himself when he supplies both parts of the
exchange after *πάλιν ἐρώτα με* (“ask me again”).

> *πότε ὁ υἱὸς γεγέννηται;* When has the Son been begotten?
>
> *ὅτε ὁ πατὴρ οὐ γεγέννηται* When the Father has not been begotten.

The first “when” asks for the date of the Son’s begetting. The
second seems to date it by the Father’s begetting. Yet the little
word “not” denies that the Father was ever begotten, leaving no
second event to reckon from.

Gregory’s clearest answer comes in the next exchange. Although the
question asks when the Spirit proceeded, *ἀχρόνως* (“timelessly”)
in the reply describes how the Son was begotten. Gregory concedes
how hard it is to strip “when,” “before” and “after” of their
suggestion of time. But the sun, he observes, is no older than its
light. If a cause need be no older than its effect, the Son can be
**from** the Father without coming **after** him.

## A question about sunlight

In [*Against the Arians* I §25](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1131-L1148)
Athanasius imagines an observer who *ἐρωτᾷ, πότε, καὶ ποῦ* (“asks when
and where”) about the sun’s radiance. The question sounds open,
especially as the list continues *καὶ εἰ πεποίηται* (“and whether it
has been made”). Yet for Athanasius the mistake precedes any answer.
Of the very radiance that comes from the light, he says
*ἔξωθεν ἐπινοεῖ* (“he conceives of it as coming from outside”).
For Gregory the sun illustrates how a cause can be as old as its
effect. For Athanasius the very question of when the light acquired
its radiance betrays the assumption that it could come from elsewhere.

Only now does Athanasius introduce someone who treats the Father’s
natural offspring as a work and says *Οὐκ ἦν πρὶν γεννηθῇ*
(“he was not before he was begotten”). The observer’s “when” concerned
the radiance. In the claim about the Son, “before he was begotten”
qualifies “he was not”.

How might someone argue for that absence? In
[I §22](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1015-L1032)
Athanasius depicts his opponents asking a woman
*Εἰ εἶχες υἱὸν πρὶν τέκῃς ;* (“Did you have a son before you gave
birth?”). They supply the answer themselves. From *ὥσπερ δὲ οὐκ εἶχες*
(“just as you did not have one”) they pass to
*οὕτω καὶ ὁ τοῦ Θεοῦ Υἱὸς οὐκ ἦν, πρὶν γεννηθῇ* (“so too the Son of
God did not exist before he was begotten”).

With the first “before” we look back from childbirth and ask what
the mother **had**. With the second we look back from the Son’s
begetting and ask whether he **existed**. Even if the woman agreed,
her answer could carry over only if human birth tells us how God
begets a son. Athanasius objects to that very comparison. We have
his polemical account and no independent reply from the woman.

## What would count as an answer?

To hear “When was the Son begotten?” as “When did the Son first
exist?” is to assume that begetting marks the beginning of existence.
Gregory challenges that assumption.

In [case 01](../studies/01-nicaea.md) Casaubon asks whether the Son
was absent before his begetting. It calls this claim
`priorabsence(word)`, where `word` names the Son.
Its [vocabulary](../../casaubon/corpus.py#L12-L27) records no date
and leaves open whether “before” marks an interval of time or an
order of origin.

[Arius and the bishops at Nicaea](../../sources/01-nicaea/case.json)
agree that the Father begot the Son, `begotten(word,father)`.
They differ over “he was not”. Selecting begetting from the alternatives
in [§4, arius-before](../../sources/catalog.json#L18-L31) at the close
of Arius’s letter to Eusebius of Nicomedia gives us his own affirmation
of prior absence (`Arius`, `SUPPORTED`). The bishops quote the claim
in the closing anathemas §2. As in [Athanasius’s reports elsewhere](countervoice.md),
quotation alone leaves assent uncertain. It is the condemnation
identified in the [note on nicaea-before](../../sources/catalog.json#L65-L77)
that warrants the denial `!priorabsence(word)` (`325`, `OPPOSED`).

In the trial below, begetting alone leaves prior absence `OPEN`.
Suppose we also grant the disputed claim in §25 that the Son is a
work, taking making to mean creation. The answer stays `OPEN`
because no [rule](../../casaubon/corpus.py#L65-L101) mentions prior
absence or its denial. Neither follows from these premises, an
instance of the
[case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply).
Only when the reader affirms prior absence separately does the
answer become `SUPPORTED`. To hear that affirmation in Gregory’s
“when” would concede the very point the speakers in §22 needed the
analogy with human birth to establish.

## Reading the passages offline

From the repository root, the first three commands open the passages
without adding premises. The fourth replays case 01. The last starts
the trial with no documents, commitments or chosen readings.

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
