# Which proofs survive a conversation?

A reader of Cyril’s second letter to Nestorius can defend Mary’s
title *Theotokos*, Mother of God, and deny that Mary gave divinity
its beginning. The local excerpt from Cyril’s closing explanation
supplies that denial. How can the reader make both claims?

On the reading adopted here, the title tells us **whom Mary bore**.
The editor takes the account of union and birth in the letter (`431`)
to identify Mary’s child with the Word, the divine Son. Since Mary
bore the child in his humanity, we can attribute that human birth
to the Word. His divinity then gives us the title. Agda checks these
inferences from the premises recorded for the letter. Whether the
passage warrants those premises remains a question for the reader.

With the letter alone, the reader can affirm the title and has no
grounds in this fragment for denying it. We call that verdict SUPPORTED.
Suppose the reader now quotes someone who denies the title itself.
Merely reporting the objection leaves the verdict unchanged.
Endorsing it while keeping the letter changes the verdict to BOTH.
Every step of the argument still works, but the reader now has
grounds for denying the title as well.

To say exactly what survives, we call an adopted document or a
speaker’s own commitment a **grant**. A **world** records which grants
each of two speakers, A and B, may use. A **signed claim** is an
affirmation or a denial. A [Script Γ Δ](../../agda/Conversation.agda)
records the speakers’ moves from world Γ to world Δ. Whatever the
moves, **every grant in Γ remains available in Δ to the same speaker**.
For either speaker and any fixed signed claim, we can therefore carry
every derivation from the start of the script to the end.

In Agda, `Inclusion` preserves grants and `Transport` carries proofs.
For a claim p we can follow two independent proofs, one from each
speaker (`Shared`), or a single proof from their combined grants (`Pool`).

```agda
scriptInclusion : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Inclusion (Γ s) (Δ s)
preserveSpeaker : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Transport (Γ s) (Δ s)
preserveShared : ∀ {Γ Δ p} → Script Γ Δ → Shared Γ p → Shared Δ p
preservePool : ∀ {Γ Δ} → Script Γ Δ → Transport (Pool Γ) (Pool Δ)
sharedToPool : ∀ {Γ p} → Shared Γ p → Derive (Pool Γ) p
```

The proof of `scriptInclusion` follows one grant through the script.
A new commitment (`commit`) or book (`adopt`) keeps the grant as `old`.
Reports, answers, and joint queries leave the world unchanged.
A supposition (`within`) may introduce new premises, but closing it
restores the world at entry. When two scripts follow one another,
the grant survives the first and so is available at the start of
the second. This completes the induction.

What does keeping a grant do for an argument? If A argues from
Cyril, [KnowledgeOrder.transport](KnowledgeOrder.md) keeps the citation
at each leaf of A’s proof tree and repeats the inferences that lead
to the title (`preserveSpeaker`). If B affirms the title directly,
we can also compare the two speakers. They share a conclusion
even though they reach it on different grounds. In general,
`Shared Γ p` requires a proof of p from each speaker’s own grants.
Carrying each proof forward separately gives `preserveShared`.

If instead we pool their grants, a single proof can draw on both
speakers. Either independent proof suffices when they agree
(`sharedToPool` chooses A’s). Now suppose we divide the premises
between them. A grants that Mary bore the child in his humanity.
B identifies the child with the Word and affirms the Word’s divinity.
Neither can establish the title alone. Each grant in `Pool Γ` names
its supplier, so
`preservePool` can carry even this proof forward by following each
premise back to the speaker who supplied it.

Why could the reader who kept the letter lose the verdict SUPPORTED?
A certificate must account for each sign, either by giving a proof
or by showing that any proposed proof leads to contradiction. The
latter is **constructive negation**. For SUPPORTED we need a proof
of the title and a way to rule out every proof of its denial.
Once the reader endorses the objection, the new commitment itself
proves the denial. We cannot carry that proof back to the letter alone.

When proofs of both signs can travel both ways, we can preserve the
whole verdict. Any proof ruled out at the start would also be
impossible at the end, since we could carry it back.

This argument assumes that the question stays fixed. To see why
that matters, we first ask what two readers of the same council
mean by “one will”. We then hold the question fixed and ask whether
an earlier work of Maximus can support an answer he gives in a later
one. When we return to Mary’s title, we will see how a joint verdict
can conceal who supplied an argument and when it became available.
We then ask when a later proof can be carried back to the earlier
evidence and how the order of the search affects which proof we see.

## Does the same question survive a change of reading?

In the [local account of Constantinople III](../../sources/07-wills/README.md),
Christ’s human will follows the divine. Their agreement presupposes
a distinction. Yet if one subject acts, why hesitate to attribute
“one will” to him? The [mapping of the Exposition](../../sources/07-wills/case.json)
under `681` counts one subject after the summary of the five synods
and two natural wills in the passage on natural volitions and action.
The [dialogue](../../sources/07-wills/dialogue.txt) lets two readers
ask what each count settles.

