# What can we recover from a summary?

Cyril of Alexandria asks his readers to confess that the Word of God
suffered in the flesh **and** was crucified in the flesh. In the
[Early Church Texts extract of Anathema XII](../../sources/catalog.json#L126-L139)
(`Cyril12`), both participles carry the same qualification. A reader
who takes crucifixion to entail suffering can omit the first clause
from her notes and still say what happened to the Word. Suppose she
later finds a witness to the suffering who says nothing about the
cross. Can she tell from her notes whether the two writers give her
a common ground for affirming that the Word suffered?

A list of every conclusion she could draw from Cyril would still
leave her in doubt about which clauses she recorded. The
[recovery criterion](../../agda/Observations.agda#L93-L125) explains
why that doubt matters for some questions and disappears for others.
Fix the admissible cases and suppose each yields one summary, with
no further clue to the editor’s choice.
**An answer can be recovered exactly when every two cases with the
same summary give the same answer.** A reader can then use any case
that produced the summary. If two disagree, even a complete inventory
of the summaries that occur cannot tell her which answer to give.

## What the second clause saves

Take “in the flesh” to mean “in his humanity.” Write $K$ for the
Word’s crucifixion in that respect and $P$ for his suffering in the
same respect. The premises an editor takes directly from a passage
are its *grants*. Cyril gives us both clauses, so the full record
is $B=\{K,P\}$ and the shortened one is $A=\{K\}$. The *closure*
$C$ keeps the grants and adds every affirmation and denial derivable
under the fixed rules. The editor’s [rule `cross`](../../casaubon/corpus.py#L70-L75)
lets us infer $P$ from $K$, so $C(A)=C(B)$.

Now bring in Gregory of Nazianzus. On the
[registered reading of Letter 101](../../sources/12-gregory/case.json)
(`Gregory101`), his grants $X$ include $P$ but lack $K$. If we
**pool** the two authors’ evidence, Gregory himself supplies the
clause we cut from Cyril. Even a witness who said nothing about
suffering could never expose the cut by pooling, since the pool
still contains $K$.

For any further grants $X$,
[the pooling law](../../agda/Presentations.agda#L28-L38) gives
$C(A\cup X)=C(C(A)\cup X)$. Closure keeps the original grants
(extensivity), and adding evidence preserves earlier proofs
(monotonicity). The grants $C(A)\cup X$ thus include the original
pool and lie within its closure. Closing that closure adds nothing
(idempotence). Since $C(A)=C(B)$, we
can substitute either record for the other in any pool.

To cite a common argument we have to set aside whatever only one
writer supplies. With Gregory’s grants as $X$, that costs us $K$.
The full record still gives $P\in C(B\cap X)$, but the shortened
one leaves us with no premise at all, so $P\notin C(A\cap X)$.
Had we closed each record **before** comparing them, we would
have found $P$ on both sides either way.

The [Horn comparison test](../../agda/Presentations.agda#L40-L80)
tells us exactly when a fixed witness makes such a loss possible.
Allow any affirmation or denial to be granted. For each rule whose
conclusion the witness grants, keep only the premises of that rule
which the witness also grants. Comparison preserves all closure
equalities exactly when those premises always suffice to prove the
conclusion. Gregory grants the conclusion of `cross` and keeps none
of its premises. Even if the only editorial choice we allow is
whether to retain Cyril’s first clause, the
[two records](theory.md#when-is-a-particular-comparison-safe)
already exhibit the failure. But on what grounds did we credit
Gregory with the event?

## Would Gregory distinguish the readings?

The [Early Church Texts extract](../../sources/catalog.json#L176-L189)
says *παθητὸν σαρκί*, capable of suffering in flesh. The registered
reading of the wider letter affirms the event and denies suffering
in divinity. The [parallel edition](../../sources/_editions/alternative.json)
withholds both commitments. Even the demand to worship “the crucified”
([Apôtre, E06](../../sources/_editions/passages.json#L48-L54)) leaves the reader
to identify the bearer and the respect of the crucifixion. These
[reversible model readings](editorial-invariance.md#two-ways-to-lose-the-same-agreement)
carry no claim of human consensus. Only the local extracts, notes
and mappings were consulted.

Withhold $P$ in Gregory and even the full record of Cyril loses its
common ground with him for the event. Could we detect that loss
simply by asking whether Gregory distinguishes two senses of “God
suffered”? For each sense we observe just whether his closure
contains an affirmation and whether it contains a denial. A denial
requires evidence of its own and supplies no constructive refutation.
The registered answers differ, SUPPORTED in humanity and OPPOSED in
divinity. In the parallel fragment both are OPEN because neither
sign follows for either sense.

Restoring the divine denial alone would let Gregory distinguish the
senses again. His answer about suffering in humanity would still be
OPEN. A summary saying only that he distinguishes the senses would
therefore fit two readings of the letter that disagree about whether
we can cite him alongside Cyril for the event.

If Gregory falls silent on both senses, we can still distinguish
them elsewhere. Keep the [answers of each witness separate](observations.md#what-does-a-collection-let-us-observe).
At Constantinople II (`553`) the [mapping](../../sources/06-one-nature/case.json)
identifies the crucified Christ of [Anathema 10, New Advent, E11](../../sources/_editions/passages.json#L93-L99)
with the Word. Given $K$, the council supports human suffering and leaves
divine suffering OPEN. Whichever reading of Gregory we adopt,
the council distinguishes the two senses.

The distinction survives across editions exactly when
**each admissible assignment** of readings gives different answers
at some witness. For a fixed pair of senses and independent editorial
choices, [local ties combine](../../agda/Observations.agda#L67-L91).
If every witness admits a reading on which the senses tie, we can
choose all those readings together. A common editorial constraint
can prevent that combination. Here the council rules out a tie on
either of its readings, though the grounds it shares with Gregory
depend on how we read another canon.

## Which agreement survives?

Anathema 3 mentions “the sufferings which he voluntarily underwent
in the flesh” ([Papal Encyclicals, E08](../../sources/_editions/passages.json#L66-L72)).
The context note identifies the dispute as a division of the acting
and suffering subject. Taking “he” to be the Word lets the parallel
editor grant $P$ directly. This reverses the move we tried with
Cyril. Where we dropped a clause because $K$ already gave us $P$,
we now enter $P$ beside $K$. Keep Cyril intact and Gregory on the
wider reading. Changing just the council leaves every conclusion
in place, yet all three witnesses can now cite the event itself.

To see what held the three together before that change, return to
the registered records. Draw a line whenever two witnesses share
a proof of any one of three claims, $P$, the Word’s human mind or
the child’s human birth from Mary. Gregory and XII share $P$
directly, while XII and the council share $K$ and can infer $P$.
Gregory and the council close the circuit on a different ground,
the mind. To fill the triangle we need one proof that serves all
three.

Could other witnesses fill the circuit with several smaller triangles?
Across all 22 records
[no filled triangle contains the Gregory–XII edge](agreement-topology.md#when-one-triangle-replaces-another).
XII supplies neither mind nor birth, and only Gregory and XII grant
$P$ directly. Even if we add triangle boundaries and cancel repeated
edges in pairs, the Gregory–XII edge can never appear in the sum.
Shortening XII breaks the circuit by removing that edge. Granting
$P$ at E08 fills the circuit with the edge still in place.

We can also fill the triangle while keeping all the registered
grants fixed. Suppose we save only each witness’s closure and
accept agreement on a conclusion by **any** proof in each text.
Every common proof still counts, so every old face remains. The
council’s inference from $K$ counts alongside the two direct grants
of $P$. The same freedom to accept different proofs of $P$ brings
in a second work by Cyril.

In [Cyril’s Second Letter](../../sources/04-ephesus/case.json) (`431`),
identifying the child with the Word transfers the child’s
suffering to him. The letter and the council thus reach $P$ by different proofs.
The new edge between them closes a circuit through
[Chalcedon](../../sources/05-chalcedon/case.json) (`451`), which shares
the child’s birth with the letter and the mind with the council.
Only 431 and 451 supply the child’s birth. The council grants the
Word’s birth, but the [birth rule](../../casaubon/corpus.py#L68-L71) runs
only from child to Word. Since 431 and 451 share neither of the
other two conclusions, their edge rules out a filling.

The [inclusion calculation](agreement-topology.md#when-one-triangle-replaces-another)
counts one independent loop in each drawing, a first homology
dimension of one over $\mathbf F_2$. To find out whether it is the
same loop, trace the original circuit in the second drawing. It now
bounds a triangle, while the new circuit needed an edge absent from
the first drawing. The induced map on first homology has rank zero.
A reader told only “one loop” could be looking at either drawing.
She cannot tell from that count whether the three sides joining
Gregory, Cyril and the council still enclose a gap. To cite all
three on common grounds she must go back to the clauses each
editor retained.
