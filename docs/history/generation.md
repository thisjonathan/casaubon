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

If begetting marks the beginning of existence, “When was the Son
begotten?” amounts to “When did the Son first exist?” Gregory’s
next reply shows why he keeps the questions apart. In Athanasius’s
account, his opponents appeal to a mother’s experience to argue
that begetting does mark a beginning. Their argument helps us see
how Arius and the bishops at Nicaea could agree that the Father
begot the Son and still disagree over whether the Son existed
before he was begotten.

Does Gregory mean that the Son’s own begetting lies outside time?
A few lines before the exchange he says *ὑπὲρ τὸ πότε ταῦτα*
(“these things are beyond ‘when’”). Mason’s footnote to line 11
takes “these things” to mean what is begotten and what proceeds.
Gregory gives us more precise evidence in his reply to the question
of when the Spirit proceeded. Again the reply begins with “when”
and the subject changes. This time Gregory says that the Son
did not proceed but was begotten. The word
*ἀχρόνως* (“timelessly”) qualifies “was begotten”. In answering
a question about the Spirit, Gregory tells us why he gave no date
for the Son.

Gregory concedes how hard it is to strip “when,” “before,” and
“after” of their suggestion of time. How, then, can the Father
be the source of the Son without being older than he is? The sun,
Gregory observes, is no older than its light. A cause need not
precede its effect in time. The Son can be **from** the Father
without coming **after** him.

## A question about sunlight

What would we have to suppose about the sun to ask when it
acquired its radiance? In [*Against the Arians* I §25](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L1131-L1148)
Athanasius imagines an observer who *ἐρωτᾷ, πότε, καὶ ποῦ* (“asks when
and where”) about the sun’s radiance. The question sounds open,
especially as the list continues *καὶ εἰ πεποίηται* (“and whether it
has been made”). Yet for Athanasius the mistake precedes any answer.
Of the very radiance that comes from the light, he says
*ἔξωθεν ἐπινοεῖ* (“he conceives of it as coming from outside”).

Athanasius sees the same mistake in an opponent who treats the
Father’s natural offspring as a work. As the observer imagines
radiance coming to the light from elsewhere, so the opponent
imagines the Son coming to the Father from outside. It is this
opponent who says *Οὐκ ἦν πρὶν γεννηθῇ*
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
woman agreed that she had no son before she gave birth, could we
infer that her son did not exist before then? Even granting that
step, we would still have to assume that human birth tells us
how God begets a son.
Athanasius objects to that very comparison. We have his polemical
account and no independent reply from the woman.

## What would count as an answer?

Who endorses the conclusion that Athanasius attributes to his
opponents in §22? In [case 01](../studies/01-nicaea.md) Casaubon
calls the claim that the Son did not exist before his begetting
`priorabsence(word)`, where `word` names the Son.
Its [vocabulary](../../casaubon/corpus.py#L12-L27) records no date
and leaves open whether “before” marks an interval of time or an
order of origin.

The [case mapping](../../sources/01-nicaea/case.json) credits both
Arius and the bishops at Nicaea with `begotten(word,father)`, the
claim that the Father begot the Son. To find the point of disagreement
we have to follow “before” to the end of the clause in each text.

In [§4, arius-before](../../sources/catalog.json#L18-L31), near the
close of Arius’s letter to Eusebius of Nicomedia, “before” introduces
four alternatives. Only after listing all four does Arius say
“he was not”. The editor takes Arius to be speaking for himself and singles
out the first alternative, begetting, as the point of reference for
“he was not”. On that reading Arius affirms prior absence (`Arius`,
`SUPPORTED`). If the four terms qualify one another, we may hesitate
to take begetting on its own. With the separate claim of prior
absence withheld, the remaining premises leave it `OPEN`.

In the closing anathemas §2 at Nicaea, “before he was begotten”
qualifies “he was not” without any intervening alternatives. The
difficulty here is whose judgment we hear. As in
[Athanasius’s reports elsewhere](countervoice.md), quotation alone
leaves assent uncertain. The [note on nicaea-before](../../sources/catalog.json#L65-L77)
identifies a condemnation that the excerpt omits. The quoted speaker
denies that the Son existed before his begetting. The editor takes
the bishops to reject that whole claim, `!priorabsence(word)`
(`325`, `OPPOSED`).

What if we had only the point on which the two witnesses agree?
In the trial below, begetting alone leaves prior absence `OPEN`.
Even if we accept the claim of Athanasius’s opponent in §25 that
the Son is a work and take making to mean creation, the answer
stays `OPEN`.
No [rule](../../casaubon/corpus.py#L65-L101) mentions prior absence
or its denial, so neither can follow unless we supply it as a
premise. This is an instance of the
[case 01 argument about isolated claims](../studies/01-nicaea.md#how-much-does-each-frame-supply).

Only when the reader affirms prior absence separately does the
answer become `SUPPORTED`. To hear that affirmation in Gregory’s
“when” would concede the very point the speakers in §22 needed the
analogy with human birth to establish.

## Reading the passages offline

From the repository root, the first three commands open the passages
without adding premises. The fourth replays case 01. The last starts
the trial with no documents, commitments, or chosen readings.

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