A and B deliberately share the council’s clauses so that both can
draw exactly the same conclusions. That full set of signed conclusions
is their **closure**. Before A chooses a reading, AMBIGUOUS warns
that the words still admit two questions. A counts natural faculties,
so the exact count of two yields a denial of `count(naturalwills,one)`.
B counts the will of the acting subject. Neither sign of
`count(personalwills,one)` follows in this fragment.
[Answers 61 and 66](../../agda/Sessions.agda#L806-L885) therefore give
OPPOSED (denial alone) and OPEN (neither sign).
`MeaningResolution.councilSplit` in
[Interpretations](../../agda/Interpretations.agda) pairs the certificates
with a proof that the verdicts differ. The readers asked different
questions of the same evidence.

A second witness, the Anglican–Oriental Orthodox statement agreed
at Cairo (`2014`), explicitly counts two natural wills and one personal
will. Which selections of documents let the two questions receive
the same answer?
[OneWill.certified](../../agda/Separation.agda) treats the council and
Cairo separately. **For any selection of registered documents without
local commitments, the two readings have a common verdict exactly when
the selection contains neither `681` nor `2014`.** In that case both
are OPEN. For example, the [final confession at Chalcedon](../../sources/05-chalcedon/case.json)
(`451`) counts two natures and one subject. Neither count settles
either question about wills, as [ChalcedonReadings.bothOpen](../../agda/All.agda)
checks in the context of that document.

The argument for `MeaningResolution.documentBoundary` turns on how
a proof could end. No book or rule affirms one natural will, and
none can establish a denial of one personal will from books alone.
That leaves OPEN as the only possible agreement. Either witness
supplies two natural wills and so excludes that agreement. When
neither is present, the premises for excluding one natural will are
unavailable and the sole documentary affirmation of one personal
will disappears.

In the dialogue B keeps the personal reading and adds the
[Cairo statement](../../sources/07-wills/README.md) (`2014`, §8, p. 5).
B now gets SUPPORTED because §8 grants one personal will directly.
Inferring that count from the council’s one subject would have given
B the same answer before Cairo entered the conversation. This comparison
uses the local notes and mappings. The linked editions were not consulted.

A reader of `681` who also grants two personal wills would get OPPOSED
twice. The rule excluding other counts now applies on both axes.
This is why the documentary result excludes local commitments.

The [earlier transport law](../../agda/StatusLaws.agda) follows one
question across different bodies of evidence. For two certified
questions on the same evidence, `MeaningResolution.invariant` gives
equal verdicts whenever we can translate proofs of affirmation both
ways and proofs of denial both ways. The reverse translations let us
rule out proofs wherever the original certificate rules them out.

The [Python check](../../tests/test_theorem_meaning_resolution.py)
varies the two documents against an empty background and against all
the other documents together. It also checks the hypothetical objection.
What happens when the question stays fixed but we compare two
works by the same author?

## Can the later Maximus speak for the earlier one?

When Maximus defends Cyril’s “one kindred operation through both,”
he has to explain how Christ’s hand can display a human activity
if the power that raises the dead is divine. In [Cyril’s commentary
on John 6:53, book IV, pp. 418–419](https://www.ccel.org/ccel/pearse/morefathers/files/cyril_on_john_04_book4.htm),
the command and the touch that restore the ruler’s daughter to life
prepare an argument about the Eucharist. If even a touch can give
life, how much more may one expect from receiving Christ’s flesh?
Maximus’s difficulty arises when the singular in that argument is
made to bear on the number of activities in Christ.

[Hans van Loon’s study of Cyril’s phrase](https://doi.org/10.31802/BCA.2021.10.2.004)
(2021, discussion around notes 50–70) distinguishes an early gloss
encompassing the two activities in union from a later identification
of the one activity as divine. As the [local dossier](../../sources/_reception/command-and-touch.json)
reports the reply of Maximus in the [*Disputation with Pyrrhus*,
`pyrrhus`, PG 91, 344A–D](https://migne.app/pg/91/disputatio/),
the activity Cyril calls one is common to the Word and the Father.
That is strong evidence for the later gloss. Yet a change in **what
Maximus takes the singular to name** is compatible with continuity
in his account of **what gives life** through command and touch.
The represented reply cannot tell us whether he had already
identified the same power in the earlier work.

The difficulty in [*Opusculum* 7, `op7`, PG 91, 85C–88A](https://migne.app/pg/91/opuscula/)
lies in the relation between two explanations. At 85C–D the cue
*οὐσιώδους αὐτοῦ ἐνεργείας* (my tentative gloss, “of his essential
activity”) belongs to an account of how the united flesh gives life.
The [local study](../history/command-and-touch.md) reports that the
adjoining relative clause brings in touch and voice. From 85D the
command displays divinity and the touch humanity. If the possessive
refers to the Word and the relative clause places both means under
his divine working, the distribution explains how a human act can
manifest the effect of that power. If the activity belongs properly
to the flesh, assigning each sign to a different activity leaves the
identity of the power at work in both unsettled. The [comparison with *Opusculum* 8 at PG 91, 109](../history/command-and-touch.md#the-hardest-passage-642)
now gives a reason to prefer the second reading. Maximus assigns
bodily movement and the uttered voice to the flesh’s own activity.
The following test retains the divine reading as a rival hypothesis.

Even on the divine reading, I question one dependency in the
[pilot](../../casaubon/reception.py). It requires both the account
of the life-giving flesh (`coworker`) and the distribution of signs
(`division`) before a reader who accepts `essential-is-divine` can
infer that one divine power works through both means (`divine-both`).
My alternative takes the relative clause itself to connect the power
to both means. The complete record conceals the difference because
both arguments succeed. Withholding the distribution still leaves
life by touch secure in both accounts, but only the alternative
retains the identification of the power. Neither argument with this
permission alone settles the referent of Cyril’s singular. Since the
two entries overlap, the experiment withdraws an editorial judgment
without pretending to excise a separable stretch of Greek.

Pooling the testimony would conceal an even larger difference.
Without any permission to identify the essential activity as divine,
the later reply alone answers the question of efficacy in the pool.
Asked separately, *Opusculum* 7 leaves it OPEN in this fragment.
With the permission, each work supplies its own grounds. A reader
can apply one policy across both works without requiring Maximus
to have argued in the same way twice.

### What may travel between the proofs?

Can we attribute the power of both command and touch to divinity
on the evidence of *Opusculum* 7 as well as the reply to Pyrrhus?
A permission lets a reader make an inference wherever its premises
are available. To see which permissions the two works require, imagine
laying out one finite proof tree for each work and marking every rule
used anywhere in the trees. A policy specifies which rules we permit.
**Each work has a proof under the policy exactly when we can choose
the trees so that the policy permits every marked rule.**

In `Permissions.Readings.pointwise` the texts, claims (atoms), and rules
can form arbitrary sets. Each rule has a finite list of premises and
one conclusion. Grants vary by text, while the policy fixes which
rules are acceptable independently of what can be derived.
[`Permissions.Program.equivalent`](../../agda/Agreement.agda) lets us
attach a static permission to a rule or supply it as a separate
premise in each work.

To recover the marks from finite proofs made under the policy, leave
each citation in its own text and follow the path to each inference.
The permission recorded there covers that occurrence. Conversely,
coverage licenses the final inference and, by extending the path
through each premise, every inference below it. We never change texts
on the way. This is where the [pooling law](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
would fall short. Under fixed rules we may replace each work’s grants
by its closure when computing a pooled answer, but that answer need
have no proof in a particular work.

In `Permissions.Touch.Trial.criterion` the only routes to efficacy
are the two-clause argument and the always licensed inference from
the later reply. Inspecting the last step in `op7` forces the disputed
permission because that work lacks the reply. Conversely the permission
suffices to construct both proofs. With it withheld, `borrowed` gives
the pooled proof and `no-local-family` rules out a pair of local proofs.
This constructive exclusion assigns no signed denial to Maximus.

The [independent check](../../tests/test_reception_locality.py)
varies all eight selections of the three clauses with the permission
withheld and granted. Nine of the sixteen cases give a pooled proof,
eight of them simply because the reply is available. Only one gives
a proof in each work, since that requires all three clauses and the
permission. The check also tests the rival reading on the fuller
record. Python represents the disputed permission as an extra premise.
Agda checks the abstract argument and the small example, leaving
Python’s support minimization and the historical mapping outside the
proof. Neither experiment adds grants or rules to the dialogues.

### Can the argument for one reading also license an objection to it?

In [*Opusculum* 8, `op8`, PG 91, 101A–D](https://migne.app/pg/91/opuscula/),
iron burns through its union with fire. The pilot takes the analogy
together with the sameness of the activity displayed in command and
touch to identify one divine power at work in both. Suppose that
power also determines what Cyril calls one. At 108C–109A Maximus
objects to a natural or hypostatic construal of the singular. If the
danger is assigning a single natural activity to the incarnate whole,
the reader can still identify the activity of divinity alone. If the
objection extends to **any** identification with a natural activity,
it reaches the very gloss the reader has just defended. The restriction
in *Opusculum* 7 at 85D–88A raises the same question of scope.

As a hypothetical test, suppose an editor who lets the nature of the
life-giving power settle reference must give the objection equally
wide scope. Under this convention `power-as-referent` entails
`broad-exclusion`. A reader who declines the inference from power
remains free to take either view of the objection. This dependency
belongs only to the test. Neither the dossier nor the registered
calculus imposes it.

The pilot compares the two early works, *Opusculum* 7 and 8, with
*Opusculum* 9 and the reply to Pyrrhus. With all four records intact,
the [pilot’s four permissions](../../casaubon/reception.py) allow
sixteen combinations. Exactly two sustain divine reference
in every work without opposition. Both accept `essential-is-divine`
and `power-as-referent` while withholding `broad-exclusion`. They differ
over whether the lesson about union also names the referent
(`lesson-as-referent`), since the pilot treats that gloss as a separate
question. The new convention excludes both choices. Of the twelve
that remain, two still supply all four positive proofs, but each
early work now supplies a denial as well. Neither later gloss incurs
that objection. Like the reply to Pyrrhus, [*Opusculum* 9, `op9`,
PG 91, 124C–125C](https://migne.app/pg/91/opuscula/) identifies the
divine working directly in the local reading. The comparison there
is with fire acting through different media.

Six of the twelve choices still sustain common divine efficacy without
opposition. In particular, accepting only the divine reading of the
possessive suffices. The convention therefore puts pressure on a
uniform account of **reference** while leaving the argument about
efficacy intact. It cannot establish van Loon’s early gloss, which
needs positive grounds of its own.

### Which permissions must be tested together?

A policy that passes `pointwise` may also license an objection.
In the pilot, `power-as-referent` licenses `power` and `broad-exclusion`
licenses `scope`. Under the proposed convention choosing an argument
that needs `power` also licenses `scope`. We need to check what that
extra permission lets each work prove.

Let L contain the required rules and U all permitted rules, with the
undisputed rules in both. Choose one positive proof tree per work.
Add every rule used to L, then include everything the editorial
dependencies require. Call the result S. Each work retains its own evidence.
Closing a set of permissions must keep the starting rules (extensivity),
preserve inclusion when we start with more rules (monotonicity), and
add nothing on a second application (idempotence).

[`Permissions.Policies.Closed.criterion`](../../agda/Agreement.agda)
proves that **an unopposed closed policy between the bounds exists
exactly when some such S lies inside U and no work can derive the
opposite sign under S**. Extensivity licenses the chosen proofs and
idempotence makes S closed. Conversely, take the trees from any
successful policy. That policy contains L and every rule used, so
monotonicity and closedness put S inside it. A denial proved under S
could then be replayed in the same work under the successful policy,
contradicting its exclusion there.

In the early works every route to divine reference uses `power`.
Closing even the smallest such choice therefore licenses `scope`
under the hypothetical convention. Only the early works supply its
other premise, the local restriction. This is why the same policy
produces a clash there and leaves the later answers unopposed.

S is least for the chosen trees. Different trees may need incomparable
permissions. With identity closure, `Permissions.Policies.independent`
recovers the [interval test](../research/theory.md#when-do-shared-permissions-force-a-clash)
directly from the union with L. Arbitrary restrictions on assignments
need not admit a least extension. The [finite check](../../tests/test_reception_locality.py)
enumerates the assignments separately, keeping the pilot’s original
reading of the iron and testing each work on its own clauses.

```sh
python3.12 -B -m unittest tests.test_reception_locality tests.test_reception
```

Pooling would let one later work answer for all the rest. In the
argument for Mary’s title, the premises can be divided so that
no single speaker can answer for the pool.

## Can two open answers predict a joint verdict?

Can two readers establish that Mary is *Theotokos*, Mother of God,
when neither can affirm or deny the title alone? With no premises,
the two readers A and B have no proof of either sign (OPEN). Pooling
their premises gives the same answer.

Now A grants that Mary bore the child in his humanity. B identifies
the child with the Word and affirms the Word’s divinity. Each speaker
still answers OPEN. Together they can attribute the child’s human
birth to the Word and, since he is divine, establish the title.

[Pooling.noVerdictCombiner](../../agda/Pooling.agda) rules out **every**
function that predicts the pooled verdict from the two private
verdicts on the title alone. By [uniqueness of the certified verdict](../../agda/StatusLaws.agda),
the same input (OPEN, OPEN) would require two different outputs,
`unsettled` in the empty world and `supported` in the second.

## Try the strict inclusion

Every conclusion either speaker can reach alone carries into the
pool. Could their combined premises establish that Mary is *Theotokos*,
Mother of God, even if each speaker alone could only deny it? In
[the original exchange in case 10](../../sources/10-premises/dialogue.txt),
A grants the human birth of Mary’s child and B grants the Word’s
divinity. B identifies the child with the Word only temporarily.
What if B keeps that premise and joins A in denying the title?

This hypothetical exchange starts in a fresh `python3.12 -B dialogue.py`
session without books or readings. After the affirmations (`+`) and
again after the denials (`-`), we put the same question (`?`) to A,
B, and the pool (`A&B`). We call the world after the three affirmations
Γ₃ and the world after both denials Γ₅.

```text
use none
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
A - theotokos(mary)
B - theotokos(mary)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

| World | A | B | Pool | Shared signs of the title |
| --- | --- | --- | --- | --- |
| Γ₃ | OPEN | OPEN | SUPPORTED | none |
| Γ₅ | OPPOSED | OPPOSED | BOTH | denial only |

In Γ₃, B’s identification lets the pool attribute the birth A
describes to the Word (`birth`). With B’s affirmation of the Word’s
divinity, `title` completes the proof (`pooled`). A lacks the divinity
premise and B lacks the birth premise. The proof `neither` takes any
proposed individual derivation of the title to ⊥, the empty type.
So the title lies outside the union of the two speakers’ conclusions.

In Γ₅ **the only sign both speakers can prove is the denial**. Why then
does the pool answer BOTH? Neither speaker withdrew a premise, so
`jointConflict` carries the earlier proof forward by `preservePool`
and adds the shared denial by `sharedToPool`.

We distributed by hand three premises that the
[local mapping](../../sources/04-ephesus/case.json) supplies together
under [431, Cyril II, union and birth](https://www.papalencyclicals.net/councils/ecum03.htm).
Attributing either hypothetical objection to a participant in the
exchange of letters would require a further reading.

## Does a preference for Christotokos count as a denial?

Does calling Mary *Christotokos*, Mother of Christ, rule out calling
her *Theotokos*, Mother of God? The editor reads [Nestorius’s reply
to Cyril (`Nestorius`)](../../sources/04-ephesus/case.json#L25-L35)
as affirming the first title (`christotokos(mary)`) and denying that
Mary bore the Word in his divinity. Neither claim settles whether
she bore him in his humanity. On the [local reading of the reply](../../sources/04-ephesus/README.md),
the preference for *Christotokos* leaves *Theotokos* OPEN in this
fragment.

Suppose A adopts Cyril’s second letter (`431`) and can infer the
title from the Word’s human birth and divinity. When B adopts
`Nestorius`, pooling the two readers’ premises gives SUPPORTED.
Reading the preference as an explicit rejection would add
`B - theotokos(mary)`, giving B OPPOSED and the pool BOTH. This
comparison uses the local notes and mappings, including “Reply on
impassibility and the Marian title”.
The [letters](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted directly.

Could the two letters together yield that denial even if neither voice
could defend it alone? [DenialObservation.titleDenial](../../agda/Pooling.agda)
answers for **any two voices with certified private verdicts on the title**.
The pool derives the denial exactly when at least one verdict is OPPOSED
or BOTH. In [Δ₃ below](#two-routes-to-the-title), B alone supplies
the denial while also affirming the title. Requiring agreement would
miss B’s objection. Conversely, two OPEN answers exclude a pooled
denial even though they leave the pooled affirmation undecided.

The [join of the verdicts](KnowledgeOrder.md) records each sign that
either speaker can prove. Every such proof carries into the pool.
For the converse, the decisive question is how a proof of
`!theotokos(mary)` could end. In the [generated calculus](../../agda/Councils.agda)
no book clause or rule concludes that sign. The only possible last step
is a local grant, and the pooled grant names its supplier. This argument
allows arbitrary books and commitments, even conflicting ones. The
[whole-document theorem](../research/theory.md) covers both signs for
selections of documents, but its hypothesis on the inputs would exclude
the very objection at issue here.

For the affirmation,
[DenialObservation.noPositivePredictor](../../agda/Pooling.agda) uses
the empty world and a world Γ₃ where A grants the human birth
of Mary’s child while B identifies the child with the Word and
affirms the Word’s divinity. Both readers answer OPEN in each world, yet
only in Γ₃ can they establish the title together. That rules out even
a yes-or-no test for pooled affirmation from the two private verdicts.

Is a denial always traceable to one speaker? The question turns on
whether a rule can infer it from premises the speakers hold separately.

In [Letter 101](https://www.newadvent.org/fathers/3103a.htm), Gregory
of Nazianzus argues that what Christ has not assumed he has not healed. The
[local mapping under `Gregory101`](../../sources/12-gregory/case.json#L4-L11)
records both the maxim and Gregory’s affirmation that Christ assumed
a human mind. In this hypothetical exchange A takes only the maxim
as applied to the intellect. B voices the reader’s objection that
Christ did not assume a human mind. This distinction follows the
[source notes](../../sources/12-gregory/README.md) on Ep. CI, against
a Christ without a human mind. The external edition was not consulted.
Can A and B conclude together that the intellect was left unhealed?

```text
use none
A + requires(intellect)
B - mind(word)
A ? healed(intellect)
B ? healed(intellect)
A&B ? healed(intellect)
```

In a fresh session with no initial grants or readings, both speakers
answer OPEN. Together they derive a denial by the rule `healing`.
Since nothing in the trial supplies an affirmation of healing, the
pool answers OPPOSED. Deleting either commitment leaves the private
answers intact and the pool OPEN.
[DenialObservation.noHealingPredictor](../../agda/Pooling.agda) uses
the same comparison with the empty world as for Γ₃. In each case a
rule can draw its premises from different speakers. The
[Python check](../../tests/test_theorem_denial_observation.py) tests
these deletions, the two readings of the reply, and all sixteen pairs
of private title verdicts.

## Which questions recover the pooled proof?

Suppose neither A nor B can affirm or deny that Mary is *Theotokos*,
Mother of God. Their two OPEN answers exclude a pooled denial because
only a speaker’s own commitment can supply it. Can we tell whether
their combined premises establish the title?

For this trial the **only** grants allowed are the three local affirmations
below, each available to neither speaker, one, or both. In the example
Γ₃, A grants that Mary bore the child in his humanity. B identifies
the child with the Word and affirms the Word’s divinity.

| Signed question | A | B |
| --- | --- | --- |
| `born(child,mary,human)` | SUPPORTED | OPEN |
| `sameperson(child,word)` | OPEN | SUPPORTED |
| `god(word)` | OPEN | SUPPORTED |

Under this restriction (`Only Γ`), [TitleObservations.reconstruct](../../agda/Pooling.agda)
says the pool supports `theotokos(mary)` exactly when **every row
has a proof in at least one column**. In Γ₃ the supplier changes
after the first row. The private verdicts on the title conceal
that division of labour (`noVerdictCombiner`).

Given the suppliers, `combine` applies `birth` and then `title` in the
pool. Working backwards, `recover` finds those same steps forced by
the restriction. No one can grant the title, so its proof must end
with the Word’s human birth and divinity as premises. The birth in
turn requires the identity and the child’s human birth. Each leaf
names a supplier, as `example` shows for `pooled`.

For [TitleObservations.predict](../../agda/Pooling.agda) we need only
six decisions, one per cell, about whether the affirmation follows.
A certified verdict supplies each decision via `fromStatus`. If
both speakers provably lack a proof in one row, `recover` rules out
a pooled affirmation. Since the restriction also excludes a denial,
the verdict is OPEN in this fragment. No general procedure for
deciding which grants a speaker holds is assumed.

In this fresh trial without books, commitments, or readings, the
individual questions declare both voices even if we omit a commitment.

```text
use none
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A ? born(child,mary,human)
B ? born(child,mary,human)
A ? sameperson(child,word)
B ? sameperson(child,word)
A ? god(word)
B ? god(word)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

The last three answers are OPEN, OPEN, and SUPPORTED. Deleting any
one commitment changes the pool to OPEN. Both personal title answers
and the other two rows stay fixed. In `NoBirth`, `NoIdentity`, and
`NoDeity`, the proofs `stillOpen`, `unchanged`, and `lost` certify these
comparisons with Γ₃. Each row therefore matters in this scheme, even
with both personal title verdicts available. This gives no lower bound
for arbitrary encodings of the argument.

Outside `Only`, a direct grant of the title would bypass all three
rows, and adding the speakers’ denials as in Γ₅ would allow BOTH.

The [Python check](../../tests/test_theorem_title_observations.py)
replays the trial and its deletions. Across all 64 distributions of
the six commitments it finds 27 SUPPORTED pools and 37 OPEN. It also
isolates each individual answer by putting the other two premises at
the other voice and checks the effects of granting
the title or the Word’s human birth directly.
Run `python3.12 -B -m unittest tests.test_theorem_title_observations`
from the repository root.

## What if the Word’s birth is a premise?

Why ask who the child is if a speaker already affirms that Mary bore
the Word in his humanity? The [mapping of Cyril’s second letter (`431`)](../../sources/04-ephesus/case.json#L8-L15)
leaves that birth to inference. The same file records it directly under
[`1994`, Union and Marian titles](../../sources/04-ephesus/case.json#L41-L48).
The latter entry also grants the title itself. Adopting the whole
[Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
would therefore hide the effect of the birth premise. Only the local
mapping and [source notes](../../sources/04-ephesus/README.md) were consulted.

[WordBirthObservations.reconstruct](../../agda/Pooling.agda) allows a
fourth local affirmation, `born(word,mary,human)`. Books, denials, and
all other grants remain excluded. The pool supports the title exactly
when **someone supplies divinity** and **either** someone grants the
Word’s human birth directly **or** the speakers supply the child’s
human birth and identity with the Word. Both routes can be available.
The three suppliers in the second argument need not coincide.

In this hypothetical trial A grants the Word’s birth directly,
leaving the first two rows of the earlier table empty. The
`python3.12 -B dialogue.py` session starts without books, commitments,
or readings.

```text
use none
A + born(word,mary,human)
B + god(word)
A ? born(word,mary,human)
B ? born(word,mary,human)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

A can establish the Word’s birth and B cannot. Would the six earlier
questions and the two personal verdicts on the title reveal A’s contribution?
[WordBirthObservations.noOriginalPredictor](../../agda/Pooling.agda)
compares this trial (`Trial.withBirth`) with B’s divinity grant
alone (`Trial.deityOnly`). Both satisfy `WordBirthObservations.Only`
and give the same eight answers (`Trial.sameAnswers`).

| Voice | Child’s human birth | Child is the Word | Word is divine | *Theotokos* |
| --- | --- | --- | --- | --- |
| A | OPEN | OPEN | OPEN | OPEN |
| B | OPEN | OPEN | SUPPORTED | OPEN |

The table asks about the child’s birth but omits the Word’s. Any
function of these eight answers must return the same verdict twice,
yet the pool goes from OPEN without A’s commitment (`Trial.baseline`) to
SUPPORTED with it (`Trial.extended`). Even a ninth answer from B
about the Word’s birth would be OPEN both times.
[WordBirthObservations.noPredictorWithoutA](../../agda/Pooling.agda)
therefore rules out predicting the pooled title from those nine
verdicts under `WordBirthObservations.Only`.

Exchange A and B. The rows trade places, and now A supplies divinity
and answers OPEN about the Word’s birth whether or not B grants it.
The pool still changes from OPEN to SUPPORTED, since exchanging
suppliers carries proofs of either sign both ways.
[WordBirthObservations.noPredictorWithoutB](../../agda/Pooling.agda)
thus rules out dropping B’s answer too. Both answers matter in this
scheme. Other questions or encodings might separate the trials.

Replace the title column with **both** answers about the Word’s
human birth. These eight premise answers can tell us whether the
argument succeeds even when they conceal how it starts. Suppose
A grants the child’s human birth and identity with the Word, while
B grants divinity. A can already infer the Word’s birth, so adding
`A + born(word,mary,human)` changes none of the eight answers or
the three title verdicts.

[WordBirthObservations.predict](../../agda/Pooling.agda) again takes
a decision on each affirmation, available from `fromStatus`. If
either speaker proves the Word’s birth, `Invert.fromAnswer` brings
that proof into the pool regardless of its source. If neither can,
a direct grant is impossible, but the speakers may still divide the
child’s birth and identity between them as in Γ₃. With either route
and divinity the verdict is SUPPORTED. If a necessary part is missing,
any title proof would recover it, and the restriction still excludes
denial. That gives OPEN without having to inspect arbitrary worlds.

The [test](../../tests/test_theorem_title_observations.py) compares the
eight individual answers with the grants and the three title verdicts
for all 256 distributions. It finds 171 SUPPORTED pools and 85 OPEN.
In six of the 171, both speakers leave the Word’s birth OPEN. There
are two ways to split the child’s birth and identity between them
and three ways to supply divinity (A, B, or both).

## What can the reader of Nestorius contribute to the title?

Can a reader of Nestorius help another reader establish that Mary is
*Theotokos*, Mother of God? In the [reply to Cyril mapped under `Nestorius`](../../sources/04-ephesus/case.json#L25-L35),
the Word is divine, yet Mary did not bear him in his divinity. The
qualification matters twice. It leaves room for a reader to affirm
his **human** birth, and the divinity already conceded then supplies
the other premise for calling Mary *Theotokos*. On the
[local reading](../../sources/04-ephesus/README.md) of “Reply on
impassibility and the Marian title”, the preference for *Christotokos*,
Mother of Christ, leaves that inference unopposed. Taking the
preference as a rejection of *Theotokos* would add a denial and turn
the resulting support into conflict.

Allowing both a letter and a personal commitment takes us beyond
the [whole-document result](../research/theory.md) and the preceding
trials with local grants alone. For **arbitrary grants at both voices**,
[PooledTitle.affirmation](../../agda/Pooling.agda) gives one test that
also explains the restricted trials. The pool affirms the title
exactly when someone already affirms it or the speakers supply
the Word’s divinity and human birth.
For the birth we can use either speaker’s proof or put together the
child’s human birth and identity with the Word. A speaker who answers
BOTH still supplies an affirmation.

To see that these routes exhaust the possibilities, trace a pooled
proof back until one speaker can take over each branch. A grant or
book clause always belongs to such a speaker. Only `title` can infer
the title and only `birth` can infer the Word’s human birth. No rule
concludes divinity, the child’s birth, or the identity. Conversely,
we can bring each speaker’s proofs into the pool and join them by
those rules.

For a denial, [PooledTitle.denial](../../agda/Pooling.agda) uses the
[earlier inversion](#does-a-preference-for-christotokos-count-as-a-denial)
to trace the objection to one speaker. Even if neither can affirm
the title, we still need evidence of an objection.
[PooledTitle.predict](../../agda/Pooling.agda) therefore asks each
speaker for a certified title verdict and decisions on the four
premise affirmations. Those answers settle which of the four pooled
verdicts holds without revealing every grant behind it.

In this hypothetical trial in a fresh `python3.12 -B dialogue.py`
session, neither voice starts with commitments or selected readings.
Only B adopts the reply. A tries both the human birth and an objection
to the title. Neither move is attributed to the letter.

```text
use none
B uses Nestorius
A + born(word,mary,human)
A - theotokos(mary)
B ? god(word)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

B supports divinity but leaves the title OPEN in this fragment.
A is OPPOSED, yet the pool answers BOTH. Deleting A’s objection
leaves the joint argument intact and gives SUPPORTED. Deleting
only A’s birth premise instead gives OPPOSED, since the objection
survives without an argument for the title. With both moves deleted,
the personal question still introduces A and the pool
returns to OPEN.

In that last trial, replacing `B uses Nestorius` with `B uses Gregory101`
gives SUPPORTED for B and the pool even though all eight premise answers
are OPEN. The [mapping of Letter 101, “Ep. CI, attribution of the passion
and the Marian title”](../../sources/12-gregory/case.json#L12-L16)
grants the title itself. This [control](../../tests/test_theorem_title_observations.py)
explains why we retained the personal title answers. The local mappings
and notes are the evidence here. The linked editions of
[Nestorius](https://www.papalencyclicals.net/councils/ecum03.htm) and
[Gregory](https://www.newadvent.org/fathers/3103a.htm) were not consulted.

## Can a partner tell whether Gregory accepts Cyril’s identification?

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L96-L109),
Cyril denies that the Word’s divinity took its beginning from Mary.
That qualification leaves a question about the child she bore. The
[reading of “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L8-L15)
identifies the child with the Word, allowing the reader to attribute
the human birth to him. The entry for Gregory of Nazianzus’s
Letter 101 (`Gregory101`) grants the title directly.
Could a judicious choice of interlocutor bring out this difference
if we heard only the joint verdict on Mary’s title?

Instead of asking each speaker about individual premises, give
each a partner who can supply all but one. Let C mean that Mary bore
the child in his humanity, I that the child is the Word, and D that
the Word is divine. The three hypothetical partners CI, CD, and ID
each grant just the indicated pair. Give each partner a column
and each speaker a row. Each cell records their pooled verdict.
The speaker’s own grants stay fixed across the three trials.

**These three partners reveal as much through the pooled title
verdict as any partner could.** We go beyond the restricted vocabulary
of the [earlier study](../research/minimal-pool.md) by allowing books
and even a direct grant of the title. The [preceding proof](#what-can-the-reader-of-nestorius-contribute-to-the-title)
lists all the ways a trial can succeed even when the verdict alone
cannot tell us which one the speaker used.

[PooledTitle.ThreePartners.covered](../../agda/Pooling.agda) proves
that the two original speakers together affirm the title exactly when
**each column has an affirmation from at least one speaker**. The speaker
can change between columns. To see why, consider a successful trial with
CI. Unless the speaker already brings the title, the argument needs D
from that speaker. With CD the speaker must bring the title, the Word’s
human birth, or I. With ID the last possibility becomes C. So if
neither speaker already affirms the title, we have D and either the Word’s
birth or both premises for inferring it. Conversely, someone with the
title succeeds in all three trials. In a distributed proof, the supplier
of D succeeds with CI, while the supplier of the Word’s birth succeeds
with both other partners. If the birth itself requires pooling, the
suppliers of I and C succeed with CD and ID respectively.

Since none of the partners denies the title and no rule concludes its
denial, [PooledTitle.ThreePartners.negative](../../agda/Pooling.agda)
lets us read the negative sign from either speaker’s objection in any
one fixed column. BOTH contributes to each sign. Failure to affirm
alone gives no evidence of denial.
[PooledTitle.ThreePartners.decode](../../agda/Pooling.agda) takes the
six certified answers and constructs a certificate for the original
pool. Thus matching rows guarantee the same verdict against every
partner. Conversely, a difference in a column already names a partner
who can distinguish the speakers.

In a fresh `python3.12 -B dialogue.py` session with no commitments or
selected readings, A’s first question introduces an empty partner
for the baseline. Each `push` opens a temporary trial and `pop`
restores the starting grants. Replacing `Nestorius` on the second
line with each other key in turn gives the remaining rows.

```text
use none
B uses Nestorius
A ? theotokos(mary)
A&B ? theotokos(mary)
push
A + born(child,mary,human)
A + sameperson(child,word)
A&B ? theotokos(mary)
pop
push
A + born(child,mary,human)
A + god(word)
A&B ? theotokos(mary)
pop
push
A + sameperson(child,word)
A + god(word)
A&B ? theotokos(mary)
pop
```

| B’s document | Empty partner | CI | CD | ID |
| --- | --- | --- | --- | --- |
| `431` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `Gregory101` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `1994` | SUPPORTED | SUPPORTED | SUPPORTED | SUPPORTED |
| `Nestorius` | OPEN | SUPPORTED | OPEN | OPEN |

The first three rows agree even though they preserve three different
arguments. Cyril’s reader needs the identification to infer the Word’s
birth. Gregory’s reader has the title without a proof of that birth.
The [1994 declaration, “Union and Marian titles”](../../sources/04-ephesus/case.json#L37-L48)
supplies the title **and** enough to infer it independently, since it
grants the Word’s human birth and divinity. In the last row only CI
completes the argument. It is A who supplies the identification there.
No trial adds historical evidence to the reply, and OPEN records only
what the selected fragment leaves undecided. These readings use the
local entries and [notes](../../sources/04-ephesus/README.md). The
[indexed edition of Cyril](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
and the linked editions of the letters and declaration were unconsulted.

The [finite check](../../tests/test_theorem_title_observations.py)
allows each speaker any subset of C, I, D, the Word’s human birth, and
the two signs of the title. Across all 4,096 ordered pairs the decoded
verdict agrees with forward closure. The 64 personal states give 16
distinct rows of three answers, falling to eight on deletion of any
column. For example, without CI the reply looks like an empty scope.

Could two different fixed partners do better? Consider just the eight
subsets of C, I, and D. On these inputs CI detects D exactly, CD detects
I, and ID detects C. All eight must therefore remain distinguishable.
For any fixed partner the negative sign is constant across those eight
inputs, since only the partner can deny the title. Two such partners
can give at most four different pairs of verdicts. Three trials are
thus necessary if the only answers we hear are pooled title verdicts.

### Could the documents themselves take the partners’ places?

Nestorius’s reply makes the difficulty especially sharp. The reader
of [“Reply on impassibility and the Marian title”](../../sources/04-ephesus/case.json#L25-L34)
can say that the Word is divine. If we heard only the verdict on
*Theotokos*, could we tell that reader from someone who said nothing?
Our hypothetical partner CI grants the human birth of Mary’s child
(C) and the child’s identity with the Word (I). Together these imply
the Word’s human birth, leaving his divinity (D) for the reader to
affirm. That is how CI distinguishes the two speakers. Cyril’s reader
has already supplied both. Even a library of such partners might
conceal the very contribution we hoped to hear.

The [general account of pooling](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
allows two speakers to stand in for one another when their answers
agree against every partner. For this title we can tell whether a
finite selection preserves that agreement by testing **four contrasts
with silence**. Starting each time with an empty speaker, we add just
C, just I, just D, or just a denial of *Theotokos*. For each addition
some partner in the selection must change the joint verdict. The partner
that detects one addition need not detect the others.

Why should so little evidence suffice? Suppose adding D changes the
verdict. Since D cannot affect denial, the partner must already supply
the Word’s human birth and lack an affirmation of the title. With any
speaker, then, that partner elicits an affirmation exactly when CI
does. The partner might even grant the Word’s birth directly. Adding
I can make a difference only where C and D are already available
and the title still lacks support, so the corresponding partner tests
what CD tests. Interchanging C and I gives the test performed by ID.
A partner who detects the fourth addition must lack a denial and
therefore reveals the speaker’s own negative sign. This last test
matters even if all three others succeed. Partners who all deny the
title can reveal a new affirmation through a change from OPPOSED to
BOTH while concealing every objection the speaker makes.

For a finite selection, [PooledTitle.FinitePartners.Family.necessary](../../agda/Pooling.agda)
searches the certified answers for these four contrasts. A missed
contrast would leave two speakers indistinguishable in the selection
although CI, CD, ID, or the empty partner tells them apart. When all
four are detected, [PooledTitle.FinitePartners.Family.sufficient](../../agda/Pooling.agda)
gives agreement against every partner from agreement on the selection.
[PooledTitle.FinitePartners.Family.recoverPool](../../agda/Pooling.agda)
reconstructs the three trials per speaker and applies the earlier
decoder. It can take the two signs from different trials, preserving
both in a conflict.

The [finite calculation](../../tests/test_theorem_title_observations.py)
brings out what the selection costs us. On the six signs above, all
unions of registered documents, including the empty union, give
nine distinct projections of their direct grants. Yet as partners
they behave in just three ways. They contribute nothing relevant,
supply D alone, or already affirm the title. None denies it. Whenever
a union supplies the Word’s human birth, directly or through C and I,
it supplies D as well. The reader of Nestorius and an empty speaker
therefore give the same joint verdict with every documentary union,
even though a question about divinity alone would distinguish them.

These partners separate the 64 possible speakers into six classes.
A speaker may already affirm the title, need only D, or still lack
support even with D. Each possibility admits either presence or
absence of denial. Adding CI, CD, and ID in that order takes us from
six to eight, then twelve and finally sixteen classes, as many as
unrestricted partners can distinguish. CI first brings the reply
into view. A speaker granting I alone still sounds like silence until
CD supplies the child’s birth and divinity. A speaker granting C
alone has to wait for ID to supply the identification instead. Across
all 65,536 selections of the sixteen distinct columns, the four
contrasts pick out exactly the 27,616 selections that preserve every
distinction.

Reading the preference for *Christotokos* as a denial of *Theotokos*
would break the agreement with silence even against the empty
partner. The baseline would become OPPOSED and CI would give BOTH.
The [case notes](../../sources/04-ephesus/README.md) keep the titles
compatible. Either way, the argument with CI depends on a step
that we have so far allowed every reader to take.

### Does Cyril’s reader need permission to infer the birth?

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L96-L109),
what Cyril excludes is a beginning of the Word’s divinity in Mary.
Whether the editor should record the Word’s human birth directly
remains a separate question. The [mapping of “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L8-L15)
gives the reader of `431` the child’s human birth (C), his identity
with the Word (I), and the Word’s divinity (D). Suppose we also recorded the
Word’s human birth (W) as a direct affirmation. Since the reader can
already infer W by `birth`, even the complete list of consequences
would stay the same. Yet an interlocutor might accept the identification
and still ask whether it licenses this attribution of birth.

The [withdrawal study](../research/minimal-pool.md#what-if-one-speaker-withdraws-permission)
shows why we must then return to the direct grants. With `birth`
withheld and `title` available, the existing reading leaves the title
OPEN, whereas the extra W lets the reader combine it with D and still
answer SUPPORTED. Withholding `title` leaves both readings OPEN in
this fragment even if the birth is secure. A third editor who grants *Theotokos* itself
(T) keeps the affirmation through either objection. That last choice
has a parallel in the mapping of `Gregory101`. The [1994 declaration](../../sources/04-ephesus/case.json#L37-L48)
illustrates why the inference can be hard to detect even here. Since
the mapping grants T alongside W and D, the direct title conceals
the loss of its independent proof. These objections concern the
editor’s choices. The registered readings stand, and we attribute
no veto to a witness.

For this hypothetical test outside the dialogue language, keep
each speaker’s direct grants fixed and vary the partner and the
rules available to the whole pool. Either voice can supply a premise.
The original three partners cannot distinguish CI from W while both
rules are available. Two more trials let us predict the joint verdict
even if the reader withholds either rule or both.

| Partner | Available rules | What the speaker must bring for affirmation |
| --- | --- | --- |
| CI | Both | T or D |
| CD | Both | T, W or I |
| ID | Both | T, W or C |
| D | Only `title` | T or W |
| Silence | Neither | T |

CD and ID both succeed with W, but their joint success can also
come from CI. The fourth trial resolves that ambiguity whenever
the speaker lacks T. The fifth tells us when T alone would explain
every success. Since no partner in the table denies the title, any
row also reveals the speaker’s denial, including one recorded in BOTH.

Each entry in the last column asks whether at least one listed grant
is present. For a new pool, an entry therefore holds if either voice
satisfies it. With both rules available the first three entries must
all hold, possibly through different voices. With only `title` the
first and fourth must both hold, since in the absence of
T they require D and W respectively. Without `title` only the fifth
matters, whatever the reader decides about `birth`. A denial from
either voice survives throughout.
[PermissionTrials.sufficient](../../agda/Pooling.agda) proves this
reconstruction independently for each sign on the six direct grants.

Could a different choice do it in four trials? Consider silence
against D, I, and C in turn, then CI against W, and finally WD
against T. Each successive row of the table distinguishes the
corresponding pair. With both rules, CI and W are interchangeable
for this question, as are WD and T. A partner can expose at most one
missing premise among D, I, and C, since exposing one requires the
rest of the argument to be in place. With only `title`, exposing D
requires W without D, whereas separating CI from W requires D
without W. Once `title` is withheld, only WD against T can differ.
None of the pairs differs in denial.
[PermissionTrials.exclusive](../../agda/Pooling.agda) proves that
no trial separates two pairs, and
[PermissionTrials.lowerBound](../../agda/Pooling.agda) finds five
distinct positions in any adequate finite family.

The [independent calculation](../../tests/test_theorem_title_observations.py)
compares all 64 presentations with all 64 partners. The sixteen
classes under both rules split into twenty-two across all four
settings. The five trials recover exactly those same groups. Even
so, a direct title still tells us nothing about Gregory’s acceptance
of I. To see what else turns on the identification we can follow
Cyril from the birth to the passion.

## Who suffered, and in what respect?

If Mary’s child is the Word and the Word is God, why does attributing
the child’s suffering to the Word leave room to deny that he suffered
in his divinity? In the [reading of Cyril’s second letter to Nestorius,
`431`](../../sources/04-ephesus/case.json#L4-L22), the identification comes
from the account of union and birth. The [case notes](../../sources/04-ephesus/README.md#L3-L10)
locate the suffering argument in §2. The editor records what happened
there as `suffered(child,human)`. The first place names the sufferer,
while the second specifies in what respect he suffered. To say that
the sufferer is God answers the first question. It leaves the second
answer intact.

The distinction matters even for readers who agree about Mary.
In the [*Birth alone* reading](../studies/04-ephesus.md#does-the-same-subject-carry-over-to-the-passion),
the editor names the Word directly at the birth and dispenses with
the identification. Mary’s title still follows, yet the affirmation
in §2 reaches only the child. Naming the Word directly there too would
restore the conclusion at the cost of making a second editorial
decision. The [indexed closing clause](../../sources/catalog.json#L95-L109)
concerns the origin of divinity and cannot settle that choice. This
argument uses the local mapping and notes. The [external collection](https://www.papalencyclicals.net/councils/ecum03.htm)
was not consulted.

[Passion.invert](../../agda/GrantSupports.agda) recovers the identity
and the child’s suffering when only those two grants are eligible.
We cannot demand both from every reader who affirms the Word’s human
suffering. A reader of [Leo’s Letter 28, V, opening paragraph](../../sources/04-ephesus/README.md#god-suffered)
can already infer it from crucifixion by `cross`. What we can recover
in an arbitrary context depends on **what the identification adds**.

[Respect.criterion](../../agda/Attribution.agda) starts with any one
speaker’s books and local commitments. The speaker adds just
`sameperson(child,word)`. An affirmation or denial about the Word’s
birth from Mary or his suffering is then derivable exactly when at
least one of two conditions holds.

* The speaker could already prove that claim with the same sign and respect.
* The claim affirms a human event and the speaker could already prove
  that event of the child in his humanity.

Either ground suffices. An earlier proof survives the addition, and
the child’s human event passes to the Word by `birth` or `passion`.
Conversely, inspection of the last step shows why every **new** proof
of a previously unavailable sign must use the second ground. The identification
cannot supply a book, a crucifixion, or the child’s event. Those premises
must already have been available. Thus even a prior denial of human
suffering survives a new affirmation, giving BOTH. Neither rule runs
backwards or transfers a divine predicate of the child to the Word.

[Respect.divineLocal](../../agda/Attribution.agda) gives a sharper
limit. In the registered calculus a proof of either divine affirmation
exists exactly when that very affirmation is a local grant. No book or
rule supplies it. For the letter alone, [Respect.letter](../../agda/Attribution.agda)
therefore has two separate grounds for OPPOSED on divine suffering.
The absence of a local affirmation rules out every proof of it, while
the reading of §2 supplies the signed denial. Human suffering is
SUPPORTED in the same context.

A hypothetical reader can separate those two grounds. In a fresh
`python3.12 -B dialogue.py` session A begins with no books, commitments,
or chosen readings. The explicit predicates fix the respect throughout.

```text
A + suffered(child,human)
A ? suffered(word,human)
A + sameperson(child,word)
A ? suffered(word,human)
A ? suffered(word,divine)
A + !suffered(word,divine)
A ? suffered(word,divine)
A + suffered(word,divine)
A ? suffered(word,divine)
```

The human answer moves from OPEN to SUPPORTED. The divine question
is still OPEN in this fragment until A supplies the denial. Only then
is it OPPOSED. The last commitment deliberately goes beyond Cyril’s
mapping and produces BOTH. The [executable check](../../tests/test_grounds_respect.py)
also varies the availability of crucifixion and direct testimony.
Where the reader already has another route, the human answer can hide
the loss of an argument. The same difficulty arises when we try to
infer from Mary’s title how a reader identified her child.

## When does the title require the child’s identity?

Cyril’s [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109)
denies that the Word’s divinity began with Mary. What, then, gives
a reader of his second letter to Nestorius grounds for calling her
Mother of God? Take the claims in the [mapping of `431`, “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L4-L16)
one at a time. Withholding the child’s identity leaves the title OPEN
in this fragment, unless we follow the rival reading and grant the
Word’s human birth directly.

The earlier prediction used speakers’ answers. To ask which premises
they actually need, [MarianTitle.criterion](../../agda/GrantSupports.agda)
allows any local grants, including denials and unrelated claims, but
excludes books. For one reader or a pool, the title follows exactly
when the grants contain at least one complete row.

| What the reader grants directly | What remains to infer |
| --- | --- |
| `theotokos(mary)` | Nothing |
| `born(word,mary,human)`, `god(word)` | The title |
| `born(child,mary,human)`, `sameperson(child,word)`, `god(word)` | The Word’s human birth, then the title |

The last two arguments agree about the person Mary bore. They differ
over where that person is named. Unless the title is granted outright,
the only possible last rule requires divinity and the Word’s human
birth. The birth in turn is either granted or inferred by identifying
the child with the Word. With books excluded, divinity, the child’s
birth, and the identity can enter only as grants. This also explains
why adding a denial of the title can produce BOTH without removing
any ground for affirmation.

Each row loses its proof if any member is removed from that row alone.
[MarianTitle.classify](../../agda/GrantSupports.agda) shows that every
minimal book-free support has exactly the grants of one row, however
many ways a speaker can cite them. A larger context may contain several
rows, so a single successful proof need not reveal all the alternatives.

Adopting the letter changes the unit of evidence.
[MarianTitle.noLocalRoute](../../agda/GrantSupports.agda) excludes
all three sets of local grants from the singleton book context `431`.
Yet this one grant suffices because the reader can draw all three
premises of the last row from it. The [finite check](../../tests/test_theorem_cut_title.py)
compares that case with the empty context and tests all 64 selections
of the five local affirmations and the title denial. The difference
between citing the letter and granting the title becomes visible when
two speakers agree.

## Two routes to the title

Suppose the combined premises of two readers support both an
affirmation and a denial of Mary’s title *Theotokos*, Mother of God.
Can the reader of Cyril’s second letter to Nestorius defend both
judgments?

In this hypothetical exchange only A adopts [`431`, Cyril II, union
and birth](../../sources/04-ephesus/case.json#L8-L15). A infers the title
from the letter. B first affirms the title directly (Δ₂) and then
adds a denial without withdrawing the affirmation (Δ₃). We start in
`python3.12 -B dialogue.py` with no commitments or readings.

```text
use none
A uses 431
B + theotokos(mary)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
B - theotokos(mary)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

| Explicit questions | A | B | Pool | Shared signs of the title |
| --- | --- | --- | --- | --- |
| Δ₂ | SUPPORTED | SUPPORTED | SUPPORTED | affirmation only |
| Δ₃ | SUPPORTED | BOTH | BOTH | affirmation only |

In Δ₂ the readers share a conclusion despite having no grant in common.
The [mapping](../../sources/README.md#where-the-interpretation-enters)
of `431` grants that Mary bore the child in his humanity and identifies
the child with the Word. In `sharedTitle A`, the rule `birth` lets A
attribute the child’s human birth to the Word. The rule `title` then
combines that inferred birth with the Word’s divinity, which the
mapping grants directly. `sharedTitle B` cites B’s own affirmation.
Counting the title itself as a direct grant of `431` would give the same
verdict but hide A’s argument.

In Δ₃, `retainedTitle` applies `preserveShared` to both proofs.
B’s denial reaches the pool through B alone. `stillSupported` uses
`privateToSpeaker` to rule out a denial at A. The interpreter also prints
judgments before commitments and when a clash appears. The table counts
only the six explicit questions.

### Who made the objection?

Exchanging A and B on the three lines that supply evidence leaves
the pool at BOTH in Δ₃. The speakers still share only the affirmation.
Yet the answer at A has changed from SUPPORTED to BOTH. The objection
now belongs to A, while B can defend the title from the letter alone.
Although the [mapping of Cyril’s letter](../../sources/04-ephesus/case.json#L8-L15)
denies that Mary gave divinity its beginning, the title depends on
whom she bore in the flesh. In either assignment only the reader without
the letter denies the title.

For any two-voice world, `VoiceExchange` in [Pooling.agda](../../agda/Pooling.agda)
exchanges the speakers’ entire stocks of books and local grants.
For a fixed signed question, `pooledSign` changes the supplier at
every leaf in either direction, even in a proof that draws on both
voices. For `shared` we simply exchange the two independent proofs.
Since this works for both signs, `pooledStatus` also preserves exclusions.
A denial after the exchange would give a denial before it, impossible
if the original verdict was SUPPORTED.

A private verdict follows its speaker to the new name (`named`).
Given both original verdicts, `fixed` shows that the answer at the
old name stays the same exactly when those verdicts agree. That is
why A’s answer conceals the exchange in Δ₂ and exposes it in Δ₃
(`fixedA`). The [Python check](../../tests/test_theorem_swap_voices.py)
compares the full sets of signed consequences, leaving open which
proof the interpreter displays. Could the full set of **shared**
conclusions do better than the verdict on the title?

### Who objects to the title?

If *Theotokos* meant that divinity took its beginning from Mary,
Cyril’s [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109)
would count against the title. On the reading in
[`431`, “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L8-L15),
the title identifies the person Mary bore. Two readers can therefore
accept both the title and Cyril’s qualification.

Give **both readers the same letter** so that each can make the
argument from birth and identity. Now any difference in what they
can defend must come from the objections we add. Both are hypothetical.
Neither occurs in the local excerpt, gloss, and mapping used here.
The [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
was not consulted. This session starts without books, commitments,
or readings.

```text
A uses 431
B uses 431
A - theotokos(mary)
B - theotokos(mary)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

Deleting either or both minus lines gives the other three trials.
The comparison column records **every** sign each reader can derive
independently. The pool instead admits premises from either reader.

| Objection retained | A | B | Common conclusions | Pooled title |
| --- | --- | --- | --- | --- |
| Neither | SUPPORTED | SUPPORTED | All 14 consequences of `431` | SUPPORTED |
| A alone | BOTH | SUPPORTED | The same 14 | BOTH |
| B alone | SUPPORTED | BOTH | The same 14 | BOTH |
| Both | BOTH | BOTH | Those 14 and `!theotokos(mary)` | BOTH |

The first three rows give the same common conclusions for a reason
that applies far beyond this letter. As long as one reader keeps the original commitments
alone, that reader sets an upper bound on what the two can share.
Every original proof survives at the other voice, so the bound is
attained. Even a further inference enabled by a lone objection could
add nothing to the comparison. The pool can detect that someone
objects here, though the middle rows show why it cannot name the
objector from the title verdict.

Fix any signed claim *p* that both speakers derive. Suppose we
can decide at each voice whether the opposite follows, with a
refutation of every proposed proof if it does not. These two decisions
give the four rows of [`SharedDisagreement.classify`](../../agda/Agreement.agda).
No general decision procedure for arbitrary grants is assumed.

The [meet of the private verdicts](KnowledgeOrder.md) tells us
whether the opposite is shared. How much else can we recover?
Consider **any function of the four possibilities**, and suppose
some context supports *p* and excludes its opposite. The function
gives the same result whenever two worlds share exactly the same
signed conclusions **if and only if it takes one value on the first
three rows**.

For necessity, `SharedDisagreement.necessary` duplicates the starting
context as we duplicated the letter. The first three rows then have
identical common conclusions. Starting with A’s proof in Δ₂,
`SharedDisagreement.cyril` supplies all four examples. Conversely,
only the fourth row shares the opposite, so that observation alone
settles any function constant on the first three.
`SharedDisagreement.sufficient` uses `VerdictMeet.shared-opposite`
for this direction without requiring a starting context.

Thus even the complete comparison cannot in general recover the
private pair (`SharedDisagreement.noRecovery`). This concerns which
signs follow, leaving aside proof identities and private citations.
Restricting the admissible worlds could change the answer. For example,
whole books alone exclude all three added objections to this title.
The [Python check](../../tests/test_theorem_shared_disagreement.py)
compares the four complete sets and the pooled verdicts.

## Can the final verdict tell us who spoke first?

Two readers agree that Mary is *Theotokos*, Mother of God. Can their
final answers tell us when each first had grounds to defend the title?
A alone adopts Cyril’s second letter to Nestorius
([`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15))
and infers the title from the Word’s human birth and divinity. B
affirms Mary’s title directly. We ask B about the title after
each grant, then reverse the order of the grants. Each hypothetical
exchange starts in a fresh `python3.12 -B dialogue.py` session without
documents, commitments, or readings.

```text
A uses 431
B ? theotokos(mary)
B + theotokos(mary)
B ? theotokos(mary)
```

| Order of the grants | B after one grant | B after both | A after both |
| --- | --- | --- | --- |
| Book first | OPEN | SUPPORTED | SUPPORTED |
| Commitment first (lines 1 and 3 exchanged) | SUPPORTED | SUPPORTED | SUPPORTED |

Whichever speaker goes first, the pool can already support the title
after one grant. If A goes first, the pool can use A’s identification
of Mary’s child with the Word to attribute the child’s human birth
to the Word (`birth`). His divinity completes the argument (`title`).
B still has no premises for either sign in this fragment.
Sharing the book (`use 431`) would give B that argument too and
erase the difference.

In these two exchanges B’s **first private answer** tells us who
spoke first. In
[AnswerHistory.separation](../../agda/Conversation.agda) the two scripts
put that question on the same turn and give it different certificates
from `ExtensionExchange` (`afterBook` or `afterCommit`). Why can we
lose that information even if we keep each speaker’s final grants
and every signed conclusion they support?

The agreement at the end holds for **any** starting world Γ and
two fixed speaker–grant pairs (s, g) and (t, h). Either grant can
be a book or a local commitment. Speakers or grants may coincide,
and either grant may already be present. The two orders give

```agda
first  = Extend (Extend Γ s g) t h
second = Extend (Extend Γ t h) s g
```

At each voice u, [ExtensionExchange.For.forward](../../agda/Conversation.agda)
and [ExtensionExchange.For.backward](../../agda/Conversation.agda)
keep every starting grant under two `old` constructors. Only the
new positions `old (new e)` and `new e` trade places, keeping the
evidence e that identifies the speaker. Thus each endpoint includes
all the grants of the other.

For a fixed signed question p and verdict v this gives a passage from
`Status (first u) p v` to `Status (second u) p v`
([ExtensionExchange.For.statusForward](../../agda/Conversation.agda))
and back ([ExtensionExchange.For.statusBackward](../../agda/Conversation.agda)).
The same holds in the pool (`pooledForward`, `pooledBackward`) because
each leaf keeps its supplier. We need a certificate at one end.
The verdict survives even when the proof terms or the histories differ.

Even B alone can produce different intermediate answers. With only
`B + theotokos(mary)` and `B - theotokos(mary)`, the first answer is
SUPPORTED or OPPOSED and the last is BOTH.

The argument requires both grants to survive. In Python each
`B uses` command **replaces** B’s supplementary list. With
`431` followed by [`Nestorius`, reply on the Marian title](../../sources/04-ephesus/case.json#L25-L35),
the last answer is OPEN. Reversing them gives SUPPORTED. The reply
supplies `christotokos(mary)` and leaves the required birth unproved.
These trials use the local mappings. The [linked letters](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted.

The [Python check](../../tests/test_theorem_commutation.py) compares
endpoint grants and signed closures for A, B, and the pool across all
36 ordered pairs drawn from either voice adopting `431`, affirming the
title, or denying it. It also checks the intermediate answers and the
replacement example. It runs with
`python3.12 -B -m unittest tests.test_theorem_commutation`.

### When is the earlier answer recoverable?

Would a list of the grants in order let us reconstruct B’s first
answer? Even a list with just one entry can leave us unsure whether
B had that premise when the question arose. This time B adopts
Cyril’s letter and merely reports the title (`~`) on a separate turn.
The report adds no premise. Each exchange starts without books,
commitments, or readings.

```text
B ~ theotokos(mary)
B ? theotokos(mary)
B uses 431
B ? theotokos(mary)
```

The first question still falls on turn two. With the report first,
B has mentioned the title but has no grounds for it. The answer is
OPEN. Exchanging the report and the adoption gives B the letter in
time to answer SUPPORTED. B can now attribute the child’s human birth
to the Word, whom the mapping identifies as God. The [editor’s decision](../../sources/README.md#where-the-interpretation-enters)
to reconstruct that argument leaves the title itself out of the
letter’s grants. Counting the report as assent would give B a direct
proof and conceal the difference.

By the last question B has the letter in either order and answers
SUPPORTED. With `Nestorius` in place of `431`, both orders give OPEN
twice. The reply supplies no proof of the Word’s human birth in this
fragment. The [independent check](../../tests/test_theorem_same_grants_different_history.py)
compares both speakers’ final grants and signed consequences in each pair.

With the reply, B’s final verdict agrees with the one B would have
given at the outset. Is that enough to settle the intervening answer
however long the exchange?

We fix one speaker and one signed question with certified answers in
an initial world and a reachable final world. We allow any script from that
start with the same final grants at each voice (inclusion both ways).
The question must fall between two complete stretches of script.
This excludes a question inside a supposition whose premises are
later discharged.

Under these conditions [AnswerHistory.criterion](../../agda/Conversation.agda)
says **all certified intermediate answers agree exactly when the
endpoint verdicts agree**. Each sign available at the start survives
to the question, and each available there survives to the end.
The final grant inclusions let us compare that end with the specified
one. If both endpoints agree on both signs, nothing in between can
change this answer, though other answers may change.

Conversely, if the endpoint verdicts differ, a report lets us exhibit
both answers. With the report before the question and the entire
script after it, the speaker answers from the initial grants. With
the script first and the report last, the speaker answers from the
final grants. Both histories end in the same world. In a historical
text the reader must first justify the distinction between reporting
and endorsing that `~` settles here by stipulation.

## Does the speaker endorse the quotation?

Who claims that the Son did not exist before he was begotten?
The [catalog](../../sources/catalog.json#L65-L77)
identifies *πρὶν γεννηθῆναι οὐκ ἦν* as the second proposition quoted
in the [Nicene anathemas](https://www.fourthcentury.com/urkunde-24/).
The excerpt omits the council’s condemnation of the words it quotes.
That frame accounts for the direct denial in `325`, Closing anathemas
§2. In Arius’s [letter to Eusebius](https://www.fourthcentury.com/urkunde-1/),
§4, the editor isolates begetting from several alternatives and reads
the close of the letter as Arius speaking for himself. Hence the affirmation
under `Arius` in the [case mapping](../../sources/01-nicaea/case.json).
The [attribution study](../research/attribution.md) gives both catalog
excerpts. The external editions were not consulted.

The same four words occur inside a rhetorical question in [Athanasius,
*Against the Arians* I.12, ed. William Bright](../../sources/_texts/first1k/tlg2035.tlg130.1st1K-grc1.xml#L584-L590).
On a tentative reading, the speaker asks who has ever seen light
without radiance. Extracting the clause would lose that challenge.
This parallel supplies no grant and establishes no line of borrowing.
The Greek above follows the catalog and matches the words in
[Open Greek and Latin’s First1KGreek](https://github.com/OpenGreekAndLatin/First1KGreek/blob/7e515cb79f2a3cab7ee9789c27ba7bd08ebb7888/data/tlg2035/tlg130/tlg2035.tlg130.1st1K-grc1.xml)
without surrounding punctuation ([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)).

What would change if a reader counted a quotation as assent as well
as recording the condemnation? This hypothetical trial starts in a fresh
`python3.12 -B dialogue.py` session without books, commitments, or readings.
Both readers are invented. B affirms the Son’s prior absence
(`priorabsence(word)`). A denies it. We vary only whether A then
reports the proposition (`~`) or endorses it (`+`). The trial isolates
the two signs from [case 01](../../sources/01-nicaea/dialogue.txt).

```text
B + priorabsence(word)
A - priorabsence(word)
A ~ priorabsence(word)
A&B ? priorabsence(word)
A ? priorabsence(word)
```

| Third line | Who affirms? | Who denies? | Pool | A |
| --- | --- | --- | --- | --- |
| Report (`~`) | B | A | BOTH | OPPOSED |
| Commitment (`+`) | A and B | A | BOTH | BOTH |

In [PriorAbsence.separation](../../agda/Attribution.agda),
the report leaves A’s grants intact. Taking the proposition as one’s
own uses `commit` (`adopt` takes a whole book). A retains the denial.
The proof that A lacks an affirmation in the first run separately
excludes a local grant and the letter. The denial alone could never
prove that absence, as the second run shows.

Could another pooled question expose the change?
[RepeatedGrant.sameVerdict](../../agda/Attribution.agda) covers any world,
speaker, and signed commitment already present **as a local grant at some
voice**. Every pooled proof survives the addition. In reverse, a proof
using the new grant can use the earlier supplier instead. Thus any two
certified pooled verdicts for the same signed question agree. Proof
labels can still reveal the supplier. Comparing separate conclusions
also detects the change here, since only in the second run do both
voices affirm. A private answer distinguishes these endpoints but
cannot tell a report from silence.

If B also merely reports (first line `B ~ priorabsence(word)`), the
two pooled answers become OPPOSED and BOTH. The [four trials](../../tests/test_theorem_quote_voice.py)
run with `python3.12 -B -m unittest tests.test_theorem_quote_voice`.

### Can the letter supply the affirmation on its own?

Can B affirm the Son’s prior absence on the strength of Arius’s letter
to Eusebius alone? As in case 01, B accepts the letter and A accepts
the Nicene creed with its anathemas. In a fresh session each reader
takes on all the mapped claims of that document.

```text
B uses Arius
A uses 325
A ~ priorabsence(word)
A&B ? priorabsence(word)
A ? priorabsence(word)
```

The pool answers BOTH and A answers OPPOSED. What if A endorses the
quoted proposition? In a second fresh session both answers are BOTH.

```text
B uses Arius
A uses 325
A + priorabsence(word)
A&B ? priorabsence(word)
A ? priorabsence(word)
```

Only then can each reader separately affirm prior absence. The trial
adds A’s assent while keeping the council’s condemnation in force.

[Documentary.documentarySeparation](../../agda/Attribution.agda) traces
the affirmation to B’s copy of the letter (`from-Arius-2`) and the denial
to A’s anathemas (`from-325-5`). Before commitment A has neither a local
affirmation nor access to B’s letter in a private proof. These exhaust
the ways to derive the affirmation in this fragment.

When B affirmed prior absence directly, we could replace A’s new
affirmation in any pooled proof with B’s earlier commitment
(`RepeatedGrant`). Here both initial grants are books. Can B’s
proof from the letter do the same work?

### When can every pooled proof go back?

Suppose two readers pool their premises. One reader makes a lasting
commitment to a signed claim p, an affirmation or a denial. Both keep
all earlier grants. When can we reconstruct every proof in the enlarged
pool using only the earlier evidence? [PriorDerivation.equivalence](../../agda/Attribution.agda)
gives the precise test. **Every later pooled proof can be carried
back exactly when the earlier pool already proves p.**

The new commitment itself gives a one-step proof of p. Any map
carrying all proofs back must handle that one, which gives
[PriorDerivation.necessary](../../agda/Attribution.agda). Conversely,
[PriorDerivation.backward](../../agda/Attribution.agda) uses `substitute`
to insert the earlier proof at every local leaf that uses the new grant,
even deep inside an argument for something else. Old local grants
keep their speakers and clauses keep their books, so every inference
can use the same rule. If either reader had already granted p
directly, that grant would suffice (`RepeatedGrant`).

In the letter trial, B accepts Arius’s letter to Eusebius (`Arius`),
which the editor reads as affirming that the Son did not exist before
he was begotten (`priorabsence(word)`). A accepts the Nicene condemnation
of that claim (`325`). What if A goes from reporting the claim to
endorsing it as well? [Documentary.backward](../../agda/Attribution.agda)
replaces A’s one-step proof in the pool with B’s proof from the letter.
[Documentary.replaceCommitment](../../agda/Attribution.agda) checks that
the result reduces to that very proof. In making the substitution
we changed both the kind of evidence and the speaker who supplied
it. What if we have to recover the grant itself, or show that A
could have made the argument alone?

* For **pooled grants**, [ReturnConditions.grantEquivalence](../../agda/Attribution.agda)
  shows that reverse inclusion holds exactly when some voice already
  has a local grant of p. Applying the inclusion to the new grant
  finds the supplier. Conversely, that supplier lets `RepeatedGrant.forget`
  replace the new grant. Here [Documentary.noReverseInclusion](../../agda/Attribution.agda)
  rules this out because neither book is a local affirmation.
* For **A’s private proofs**, [ReturnConditions.privateEquivalence](../../agda/Attribution.agda)
  requires exactly an earlier proof of p available to A. The same leaf
  substitution works within one voice, where B’s letter is unavailable.
  [Documentary.noPrivateBackward](../../agda/Attribution.agda) follows
  because A previously lacked a proof of the affirmation.

The two requirements can come apart in either direction. With
`B + priorabsence(word)` in place of `B uses Arius`, B supplies the
local grant while A still lacks a private proof. If instead the readers
exchange books, beginning with `B uses 325` and `A uses Arius`, A can
already prove the affirmation from the letter although neither reader
has granted it locally. A now answers SUPPORTED after either move.
The pool answers BOTH throughout these variations. Its verdict alone
cannot tell us whether A took the quoted words as a personal commitment.

Given the earlier pooled proof of p, [PriorDerivation.forwardStatus](../../agda/Attribution.agda)
and [PriorDerivation.backwardStatus](../../agda/Attribution.agda)
carry a certificate for any fixed signed question q either way.
This covers SUPPORTED, OPPOSED, OPEN, and BOTH, even when q differs
from p. If the two endpoints have independently constructed
certificates, [PriorDerivation.sameVerdict](../../agda/Attribution.agda)
brings the later one back and applies [status-unique](../../agda/StatusLaws.agda)
in the earlier pool. Their verdicts agree even if their proofs
cite different speakers.

For example, [Documentary.letterVerdict](../../agda/Attribution.agda)
uses the letter to fix the pooled verdict on prior absence at BOTH.
With B’s `Arius` and A’s `325` still in force, these further questions
can follow either A’s report or A’s commitment. They give SUPPORTED,
OPPOSED, and OPEN respectively.

```text
A&B ? beforeages(word)
A&B ? created(word)
A&B ? theotokos(mary)
```

The [Python regression](../../tests/test_theorem_quote_voice.py) finds
the same seven pooled signs in the two documentary trials. The five
claims of `325` and three of `Arius` overlap on `begotten(word,father)`.
Even after A assents, the pooled explanation still cites Arius for
the affirmation. The [interpreter](../../casaubon/dialogue.py#L116-L135)
considers books before local grants and keeps the first proof it finds.
Here even the citation conceals the change in what the readers share.

Replace `B uses Arius` with `B ~ priorabsence(word)` to keep B
in the conversation without the letter. A’s report now leaves
the pool OPPOSED and A’s commitment makes it BOTH. We get the
same answers with `B uses none`, where B makes no report either.
With only `325` in the pool, [WithoutLetter.noBackward](../../agda/Attribution.agda)
rules out a map carrying all proofs back. There is nowhere to send
A’s new proof, since neither a local affirmation nor the letter was
available. The Nicene denial survives both moves.

### What if neither reader can supply the proof alone?

Can a reader’s assent leave every pooled verdict unchanged even when
the earlier proof needed both readers? In this hypothetical variation
on [case 10](../../sources/10-premises/dialogue.txt),
A grants the human birth of Mary’s child. B affirms the Word’s divinity
and identifies the child with the Word. Together these three grants
(Γ₃) let the readers infer Mary’s title *Theotokos*. We vary whether A
reports the title or affirms it. Each `python3.12 -B dialogue.py`
session starts without books, grants, or readings.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A ~ theotokos(mary)
A&B ? theotokos(mary)
A ? theotokos(mary)
```

The pool supports the title while A leaves it OPEN. When A affirms
the title instead of reporting it in a second fresh session, A also
answers SUPPORTED.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A + theotokos(mary)
A&B ? theotokos(mary)
A ? theotokos(mary)
```

[Distributed.titleVerdict](../../agda/Attribution.agda) uses the earlier
joint argument to fix the pooled answer at SUPPORTED. Both pools contain
exactly the three starting signs, the Word’s human birth, and the title.
Since A alone supplies the child’s birth, B still lacks a proof of the
title. Neither reader initially granted the title, which rules out
reverse inclusion ([Distributed.noReverseInclusion](../../agda/Attribution.agda)).
A’s own lack of a prior proof rules out backward private transport
([Distributed.noPrivateBackward](../../agda/Attribution.agda)).

Here the pooled explanation does reveal A’s assent. Since local grants
enter before any inference runs, the display cites A’s commitment on
turn four in place of the inference by `title`. Both proofs remain available
in Agda and have distinct last steps. Under substitution the commitment
expands to the original joint argument
([Distributed.replaceCommitment](../../agda/Attribution.agda)).
[Distributed.collapse](../../agda/Attribution.agda) shows that substitution
takes both to the same earlier proof. The backward map can erase provenance.

A second pair of runs replaces the title on line four alone with
`born(word,mary,human)`, again comparing `~` and `+`. The five signs
remain the same. A still lacks divinity and leaves the title OPEN.
The pooled explanation now ends in `title` in both runs. Only by following
its birth premise can we see A’s commitment replace the joint inference.
[Distributed.titleAfterBirth](../../agda/Attribution.agda) applies the
verdict theorem to the title using the earlier proof of the Word’s birth.
[Distributed.nested](../../agda/Attribution.agda) checks the change
inside the proof. Under `rule-title`, A’s new birth leaf expands to
`rule-birth` using B’s identification and A’s account of the child’s birth.

The force of the identification becomes clear if line three drops out
of the two title trials. The [personal reading of Cyril’s argument](../../sources/10-premises/README.md)
requires a reason to attribute this child’s birth to the Word. With
only the child’s birth and the Word’s divinity, the report leaves the
title OPEN in this fragment. The commitment makes it SUPPORTED without
establishing the Word’s birth. [WithoutIdentity.noBackward](../../agda/Attribution.agda)
applies necessity to [the missing premise](../../agda/Pooling.agda).
Any backward map would turn A’s new assent into the very proof excluded
by `TitleObservations.NoIdentity.lost`. Reading the title itself as a
starting grant would bypass the disputed identification and conceal
the difference between the two arguments.

## Can B try both sides without keeping either?

If A accepts Cyril’s second letter to Nestorius, can B try affirming
and denying Mary’s title *Theotokos*, Mother of God, and still leave
the question open? In this hypothetical trial A alone adopts
[`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The local mapping identifies Mary’s child with the Word. A can thus
attribute the child’s human birth to the Word and infer the title
from that birth and the Word’s divinity. The [external edition](https://www.papalencyclicals.net/councils/ecum03.htm)
was not consulted.

This session starts in `python3.12 -B dialogue.py` without grants or
readings. Each `push` opens a supposition and `pop` restores the
premises available when it opened. B tries the denial inside the
supposition that Mary bears the title.

```text
B ? theotokos(mary)
A uses 431
push
B + theotokos(mary)
B ? theotokos(mary)
push
B - theotokos(mary)
B ? theotokos(mary)
pop
B ? theotokos(mary)
pop
B ? theotokos(mary)
A&B ? theotokos(mary)
B + theotokos(mary)
B ? theotokos(mary)
```

B’s explicit answers through the second `pop` are OPEN, SUPPORTED,
BOTH, SUPPORTED, and OPEN. The inner discharge removes the denial and
leaves the affirmation. The outer discharge removes that too. The pool
already supports the title through A alone. Only the last commitment
gives B lasting support.

What if the readers share the book? Replacing line two with `use 431`
followed by `A uses none` declares A for the pooled question without
adding a private book. B now answers SUPPORTED after the outer discharge
because both readers can use Cyril’s premises.

B can try both sides because the only lasting change before the
second `pop` belongs to A. This is the simplest case of a general
question. When can a speaker take **every** final proof back to the
start? We can begin with speakers who make no lasting change of
their own, then consider commitments, and finally whole books.

For any script from world Γ to world Δ (`Script Γ Δ`) and any
speaker t, `PrivatePath.Avoids` requires
every permanent `commit` and `adopt` in both parts of any sequence
to belong to someone else. Reports, answers, and joint queries are
unrestricted. So is the interior of a completed `within` block,
as in [PrivatePath.trial](../../agda/Conversation.agda).

The script keeps t’s original grants, and `privateToSpeaker` can
strip away other speakers’ additions in reverse order. Hence for
any fixed signed p and verdict v, [PrivatePath.forward](../../agda/Conversation.agda)
carries `Status (Γ t) p v` to `Status (Δ t) p v` and
[PrivatePath.backward](../../agda/Conversation.agda) carries it back.
For OPEN the two maps let us exclude proofs of both affirmation
and denial at either endpoint if we can exclude them at the other.

Avoidance is sufficient even when intermediate answers differ,
but it also excludes harmless repetitions. The last `B +` shows
why we still need some restriction. In `PrivatePath.boundary` it
takes us from Δ₁, where only A has the letter, to Δ₂, where B also
has a lasting affirmation. Since B lacked a title proof in Δ₁,
[PrivatePath.noReturn](../../agda/Conversation.agda) rules out taking
all B’s proofs back there. The [Python test](../../tests/test_theorem_private_path.py)
checks the seven query contexts and repeats the change with just
B’s question, affirmation, and question in an empty session. It runs
with `python3.12 -B -m unittest tests.test_theorem_private_path`.

### What does B add by affirming Cyril’s conclusion?

Cyril discusses Mary’s title, yet the [editorial reading of his letter](../../sources/README.md#where-the-interpretation-enters)
deliberately leaves *Theotokos* out of the grants. If B accepts the
letter and then affirms the title, the record gains a premise. Does
anything new follow from it?

In this fresh hypothetical session B alone takes `431`. There are no
initial grants or readings.

```text
B uses 431
B ? theotokos(mary)
B + theotokos(mary)
B ? theotokos(mary)
push
B - theotokos(mary)
B ? theotokos(mary)
push
B uses 681
pop
pop
B ? theotokos(mary)
B + theotokos(mary)
B ? theotokos(mary)
```

At the first question B infers the Word’s human birth from the
child’s identity and birth, then the title from that birth and
divinity ([PriorPath.inferred](../../agda/Conversation.agda)).
There is as yet no local title grant ([PriorPath.noLocal](../../agda/Conversation.agda)).
At turn 3 the interpreter replaces the citation of `title` with B’s
own affirmation, leaving all fourteen signed consequences intact.

The temporary denial gives BOTH. Closing the inner block restores
B’s letter with the denial still in force. Only the outer discharge
restores unopposed assent. At turn 13 B can cite the earlier grant
([PriorPath.repeated](../../agda/Conversation.agda)). Repetition moves
the citation to turn 13 without changing the fourteen signs.

Why distinguish the two affirmations? At turn 3 we can replace a
use of B’s new premise by Cyril’s argument ([TitlePath.firstBack](../../agda/Conversation.agda)),
but a map taking every grant back would need an earlier local
affirmation ([TitlePath.noInclusion](../../agda/Conversation.agda)).
Only at turn 13 can [TitlePath.repeatInclusion](../../agda/Conversation.agda)
send one occurrence of the grant back to another.

What if the move to be undone is B’s original choice of the letter?
With the same empty start the difference appears in three turns.

```text
B ? theotokos(mary)
B uses 431
B ? theotokos(mary)
```

The first answer is OPEN in the empty fragment. The second is SUPPORTED
because the book supplies the grounds for the inference. Transporting
that inference back would give B a proof of the title in the empty
fragment, which [TitlePath.freshBook](../../agda/Conversation.agda)
shows is impossible.

The choice of letter also determines what B adds by assenting.
Replacing the opening move of the fourteen-turn trial with
`B uses Nestorius` leaves the first question OPEN, so that B’s
affirmation at turn 3 changes the verdict to SUPPORTED.
The [reply on impassibility and the Marian title](../../sources/04-ephesus/case.json#L26-L35)
supplies *Christotokos* and the Word’s divinity. It supplies neither
the missing human birth of the Word nor a denial of *Theotokos*.
The affirmation adds exactly the title to the four signed consequences
of this reading. Counting a preference for *Christotokos* as a denial
would instead give OPPOSED followed by BOTH. Both trials keep the
[local readings of the letters](../../sources/04-ephesus/README.md) fixed.

The [pooled theorem](#when-can-every-pooled-proof-go-back) allows A
to supply an argument B lacks. For B to recover a private proof,
the earlier argument must be B’s own. Suppose only other speakers
adopt books permanently ([PriorPath.OtherBooks](../../agda/Conversation.agda)).
Then every final private proof goes back to the start exactly when
**B could already prove each lasting commitment immediately before
making it** ([PriorPath.Ready](../../agda/Conversation.agda)).

This works for any fixed speaker. Other voices can commit freely.
Each part of a sequence starts from the world reached so far.
Reports, questions, and completed suppositions leave that world
intact. Even B’s adoption of `681` in [PriorPath.example](../../agda/Conversation.agda)
falls inside a supposition. Agda accumulates books while Python
replaces the supplementary selection, but both restore the earlier
context on discharge. A permanent Python replacement falls outside
this law.

Why does a condition on the endpoints constrain every lasting
commitment? Take the direct proof available just after the commitment.
[PriorPath.necessary](../../agda/Conversation.agda) carries it to the
end, uses the assumed reverse map to reach the start, then follows
the script up to the moment before the commitment. Agreement on a
few selected questions would give no such map.

Conversely, [PriorPath.back](../../agda/Conversation.agda) undoes
the commitments in reverse order, substituting the earlier proof
for each new grant and keeping old grants and books. The last
affirmation can thus use the first, which can use Cyril’s argument.
[PriorPath.forwardStatus](../../agda/Conversation.agda) and
[PriorPath.backwardStatus](../../agda/Conversation.agda) carry whole
verdict certificates between the endpoints.

Because `Attribution` already imports `Conversation`, the proof takes
[Attribution.substitute](../../agda/Attribution.agda) as an argument.
In a module importing both, the following application recovers the
earlier proof from the last local grant.

```agda
open import Councils
open import Base using (_≡_; refl)
open import Conversation
open import KnowledgeOrder using (Transport)
import Attribution
open PriorPath

reverseExample : Transport (twice B) (letter B)
reverseExample = back Attribution.substitute B example readyExample

collapse : reverseExample (given (new refl)) ≡ inferred
collapse = refl
```

### Who repeats the premise?

In Cyril’s argument, the birth of Mary’s child can establish the
Word’s human birth only if the reader accepts the identification of
the two. The [mapping of `431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
supplies both premises together. Suppose instead that A supplies the
birth and B accepts the identification and the Word’s divinity, as in
[the earlier trial](#try-the-strict-inclusion). Whose assent would let
B complete the argument alone?

This variation starts without books, commitments, or readings. It keeps
the three premises in force and repeats the first after B has spoken.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A + born(child,mary,human)
A ? theotokos(mary)
B ? theotokos(mary)
A&B ? theotokos(mary)
```

Deleting turn 4 leaves both private answers OPEN and the pool SUPPORTED.
With the repetition, the pooled proof cites turn 4 in place of turn 1,
but the same three answers stand. Changing just the speaker on turn 4
to B also leaves the pool SUPPORTED. This time B can supply every leaf
of the argument. [GrantContraction.privateTitle](../../agda/Conversation.agda)
gives that proof, and [GrantContraction.noReturn](../../agda/Conversation.agda)
shows why it cannot go back to B’s earlier context. If B merely reported
the identification, even adding the birth to B’s grants would leave
the title OPEN in this fragment. The trial changes who accepts a premise
while keeping the [local reading](../../sources/04-ephesus/README.md) fixed.
The [edition](https://www.papalencyclicals.net/councils/ecum03.htm) was
not consulted.

A’s private answer is already covered by `PriorPath`. For every
speaker **and** the pool we can say more. In any world Γ, let s
repeat a grant g already held by s, whether a book or a commitment
of either sign. Every old occurrence survives, and the new one can
be replaced by an earlier occurrence **at the same voice**.
[Attribution.RepeatedGrant](../../agda/Attribution.agda) needs only
a supplier somewhere in the pool. B’s new argument shows why that
weaker condition cannot protect private answers.

Keeping the supplier at each leaf carries any given verdict
certificate for a fixed signed question both ways, for any speaker
([GrantContraction.For.speakerForward](../../agda/Conversation.agda),
[GrantContraction.For.speakerBackward](../../agda/Conversation.agda))
and for the pool ([GrantContraction.For.poolForward](../../agda/Conversation.agda),
[GrantContraction.For.poolBackward](../../agda/Conversation.agda)).
This assumes no decision procedure for arbitrary worlds.

For two successive commitments by s to the same signed claim,
[GrantContraction.Commit.distinct](../../agda/Conversation.agda)
distinguishes the two direct proofs in the final world.
[GrantContraction.Commit.merged](../../agda/Conversation.agda) shows
that sending them back gives the same proof. The [Python check](../../tests/test_theorem_script_idempotent.py)
compares signed closures and tracks the selected birth citation.
Repetition accounts for the new citation here. But could a speaker
accept a book for the first time and still have had an argument for
everything it says?

### What does Cyril’s confession add after Leo?

In [Anathema 12](../../sources/catalog.json#L126-L140), Cyril repeats
*σαρκὶ* after each of two participles, *παθόντα* and *ἐσταυρωμένον*.
The confession concerns both suffering and crucifixion. A reader who
already attributes human suffering to the Word might still hesitate
over the second event. What matters for that reader is the direction
of the inference. Crucifixion entails suffering in this fragment.
Suffering alone leaves crucifixion undecided.

The [mapping of the two passages](../../sources/04-ephesus/case.json#L51-L69)
takes *σαρκὶ* to specify the human respect in both clauses. For Leo’s
[Letter 28, V, opening paragraph](../../sources/catalog.json#L142-L155),
it accepts the attribution in *crucifixus dicitur*, identifies the Son
with the Word, and draws the human qualification from the contrast
described in the [source note](../../sources/04-ephesus/README.md#god-suffered).
On this reading a reader of Leo already has the stronger premise.
The comparison uses the local catalog and note. The linked
[Greek](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
and [Latin](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
editions were not consulted.

In a fresh dialogue without grants or readings, B keeps Leo when
adding Cyril by naming both documents in the second selection.

```text
B uses Leo28
B ? suffered(word,human)
B uses Leo28 Cyril12
B ? suffered(word,human)
```

Both answers are SUPPORTED, and both signed closures contain exactly
`crucified(word,human)` and `suffered(word,human)`. Yet the first
answer cites Leo through `cross`, while the second cites Cyril directly.
The interpreter records the direct grants before trying any rules.
Writing just `B uses Cyril12` would give the same second answer while
removing Leo. Python replaces the supplementary selection on each
`uses` turn. Agda’s `adopt` retains every earlier grant.

[Letters.replace-book](../../agda/KnowledgeOrder.agda) supplies a
proof from Leo for each of Cyril’s clauses. Although B has never
adopted Cyril’s book before ([FactPath.noCyril](../../agda/Conversation.agda)),
[FactPath.afterLeo](../../agda/Conversation.agda) can use these proofs
to replace every appeal to it. Consequently
[FactPath.letterStatus](../../agda/Conversation.agda) carries every
private verdict certificate both ways.

This gives one test for **any script and any fixed speaker**.
Every final private derivation goes back to the start exactly when
the speaker could already derive **each sign supplied by each
lasting move of their own**, immediately before making it.
[FactPath.Ready](../../agda/Conversation.agda) uses
[Semantics.Fact](../../agda/KnowledgeOrder.agda) to count one sign
for a commitment and every mapped clause for a book, including
denials. Reports, answers, joint demonstrations, and completed
suppositions supply nothing at their endpoints.

For a commitment this is the prior proof test
([FactPath.commitment](../../agda/Conversation.agda)). When only
other speakers adopt books, [FactPath.fromPrior](../../agda/Conversation.agda)
and [FactPath.toPrior](../../agda/Conversation.agda) give the equivalence
with `PriorPath.Ready` for the whole script. For the speaker’s own
book, [FactPath.adoption](../../agda/Conversation.agda) lets us use
a reverse map on private proofs across that step instead of listing
the clauses again. Such a map recovers each clause from its direct
proof. Conversely, the earlier clause proofs can replace every appeal
to the book. Leo lets B do this for Cyril’s confession. No such map
could undo the first acquisition of `431` in an empty dialogue.

The necessity argument for commitments now applies to each clause.
[FactPath.necessary](../../agda/Conversation.agda) carries its direct
proof to the end, back to the start, and forward to just before the
move. For the converse, consider any assignment that accepts the
earlier grants and respects the rules. It must accept every sign
already derivable, so it also accepts the new clauses. The rules
stay fixed. In particular, the earlier derivations themselves form
such an assignment, the least model. Every later proof across this
step therefore has an earlier proof. [FactPath.back](../../agda/Conversation.agda)
composes these maps in reverse order, giving the two directions
needed for [FactPath.forwardStatus](../../agda/Conversation.agda)
and [FactPath.backwardStatus](../../agda/Conversation.agda).

The second participle makes the limit concrete. If B begins with only
`B + suffered(word,human)`, adopting `Cyril12` leaves suffering SUPPORTED
but takes crucifixion from OPEN to SUPPORTED.
[FactPath.noReturn](../../agda/Conversation.agda) rules out reverse
transport for that adoption. If *dicitur* merely reports another’s
words, even Leo’s crucifixion premise disappears and Cyril supplies
both signs anew. Neither reading supplies a denial of divine suffering.
The change of citation in the original trial thus depends on what the
reader accepts from Leo. A citation can also change for the simpler
reason that another speaker has intervened.

## Does a new turn number change the proof?

If B adopts Cyril’s second letter to Nestorius, whose account of the
birth appears in A’s argument for calling Mary *Theotokos*?
In these hypothetical sessions A supplies all three premises
of the [title argument](../../sources/04-ephesus/README.md). Each starts
in `python3.12 -B dialogue.py` without books, commitments, or readings.

```text
A + born(child,mary,human)
A + sameperson(child,word)
A + god(word)
A ? theotokos(mary)
```

```text
B uses 431
A + born(child,mary,human)
B + theotokos(mary)
A + sameperson(child,word)
A + god(word)
A ? theotokos(mary)
```

Both replies are SUPPORTED. Under `title`, the `birth` rule cites the
identity and then the child’s birth. The other branch cites divinity.
In that proof order A’s turns **2, 1, 3** become **4, 2, 5**. Even a
single offset would give the wrong answer. A’s five signed consequences
stay fixed. Neither B’s book nor B’s direct affirmation supplies a leaf.

[PrivatePath](#can-b-try-both-sides-without-keeping-either) already handles
a bystander’s endpoint verdict. Here A also speaks between B’s moves.
Exchanging two grants preserves availability, but what identifies the
same occurrence throughout a longer exchange?

### Which numbers can disappear?

Which turns can we omit when comparing two proofs by the same speaker?
For a fixed signed question, `Trace xs` records one grant per turn
before the question. The list xs contains only grants the speaker
can use. A `see` adds a grant to that list.
An `other` records another voice’s private grant and leaves xs alone.
Two traces with the same list xs allow arbitrary insertions, deletions, and
reordering of those hidden turns. Shared books count as visible.
A prefix ending at each corresponding question gives the same argument.

A leaf in `At` points to a visible grant by counting past both kinds of
turn. [Renumber.project](../../agda/Conversation.agda) replaces each
pointer by its position among visible grants. It retains the signed
claim, documentary clause, rule, and order of premises. Even two grants
of the same sign have distinct positions. `Related` means equality of
these projected derivations. The speaker is fixed throughout.

`rank` finds a grant’s position among visible grants and `locate`
finds the corresponding turn in the full exchange. Since the two
operations are inverse, we can follow a leaf through its visible
position to the corresponding global turn in either trace.
Why does this suffice for nested proofs? `Triangle.lift` proves a more
general fact. Whenever two successive maps of grants agree pointwise
with a direct map, the two transports of **any derivation** equal the
direct transport. Each leaf uses the assumed equality. Each inference
uses the equalities for all its premises.

Thus [Renumber.invariant](../../agda/Conversation.agda) identifies the
projection after renumbering with the original projection.
[Renumber.example](../../agda/Conversation.agda) checks the two explicit
trees above. For independently certified answers, [Renumber.sameVerdict](../../agda/Conversation.agda)
uses transport both ways and verdict uniqueness. Here only the verdicts
must agree. The proofs may differ.

### What if A can use the letter?

Changing only `B uses 431` to `use 431` deliberately shares the book.
A still gets SUPPORTED, now with all three leaves from
[`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The interpreter considers documents before local commitments. These are
different grounds even though A’s own lines have identical numbers.
Deleting B’s affirmation on both sides preserves this difference alone.
Deleting any one of A’s three premises as well changes the private
answer to OPEN while the shared book still suffices.

Deleting all four commitments leaves `B uses 431` followed by
`A ? theotokos(mary)`, against `use 431` followed by that question.
The first answer is OPEN in this fragment and the second SUPPORTED.
Deleting the book move on both sides leaves OPEN twice. Deleting the
question removes the observation. [Renumber.sharing](../../agda/Conversation.agda)
rules out sending every proof from the shared context back to the
private one. The query still concerns A alone. No pooling occurs.

The local reading identifies Mary’s child with the Word. Treating that
identity as a report would break the birth inference from the other two
premises alone. Moving the citation leaves the reading fixed and gives
no reason to choose it over that alternative. The
[external edition](https://www.papalencyclicals.net/councils/ecum03.htm)
was not consulted.

The [regression](../../tests/test_foundations_renumber.py) runs with
`python3.12 -B -m unittest tests.test_foundations_renumber`. It also
checks both signs after repeated assent. Python keeps the latest local
origin for a repeated sign. The [transcript comparison](../dialogue-diff/README.md)
ignores local turn numbers altogether, a coarser observation than visible
position. Agda models cumulative grant occurrences. It does not verify
Python’s choice among proofs, classify commands as private, or cover
document replacement, changing readings, or scope restoration in this model.

## When does a forward round justify a backward proof?

In the [catalog entry for `431`, Cyril’s second letter, closing
explanation of Theotokos](../../sources/catalog.json#L95-L109),
τὴν ἀρχὴν τοῦ εἶναι grounds just one denial, `!originates(mary,divine)`.
It counts against taking Mary’s title to mean that she gave divinity
its beginning. On the [personal reading](../studies/04-ephesus.md),
what matters is whom she bore. How many steps separate that reading
of [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15)
from the title? The calculation presupposes the editorial choice.
It uses the local excerpt, gloss, and mapping. The [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
was not consulted.

In the [original exchange](../../sources/04-ephesus/dialogue.txt#L2-L10),
C, the reader of Cyril’s letter, first tries `birth`, the rule that
attributes the child’s human birth to the Word. Keeping only lines
2 and 10 still gives SUPPORTED in a fresh session without books,
commitments, or readings. The speaker can skip asking about the birth.
Can the proof skip it too?

```text
C uses 431
C by title
```

The session uses the whole book. To isolate the argument,
[Recovery.Marian](../../agda/Recovery.agda) takes the first five
`431` clauses and the [birth and title rules](../../casaubon/corpus.py#L68-L77).
In each round a rule may use only what was available at the end
of the previous round.

| Round | Newly available signs |
| --- | --- |
| 0 | `sameperson(child,word)`, `god(word)`, `born(child,mary,human)`, `!born(word,mary,divine)`, `!originates(mary,divine)` |
| 1 | `born(word,mary,human)` |
| 2 | `theotokos(mary)` |

Divinity is available from the start, but `title` must wait for
`birth`. Using its result in the same round would put the title one
round too early. `tooEarly` excludes round one in this fragment.
At round two we can trace the title back through the rules to the
clauses. Mapped into [Councils](../../agda/Councils.agda), this tree
reduces to the positive proof of [answer 29](../../agda/Sessions.agda#L394-L405)
(`agrees`). The generated answer separately excludes a derivation
of the opposite. Neither signed denial in round zero does that work.

If the editor withholds the identity, the two remaining affirmative
premises alone leave the question OPEN. The same deletion explains
the failed pool in [the three-row trial](#which-questions-recover-the-pooled-proof).
A direct grant of the Word’s human birth moves the inference to round
one given divinity. A grant of the title itself, as under `1994`, puts
it in round zero. These are different grounds for the same answer.

### Why does the bound work for every finite body?

The title takes two rounds because the longest branch of its proof
contains two inferences. That number is the **depth** of the proof.
[Closure.Horn](../../agda/Closure.agda)
gives finite proof trees and a criterion for distributing closure
over document unions. [KnowledgeOrder.Semantics](../../agda/KnowledgeOrder.agda)
characterizes derivability by truth in all models. To tell **when**
a claim becomes available, [Rounds](../../agda/Recovery.agda) relates
those same Horn trees to simultaneous rounds.

Fix the grants, their selection, and the rules. Each rule goes from
a finite list of specific claims (its body) to a specific conclusion
(its head). In these positive ground rules, affirmations and denials
count as independent atoms. Neither the atoms nor the rules need be
enumerable. Round zero contains the selected facts. Each new round
retains earlier signs and applies the rules to the previous round.

**A sign belongs to round *n* exactly when it has a proof of depth
at most *n*.** Going from tree to rounds, `forward` uses the depth bound
at each premise, letting a leaf wait for the other branches.
Thus `schedule` puts any finite tree in the round given by its depth.
Going back, `backward` drops waiting steps and builds each rule node
from the proofs of its premises. Its depth is one plus their maximum
depth, taking the empty maximum as zero. The lemmas `branch` and `bound` pass between
the bound on the whole tree and the bounds on its branches.

Round one shows why a missing sign may yet appear. Once every sign
in the next round already belongs to this one, `stable` puts every
finite tree here. Induction applies that inclusion at each rule node.

In the hypothetical `Cycle`, only a denial is granted and the sole
rule requires the very affirmation it concludes. Round zero already
absorbs its successor. `noTree` and `noRound` exclude the affirmation
at every depth. This example changes no registered rule.

The [regression](../../tests/test_foundations_certificates.py) computes
simultaneous rounds to the first unchanged stage. Across 150 replayed
judgments the two certificate roots per question give 97 direct proofs,
25 of depth one, three of depth two, and 175 absences. All three
depth-two proofs establish the title. Answer 29 uses the letter.
Answers 93 and 95 [pool the speakers’ grants](../../sources/10-premises/dialogue.txt#L8-L13).
A’s denial changes SUPPORTED to BOTH while the affirmative tree
keeps its depth. Each **selected proof** attains the first round in
which its sign is available. This optimality is a finding about the
emitted roots. The theorem guarantees a proof within the bound without
prescribing which proof a search procedure will select.

What might a depth of zero conceal? In the [`1994` declaration, Union
and Marian titles](../../sources/04-ephesus/case.json#L37-L49), the
editor records together the title, the Word’s human birth, and his
divinity. The [mapping for `553`](../../sources/06-one-nature/case.json#L12-L34)
distributes them across the anathemas. Anathema 6 supplies the title
directly, but a reader can also join the birth in 2–3 to the divinity
in 10. Reading the title solely as an inference would obscure the
independent force the mapping gives to Anathema 6. Only the local
mappings were consulted for this comparison.

[Answer 35](../../agda/Sessions.agda#L492-L514) cites the declaration
and [answer 60](../../agda/Sessions.agda#L796-L804) cites Anathema 6.
In each unchanged context, [`Recovery.TitleAlternatives`](../../agda/Recovery.agda)
applies `rule-title` to the birth and divinity grants. Since this
proof ends in a rule application where the emitted proof cites a
clause, Agda can distinguish the two proofs of the same affirmation.
The inference has depth one even though the title was available
before the interpreter visited any rule.

### Why can one scan do the work of two rounds?

Cyril’s argument for Mary’s title has two inferences even though
[Python](../../casaubon/dialogue.py#L112-L135) finds the title on its
first pass. When the interpreter reaches `title`, it can already use
the human birth of the Word established earlier in that pass. Reversing
the two rules makes `title` wait until the next pass. In either order
the proof must still account for the identification of the child with
the Word. Finding the title sooner gives no reason to read it as a
direct grant of Cyril’s closing explanation.

Starting with the first five clauses of `431`, the [scan regression](../../tests/test_foundations_certificates.py)
records each addition in the interpreter. Both orders finish with the
same seven signs, including both denials. Each takes one further scan
without additions to detect that it has finished. Omitting `title`
altogether also gives an unchanged scan, this time with only six signs.
The difference explains why a stopping test needs a guarantee about
which rules the interpreter has visited.

A scan can cross several depths because each visit to a rule uses
all the signs available **at that moment**. It keeps those signs
and adds the conclusion if all the premises hold. For any finite
ordered list of rules, [Recovery.Rounds](../../agda/Recovery.agda)
separates two guarantees.

Whatever the list omits, every discovery has a proof. At each visit
`visitProof` builds a tree from the available proofs of the premises,
so `fromScan` works even after a partial scan. In the Marian example
`scanAgrees` and `reverseAgrees` recover the very proof emitted for
answer 29, while `reverseTooEarly` excludes the title after one
reverse pass.

A **complete** list visits every rule at least once. This guarantees
that a scan finds at least what a simultaneous round would find.
Each starting premise survives until its rule is visited and each
new conclusion survives to the end (`completeScan`). Repeating
this argument puts every sign from round *n* within reach by scan
*n* (`byScan`).

There is a common deadline even when the grants cannot be enumerated.
For a covering list of length *m*, `finiteRound` places every provable
sign in round *m*. To see why, consider a branch on which the same rule
occurs twice. The lower application already proves the head needed at
the upper one, so its subtree can replace the whole intervening argument.
The proof reserves a list position on descent and returns to the earlier
application if that position recurs. Sibling branches can use the same
positions independently. This bounds the required depth by the list
length without bounding the number of leaves.

Consequently `eventual` gives both inclusions between rounds and scans
at every stage from *m* onward. Both then contain exactly the signed
closure. An unchanged complete scan can certify this sooner, since
`scanStable` puts every finite proof in any such state containing the
grants. These guarantees concern conclusions. For Mary’s title the
two orders even gave the same proof.

### Whose testimony explains the answer?

Two letters offer different grounds for saying that the Word suffered
in his humanity. In the [Latin excerpt from Leo’s Letter 28 to Flavian,
V, opening paragraph](../../sources/catalog.json#L141-L155),
*Filius Dei crucifixus dicitur* means, in the catalog gloss,
“the Son of God is said to have been crucified”. If *dicitur* merely
reports what others say, Leo’s fragment alone leaves the question
OPEN. The [local reading of `Leo28`](../../sources/04-ephesus/README.md#god-suffered)
accepts the attribution, identifies the Son with the Word, and takes
the human respect from the accompanying contrast. The editor grants
only crucifixion, from which `cross` infers suffering.

Cyril’s second letter to Nestorius supplies a different argument.
The [mapping for `431`](../../sources/04-ephesus/case.json#L8-L19)
identifies Mary’s child with the Word in the account of union and birth.
From §2 it takes the child’s human suffering. The rule `passion` changes
the name of the sufferer while preserving the respect in which he
suffers. Thus the same mapping can deny divine suffering without
opposing the answer about human suffering. These readings use the local
notes and catalog. Neither the [council text](https://www.papalencyclicals.net/councils/ecum03.htm)
nor the [Latin edition](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
was consulted.

In this constructed exchange each speaker begins without books,
commitments, or readings. The last question pools the premises of the
two letters, bringing Leo’s later testimony into the comparison.

```text
A uses 431
B uses Leo28
A ? suffered(word,human)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

All three answers are SUPPORTED. The pool cites only Cyril, even
if we omit the two private questions. Both rules have their premises
at the outset, and the interpreter keeps the first proof it finds.
Exchanging just `passion` and `cross` among the 61 rules gives Leo
sole credit without changing any of the pool’s 15 signed consequences
or either reader’s private argument. The order of discovery cannot
tell us whether Leo endorsed the attribution.

Adding Cyril’s separate confession, `Cyril12`, settles the question
before either rule runs. Its direct grant of human suffering takes
precedence over both inferences. Knowing [which sets of grants
suffice](../research/hidden-bridges.md) identifies the available arguments,
and `eventual` tells us when both scans contain the answer. Neither
determines which proof the reader sees.

In [Recovery.Rounds](../../agda/Recovery.agda) each visit to a rule
keeps every proof already on record (`unchanged`). A `FirstVisit`
can add a proof only if the rule’s conclusion was absent just before
the visit. Dropping that restriction gives an ordinary scan. For the
same sequence of visits, both scans reach the same signs if we can
decide at each visit whether the conclusion is present. Whenever
the ordinary scan offers another proof of a known sign,
`firstComplete` uses the proof already on record.

For a fixed order, agreement on the initial proofs ensures agreement
at every step (`deterministic`). To vary the order, first resolve ties
among sources so each initial sign has a unique selected grant. For
each remaining sign, count the **enabled** rules that conclude it.
A rule counts if all its premises are provable from the selected
grants, however many passes it takes to find them.

If at most one such rule is enabled for each ungranted sign,
**the first proofs retained in any two orders agree on every sign
both scans reach**
(`orderIndependent`). For a granted sign both keep the original
citation. Otherwise both must have used the same rule, and we can
repeat the argument for each premise in order, down to the grants.
The comparison ignores the evidence used to check absence. Even
incomplete scans agree in this sense, though one may reach more signs.

In the Marian fragment only `birth` can establish the Word’s human
birth and only `title` can establish Mary’s title. Reversing their
order delays the proof without changing it. In `Recovery.Suffering`
both `passion` and `cross` can establish the Word’s human suffering.
This Agda example keeps just the three affirmative premises and
Cyril’s denial of divine suffering. Either order yields the whole
closure, but `forced` fixes which proof each order retains.
`differentProofs` distinguishes the two [council derivations](../../agda/Councils.agda#L326-L333).
One cites clauses 1 and 7 of `431`, the other clause 1 of `Leo28`.
The [regression](../../tests/test_foundations_certificates.py) uses
the complete documents and traversal.

### Can every enabled rule supply the first proof?

When we pool Cyril’s and Leo’s letters, either argument for the
Word’s human suffering can come first because both start from granted
premises. Now suppose, purely as a test, that a second rule licenses
*Theotokos* from the Word’s divinity alone. In a pass through `title`,
`birth`, and the shortcut, `title` comes too early to use the result
of `birth`. The shortcut supplies the first proof. Exchanging the
first two rules lets Cyril’s argument succeed before the shortcut.
Can we always prepare a rule’s premises while leaving its conclusion
unproved?

One way to ensure this is to assign each signed claim a natural
number, its **rank**, so that every premise ranks strictly below its
rule’s conclusion. In the Marian argument the grants can take rank
zero, the Word’s human birth rank one, and the title rank two. In the
smaller suffering example only the Word’s human suffering needs rank
one. We also need a finite list covering every rule and a way to decide
at each visit in any finite traversal whether the conclusion is already
present. A traversal may repeat rules or whole passes.

Under these assumptions **any enabled rule with an ungranted conclusion
can supply its first proof** (`realize`). Follow proofs of the chosen
rule’s premises, visiting each rule only after preparing its own
premises. Each branch keeps the discoveries made on earlier branches.
All these steps establish claims of lower rank, so none can have
introduced the intended conclusion. The chosen rule can now do so.
Appending the covering list preserves that proof, as does any further
pass needed to reach the whole closure.

If two different rules qualify, we can therefore arrange two covering
traversals whose retained proofs differ at the last inference, the
root of the tree. Thus agreement across all covering traversals
requires at most one enabled rule per ungranted conclusion (`converse`).
With the initial citations fixed, `orderIndependent` gives the reverse
implication. For the letters, `competingRoots` gives a traversal for
each of `passion` and `cross`. The choice depends on accepting Leo’s
attribution. If *dicitur* merely reports what others say, no change
of order can restore his argument.

Without the rank condition even two enabled rules can leave no
choice. In `SelfDependency` nothing is granted. One rule concludes
a claim without premises and the other repeats it from itself. Once
the first has fired, both have provable premises. Yet to introduce
the claim, the repetition would need it present as a premise and
absent as a conclusion at the same visit. Hence `onlyBase` fixes
the first rule as the root wherever the claim is reached. The
repetition would require a rank strictly below itself and belongs
only to this hypothetical example, outside the registered calculus.

```sh
python3.12 -B -m unittest tests.test_foundations_certificates
(cd agda && agda --no-libraries --safe --without-K All.agda)
```

## Limits and checks

The opening guarantee concerns the endpoints of a script. A reader
can keep the argument for Mary’s title through an objection, yet
lose the proof that no objection was available. A premise tried
inside `within` need not survive its discharge. Python document
replacement can remove grants, and a new reading can change the
signed question. Neither change is covered in general.

Run `python3.12 -B -m unittest tests.test_law_conversation` at the root and
`agda --no-libraries All.agda` in `agda/`. The tests compare signed closures
at six queries per example. Forward closure and backward certificate search share
the mapped inputs. [Python closure](../../casaubon/dialogue.py) can reuse
a new head within a scan. [Certificate search](../../casaubon/certify.py)
rejects an active cyclic dependency. Agda checks emitted contexts and
the hand-written proofs. The theorem verifies neither Python algorithm,
the translation of every rule, nor the mapping from transcripts to worlds.
