# Can a council assume what it later defends?

At Constantinople in 553 Mary already bears the title “mother of God”
when the council comes to her Son’s second birth. Four anathemas later
it gives a reason for calling her that. If we cite only the argument,
we lose a place where the council expects its hearers to recognize the
title. If we cite the two passages interchangeably, we lose the argument.

In this [parallel edition of v1](alternative.json) I count both occurrences of
the title. The distinction between what the council assumes and what it argues
for also affects how I read its account of suffering. When the council asks
*who* suffered, I take it to grant that someone did.

Two further comparisons turn on how much the wording warrants. I withhold two
judgments about suffering in Gregory and record four exclusions in each of two
later confessions. The [reference cases](../README.md) remain the control. Each
replacement covers a whole document, so we can recover the reference reading by
omitting that entry. Chalcedon needs no replacement.

Casaubon calls a claim we accept as a starting premise a *grant*.
Recording how a phrase occurs and deciding whether it warrants a
grant are separate judgments. A speaker can rely on a claim without
arguing for it, just as a speaker can rehearse an objection at length
without accepting it.

I used the local [excerpts and context notes](passages.json), the
[five editorial warrants](links.json) and the three discussions linked
below. The excerpts come from the editions credited at each locator.
The notes paraphrase the surrounding argument. I have not consulted
the external editions or checked their quotation boundaries. The
masked readings are model responses. Their differences expose choices
of interpretation and their agreement cannot establish human consensus.

## When the title changes its role

