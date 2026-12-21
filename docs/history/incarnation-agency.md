# Who suffers when the Word offers his body?

In [*On the Incarnation* §20.6](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L366-L367)
Athanasius of Alexandria explains why the Word took a body capable
of dying. His reason seems to exclude the Word from what follows.
Of *ὁ Λόγος* he says *ἀθάνατος γὰρ ἦν* (“for he was immortal”).
Yet within the same sentence the one who makes the offering appears
as the sufferer. The difficulty turns on the difference between
“it” and “he himself.”

The distinction is clearest if we begin with the death. In
[§20.4](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L362-L363)
*Τὸ μὲν οὖν σῶμα* (“the body, then”) supplies the subject for
*καὶ ἀπέθνησκε* (“and it died”). Athanasius explains what the body
shares with others, *σῶμα γὰρ ἦν ἀνθρώπινον* (“for it was a human
body”). The indwelling Word accounts for its escape from corruption.
We could thus distinguish what the body undergoes from what the
Word accomplishes through it.

That distinction holds for the offering in §20.6. In the purpose
clause *αὐτὸ προσενέγκῃ* (“that he might offer it”), the neuter
pronoun picks out the body as the object. But Athanasius continues
*ὡς αὐτὸς ὑπὲρ πάντων πάσχων* (“as he himself suffers for all”).
Both the emphatic pronoun and the participle are masculine nominative
singular. They take us back to the Word. The XML marks a quotation
beginning with *καταργήσῃ* (“that he might bring to nothing”).
The edition thus places the suffering participle in Athanasius’s own
account of how the Word acts, before the words he cites.

## How much does “as” concede?

A cautious reader could hear in *ὡς* a qualification of the whole
attribution. The Word offers his own body, so he can figure as
suffering for all while the experience belongs to the body
alone. On this reading even the emphatic “himself” tells us who can
be spoken of in this way without settling who underwent the suffering.
The [Ephesus study](../studies/04-ephesus.md) finds a reason for such
personal language in the ownership of the body at §18.1.

The account of the cross in
[§19.3](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L350-L351)
makes that restriction harder to sustain. Athanasius has all creation
confess *τὸν ἐν τῷ σώματι γνωριζόμενον καὶ πάσχοντα* (“the one
made known in the body and suffering”) to be *Θεοῦ Υἱὸν* (“Son of
God”). A single article joins the two masculine participles under
one description. Even if “in the body” attaches most closely to
“made known,” the one whom creation recognizes as Son is also the
one who suffers. I therefore read §20.6 as attributing suffering to
the Word himself. Its human respect is an inference from the account
of the body in §20.4. The gender of the participle alone cannot supply it.

## When the two readings give the same answer

Casaubon asks separately who suffered and in what respect. In
[`suffered(Person,Nature)`](../../casaubon/corpus.py#L12-L41) the
body has no place among the personal names. Calling it the child
would introduce an identification the clause never makes. Reader A
therefore grants `suffered(word,human)` directly on the personal
reading. Reader B, who confines the experience to the body, has no
corresponding premise to enter. B withholds assent without denying
that the Word suffered. Neither reader takes inability to die as
a denial of suffering in the divine respect.

With just those choices the human question is `SUPPORTED` for A
and `OPEN` for B. But suppose both also accept the
[local reading of Leo’s Letter 28 to Flavian, V, opening paragraph](../../sources/04-ephesus/case.json#L61-L68).
Its sole grant, `crucified(word,human)`, suffices by the
[`cross` rule](../../casaubon/corpus.py#L70-L73) to establish human
suffering independently. Both now answer `SUPPORTED`. Agreement
after adding Leo would conceal precisely what was disputed in
Athanasius. Whenever the shared evidence already establishes a claim,
granting it again changes nothing in what either reader can derive.
Yet the grounds remain visible in the dialogue. A can still cite the
initial commitment where B must appeal to Leo.

Throughout, `suffered(word,divine)` stays `OPEN`. Neither sign
follows from these selections and rules. The trial illustrates a
limit of [comparing answers](../research/theory.md). Here the readers
differ over a local premise and we compare them separately, so the
theorem about pooling whole documents does not decide the issue.
The comparison implies no dependence between the authors.

## Text and offline reading

The Greek excerpts are unchanged from Open Greek and Latin’s
[First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg002/tlg2035.tlg002.1st1K-grc1.xml),
[CC BY-SA 4.0 and local reuse note](../../sources/_texts/first1k/README.md#editions-and-reuse).
The [header](../../sources/_texts/first1k/tlg2035.tlg002.1st1K-grc1.xml#L6-L51)
identifies Archibald Robertson’s second edition (1893). The quotation
boundary is editorial markup lost in the reading view. English
renderings here are my tentative local glosses. I consulted the
local XML and mapping only, without checking manuscripts, printed
pages or the external edition of Leo.

```sh
python3.12 -B -m casaubon.patristics incarnation 19.3
python3.12 -B -m casaubon.patristics incarnation 20.4
python3.12 -B -m casaubon.patristics incarnation 20.6
```

The reader key `incarnation` supplies no registered grant. In a fresh
`python3.12 -B dialogue.py` session both hypothetical readers start
without documents, commitments or chosen senses. The questions name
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
