# When was the Son begotten?

In [*Oration* 29 §3](../../sources/_texts/first1k/tlg2022.tlg009.1st1K-grc1.xml#L307-L370)
Gregory of Nazianzus tells his listener *πάλιν ἐρώτα με* (“ask me again”).
He then supplies both the question and the answer.

> *πότε ὁ υἱὸς γεγέννηται;* When has the Son been begotten?
>
> *ὅτε ὁ πατὴρ οὐ γεγέννηται* When the Father has not been begotten.

The first “when” asks for the date of the Son’s begetting. The
second promises a point of reference, much as we might date one
birth by another. But Gregory repeats the verb “has been begotten”
with a new subject, the Father, and a negative. In Gregory’s
account the Father was never begotten. There is no second birth
to reckon from.

Does Gregory mean that the Son’s own begetting lies outside time?
A few lines earlier he says *ὑπὲρ τὸ πότε ταῦτα*
(“these things are beyond ‘when’”). Mason’s footnote to line 11
takes “these things” to mean what is begotten and what proceeds.
Whatever the reach of “these things”, Gregory names the Son in
his answer to the next question, which asks when the Spirit
proceeded. Again the reply begins with “when” and the subject
changes. The Son, he says, did not proceed but was begotten.
It is “was begotten” that *ἀχρόνως* (“timelessly”) qualifies.

Gregory concedes how hard it is to strip “when,” “before” and
“after” of their suggestion of time. How, then, can the Father
be the source of the Son without being older than he is? The sun,
Gregory observes, is no older than its light. A cause need not
precede its effect in time. The Son can be **from** the Father
without coming **after** him.

## A question about sunlight

In [*Against the Arians* I §25](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1131-L1148)
Athanasius imagines an observer who *ἐρωτᾷ, πότε, καὶ ποῦ* (“asks when
and where”) about the sun’s radiance. The question sounds open,
especially as the list continues *καὶ εἰ πεποίηται* (“and whether it
has been made”). Yet for Athanasius the mistake precedes any answer.
Of the very radiance that comes from the light, he says
*ἔξωθεν ἐπινοεῖ* (“he conceives of it as coming from outside”).
To ask when the light acquired its radiance is already, in
Athanasius’s view, to suppose that it could come from elsewhere.

Only now does Athanasius introduce someone who treats the Father’s
natural offspring as a work and says *Οὐκ ἦν πρὶν γεννηθῇ*
(“he was not before he was begotten”). The observer’s “when” concerned
the radiance. In the claim about the Son, “before he was begotten”
qualifies “he was not”. Where Gregory denied that the Father was
begotten, the speaker Athanasius imagines denies that the Son
**existed** before his begetting.

How might someone argue for that absence? In
[I §22](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1015-L1032)
Athanasius depicts his opponents asking a woman
*Εἰ εἶχες υἱὸν πρὶν τέκῃς ;* (“Did you have a son before you gave
birth?”). They supply the answer themselves. From *ὥσπερ δὲ οὐκ εἶχες*
(“just as you did not have one”) they pass to
*οὕτω καὶ ὁ τοῦ Θεοῦ Υἱὸς οὐκ ἦν, πρὶν γεννηθῇ* (“so too the Son of
God did not exist before he was begotten”).

The symmetry of “just as” and “so too” makes it easy to miss the
change of verb. With the first “before” we look back from childbirth
and ask what the mother **had**. With the second we look back from
the Son’s begetting and ask whether he **existed**. Even if the
woman agreed, her answer could carry over only if human birth tells
us how God begets a son. Athanasius objects to that very comparison.
We have his polemical account and no independent reply from the woman.

## What would count as an answer?

If begetting marks the beginning of existence, “When was the Son
begotten?” amounts to “When did the Son first exist?” Gregory’s
answer gives us reason to keep the two questions apart. In
[case 01](../studies/01-nicaea.md) Casaubon asks what grounds we
have for saying that the Son was absent before his begetting.
It calls this claim `priorabsence(word)`, where `word` names the Son.
Its [vocabulary](../../casaubon/corpus.py#L12-L27) records no date
and leaves open whether “before” marks an interval of time or an
order of origin.

The [case mapping](../../sources/01-nicaea/case.json) credits both
Arius and the bishops at Nicaea with `begotten(word,father)`, the
claim that the Father begot the Son. The editor reads
[§4, arius-before](../../sources/catalog.json#L18-L31) at the close
of Arius’s letter to Eusebius of Nicomedia as Arius’s own statement.
There “before” introduces a list of alternatives. Singling out
begetting gives us an affirmation of prior absence (`Arius`,
`SUPPORTED`). If we keep the list intact and withhold that separate
claim, the remaining premises from the letter leave it `OPEN`.

The bishops quote the claim in the closing anathemas §2. As in
[Athanasius’s reports elsewhere](countervoice.md), quotation alone
leaves assent uncertain. The [note on nicaea-before](../../sources/catalog.json#L65-L77)
identifies a condemnation that the excerpt omits. The editor reads
it as a denial of the whole claim, `!priorabsence(word)` (`325`,
`OPPOSED`).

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
