# Who suffers when the Word offers his body?

In [*On the Incarnation* §20.6](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L366-L367)
Athanasius of Alexandria explains why the Word, God’s Son, took a
body capable of dying. The Word himself could not die
(*ἀθάνατος γὰρ ἦν*, “for he was immortal”). Yet in the same sentence,
just after describing the offering of the body, Athanasius writes
*ὡς αὐτὸς ὑπὲρ πάντων πάσχων* (“as he himself suffers for all”).
If the body dies, why does Athanasius name the Word as the sufferer?

Two readers might agree that the Word suffered in his humanity
and still disagree about whether they can cite Athanasius for
that claim. The pronouns tell us whom Athanasius calls the
sufferer. His account of the Word’s birth gives us reason to
hesitate before we infer that the Word himself underwent the
suffering. I find the strongest case for that inference in the
confession of all creation at the cross. Once both readers can
appeal to Leo of Rome, we will see how easily their disagreement
can disappear from view.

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

Which of the two does Athanasius have in view when he goes on
to speak of suffering? The English verb “suffers” translates a
Greek participle, *πάσχων*.
Both the participle and the emphatic pronoun *αὐτὸς*
are masculine nominative singular and agree with *ὁ Λόγος*.
Where “it” refers to the body, “he himself” refers to the Word
who offers it.

The local edition marks the start of a quotation a few words later,
at *καταργήσῃ* (“that he might bring to nothing”). On that division
the description of the sufferer belongs to Athanasius’s own argument.

## How much does “as” concede?

A reader can agree that “he himself” means the Word and still
take *ὡς* (“as”) to qualify the whole attribution. Athanasius
himself gives us reason to distinguish what people say of the
Word from what he says happened to the body.

In §18.1, discussed in the [Ephesus study](../studies/04-ephesus.md),
Athanasius reports that theologians speak of the Word eating,
drinking, and being born. The change of subject is easiest to
hear in the account of the birth. Where the theologians say
the Word was born, Athanasius says the body was born. He defends
their way of speaking by pointing out whose body it was.

It is in this explanation that suffering first enters the list.
The body that ate, was born, and suffered belonged to the Word.
On a cautious reading of §20.6, the same explanation holds for
suffering as for birth. If the body was the Word’s own, Athanasius
could speak of the Word himself as suffering even if the body
alone underwent the experience.

How well does that explanation fit the confession at the cross?
In [§19.3](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L350-L351),
all creation confesses *τὸν ἐν τῷ σώματι γνωριζόμενον καὶ πάσχοντα*
(“the one made known in the body and suffering”) to be *Θεοῦ Υἱὸν*
(“Son of God”). Here the English “the one” does the work of a
single Greek article governing both masculine participles. Even if
“in the body” goes only with “made known,” creation recognizes
the sufferer himself as the Son of God.

The cautious reader could appeal to §18.1 here too. If the body
was the Son’s, creation could speak of its suffering as his.
What weighs with me is the direction of the confession. In §18.1
Athanasius starts with the Word and explains why we can speak
of him as we do. In §19.3 creation identifies the one who suffers
as the Son of God, without any qualifying “as.”
I therefore read §20.6 as saying that the Word himself suffered.

Even on my reading, to say that the Word suffered **in his humanity**
takes a further step. The agreement of the participle with “the Word”
tells us whom it describes, but leaves open in what respect he
suffered. I take the suffering in §20.6 to be the suffering of
the body the Word offers. Since Athanasius traces that body’s
mortality to its humanity in §20.4, I understand the Word to
have suffered in his humanity.

## When the two readings give the same answer

To see how much depends on that reading of Athanasius, we can
ask what each reader can establish before either appeals to Leo.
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
`SUPPORTED` and B gets `OPEN`. B’s evidence so far warrants
neither the claim nor its denial.

Now suppose both readers accept the
[local reading of Leo’s Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L68).
It supplies just one premise, `crucified(word,human)`. By the
[`cross` rule](../../casaubon/corpus.py#L70-L73), crucifixion in
the flesh entails suffering in the flesh. Both readers now get
`SUPPORTED`.

The question about his divinity, `suffered(word,divine)`, stays
`OPEN` for both. Neither reader takes the Word’s inability to die
as a denial that he suffered in his divinity, and neither an
affirmation nor a denial follows from the selected evidence and rules.

Why does [comparing answers](../research/theory.md) now hide the
disagreement over “as”? Wherever A could use the claim about
suffering as a premise, B can first derive it from Leo’s account
of the crucifixion. A can make that inference too. So the two
readers can now derive exactly the same claims. We have kept
their commitments separate throughout. The theorem about pooling
whole documents does not decide this case, and the comparison
implies no dependence between the authors.

The difference comes out if we ask whom each reader can cite.
B needs Leo. A can already make the case from Athanasius by
reading “he himself” in §20.6 alongside the account of the human
body in §20.4. The dialogue preserves A’s original commitment
even after Leo gives both readers a reason to agree.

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
