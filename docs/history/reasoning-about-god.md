# Who may reason about God?

*Οὐ παντός* (“not everyone’s”). Gregory of Nazianzus repeats the
restriction at the opening of [Oration 27 §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L333-L340).
Between the two negatives he names what he reserves for some,
*τὸ περὶ θεοῦ φιλοσοφεῖν* (“reasoning about God”). Why should it
matter who does the reasoning if the argument is sound?

Gregory requires speakers to have been tested and to be advanced
in contemplation. He also expects them to have undergone
purification in soul and body. His comparison with sunlight
suggests why experience alone might leave the speaker at risk.

The very light that makes sight possible can injure a weak eye.
For Gregory, approaching what is pure while still impure can be
just as dangerous. On this analogy, the soundness of the
argument alone tells us too little to judge whether the speaker
can safely reason about God.

Gregory does make one concession. The participle *καθαιρομένων*
(“being purified”) allows purification to be still under way
without relaxing the demand for experience in contemplation.

A speaker so prepared might still choose the wrong moment. Gregory
adds *οὐδὲ πάντοτε* (“nor always”). As [his questions in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L385-L398)
suggest, we need respite from disturbance to judge whether we are
speaking rightly about God. But the speaker may have found a
quiet moment in the wrong company. Gregory asks *τίσι δέ;*
(“to whom?”). He wants hearers who take the matter seriously.
For some, he complains, a clever exchange is one more pleasure
after the races and the theatre.

Even serious hearers can be overwhelmed. How is a speaker to
decide what to discuss and how far to go? Gregory’s first answer,
*ὅσα ἡμῖν ἐφικτά* (“as much as lies within our reach”), could
set a limit on what human beings can know. If “our” includes
everyone, some questions may elude even the best prepared among
us. Gregory names no particular claim here that no one can know.

His second answer turns on the capacity *τοῦ ἀκούοντος* (“of the hearer”).
An argument within the speaker’s grasp could still be too much
for this listener. [Gregory’s comparison with sound in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L457-L463)
recalls the danger he saw in sunlight. This time the speaker
risks injuring the hearer. Just as a loud voice can impair the
very hearing on which it depends, a difficult argument can leave
a listener less able to follow even what was once within reach.

## What may continue all the time?

If the time is wrong for discussion, must we put God out of mind?
Gregory anticipates that objection in [§4](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L466-L470).
He insists *μνημονευτέον γὰρ θεοῦ* (“for one must remember God”),
more often even than one breathes.

When [Gregory returns to theology in §4](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L532-L536),
he says he does not forbid remembering God continually. In the
next clause he names what he does forbid. Read on its own,
that clause seems to ban all discussion of theology. Why, then,
has Gregory just taken such care to say who may undertake it?

If we carry *continually* over from the first clause to the
second, Gregory rules out incessant discussion of theology.
His next words explain why even a qualified speaker might have
to stop. He objects to *τὴν ἀκαιρίαν* (“bad timing”) in theological
discussion and *τὴν ἀμετρίαν* (“excess”) in teaching. A teacher
can break off an argument and go on remembering God.

In Arthur James Mason’s text Gregory expressly rejects the idea
that he forbids theology because it is *ἀσεβές* (“impious”) in
itself. The [record of variant readings under §5 in the XML](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L545-L558)
includes “εὐσεβὲς acd”. Though Mason thinks this well-attested
alternative arose from a misunderstanding, he explains how it
would qualify Gregory’s defence. On that reading, Gregory would
allow theology on condition that the speaker discuss it piously.
The objections to timing and excess survive either way.

## Would postponing a discussion contradict the creed?

We can take an example from a separate witness. The
[Spirit clause of the creed attributed to Constantinople I](../../sources/catalog.json#L79-L94)
affirms that the Holy Spirit proceeds from the Father. Suppose
a teacher waits until a hearer is ready to discuss what that
means. Would the delay give us grounds to think the teacher
disagreed with the creed?

Casaubon [records the clause under `381`, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
as a direct affirmation, `proceeds(spirit,father)`. The
[Constantinople study](../studies/03-constantinople.md#381--follow-the-two-clauses)
asks what the creed affirms. Our difficulty is how to record
the teacher’s decision to wait.

The [two names in the formula](../../casaubon/corpus.py#L12-L32)
identify the Spirit and the Father. The formula tells us nothing
about the teacher, the hearer, the occasion, or what either
person can know. A teacher could accept the clause and still
judge that this hearer was unready. Even if “within our reach”
sets a limit on what any of us can know, Gregory gives us no
reason here to place the Spirit’s procession beyond that limit,
much less to deny it.

We can see how an editor might make the teacher appear to
disagree with the creed. In this hypothetical exchange A, the
teacher, starts with no personal commitments or special readings.
The reader key `oration-27` adds no premises. With `381` alone,
A asks whether the Spirit proceeds from the Father. The answer
is `SUPPORTED` because only the affirmation follows. What happens
if the editor uses the minus sign to record the postponement
and A asks again?

```text
use 381
A ? proceeds(spirit,father)
A - proceeds(spirit,father)
A ? proceeds(spirit,father)
```

The answer becomes `BOTH` because the editor has made A deny
what the creed still affirms. A signed denial supplies no proof
that the affirmation cannot be derived. By the [general preservation law](../../agda/KnowledgeOrder.agda#L788-L821),
the original proof survives whenever we keep all the earlier
premises. Here A still accepts the creed, the very source of the
affirmation. The example in Agda concerns suffering, while the
[Python check](../../tests/test_dossier_reasoning_about_god.py)
replays the exchange about procession.

Neither check decides when to speak. For evidence that the
teacher disagrees with the creed we would need more than a
pause in the discussion. In Gregory’s terms, a teacher might
stop precisely to protect the hearer’s ability to follow the
argument.

## Reading the passages offline

```sh
python3.12 -B -m casaubon.patristics oration-27 3
python3.12 -B -m casaubon.patristics oration-27 4
python3.12 -B -m casaubon source 381 'proceeds(spirit,father)'
```

The Greek excerpts are unchanged from the [local edition](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml),
Arthur James Mason (1899), via Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2022/tlg007/tlg2022.tlg007.1st1K-grc1.xml),
[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
The [local licensing and reader note](../../sources/_texts/first1k/README.md#editions-and-reuse)
explains why the apparatus appears only in the XML. English renderings
are my tentative local glosses. Only repository files were consulted.
