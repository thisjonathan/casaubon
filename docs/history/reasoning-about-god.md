# Who may reason about God?

*Οὐ παντός* (“not everyone’s”). Gregory of Nazianzus repeats the
restriction at the opening of [Oration 27 §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L333-L340).
Between the two negatives he names what he reserves for some,
*τὸ περὶ θεοῦ φιλοσοφεῖν* (“reasoning about God”). Why should it
matter who does the reasoning?

For Gregory, approaching what is pure while still impure can be
as dangerous as looking into sunlight with weak eyes. That helps
explain why he expects even those tested and advanced in contemplation
to have undergone purification in soul and body. Yet *καθαιρομένων*
(“being purified”) allows the work to be still under way.

A speaker so prepared might still choose the wrong moment. Gregory
adds *οὐδὲ πάντοτε* (“nor always”). As [his questions in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L385-L398)
suggest, we need respite from disturbance to judge whether we are
speaking rightly about God. Then *τίσι δέ;* (“to whom?”) turns
to the company. Gregory wants hearers who take the matter seriously,
though for some a clever exchange is one more pleasure after the
races and the theatre.

Even serious hearers can be overwhelmed. When Gregory asks what
to discuss and how far to go, his first measure is *ὅσα ἡμῖν ἐφικτά*
(“as much as lies within our reach”). A strong reading takes “our”
to set a limit on what human beings can know. Yet Gregory goes on
to measure the capacity *τοῦ ἀκούοντος* (“of the hearer”).
[His comparison with sound in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L457-L463)
recalls the danger he saw in sunlight. This time a voice can damage
the very hearing on which it depends. An argument within the
speaker’s grasp could still be too much for this listener. The
passage leaves room for limits on human knowledge without naming
a single claim that no one can know.

## What may continue all the time?

If the time is wrong for discussion, must we put God out of mind?
Gregory anticipates that objection in [§4](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L466-L470).
He insists *μνημονευτέον γὰρ θεοῦ* (“for one must remember God”),
more often even than one breathes. When [Gregory returns to theology in §4](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L532-L536),
he objects to *τὴν ἀκαιρίαν* (“bad timing”) in theological discussion
and *τὴν ἀμετρίαν* (“excess”) in teaching. A teacher can break off
an argument and go on remembering God.

In Arthur James Mason’s text Gregory expressly rejects the idea
that he forbids theology because it is *ἀσεβές* (“impious”) in
itself. The [record of variant readings under §5 in the XML](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L545-L558)
includes “εὐσεβὲς acd”. Though Mason thinks this well-attested
alternative arose from a misunderstanding, he explains how it
would qualify Gregory’s defence. Gregory would allow theology
done piously, making the manner of speaking matter even here.
The objections to timing and excess survive either way.

## Would postponing a discussion contradict the creed?

Suppose a teacher waits until a hearer is ready to discuss what
it means for the Holy Spirit to proceed from the Father.
The example comes from a separate witness, the [Spirit clause of the creed attributed to Constantinople I](../../sources/catalog.json#L79-L94).
Casaubon [records the clause under `381`, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
as a direct affirmation, `proceeds(spirit,father)`. Where the
[Constantinople study](../studies/03-constantinople.md#381--follow-the-two-clauses)
asks what the creed affirms, our difficulty is how to record
the teacher’s decision to wait.

The [two names in the formula](../../casaubon/corpus.py#L12-L32)
identify the Spirit and the Father. There is no place here for
teacher or hearer, readiness, occasion or what anyone can know.
Even the stronger reading of “within our reach” gives us no reason
to deny that the Spirit proceeds from the Father.

In this hypothetical exchange A starts with no personal commitments
or special readings. The reader key `oration-27` adds no premises.
With `381` alone the answer is `SUPPORTED` because only the
affirmation follows. What if an editor uses the minus sign to
record the postponement?

```text
use 381
A ? proceeds(spirit,father)
A - proceeds(spirit,father)
A ? proceeds(spirit,father)
```

The answer becomes `BOTH` because the editor has made A deny
what the creed still affirms. A signed denial supplies no proof
that the affirmation cannot be derived. The [general preservation law](../../agda/KnowledgeOrder.agda#L788-L821)
explains why the original proof survives whenever we keep all
the earlier premises. The example in Agda concerns suffering,
while the [Python check](../../tests/test_dossier_reasoning_about_god.py)
replays the exchange about procession. Neither decides when to
speak. In Gregory’s terms, a teacher might stop precisely to
protect the hearer’s ability to follow the argument.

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
