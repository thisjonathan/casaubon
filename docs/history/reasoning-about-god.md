# Who may reason about God?

*Οὐ παντός* (“not everyone’s”). Gregory of Nazianzus repeats the
restriction at the opening of [Oration 27 §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L333-L340).
What does he reserve for some? Between the two negatives he names an activity,
*τὸ περὶ θεοῦ φιλοσοφεῖν* (“reasoning about God”). He looks for people
tested and advanced in contemplation, purified in soul and body. Then
he allows a striking minimum, *καθαιρομένων* (“being purified”).
Even here the work of purification can still be under way.

Can such a person speak whenever the opportunity arises? Gregory adds
*οὐδὲ πάντοτε* (“nor always”). [His questions in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L385-L398)
separate two difficulties. The speaker needs respite from disturbance.
Then *τίσι δέ;* (“to whom?”) turns to the company. For some, a clever
exchange is one more pleasure after the races and the theatre. Gregory
wants hearers who take the matter seriously.

Even serious hearers can be overwhelmed. When Gregory asks what to
discuss and how far to go, his first measure is *ὅσα ἡμῖν ἐφικτά*
(“as much as lies within our reach”). A strong reading takes this as
a limit on what human beings can know. That gives real weight to
“our”. Yet the next measure belongs to someone in particular,
*τοῦ ἀκούοντος* (“of the hearer”). [The comparison with sound in §3](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L457-L463)
makes the danger concrete. A voice can damage the very hearing on which
it depends. An account within the speaker’s grasp could still be too
much for this listener. The passage leaves room for limits on human
knowledge without identifying a proposition no one can know.

## What may continue all the time?

Gregory anticipates a hasty objection in [§4](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L466-L470).
He insists *μνημονευτέον γὰρ θεοῦ* (“for one must remember God”),
more often even than one breathes. In [§4 he returns to theological discussion and teaching](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L532-L536).
His two corrections
locate the faults in *τὴν ἀκαιρίαν* (“bad timing”) and *τὴν ἀμετρίαν*
(“excess”). A ban on every form of attention to God at certain times
would catch the remembrance he commends.

There is a small textual risk here. The paragraph reads *ἀσεβές*
(“impious”). Gregory disclaims forbidding theology on the grounds that
it is impious in itself. The [apparatus
embedded in the XML under §5](../../sources/_texts/first1k/tlg2022.tlg007.1st1K-grc1.xml#L545-L558)
records “εὐσεβὲς acd”. The accompanying editorial note takes that
alternative to allow theology done piously. On that reading the manner
of speaking matters even in this clause. The explicit complaints about
timing and excess survive either way.

## Would postponing a discussion contradict the creed?

Suppose a teacher defers discussion of procession until the hearer is
ready. The example comes from a separate witness. For the [creed
attributed to Constantinople I, Spirit clause](../../sources/catalog.json#L79-L94),
the [mapping of `381`, Exposition of the 150, Spirit](../../sources/03-constantinople/case.json#L15-L18)
directly grants `proceeds(spirit,father)`. [The Constantinople study](../studies/03-constantinople.md#381--follow-the-two-clauses)
asks what the clause affirms. Here the question is whether declining
to discuss it changes that affirmation.

With `381` alone the answer is `SUPPORTED`. The two [person arguments](../../casaubon/corpus.py#L12-L32)
name the Spirit and the Father. Neither names the teacher or hearer.
The language has no place here for readiness, occasion or knowability.
Even the stronger reading of “within our reach” supplies no denial of
procession. The reader key `oration-27` supplies no grants.

In this hypothetical exchange A starts with no local commitments or
special readings. The minus sign tries out the mistaken editorial choice.

```text
use 381
A ? proceeds(spirit,father)
A - proceeds(spirit,father)
A ? proceeds(spirit,father)
```

The last answer is `BOTH`. A has added a signed denial while retaining
the creed’s affirmation. The denial supplies no constructive refutation
of the proof. This is an instance of the [general preservation law](../../agda/KnowledgeOrder.agda#L788-L821)
for extending grants. The Agda example concerns suffering. The exchange
here is a [Python check](../../tests/test_dossier_reasoning_about_god.py).
Neither decides when a teacher should speak.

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
