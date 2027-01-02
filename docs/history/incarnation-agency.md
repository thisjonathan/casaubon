# Who suffers when the Word offers his body?

In [*On the Incarnation* §20.6](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L366-L367)
Athanasius of Alexandria explains why the Word, God’s Son, took a
body capable of dying. The Word himself could not die
(*ἀθάνατος γὰρ ἦν*, “for he was immortal”). Yet in the same sentence,
just after saying that the Word offers his body, Athanasius writes
*ὡς αὐτὸς ὑπὲρ πάντων πάσχων* (“as he himself suffers for all”).
If the body dies, why does Athanasius name the Word as the sufferer?

The difficulty is that Athanasius sometimes explains what people
say of the Word by telling us what happened to his body. His
account of the Word’s birth helps explain why two readers who
agree about the pronouns here might still disagree about whether
the Word himself underwent the suffering. I find the strongest
case for that inference in the confession of all creation at the cross.

We can follow the change of subject even in translation.
In [§20.4](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L362-L363)
the opening words *Τὸ μὲν οὖν σῶμα* (“the body, then”) supply the
subject of *καὶ ἀπέθνησκε* (“and it died”). Athanasius explains
the body’s mortality by its humanity, *σῶμα γὰρ ἦν ἀνθρώπινον*
(“for it was a human body”). That same body escaped decay because
the Word dwelt in it.

In §20.6 *ὁ Λόγος* (“the Word”) takes that mortal body to offer
it as his own. In *αὐτὸ προσενέγκῃ* (“that he might offer it”),
“he” is still the Word, while the neuter *αὐτὸ* (“it”) refers
to the body. The body that was the subject of the verb for dying
is now the object of “offer.”

Does “suffers” go with the Word who offers or with the body
he offers? The English verb translates a Greek participle,
*πάσχων*. Both the participle and the emphatic pronoun *αὐτὸς*
are masculine nominative singular and agree with *ὁ Λόγος*.
Where “it” refers to the body, “he himself” refers to the Word
who offers it.

The local edition marks the start of a quotation a few words later,
at *καταργήσῃ* (“that he might bring to nothing”). On that division
the description of the sufferer belongs to Athanasius’s own argument.

## How much does “as” concede?

A reader can agree that “he himself” means the Word and still
take *ὡς* (“as”) to qualify the whole attribution. Could Athanasius
be speaking of the Word as suffering simply because the body
that suffered was his?

In §18.1, discussed in the [Ephesus study](../studies/04-ephesus.md),
Athanasius reports that theologians speak of the Word eating,
drinking, and being born. Where the theologians say the Word
was born, Athanasius says the body was born. He defends their
way of speaking by pointing out whose body it was.

Only when Athanasius gives that explanation does suffering enter
the list. The body that ate, was born, and suffered belonged to
the Word. On a cautious reading of §20.6, Athanasius can attribute
suffering to the Word for the same reason the theologians can
attribute birth to him. The body was his own, even if the body
alone underwent the suffering.

How well does that explanation fit the confession at the cross?
In [§19.3](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L350-L351),
all creation confesses *τὸν ἐν τῷ σώματι γνωριζόμενον καὶ πάσχοντα*
(“the one made known in the body and suffering”) to be *Θεοῦ Υἱὸν*
(“Son of God”). Here the English “the one” does the work of a
single Greek article governing both masculine participles. The
one who suffers is the very one who is made known. Even if
“in the body” goes only with “made known,” creation recognizes
the sufferer himself as the Son of God.

The cautious reader could appeal to §18.1 here too. If the body
was the Son’s, creation could speak of its suffering as his.

What weighs with me is the direction of the confession. In §18.1
Athanasius starts with what the theologians say of the Word and
explains why they can attribute the body’s birth to him. In §19.3
creation starts with the sufferer and confesses who he is, without
any qualifying “as.” In light of that confession, I read §20.6
as saying that the Word himself suffered.

Even on my reading, to say that the Word suffered **in his humanity**
takes a further step. The agreement of the participle with “the Word”
tells us whom it describes, but leaves open in what respect he
suffered. I take the suffering in §20.6 to be the suffering of
the body the Word offers. Since Athanasius traces that body’s
mortality to its humanity in §20.4, I understand the Word to
have suffered in his humanity.

## When the two readings give the same answer

Two readers might agree that the Word suffered in his humanity
and still disagree about whether they can cite Athanasius for
that claim. We can see what divides them if we ask what each
can establish from Athanasius alone before giving both a second
source, Leo of Rome’s account of the crucifixion.

Casaubon gives the two parts of the claim separate places in
[`suffered(Person,Nature)`](../../casaubon/corpus.py#L12-L41).
The first names the sufferer and the second specifies whether
he suffered in his humanity or in his divinity.

Reader A accepts my reading and enters `suffered(word,human)`.
Reader B takes Athanasius to confine the experience to the body.
The body has no place among the personal names, and calling it
the child would introduce an identification the clause never
makes. B therefore withholds A’s claim without denying it.

Asked whether the Word suffered in his humanity, A now gets
`SUPPORTED` and B gets `OPEN`. A has grounds for the affirmation
alone. B’s evidence so far warrants neither the claim nor its denial.

Now suppose both readers accept the
[local reading of Leo’s Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L68).
The one premise both readers take from Leo is that the Word was
crucified in his humanity, `crucified(word,human)`. By the
[`cross` rule](../../casaubon/corpus.py#L70-L73), crucifixion in
the flesh entails suffering in the flesh. Both readers now get
`SUPPORTED`.

For both readers the question of whether the Word suffered in his
divinity, `suffered(word,divine)`, stays `OPEN`. Neither reader
takes the Word’s inability to die as a denial that he suffered
in his divinity. Neither an affirmation nor a denial follows
from the selected evidence and rules.

Why does [comparing answers](../research/theory.md) now hide the
disagreement over “as”? A’s one extra premise is the very claim
that B can now derive from Leo. Wherever A uses that premise,
B can first infer it by the same rule available to A. And since
A has all of B’s evidence, A can follow every argument B makes.
The two readers can now derive exactly the same claims.

We have compared the readers’ answers while keeping their
commitments separate. The theorem about pooling whole documents
does not decide this case, and the comparison implies no
dependence between the authors.

The difference comes out if we ask whom each reader can cite.
B needs Leo. A can already make the case from Athanasius by
reading “he himself” in §20.6 alongside the confession at the
cross in §19.3 and the account of the human body in §20.4.
The dialogue preserves A’s original commitment even after Leo
gives both readers a reason to agree.

## Text and offline reading

The Greek excerpts are unchanged from Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0 and local reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse).
The [header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
identifies Archibald Robertson’s second edition (1893). The quotation
boundary is editorial markup lost in the reading view. English
renderings here are my tentative local glosses. I consulted the
local XML and mapping only, without checking manuscripts, printed
pages, or the external edition of Leo.

```sh
python3.12 -B -m casaubon.patristics incarnation 19.3
python3.12 -B -m casaubon.patristics incarnation 20.4
python3.12 -B -m casaubon.patristics incarnation 20.6
```

The reader key `incarnation` supplies no registered grant. In a fresh
`python3.12 -B dialogue.py` session both hypothetical readers start
without documents, commitments, or chosen senses. The questions name
each respect explicitly. The initial `OPEN` on the first line reports
A’s position before accepting the premise. Only Leo’s document is shared.

```text
A + suffered(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
A ? suffered(word,divine)
B ? suffered(word,divine)
use Leo28
A ? suffered(word,human)
B ? suffered(word,human)
A ? suffered(word,divine)
B ? suffered(word,divine)
```