For [`553`](../06-one-nature/case.json), the two readers in the
[council study](council.md) disagree over how much we hear in
[E07](passages.json#L56-L64), [Anathema 2, second birth](https://www.papalencyclicals.net/councils/ecum05.htm)
(Papal Encyclicals). “Mary, mother of God and ever-virgin” has no
finite verb. Reader 1 is right that a critic could repeat those words.
Yet the note puts them in an account of birth, where both descriptions
identify the mother without interrupting the narrative to establish
either title. I follow reader 2 in taking the first for granted there.
The alternative adds `theotokos(mary)` as **presupposed** in
`Anathemas 2–3`. The vocabulary has no corresponding entry for virginity.

By contrast, in [E10](passages.json#L83-L91), [Anathema 6, grounds of the title](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14)
(Azbyka), Θεοτόκον is predicated of “her”. A report that somebody
confesses her as God-bearer would leave both speaker and woman uncertain.
The note identifies Mary and says the canon censures refusal because
the Word begotten of the Father was born of her. That reason favours
“properly and in truth” as a defence of the title’s fitness over a
direction about how to speak. I retain the grant at `Anathema 6` as
**argued**. A single proof now cites the earlier occurrence first.
The two occurrences belong to one witness, and the bare formula cannot
express the difference between literal and figurative use. Even without
either occurrence the [rule for the title](../../casaubon/corpus.py#L76-L77)
recovers it from the human birth in 2–3 and the Word’s divinity in 10.
That inference cannot tell us where the council used the title.

Gregory’s conditional makes the danger of counting every mention
particularly clear. In [E04](passages.json#L29-L37), [Letter 101, condition about Mary](https://www.apotre.org/livres/gregoire-nazianze-lettre-cledonius/grc)
(Apôtre), οὐ belongs to the hypothetical dissenter’s judgment.
As the [Gregory study](gregory.md) observes, the opening leaves the
consequence unstated. I use `quoted` with `grant: false` for that
reported position. The sign `!theotokos(mary)` represents a possible
rejection, a stronger reading than mere failure to assent. It documents
neither a historical utterance nor a denial by Gregory. The exclusion
from fellowship in the note warrants retaining Gregory’s positive
requirement under [`Gregory101`](../12-gregory/case.json),
`Ep. CI, attribution of the passion and the Marian title`. A quotation
of a sanction he meant to dispute would undo that attribution. No
logical rule turns a condemned refusal into assent.

## What can we supply from the surrounding argument?

The two authors also agree, on this reading, that the Word assumed a
human mind. They give us different reasons for saying so. In
[E05](passages.json#L38-L46), [Letter 101, condition preceding the healing maxim](https://www.apotre.org/livres/gregoire-nazianze-lettre-cledonius/grc)
(Apôtre), “foolish” would allow the man to possess the very faculty
whose absence matters in the [argument about assumption](../12-gregory/README.md).
I therefore read ἄνουν as “without a mind”. Gregory’s rebuke and his
distinction between soul and intellect favour an assumed human faculty
over the Word supplying intelligence in its place. I keep `mind(word)`
alongside `requires(intellect)` in `Ep. CI, against a Christ without a human mind`.
The [maxim](../catalog.json#L191-L205) supplies the second premise.
Even adding healing to it would leave assumption undecided under the
signed rules, where `!` records a denial and carries no constructive
proof of negation.

At 553, [E09](passages.json#L74-L82), [Anathema 4, union with human flesh](https://www.papalencyclicals.net/councils/ecum05.htm)
(Papal Encyclicals), describes “a rational and intellectual soul”.
The adjectives qualify one soul, but even a rejected account could
contain that phrase. I retain `mind(word)` in `Anathemas 4–5` because
the note locates the dispute in how union occurs. I take the soul to
belong to the humanity assumed by the Word and its intellectual power
to count as a human mind. Withhold either identification and union
alone cannot recover the premise.

An intellectual power may suffice to identify a faculty. Does a
capacity for suffering establish an event? At [E12](passages.json#L101-L109),
[Contrast of flesh and divinity](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
(Early Church Texts, PG 37, cols. 177–189), the paired adjectives
παθητὸν σαρκί, ἀπαθῆ θεότητι suggest one bearer capable of suffering
in flesh and impassible in divinity. Even granting the parallelism,
we lack the governing clause identifying him. The [catalog](../catalog.json#L175-L190)
records the wider letter’s event reading. I withhold both
`suffered(word,human)` and `!suffered(word,divine)` in Gregory’s
passion and title group. The second has the stronger case for retention
if the impassibility holds of the Word at the relevant time. Restoring
that denial alone would still leave actual human suffering open.

[E06](passages.json#L47-L55), [Letter 101, worship of the crucified](https://www.apotre.org/livres/gregoire-nazianze-lettre-cledonius/grc)
(Apôtre), supplies an event. Whether we translate προσκυνεῖ as
“venerates” or, with the note, “worships”, the sanction presupposes
someone crucified. It neither names the Word nor attaches E12’s
“in flesh” to the participle. Supplying both would yield
`crucified(word,human)`, hence suffering by the rule `cross`.
[Cyril’s Anathema 12](../catalog.json#L126-L139) actually puts the
words together. I decline to complete Gregory’s syntax from Cyril.

## Why allow the council a direct claim about suffering?

In [E08](passages.json#L65-L73), [Anathema 3, common subject of miracles and sufferings](https://www.papalencyclicals.net/councils/ecum05.htm)
(Papal Encyclicals), “the sufferings which he voluntarily underwent
in the flesh” already locates the event in Christ’s humanity. The relative
clause indicates willingness without implying a desire for pain. A
critic might quote it to contest that willingness, but the note puts
the division of the agent at issue. The identification of the child
with the Word in `Anathemas 2–3` gives “he” a referent. On that basis
I add `suffered(word,human)` as a presupposition there.

The reference instead needs [E11](passages.json#L92-L100),
[Anathema 10, crucifixion](https://www.newadvent.org/fathers/3812.htm)
(New Advent). “Our Lord Jesus Christ” is the subject of “is true God”.
The intervening relative clause presupposes his crucifixion in the
flesh. I retain `god(word)` and `crucified(word,human)` at `Anathema 10`
because the note describes a required confession. Calling him God
alone would leave the divine person unspecified. As in E08, I identify
Jesus with the child of 2–3. Neither passage decides divine suffering.

Both editions thus support human suffering at 553. Remove Anathema 10
and only the parallel reading still does. This is an instance of the
[existing result on closure and comparison](../../docs/research/theory.md#which-distinctions-between-presentations-matter-under-which-operations).
Adding a conclusion already obtainable by `cross` preserves the full
set of consequences even after pooling with any other premises.
Comparing only direct grounds gives a different test. Hold Gregory
at the reference reading and only the revised council shares his
direct premise about suffering. Adopt the capacity reading too and
the common premise disappears again. The apparent agreement cannot
decide either attribution.

## Which words do the four exclusions qualify?

The same caution about joining clauses matters when a formula recurs.
In [E01](passages.json#L2-L10), [Definition, recognition in two natures](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14)
(Azbyka), the numeral is explicit even if the speaker takes the count
for granted. The [Early Church Texts excerpt](../catalog.json#L156-L174)
continues with γνωριζόμενον, “recognized”. Together with the confession
of one Son this favours endorsement over hostile quotation. I keep
[`451`, Definition, final confession](../05-chalcedon/case.json#L11-L25)
unchanged. Its four denials concern confusion, change, division and
separation independently of the count.

At [E02](passages.json#L11-L19), [Exposition following the five synods, recognition in two natures](https://azbyka.ru/otechnik/greek/o-theologikos-dialogos-orthodoxon-kai-antichalkedonion/14)
(Azbyka), separation precedes division. The [parallel readings](parallel.md)
allow qualification or rejection of a quoted formula. Although the
governing verb is absent here, the locator and the council’s own
recognition of two natures in the [local mapping](../07-wills/case.json#L8-L21)
favour applying all four constraints to the union acknowledged there.
I add `!fusion`, `!changed`, `!separated`, `!divided` to `681`,
`Exposition, following the five synods`. Carrying them into
`Exposition, natural volitions and action` would confuse the objects
of the qualifications. That passage retains two natural wills, two
operations, concord and the denial of opposition. The personal count
still needs [Cairo §8](../07-wills/README.md).

[E03](passages.json#L20-L28), [Common Christological Declaration, paragraph beginning Our Lord Jesus Christ is true God](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
(Vatican), supplies its own verb. “His divinity and his humanity”
can be taken for granted while their union in one person is affirmed.
The paragraph opening favours a joint avowal over a report. I add
the four denials in Chalcedon’s order to [`1994`, Union and Marian titles](../04-ephesus/case.json#L41-L48).
Counting two natures would supply a numeral the sentence lacks.

The reference leaves `united` OPEN in both later texts, meaning that
neither sign follows from the selected premises and rules. Both now
support it. The [rule](../../casaubon/corpus.py#L74-L75) needs only
union and the denials of fusion and division. Selecting just those
two denials would reproduce the answer while suppressing half the
qualifications. The wording warrants all four even where the question
cannot distinguish them.
