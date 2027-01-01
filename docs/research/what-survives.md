# What can we recover from a summary?

Cyril of Alexandria asks his readers to confess that the Word of God
suffered in the flesh **and** was crucified in the flesh. In the
[Early Church Texts extract of Anathema XII](../../sources/catalog.json#L126-L139)
(`Cyril12`), both participles carry the same qualification. A reader
who takes crucifixion to entail suffering can spare the first clause
and still answer a question about what happened to Christ. Could she
also tell whether Gregory of Nazianzus gives the same grounds for
her answer?

One [recovery criterion](../../agda/Observations.agda#L93-L125)
serves both purposes. Fix the admissible cases and suppose each
yields one summary, with no further clue to the editor’s choice.
**An answer can be recovered exactly when every two cases with the
same summary give the same answer.** A reader can then use any case
that produced the summary. If two disagree, even a complete inventory
of the summaries that occur cannot tell her which answer to give.

## What the second clause saves

Take “in the flesh” to mean “in his humanity.” Write $K$ for the
Word’s crucifixion in that respect and $P$ for his suffering.
The premises an editor takes directly from a passage are its *grants*.
Their closure $C$ keeps them and adds every affirmation and denial
derivable under the fixed rules. Our [rule `cross`](../../casaubon/corpus.py#L70-L75)
makes $C(\{K\})=C(\{K,P\})$. Cyril supplies the two clauses.
The editor supplies the inference.

Let $A$ be either record. Their equality of closure survives
**pooling** with any further grants $X$.
For an extensive, monotone, idempotent closure,
[the pooling law](../../agda/Presentations.agda#L28-L38) gives
$C(A\cup X)=C(C(A)\cup X)$, since everything added by closing $A$
already follows in the pool. We can therefore substitute either
record of Cyril for the other and continue reasoning.

Now take $X$ to be the [registered reading of Letter 101](../../sources/12-gregory/case.json)
(`Gregory101`). On this reading Gregory grants $P$ without $K$. To cite the same
grounds in both texts we must close their **common premises**,
$C(A\cap X)$. Only the longer record retains $P$ there, although
$P$ belongs to both authors’ separate closures either way.
This is precisely the failure identified by the
[Horn comparison test](../../agda/Presentations.agda#L40-L80).
When any sign may be granted, comparison with a fixed witness preserves
all closure equalities exactly when, for each rule whose conclusion
the witness grants, its retained premises suffice to prove that
conclusion. Gregory keeps none of the premises of `cross`.
The [two records](theory.md#when-is-a-particular-comparison-safe)
already exhibit the failure if we allow just that editorial cut.

## Would Gregory distinguish the readings?

The [Early Church Texts extract](../../sources/catalog.json#L176-L189)
says *παθητὸν σαρκί*, capable of suffering in flesh. The wider
reading takes the letter to affirm the event and deny suffering in
divinity. The [parallel edition](../../sources/_editions/alternative.json)
withholds both commitments. Even the demand to worship “the crucified”
([Apôtre, E06](../../sources/_editions/passages.json#L48-L54)) leaves the reader
to identify the bearer and the respect of the crucifixion. These
[reversible model readings](editorial-invariance.md#two-ways-to-lose-the-same-agreement)
carry no claim of human consensus. Only the local extracts, notes
and mappings were consulted.

For “God suffered” we observe just whether each reading has an
affirmation and whether it has a denial. Recording a denial requires evidence of its own
and supplies no constructive refutation. Gregory’s registered answers,
SUPPORTED in humanity and OPPOSED in divinity, distinguish the readings.
In the parallel fragment both are OPEN because neither sign follows
for either reading. Restoring the divine denial alone would distinguish
them again while leaving Cyril without Gregory’s testimony to the event.

To guarantee a distinction across editions we need a difference
at some witness in **each admissible assignment** of readings.
We keep the [answers of each witness separate](observations.md#what-does-a-collection-let-us-observe).
For a fixed pair, [local ties combine](../../agda/Observations.agda#L67-L91)
when choices are independent. A common editorial constraint can
prevent that combination. Here Constantinople II (`553`) settles the
comparison on either reading of Gregory. The [mapping](../../sources/06-one-nature/case.json)
identifies the crucified Christ of [Anathema 10, New Advent, E11](../../sources/_editions/passages.json#L93-L99)
with the Word. Given $K$, the council supports human suffering and leaves
divine suffering OPEN. What it shares with Gregory still depends
on how we read another canon.

## Which agreement survives?

Anathema 3 mentions “the sufferings which he voluntarily underwent
in the flesh” ([Papal Encyclicals, E08](../../sources/_editions/passages.json#L66-L72)).
The context note identifies the dispute as a division of the acting
and suffering subject. Taking “he” to be the Word lets the parallel
editor grant $P$ directly. Switch just this council reading and keep
Gregory’s wider one. No conclusion changes, yet all three witnesses
can now cite the event itself.

To see the difference, start again with the registered records.
Allow a common proof of any one of three claims, $P$, the Word’s
human mind or the child’s human birth from Mary. Join witnesses
when they share such a proof, and fill a triangle when one proof
serves all three.
Gregory and XII share $P$, XII and the council share $K$ proving $P$,
and the council and Gregory share the mind. Across all 22 records
[no filled triangle contains the Gregory–XII edge](agreement-topology.md#when-one-triangle-replaces-another).
Only they grant $P$ directly, and XII supplies neither mind nor birth.
Even adding triangle boundaries with repeated edges cancelling in
pairs cannot produce this circuit. Shortening XII breaks it, while
the council’s E08 grant fills it.

What if the summary keeps only each witness’s closure? Return to
the registered readings and allow agreement by **any** proof in
each text. Every old face remains, but the council’s inference now
fills the old circuit. It also joins the council to
[Cyril’s Second Letter](../../sources/04-ephesus/case.json) (`431`),
where identifying the child with the Word transfers the child’s
suffering to him. This new edge closes a circuit through
[Chalcedon](../../sources/05-chalcedon/case.json) (`451`), which shares
the child’s birth with the letter and the mind with the council.
Only 431 and 451 supply the child’s birth. The council grants the
Word’s birth, but the [birth rule](../../casaubon/corpus.py#L68-L71) runs
only from child to Word. Since 431 and 451 share neither of the
other two conclusions, their edge rules out a filling.

The [inclusion calculation](agreement-topology.md#when-one-triangle-replaces-another)
gives first homology dimension one over $\mathbf F_2$ in each drawing.
Yet the induced map has rank zero. The old generator bounds a triangle,
and the new one needed an edge the old drawing lacked. A summary
that reports one loop has kept the count while losing the answer
to the historian’s question about whom she can cite alongside Cyril.
