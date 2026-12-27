# Which proofs survive a conversation?

For any two worlds Γ and Δ, a [Script Γ Δ](../../agda/Conversation.agda)
retains every starting grant at its original voice. For either voice and
any fixed signed claim, this preserves a derivation through the script.

```agda
scriptInclusion : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Inclusion (Γ s) (Δ s)
preserveSpeaker : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Transport (Γ s) (Δ s)
preserveShared : ∀ {Γ Δ p} → Script Γ Δ → Shared Γ p → Shared Δ p
preservePool : ∀ {Γ Δ} → Script Γ Δ → Transport (Pool Γ) (Pool Δ)
sharedToPool : ∀ {Γ p} → Shared Γ p → Derive (Pool Γ) p
```

By induction on the script, `commit` and `adopt` retain grants via `old`.
Reports, answers, joint queries and a whole `within` block preserve the
input world. Sequencing composes the inclusions. [KnowledgeOrder.transport](KnowledgeOrder.md)
rebuilds each derivation using the retained grants and the same rules.

* `Shared Γ p` means each voice derives p independently. Apply
  `preserveSpeaker` to each proof. The two proofs can use different grants.
* In `Pool Γ`, each grant has a supplying voice. Keep that voice while
  transporting the grant. Different leaves of one proof can use different
  voices. To move a shared conclusion into the pool, either proof suffices.
  `sharedToPool` chooses A.

## Does the same question survive a change of reading?

In the [local account of Constantinople III](../../sources/07-wills/README.md),
the human will follows the divine. Their agreement presupposes a
distinction. Yet if one subject acts, why should a reader hesitate
to attribute “one will” to him? The [mapping of the Exposition](../../sources/07-wills/case.json)
under `681` counts one subject after the summary of the five synods
and two natural wills in the passage on natural volitions and action.
To infer one personal will from the first count would already answer
the question that the [dialogue](../../sources/07-wills/dialogue.txt)
leaves for Cairo.

A and B deliberately share the council’s clauses. Before A chooses
a reading, AMBIGUOUS signals that the words still admit two questions.
A counts natural faculties, so the exact count of two yields a denial
of `count(naturalwills,one)`. B counts the will of the acting subject.
Neither sign of `count(personalwills,one)` follows in this fragment.
[Answers 61 and 66](../../agda/Sessions.agda#L806-L885) therefore give
OPPOSED and OPEN in a single context. `MeaningResolution.councilSplit`
in [Interpretations](../../agda/Interpretations.agda) pairs these
certificates with a proof that the verdicts differ. What changed was
the claim observed in the same closure.

How much of that distinction depends on reading the council alone?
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

On B’s reading, adding the [Cairo statement](../../sources/07-wills/README.md)
(`2014`, §8, p. 5) supplies that affirmation directly. Reading the
council’s one subject as sufficient would make B’s answer SUPPORTED
before Cairo entered the conversation. The local notes and mappings
are the basis for this comparison. The linked editions were not consulted.

The restriction on commitments matters. Suppose a reader of `681`
also grants two personal wills. The same exclusion rule on that
axis now makes both answers OPPOSED. This hypothetical agreement
illustrates a more general test. For any two certified questions in
one scope, `MeaningResolution.invariant` gives equal verdicts if proofs
of affirmation can be carried in both directions and proofs of denial
can be carried in both directions. A proof travels forward, while
a proof of impossibility uses the reverse map to rule out a proposed
witness. A signed denial alone gives no such impossibility.
The [earlier transport law](../../agda/StatusLaws.agda) holds the
question fixed across scopes. Here the questions themselves can differ.

The [Python check](../../tests/test_theorem_meaning_resolution.py)
varies the two documents against an empty background and against all
the other documents together. It also checks the hypothetical objection.
What happens when the question stays fixed but the same reader
offers different arguments in two works?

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

[`Permissions.Program.equivalent`](../../agda/Agreement.agda) already
allows a static permission to be carried on a rule or supplied as
a separate premise in one context. Applying it to each work translates
the proofs individually. To identify exactly what a single policy
must cover, `Permissions.Readings.pointwise` tracks rule occurrences
throughout the chosen trees. The sets of texts, atoms and rules are
arbitrary. Each rule has a finite premise list and a head. Grants
depend on the text, while a single acceptance predicate on rules
is fixed independently of derivation. An atom has a finite restricted
proof in every text exactly when one can choose a local proof tree
per text whose combined rule occurrences the policy covers.

Forgetting permissions leaves each citation at its original text.
Following a path to any rule in the tree recovers its acceptance
from the corresponding step of the restricted proof. Conversely,
coverage supplies permission at the root and, by extending paths
through each premise, throughout every subtree. The text index
stays fixed on descent. This explains why a rule can be licensed
everywhere even when only one work supplies its premises. The
[pooling law](../research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)
allows each work’s full closure to replace its grants when computing
the pooled answer under fixed rules. It gives no way to send that
answer back to each contributing work.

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

With all four records intact, the [pilot’s four permissions](../../casaubon/reception.py)
give sixteen independent choices. Exactly two sustain divine reference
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

`pointwise` tells us whether a given policy covers the proofs. To
find an unopposed policy we must also ask what else those proofs
commit the editor to. Let L contain the required rules and U all
permitted rules, including the undisputed rules in both bounds.
In the pilot, for example, accepting `power-as-referent` licenses
the rule `power`, and accepting `broad-exclusion` licenses `scope`.
For each choice of one positive tree per work, add every rule used
in those trees to L and close the result under the editorial
dependencies. Call the resulting policy S. This closure acts on
permissions. Each work still has its own derivations of signed claims.

[`Permissions.Policies.Closed.criterion`](../../agda/Agreement.agda)
proves that **an unopposed closed policy between the bounds exists
exactly when some such S lies inside U and no work can derive the
opposite sign under S**. The permission closure must be extensive,
monotone and idempotent. Extensivity licenses every step of the
chosen trees, and idempotence makes S closed. Conversely, the local
proofs under any successful policy give a family of trees. Since
that policy already contains L and every rule used, monotonicity
and closedness put S inside it.
Any proof of the opposite sign under S could therefore be replayed
at the same text under the successful policy. Its exclusion there
rules it out here. A signed denial is a proof one could replay.
Constructive exclusion is a function taking any such proof to absurdity.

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

Pooling would bypass the early arguments by citing just one later work.
The Marian title illustrates a different use of a pool, in which each speaker
supplies something the other lacks.

## Can two open answers predict a joint verdict?

Imagine a reader who sees only A's and B's answers on the Marian title.
With no grants, both answers are open. The joint answer is open too.
After A supplies the birth and B supplies the identity and divinity,
the reader still sees two open answers. Now the pool proves the title.

[Pooling.noVerdictCombiner](../../agda/Pooling.agda) rules out **every**
function of those two verdicts. On the same input it would have to return
both `unsettled` in the empty world and `supported` in the second world.
The uniqueness of a [certified verdict](../../agda/StatusLaws.agda)
makes the two requirements incompatible. A reader who sees the underlying
grants has more information and can recompute the joint closure.

## Try the strict inclusion

Start `python3.12 -B dialogue.py` at the repository root in a fresh session.
This hypothetical variation of [case 10](../../sources/10-premises/dialogue.txt)
uses no books or readings. It keeps the identity premise in scope and adds
a second denial.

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

In Γ₃, `birth` uses B's identity and A's birth premise. Then `title`
uses B's divinity premise. The proofs `pooled` and `neither` show that even
the union of individual conclusions misses a pooled consequence.
In Γ₅, `jointConflict` transports that proof through both commitments
and imports the shared denial. A signed denial can coexist with the
affirmation. A function from a derivation to ⊥ would rule it out.

The [local mapping](../../sources/04-ephesus/case.json) for
[431, Cyril II, union and birth](https://www.papalencyclicals.net/councils/ecum03.htm)
supplies the three starting premises together. The trial distributes them
by hand. Both objections in Γ₅ are hypothetical. Attributing either to
a participant in the exchange of letters would require a further reading.

## Does a preference for Christotokos count as a denial?

The [reply under `Nestorius`](../../sources/04-ephesus/case.json#L25-L35)
grants `christotokos(mary)` and denies that Mary bore the Word in his
divinity. Neither settles whether she bore him in his humanity. On the
[local reading of the reply](../../sources/04-ephesus/README.md), the
preference for *Christotokos* leaves *Theotokos* OPEN in this fragment.
When A adopts `431` and B adopts `Nestorius`, Cyril’s argument supplies
the affirmation and the pool answers SUPPORTED. Reading the preference
as an explicit rejection would give B an additional commitment,
`B - theotokos(mary)`.
B would then be OPPOSED and the pool would answer BOTH. Only the local
notes and mappings were consulted, including “Reply on impassibility
and the Marian title”. The [letters](https://www.papalencyclicals.net/councils/ecum03.htm)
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
Γ₃ and the empty world to rule out even a yes-or-no test on the two
private verdicts. What matters is whether an inference can bring
together premises that the speakers hold separately. A denial can
depend on just such an inference.

In [Letter 101](https://www.newadvent.org/fathers/3103a.htm), Gregory
argues that what Christ has not assumed he has not healed. The
[local mapping under `Gregory101`](../../sources/12-gregory/case.json#L4-L11)
records both the maxim and Gregory’s affirmation that Christ assumed
a human mind. In this hypothetical exchange A takes only the maxim
as applied to the intellect. B voices the reader’s objection that
Christ did not assume a human mind. This distinction follows the
[source notes](../../sources/12-gregory/README.md) on Ep. CI, against
a Christ without a human mind. The external edition was not consulted.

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
these deletions, the two readings of the reply and all sixteen pairs
of private title verdicts.

## Which questions recover the pooled proof?

Returning to Γ₃, the reader can already exclude a pooled denial from
the two OPEN answers. What further questions would establish whether
Cyril’s argument goes through? Asking B who the child is makes the
difference. Without that identification, the pool has evidence of a
human birth and of the Word’s divinity, but nothing connects the child
to the Word.

Suppose the **only** grants at either voice are local affirmations
drawn from these three rows. Each may occur at neither voice, at one
or at both. The answers shown here are for Γ₃.

| Signed question | A | B |
| --- | --- | --- |
| `born(child,mary,human)` | SUPPORTED | OPEN |
| `sameperson(child,word)` | OPEN | SUPPORTED |
| `god(word)` | OPEN | SUPPORTED |

[TitleObservations.reconstruct](../../agda/Pooling.agda) proves that
under this restriction (`Only Γ`), the pool supports `theotokos(mary)`
if and only if **each row has a proof in at least one column**.
The supplier may change between rows. Requiring a complete column
would miss Γ₃. Intersecting the two sets of conclusions would lose
all three premises here. The earlier `noVerdictCombiner` concerns
observers who see only the two personal verdicts on the title itself.

How can a reader recover the suppliers? In the forward direction,
`combine` brings the proofs into the pool and applies `birth` and
`title`. In reverse, `recover` inspects the final rule of a title
proof. With books and other local grants excluded, the rule requires
the Word’s human birth and divinity. That birth in turn requires the
identity and the child’s human birth. Each leaf must be a local grant
with a supplying voice. The witness `example` recovers these three
suppliers from `pooled`.

[TitleObservations.predict](../../agda/Pooling.agda) takes decisions
on the six individual affirmations. A certified verdict supplies such
a decision via `fromStatus`. If both voices provably lack a derivation
in one row, the pooled proof is impossible. The restriction also rules
out a signed denial of the title, so the answer is OPEN in this fragment.
The theorem assumes no general way to decide arbitrary grant predicates.

This shorter hypothetical trial starts in a fresh session without
books, commitments or readings. The individual questions declare both
voices even when a commitment is omitted.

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

The last three answers are OPEN, OPEN and SUPPORTED. Deleting any
one commitment changes the pool to OPEN. Both personal title answers
and the other two rows stay fixed. In `NoBirth`, `NoIdentity` and
`NoDeity`, the proofs `stillOpen`, `unchanged` and `lost` certify these
comparisons with Γ₃. Each row therefore matters in this scheme, even
with both personal title verdicts available. This gives no lower bound
for arbitrary encodings of the argument.

What if an editor grants the Word’s human birth directly? In a fresh
trial with only `A + born(word,mary,human)` and `B + god(word)`, both
personal titles remain OPEN and the pool still supports the title,
even though the first two rows are empty. Granting the title itself
would bypass all three rows. A denial as in Γ₅ would allow BOTH.
Each change falls outside `Only`.

The [Python check](../../tests/test_theorem_title_observations.py)
replays the trial and its deletions. Across all 64 distributions of
the six commitments it finds 27 SUPPORTED pools and 37 OPEN. It also
isolates each individual answer by putting the other two premises at
the other voice and checks both direct-grant counterexamples.
Run `python3.12 -B -m unittest tests.test_theorem_title_observations`
from the repository root.

## What if the Word’s birth is a premise?

Why ask who the child is if a speaker already affirms that Mary bore
the Word in his humanity? The [mapping for `431`](../../sources/04-ephesus/case.json#L8-L15)
leaves that birth to inference. The same file records it directly under
[`1994`, Union and Marian titles](../../sources/04-ephesus/case.json#L41-L48).
The latter entry also grants the title itself. Adopting the whole
[Catholic–Assyrian declaration](https://www.vatican.va/content/john-paul-ii/en/speeches/1994/november/documents/hf_jp-ii_spe_19941111_dichiarazione-cristologica.html)
would therefore hide the effect of the birth premise. Only the local
mapping and [source notes](../../sources/04-ephesus/README.md) were consulted.

[WordBirthObservations.reconstruct](../../agda/Pooling.agda) allows a
fourth local affirmation, `born(word,mary,human)`. Books, denials and
all other grants remain excluded. The pool supports the title exactly
when **someone supplies divinity** and **either** someone grants the
Word’s human birth directly **or** the speakers supply the child’s
human birth and identity with the Word. Both routes can be available.
The three suppliers in the second argument need not coincide.

This hypothetical trial in a fresh `python3.12 -B dialogue.py` session
starts without books, commitments or readings.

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

A alone supports the Word’s birth. Both personal titles are OPEN and
the pooled title is SUPPORTED. Deleting A’s commitment leaves the six
earlier answers unchanged. Only B’s divinity answer is positive among
them. Both personal titles stay OPEN, but the pool now has no birth
proof and leaves the title OPEN in this fragment.

Could the two personal title verdicts replace the questions about the
Word’s birth? [WordBirthObservations.noOriginalPredictor](../../agda/Pooling.agda)
rules this out. In `Trial.deityOnly` B grants divinity. In `Trial.withBirth`
A also grants the Word’s human birth. Both worlds satisfy
`WordBirthObservations.Only`. The proof `Trial.sameAnswers` certifies
the same table in both worlds.

| Voice | Child’s human birth | Child is the Word | Word is divine | *Theotokos* |
| --- | --- | --- | --- | --- |
| A | OPEN | OPEN | OPEN | OPEN |
| B | OPEN | OPEN | SUPPORTED | OPEN |

Any function of this table must return the same verdict twice. Yet
`Trial.baseline` certifies OPEN and `Trial.extended` certifies SUPPORTED
for the pool. A’s answer about the Word’s birth distinguishes the trials.
Would B’s answer do as well?

Even with divinity granted, B has no way to establish the Word’s
human birth. Adding B’s OPEN answer to the eight entries above thus
leaves the trials indistinguishable.
[WordBirthObservations.noPredictorWithoutA](../../agda/Pooling.agda)
rules out any function of those nine verdicts that always gives the
pooled title under `WordBirthObservations.Only`. The earlier result
alone left room for that ninth answer to settle the question.

Exchanging A and B in the trial exchanges the rows of the table.
Now A grants divinity and leaves the Word’s birth OPEN whether or
not B grants that birth. With A supplying the ninth answer, all nine
verdicts agree within this new pair. The pool still changes from OPEN
to SUPPORTED because renaming the suppliers carries proofs of either
sign across the exchange in both directions.
[WordBirthObservations.noPredictorWithoutB](../../agda/Pooling.agda)
therefore rules out dropping B’s answer too. Each speaker’s answer
matters in this fixed scheme. Other questions or encodings might
distinguish the trials too.

What do we learn if we replace the title column with **both** answers
about the Word’s human birth? Even these eight premise answers can
leave the grounds of an affirmation obscure.
Suppose instead that A grants the child’s human birth and identity
with the Word, while B grants divinity. A can now infer the Word’s
birth. Adding `A + born(word,mary,human)` changes none of the eight
answers or the three title verdicts. The answers alone cannot reveal
that additional commitment.

[WordBirthObservations.predict](../../agda/Pooling.agda) shows why
the eight premise answers suffice for the pooled verdict. It takes a
decision on each individual affirmation, as supplied by `fromStatus`.
Given a positive answer about the Word’s birth, `Invert.fromAnswer`
transports its proof into the pool. Either route suffices. If both
voices lack a proof, neither could have granted that birth directly.
The pool can still derive it when A supplies the child’s birth and B
supplies the identity, as in Γ₃.

With divinity and a birth route, the result certifies SUPPORTED.
If either is missing, any title proof would recover the missing
evidence. The restriction separately excludes a signed denial, so
the result certifies OPEN in this fragment. The decisions are inputs
to the theorem. It assumes no procedure for inspecting arbitrary worlds.

The [test](../../tests/test_theorem_title_observations.py) compares the
eight individual answers with the grants and the three title verdicts
for all 256 distributions. It finds 171 SUPPORTED pools and 85 OPEN.
In six of the 171, both speakers leave the Word’s birth OPEN. There
are two ways to split the child’s birth and identity between them
and three ways to supply divinity (A, B or both).

## What can the reader of Nestorius contribute to the title?

In the [reply mapped under `Nestorius`](../../sources/04-ephesus/case.json#L25-L35),
the Word is divine, yet Mary did not bear him in his divinity. The
qualification matters twice. It leaves room for a reader to affirm
his **human** birth, and the divinity already conceded then supplies
the other premise for calling Mary *Theotokos*. On the
[local reading](../../sources/04-ephesus/README.md) of “Reply on
impassibility and the Marian title”, the preference for *Christotokos*
leaves that inference unopposed. Taking the preference as a rejection
of *Theotokos* would add a denial and turn the resulting support into
conflict.

The [whole-document result](../research/theory.md) cannot settle this
exchange because one speaker brings a premise of their own. And the
preceding proof excludes the very letter that supplies divinity.
[PooledTitle.affirmation](../../agda/Pooling.agda) covers arbitrary
grants at both voices. The pool affirms the title exactly when
**a speaker already affirms it** or the speakers supply both the
Word’s divinity and his human birth. Divinity must come from one
voice. For the birth, either a speaker already affirms the Word’s
human birth or the speakers supply the child’s human birth and the
child’s identity with the Word. The supplier can change at each
premise, and an affirmation counts even in BOTH.

Why can we stop asking questions there? A local grant or a clause of
a book always belongs to a speaker who can use it alone. If the pool
infers the title, the rule `title` requires divinity and the Word’s
human birth. Only `birth` can infer the latter. No rule concludes
divinity, the child’s birth or the identity. Bringing the individual
proofs into the pool lets us apply those same rules, even when the
speakers share no premises. [PooledTitle.denial](../../agda/Pooling.agda)
uses the [earlier inversion](#does-a-preference-for-christotokos-count-as-a-denial)
to show that the pool derives a denial exactly when a speaker does.
A proof that neither speaker can derive the affirmation supplies no
such denial.

[PooledTitle.predict](../../agda/Pooling.agda) combines these two
tests into a certificate for any of the four verdicts. Each speaker
provides decisions on the four premise affirmations and a certified
title verdict. The decisions concern what follows, so the observer
need never decide which grants belong to a speaker. These answers
recover the verdict without identifying every source of its proof.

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
the human birth to him. Gregory’s entry grants the title directly.
Could a judicious choice of interlocutor bring out this difference
if we heard only the joint verdict on Mary’s title?

Three hypothetical partners exhaust what **any** partner could reveal
through that verdict. Each supplies two affirmations and nothing else.
Let C mean that Mary bore the child in his humanity, I that the child
is the Word, and D that the Word is divine. Each speaker in turn pools
with CI, CD and ID, always starting from the same personal grants.
The [earlier study](../research/minimal-pool.md) distinguishes reports
over a restricted vocabulary. Here even a book or a direct affirmation
of the title is admissible. The [preceding proof](#what-can-the-reader-of-nestorius-contribute-to-the-title)
explains which premises suffice, but a verdict in one of these trials
need not tell us which premise the speaker supplied.

[PooledTitle.ThreePartners.covered](../../agda/Pooling.agda) proves
that the two original speakers together affirm the title exactly when
**each column has an affirmation from at least one speaker**. The speaker
can change between columns. To see why, consider a successful trial with
CI. Unless the speaker already brings the title, the argument needs D
from that speaker. With CD the speaker must bring the title, the Word’s
human birth or I. With ID the last possibility becomes C. So if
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
selected readings, A’s first question introduces an empty partner.
The first joint answer gives the baseline. Each `pop` withdraws just
the preceding experiment. Replacing `Nestorius` on the second line
with each of the other keys in turn gives the remaining rows.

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
allows each speaker any subset of C, I, D, the Word’s human birth and
the two signs of the title. Across all 4,096 ordered pairs the decoded
verdict agrees with forward closure. The 64 personal states give 16
distinct rows of three answers, falling to eight on deletion of any
column. For example, without CI the reply looks like an empty scope.

Could two different fixed partners do better? Consider just the eight
subsets of C, I and D. On these inputs CI detects D exactly, CD detects
I and ID detects C. All eight must therefore remain distinguishable.
For any fixed partner the negative sign is constant across those eight
inputs, since only the partner can deny the title. Two such partners
can give at most four different pairs of verdicts. Three trials are
thus necessary if the only answers we hear are pooled title verdicts.

### Could the documents themselves take the partners’ places?

Nestorius’s reply makes the difficulty especially sharp. The reader
of [“Reply on impassibility and the Marian title”](../../sources/04-ephesus/case.json#L25-L34)
can say that the Word is divine. If we heard only the verdict on
*Theotokos*, could we tell that reader from someone who said nothing?
CI lets us do so because it entails the human birth of the Word
while leaving his divinity for the reader to affirm. Cyril’s reader
has already supplied both. Even a library of such partners might
conceal the very contribution we hoped to hear.

The [general account of pooling](../research/theory.md#the-smallest-report-for-arbitrary-pooling)
allows two speakers to stand in for one another when their answers
agree against every partner. For this title we can tell whether a
finite selection preserves that agreement by testing **four contrasts
with silence**. Starting each time with an empty speaker, we add just
C, just I, just D or just a denial of *Theotokos*. For each addition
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

[PooledTitle.FinitePartners.Family.necessary](../../agda/Pooling.agda)
searches the certified answers for the empty speaker and the four
singletons. If a contrast went undetected, the two speakers would
agree throughout the selection although one of CI, CD, ID or the
empty partner distinguishes them.
[PooledTitle.FinitePartners.Family.sufficient](../../agda/Pooling.agda)
proves that when all four contrasts are detected, agreement throughout
the selection entails agreement against every partner.
[PooledTitle.FinitePartners.Family.recoverPool](../../agda/Pooling.agda)
then reconstructs the three trials for each speaker from certified
answers and applies the earlier decoder. The two signs can come from
different trials, so neither is lost in a conflict.

The [finite calculation](../../tests/test_theorem_title_observations.py)
brings out what the selection costs us. On the six signs above, all
unions of registered documents, including the empty union, give
nine distinct projections of their direct grants. Yet as partners
they behave in just three ways. They contribute nothing relevant,
supply D alone or already affirm the title. None denies it. Whenever
a union supplies the Word’s human birth, directly or through C and I,
it supplies D as well. The reader of Nestorius and an empty speaker
therefore give the same joint verdict with every documentary union,
even though a question about divinity alone would distinguish them.

These partners separate the 64 possible speakers into six classes.
A speaker may already affirm the title, need only D, or still lack
support even with D. Each possibility admits either presence or
absence of denial. Adding CI, CD and ID in that order takes us from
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
gives the reader of `431` C, I and D. Suppose we also recorded the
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

How many joint verdicts suffice if the reader may withhold either
rule or both? A trial fixes a partner and the rules available to the
pool. Either voice may supply a premise. The permission applies to
the whole argument, and each trial begins again from the same direct
grants. These are hypothetical conditions outside the dialogue
language. The earlier three trials keep both rules in force, so
they cannot see the difference between CI and W. Two further trials
complete the inquiry.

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
against D, I and C in turn, then CI against W, and finally WD
against T. Each successive row of the table distinguishes the
corresponding pair. With both rules, CI and W are interchangeable
for this question, as are WD and T. A partner can expose at most one
missing premise among D, I and C, since exposing one requires the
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
cannot supply a book, a crucifixion or the child’s event. Those premises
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
`python3.12 -B dialogue.py` session A begins with no books, commitments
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

In the [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109)
in Cyril’s second letter to Nestorius, the Word’s divinity receives
no beginning from Mary. That denial alone gives us no reason to call
her Mother of God. The [mapping of `431`, “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L4-L16)
takes Mary’s child to be the Word. If we consider the mapped claims
as separately granted premises and withhold that identification, the
title becomes OPEN in this fragment. A reader who takes Cyril to
attribute human birth to the Word directly can dispense with the
identification. How much of the argument survives then?

[MarianTitle.criterion](../../agda/GrantSupports.agda) answers for
any context without book grants, whether one reader’s commitments or
a pool. The earlier prediction used answers to selected questions.
Here we ask which **grants** suffice, even when the title itself,
unrelated claims or signed denials are available. A proof of the
affirmation exists exactly when the context contains one or more of
these sets.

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
birth and the identity can enter only as grants. This also explains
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

If the pool both affirms and denies the title, does the reader of
Cyril’s letter have grounds for both judgments? In this
hypothetical exchange only A adopts [`431`, Cyril II, union and
birth](../../sources/04-ephesus/case.json#L8-L15). B first affirms the
title directly and then objects to it. The session starts in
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

In Δ₂ the voices share a conclusion despite having no grant in common.
`sharedTitle A` applies `birth` and `title` to the identity, human birth
and divinity grants from `431`. `sharedTitle B` uses B's local commitment.
Counting the title itself as a direct grant of `431` would give the same
verdict but hide the inference this [mapping](../../sources/README.md#where-the-interpretation-enters)
lets us inspect.

In Δ₃, `retainedTitle` applies `preserveShared` to both proofs.
B's denial reaches the pool through B alone. `stillSupported` uses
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
whom she bore in the flesh. In either assignment only the other
speaker denies the title.

In [Pooling.agda](../../agda/Pooling.agda), `VoiceExchange` assigns
each name the other’s entire stock of books and local grants. For
any two-voice world and any fixed signed question, `pooledSign`
carries a derivation in either direction by changing the supplier
at every leaf. This works even when the premises come from different
voices. By contrast, `shared` exchanges two independent proofs.
Both arguments apply equally to the question and its opposite.
To preserve a verdict such as SUPPORTED, `pooledStatus` also has to
exclude a denial. Any proposed denial would travel back to the
original pool, where the certificate rules it out.

The verdict follows the speaker to the new name (`named`). Given
both original verdicts, `fixed` shows that keeping the old name
preserves its answer exactly when the two verdicts agree. That
explains why A’s verdict conceals the exchange in Δ₂ and exposes
it in Δ₃ (`fixedA`).
The [Python check](../../tests/test_theorem_swap_voices.py) compares
the full sets of signed consequences. The argument leaves open
which proof the interpreter displays. Exchanging the order of the
moves while keeping their authors fixed poses a different question.

### Who objects to the title?

Cyril’s [closing explanation of *Theotokos*](../../sources/catalog.json#L95-L109)
denies that divinity took its beginning from Mary. If that were what
the title meant, the qualification would count against it. Under
[`431`, “Cyril II, union and birth”](../../sources/04-ephesus/case.json#L8-L15),
the title identifies the person Mary bore. Two readers can therefore
accept both the qualification and the title without either reader
objecting to the title. Can we tell from their common conclusions
whether one of them also has grounds to object?

The two rows above leave room for doubt. Perhaps some other shared
conclusion would reveal B’s additional commitment. To test that possibility,
suppose **each reader adopts the same letter**. This gives both the
argument from birth and identity, removing the difference in their
grounds. In this fresh session there are no initial books, commitments
or readings. Both objections are hypothetical additions to the
readers’ commitments. Neither occurs in the mapping. We consulted
the local excerpt, gloss and mapping. The [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
was not consulted.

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

The first three rows agree for a reason that applies far beyond
this letter. As long as one reader keeps the original commitments
alone, that reader sets an upper bound on what the two can share.
Every original proof survives at the other voice, so the bound is
attained. Even a further inference enabled by a lone objection could
add nothing to the comparison. The pool can detect that someone
objects here, though the middle rows show why it cannot name the
objector from the title verdict.

For any fixed signed claim *p* that both derive,
[`SharedDisagreement.classify`](../../agda/Agreement.agda) gives the
four possibilities above, provided we can decide at each voice
whether the opposite follows. A decision against derivability is a
proof that any proposed derivation leads to contradiction. By contrast,
deriving a signed denial leaves the affirmation available, as the last
row shows. The theorem assumes no decision procedure for arbitrary grants.

The [meet of the private verdicts](KnowledgeOrder.md) already tells
us when the opposite survives. The new question concerns **any
function of the four possibilities**. Suppose some context supports
*p* and excludes a derivation of its opposite. Then the function
has the same value whenever two worlds share exactly the same signed
conclusions **if and only if it takes one value on the first three
rows**. The proof of `SharedDisagreement.necessary` uses two copies
of that context as above. With A’s proof in Δ₂ as the starting point,
`SharedDisagreement.cyril` supplies all four examples. The converse,
`SharedDisagreement.sufficient`, uses `VerdictMeet.shared-opposite`
without requiring a starting context.
The fourth row alone shares the opposite, so that single observation
settles every such function.

Thus even the complete comparison cannot in general recover the
private pair (`SharedDisagreement.noRecovery`). This concerns which
signs follow, leaving aside proof identities and private citations.
Restricting the admissible worlds could change the answer. For example,
whole books alone exclude all three added objections to this title.
The [Python check](../../tests/test_theorem_shared_disagreement.py)
compares the four complete sets and the pooled verdicts. The next
exchange asks what even the private answers at the end can conceal.

## Can the final verdict tell us who spoke first?

Suppose A adopts Cyril’s second letter and B affirms the Marian title.
When could B first defend the title? This hypothetical trial starts in
a fresh `python3.12 -B dialogue.py` session without documents, commitments
or readings. A alone adopts [`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).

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

After the book alone, B has no premises. Neither sign follows for B
in this fragment. A can already infer the title by `birth` and `title`.
Treating A’s book as shared (`use 431`) would give B that argument too
and erase the difference. In [AnswerHistory.separation](../../agda/Conversation.agda)
the two scripts put B’s question on the very same turn. Each uses the
corresponding certificate from `ExtensionExchange` (`afterBook` or
`afterCommit`). The difference survives even if we keep the final grants
of **each** speaker and every signed answer they support.

Why do the final answers agree? For **any** starting world Γ and two
fixed speaker–grant pairs (s, g) and (t, h), the endpoints are

```agda
first  = Extend (Extend Γ s g) t h
second = Extend (Extend Γ t h) s g
```

At each voice u, [ExtensionExchange.For.forward](../../agda/Conversation.agda)
and [ExtensionExchange.For.backward](../../agda/Conversation.agda) give
grant inclusions in both directions. A starting grant stays under two
`old` constructors. The two new positions, `old (new e)` and `new e`,
exchange places with the same evidence e identifying the speaker.
The speakers may coincide, the grants may coincide, and either grant
may already be present. Both books and local grants qualify.

For a fixed signed question p and verdict v,
[ExtensionExchange.For.statusForward](../../agda/Conversation.agda) takes
`Status (first u) p v` to `Status (second u) p v`.
[ExtensionExchange.For.statusBackward](../../agda/Conversation.agda)
returns a certificate in the other direction. Each derivation travels
with the inclusion. To rule out a derivation at the destination, the
proof sends any proposed derivation **back** to the original impossibility
proof. A signed denial travels as a derivation. The same argument works
in the pool (`pooledForward`, `pooledBackward`) because each leaf keeps
its supplier. This requires a starting certificate and asserts no
equality of proof terms or transcript histories.

Even B alone can produce different intermediate answers. With only
`B + theotokos(mary)` and `B - theotokos(mary)`, the first answer is
SUPPORTED or OPPOSED and the last is BOTH. There is a further limit in
Python. Two successive `B uses` commands **replace** B’s list. With
`431` followed by [`Nestorius`, reply on the Marian title](../../sources/04-ephesus/case.json#L25-L35),
the last answer is OPEN. Reversing them gives SUPPORTED. The reply
supplies `christotokos(mary)` and leaves the required birth unproved.
These trials use the local mappings. The [linked letters](https://www.papalencyclicals.net/councils/ecum03.htm)
were not consulted.

The [Python check](../../tests/test_theorem_commutation.py) compares
endpoint grants and signed closures for A, B and the pool across all
36 ordered pairs drawn from either voice adopting `431`, affirming the
title or denying it. It also checks the intermediate answers and the
replacement example. It runs with
`python3.12 -B -m unittest tests.test_theorem_commutation`.

### When is the earlier answer recoverable?

Even the order of the grants can stay fixed. Suppose B reports the title
without endorsing it, then adopts Cyril’s letter. In a fresh session with
no books, commitments or readings, the only grant is the letter.

```text
B ~ theotokos(mary)
B ? theotokos(mary)
B uses 431
B ? theotokos(mary)
```

With the report first, B moves from OPEN to SUPPORTED. Exchanging the
report and the adoption gives SUPPORTED at both questions. By the end
of either exchange B can identify Mary’s child with the Word and so
attribute human birth to the one whom the mapping identifies as God.
The [editor’s decision](../../sources/README.md#where-the-interpretation-enters)
to reconstruct that argument leaves the title itself out of the grants.
Counting the report as assent would supply the title immediately and
conceal the difference. With `Nestorius` in place of `431`, both orders
instead give OPEN twice. The report adds nothing and the reply never
supplies the missing birth. The [independent check](../../tests/test_theorem_same_grants_different_history.py)
compares both speakers’ final grants and signed consequences in each pair.

This control illustrates a general limit on what a lost transcript can
hide. Fix an initial world, a reachable final world, one speaker and one
signed question with certified answers at both ends. Allow any script
from that start whose final grants include and are included in the
specified ones at each voice. Then **all certified intermediate answers
agree exactly when the two endpoint verdicts agree**.

For [AnswerHistory.criterion](../../agda/Conversation.agda), the question
falls between two complete stretches of dialogue. Each sign proved at
the start survives to the question, and each sign proved there survives
to the end. Transport across the final grant inclusions lets us compare
that end with the specified one. If the endpoints agree on both signs,
there is no room for a different verdict between them. Conversely, any
script reaching the chosen end can run entirely before or entirely after
the question, with a report on the other side. These two histories
realize the endpoint verdicts even with identical final worlds.

The result concerns a single question. Other answers can change along
the way. It excludes questions inside a supposition whose premises are
later discharged, since the proof needs both stretches to preserve grants.
In a historical text the reader must first justify the very distinction
that the symbol `~` settles here by stipulation.

## Does the speaker endorse the quotation?

Who says that the Son once lacked existence? The [catalog](../../sources/catalog.json#L65-L77)
identifies *πρὶν γεννηθῆναι οὐκ ἦν* as the second proposition quoted
in the [Nicene anathemas](https://www.fourthcentury.com/urkunde-24/).
The excerpt omits the condemnation. That frame accounts for the direct
denial in `325`, Closing anathemas §2. In the [letter to Eusebius](https://www.fourthcentury.com/urkunde-1/),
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
`python3.12 -B dialogue.py` session without books, commitments or readings.
A and B are invented voices. The trial isolates the two signs from
[case 01](../../sources/01-nicaea/dialogue.txt).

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

The second run changes only `~` to `+`. In [PriorAbsence.separation](../../agda/Attribution.agda),
the report leaves A’s grants intact. Taking the proposition as one’s
own uses `commit` (`adopt` takes a whole book). A retains the denial.
The proof that A lacks an affirmation in the first run separately
excludes a local grant and the letter. The denial alone could never
prove that absence, as the second run shows.

Could another pooled question expose the change?
[RepeatedGrant.sameVerdict](../../agda/Attribution.agda) covers any world,
speaker and signed commitment already present **as a local grant at some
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

What if B accepts the letter and A accepts the creed, as the two readers
do in case 01? In a fresh session the hypothetical readers now take on
all the mapped claims of their respective documents.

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

The difficulty for `RepeatedGrant` is that both initial grants are books.
Neither reader has made a local commitment to prior absence. Yet the
letter already gives the pool a proof of precisely what A now affirms.

### When can every pooled proof go back?

[PriorDerivation.equivalence](../../agda/Attribution.agda) gives an exact
condition for a single cumulative commitment of a signed claim p at either
voice. **Every pooled derivation goes back exactly when the earlier pool
already derives p.** The new grant gives the later pool a one-step proof
of p. [PriorDerivation.necessary](../../agda/Attribution.agda) applies
the proposed backward map to this proof to recover an earlier proof of p.

An earlier proof of p suffices even when p serves as a premise in an
argument for another claim. [PriorDerivation.backward](../../agda/Attribution.agda)
uses `substitute` to insert that proof
at every local leaf that uses the new grant. Each old local grant keeps
its voice and each documentary clause keeps its book. Since the premises
still establish the same claims, the function can rebuild each inference
with the same rule. An earlier local grant as in `RepeatedGrant` is one
way to supply the required proof.

In the letter trial [Documentary.backward](../../agda/Attribution.agda)
takes A’s one-step proof to B’s letter proof lifted into the pool.
[Documentary.replaceCommitment](../../agda/Attribution.agda) checks that
the result reduces to that very proof. Two other ways of undoing the
commitment would require different evidence.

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

[PriorDerivation.forwardStatus](../../agda/Attribution.agda) and
[PriorDerivation.backwardStatus](../../agda/Attribution.agda) carry a
certificate of SUPPORTED, OPPOSED, OPEN or BOTH for any fixed signed
question in either direction. A derivation of the opposite sign travels
like any other proof. Evidence of absence runs the other way. To exclude
a later proof, for example, the earlier refutation consumes its backward
image. OPEN excludes both signs in this fragment.

Could an independently constructed certificate give a different verdict?
[PriorDerivation.sameVerdict](../../agda/Attribution.agda) takes an earlier
pooled proof of p and two certificates for a question q, one at each
endpoint. It carries the later certificate back and applies
[status-unique](../../agda/StatusLaws.agda) in the earlier pool. The
verdicts must agree even when q differs from p. This establishes equality
of verdicts only. The proof terms and their suppliers can differ.

For example, [Documentary.letterVerdict](../../agda/Attribution.agda)
uses the letter to fix the pooled verdict on prior absence at BOTH.
These further questions can follow either documentary transcript.
They give SUPPORTED, OPPOSED and OPEN respectively.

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

With `B ~ priorabsence(word)` in place of `B uses Arius`, B remains a
participant but the letter drops out. Now A’s report leaves the pool
OPPOSED and A’s commitment makes it BOTH.

The same answers follow with `B uses none` as the first line of each
fresh session. B now makes no report either. With only `325` in the pool,
[WithoutLetter.noBackward](../../agda/Attribution.agda) rules out any
backward transport. Where could it send A’s new proof? Neither a local
affirmation nor the letter is available. The Nicene denial survives
both moves and supplies the other half of BOTH after A commits.

### What if neither reader can supply the proof alone?

In this hypothetical variation on [case 10](../../sources/10-premises/dialogue.txt),
the first three moves build Γ₃ in a fresh `python3.12 -B dialogue.py`
session without books, grants or readings.

```text
A + born(child,mary,human)
B + god(word)
B + sameperson(child,word)
A ~ theotokos(mary)
A&B ? theotokos(mary)
A ? theotokos(mary)
```

The pool supports the title while A leaves it OPEN. In a second fresh
session A also answers SUPPORTED.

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
exactly the three starting signs, the Word’s human birth and the title.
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

If A accepts Cyril’s second letter, can B explore an objection to
*Theotokos* and still leave the question open? In this hypothetical
trial A alone adopts [`431`, Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The local mapping lets A infer the title from the child’s identity,
human birth and the Word’s divinity. The [external edition](https://www.papalencyclicals.net/councils/ecum03.htm)
was not consulted.

This session starts in `python3.12 -B dialogue.py` without grants or
readings. B first tries an affirmation, then adds a denial inside it.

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
BOTH, SUPPORTED and OPEN. The inner discharge removes the denial and
leaves the affirmation. The outer discharge removes that too. The pool
already supports the title through A alone. Only the last commitment
gives B lasting support.

What if the readers share the book? Replacing line two with `use 431`
followed by `A uses none` declares A for the pooled question without
adding a private book. B now answers SUPPORTED after the outer discharge
because both readers can use Cyril’s premises.

What makes B a bystander here? For any `Script Γ Δ` and voice t,
`PrivatePath.Avoids` requires every permanent `commit` and `adopt` to
belong to a voice distinct from t. Reports, answers and joint queries
are unrestricted. Both parts of a sequence must qualify. A whole
`within` qualifies regardless of its contents, as in
[PrivatePath.trial](../../agda/Conversation.agda).

For any fixed signed p and verdict v, [PrivatePath.forward](../../agda/Conversation.agda)
takes a certificate of `Status (Γ t) p v` to one of `Status (Δ t) p v`.
[PrivatePath.backward](../../agda/Conversation.agda) takes it back.
The script retains each starting grant. In reverse, `privateToSpeaker`
removes each other speaker’s extension, starting with the last one.
Thus either endpoint can supply a derivation to the other. To exclude
a derivation, a refutation consumes a proof carried in the reverse
direction. This accounts for both absences in OPEN within the fragment.

The condition suffices even when intermediate answers differ. It can
exclude harmless repetitions of an existing grant. But dropping it
altogether fails. In `PrivatePath.boundary` the final `B +` reaches Δ₂.
[PrivatePath.noReturn](../../agda/Conversation.agda) rules out transporting
all B’s derivations back to Δ₁, where B lacked a title proof.
The [Python test](../../tests/test_theorem_private_path.py) checks the
seven query contexts and repeats the change with just B’s question,
affirmation and question in an empty session. It runs with
`python3.12 -B -m unittest tests.test_theorem_private_path`.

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

At the first question B can already follow the argument from the
child’s identity and birth to the Word’s human birth, then from that
birth and the Word’s divinity to the title. This is
[PriorPath.inferred](../../agda/Conversation.agda). Although
[PriorPath.noLocal](../../agda/Conversation.agda) rules out a local
title grant at this point, the first affirmation leaves all fourteen
signed consequences intact. The interpreter now cites B’s turn 3
where it had cited the rule `title`. By turn 13 B can appeal directly
to the earlier grant, as [PriorPath.repeated](../../agda/Conversation.agda)
shows. Repetition moves the citation to turn 13 while preserving the
same fourteen signs. The temporary denial gives BOTH. Closing the inner
block restores B’s letter with that denial still in force. Only the
outer discharge restores the unopposed assent.

The two affirmations therefore agree in verdict but differ in what
can be recovered from the earlier record. At turn 3 the reader can
replace a use of B’s new premise by Cyril’s argument, as
[TitlePath.firstBack](../../agda/Conversation.agda) shows. A map taking
every grant back would have to find an earlier local affirmation.
[TitlePath.noInclusion](../../agda/Conversation.agda) rules that out.
At turn 13 [TitlePath.repeatInclusion](../../agda/Conversation.agda)
can send the second occurrence to the first. This explains why the
proof can survive even when its citation changes.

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

The [pooled theorem](#when-can-every-pooled-proof-go-back) explains how
to replace one new premise by a proof. Its premise is too weak here.
In the earlier trial A could supply the pool with precisely the argument
B lacked. For a private proof the decisive question is what B could
derive **immediately before each permanent commitment**.

For a fixed voice, [PriorPath.OtherBooks](../../agda/Conversation.agda)
reserves permanent book adoptions to other speakers. Under that restriction,
every final private derivation can go back to the start exactly when
[PriorPath.Ready](../../agda/Conversation.agda) holds. Each commitment by
the observed voice needs a prior private derivation of the same signed
claim. Other voices can commit freely. Both parts of a sequence must
qualify, each in its own starting world. Reports and questions leave
that world intact, as does a discharged block whatever happens inside.
In [PriorPath.example](../../agda/Conversation.agda) even B’s adoption of
`681` lies inside such a block. Agda accumulates books while Python
replaces the supplementary selection. Both restore the earlier context
on discharge. A permanent Python replacement falls outside this law.

Why must each step qualify if only the endpoints are known?
[PriorPath.necessary](../../agda/Conversation.agda) starts with the
one-step proof from a new commitment. The remaining script carries
that proof to the end. The assumed reverse map takes it to the start,
and the preceding script carries it forward to just before the commitment.
Agreement on a few selected questions alone cannot guarantee such a map.

Conversely, [PriorPath.back](../../agda/Conversation.agda) works through
the script in reverse order. At a commitment it replaces every use of
the new local grant by the earlier derivation, keeping the old grants
and books. Thus the last affirmation can use the first, which in turn
can use Cyril’s argument. [PriorPath.forwardStatus](../../agda/Conversation.agda)
and [PriorPath.backwardStatus](../../agda/Conversation.agda) carry any
whole verdict certificate between the endpoints. For example, to exclude
a denial at the end, the initial refutation consumes a purported final
denial carried back along the script.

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

This variation starts without books, commitments or readings. It keeps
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

For A’s repetition, the private result already follows from `PriorPath`.
There is a stronger reason why all the answers survive together.
In any world Γ, suppose the speaker s already holds the very grant g
being added. Every old occurrence remains available, and a use of the
new one can refer back to that earlier grant **at the same voice**.
This works for a book or a local commitment of either sign. A pooled
supplier alone would suffice for [Attribution.RepeatedGrant](../../agda/Attribution.agda),
but might change the voice at a leaf, as B’s new argument illustrates.

For every signed question and verdict,
[GrantContraction.For.speakerForward](../../agda/Conversation.agda) and
[GrantContraction.For.speakerBackward](../../agda/Conversation.agda)
carry a certificate in either direction for any chosen speaker.
Keeping the supplier at each leaf gives the same result for the pool
in [GrantContraction.For.poolForward](../../agda/Conversation.agda) and
[GrantContraction.For.poolBackward](../../agda/Conversation.agda).
To carry OPEN forward, for example, one sends any proposed proof of
either sign back to the context where it was excluded. No decision
procedure for arbitrary worlds is assumed.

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
with the Word and draws the human qualification from the contrast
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

[Letters.replace-book](../../agda/KnowledgeOrder.agda) already supplies
the two proofs from Leo that Cyril’s clauses require. What makes this
example exceed the scope of grant repetition is that B has no earlier
grant of Cyril’s book, as [FactPath.noCyril](../../agda/Conversation.agda)
shows. [FactPath.afterLeo](../../agda/Conversation.agda) uses those proofs
instead, and [FactPath.letterStatus](../../agda/Conversation.agda) carries
every private verdict certificate both ways.

For an arbitrary script and a fixed speaker, **every final private
derivation can go back exactly when the speaker could already derive
each sign supplied by each permanent move of their own**, immediately
before making it. [FactPath.Ready](../../agda/Conversation.agda) uses
[Semantics.Fact](../../agda/KnowledgeOrder.agda) to count a commitment
as one signed premise and a book as all its mapped clauses, including
denials. Reports, answers and joint demonstrations add no grants.
A discharged block exports nothing, so even a genuinely new assumption
inside it needs no prior proof.

The same test can be applied without enumerating a book’s clauses
again. For a commitment, [FactPath.commitment](../../agda/Conversation.agda)
reduces the test to the speaker’s prior proof of the sign whenever
the speaker is the observer. For a book, [FactPath.adoption](../../agda/Conversation.agda)
allows a reverse map on private derivations across that single step
in place of the clause proofs. Such a map recovers each clause by
taking its direct proof back. Conversely the clause proofs suffice
to replace every appeal to the book. Thus B can use Leo’s argument
to undo the addition of Cyril’s confession, whereas no such map
can undo the first acquisition of `431` in the empty dialogue.
In a sequence each test uses the world reached by the preceding moves.
When only other speakers adopt books,
[FactPath.fromPrior](../../agda/Conversation.agda) and
[FactPath.toPrior](../../agda/Conversation.agda) identify this condition
with the earlier `PriorPath.Ready`.

For necessity, each new clause has a direct proof just after the move.
[FactPath.necessary](../../agda/Conversation.agda) carries it through
the remaining script, back to the beginning by hypothesis and forward
through the prefix. Conversely, every model of the earlier grants
already validates the new clauses by their prior derivations. Since
the rules stay fixed, that same assignment satisfies the extended
context. Applying this observation to the earlier derivations themselves
as the least model gives the reverse map for one move.
[FactPath.back](../../agda/Conversation.agda) composes these maps in
reverse order. [FactPath.forwardStatus](../../agda/Conversation.agda)
and [FactPath.backwardStatus](../../agda/Conversation.agda) use both
directions because excluding a proof requires carrying a proposed
counterexample the other way.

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

If B adopts Cyril’s letter, whose account of the birth appears in A’s
argument? In these hypothetical sessions A supplies all three premises
of the [title argument](../../sources/04-ephesus/README.md). Each starts
in `python3.12 -B dialogue.py` without books, commitments or readings.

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

For one fixed speaker, `Trace xs` counts one grant per turn before a fixed
signed question. A `see` contributes a grant to the ordered list xs.
An `other` records another voice’s private grant and leaves xs alone.
Two traces with the same index allow arbitrary insertions, deletions and
reordering of those hidden turns. Shared books count as visible.
A prefix ending at each corresponding question gives the same argument.

A leaf in `At` points to a visible grant by counting past both kinds of
turn. [Renumber.project](../../agda/Conversation.agda) replaces each
pointer by its position among visible grants. It retains the signed
claim, documentary clause, rule and order of premises. Even two grants
of the same sign have distinct positions. `Related` means equality of
these projected derivations. The speaker is fixed throughout.

The two inverse laws for `rank` and `locate` let a leaf travel through
its visible position to the corresponding global turn in either trace.
Why does this suffice for nested proofs? `Triangle.lift` proves a more
general fact. Whenever two successive maps of grants agree pointwise
with a direct map, the two transports of **any derivation** equal the
direct transport. Each leaf uses the assumed equality. Each inference
uses the equalities for all its premises.

Thus [Renumber.invariant](../../agda/Conversation.agda) identifies the
projection after renumbering with the original projection.
[Renumber.example](../../agda/Conversation.agda) checks the two explicit
trees above. [Renumber.sameVerdict](../../agda/Conversation.agda)
also compares independently certified answers. It carries evidence in
both directions and uses verdict uniqueness. This last result allows
different proofs. A signed denial travels like any other derivation.
Constructive absence consumes a derivation carried back.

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
document replacement, changing readings or scope restoration in this model.

## When does a forward round justify a backward proof?

Does Cyril’s denial that Mary gave divinity its beginning settle the
title? The [catalog entry for `431`, Cyril’s second letter, closing
explanation of Theotokos](../../sources/catalog.json#L95-L109) links
τὴν ἀρχὴν τοῦ εἶναι to just one grant, `!originates(mary,divine)`.
That would count against a reading of the title as a claim about the
origin of divinity. On the [personal reading](../studies/04-ephesus.md),
the question is whom Mary bore. The affirmative argument needs the
wider mapping of [Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L15).
The round calculation leaves this editorial choice open. Only the local
excerpt, gloss and mapping were consulted. The [indexed edition](https://earlychurchtexts.com/main/cyrilofalex/second_letter_to_nestorius.shtml)
was not consulted.

In the [original exchange](../../sources/04-ephesus/dialogue.txt#L2-L10),
C first tries `birth`. Does the next query need that earlier move?
Lines 2 and 10 alone give the same SUPPORTED answer in a fresh session
without initial books, commitments or readings.

```text
C uses 431
C by title
```

[Recovery.Marian](../../agda/Recovery.agda) selects the first five
`431` clauses and the [birth and title rules](../../casaubon/corpus.py#L68-L77).
The session uses the whole book. The smaller proof uses these stages.

| Round | Newly available signs |
| --- | --- |
| 0 | `sameperson(child,word)`, `god(word)`, `born(child,mary,human)`, `!born(word,mary,divine)`, `!originates(mary,divine)` |
| 1 | `born(word,mary,human)` |
| 2 | `theotokos(mary)` |

The divinity premise waits one round. Using the result of `birth` in
the same round would put the title one round too early. `tooEarly`
excludes round one in this fragment. `agrees` checks by reduction that
the tree recovered at round two, mapped into [Councils](../../agda/Councils.agda),
is the positive proof of [answer 29](../../agda/Sessions.agda#L394-L405).
The generated answer separately excludes a derivation of the opposite.
Neither signed denial in round zero does that work.

If the editor withholds the identity, the two remaining affirmative
premises alone leave the question OPEN. The same deletion explains
the failed pool in [the three-row trial](#which-questions-recover-the-pooled-proof).
A direct grant of the Word’s human birth moves the inference to round
one given divinity. A grant of the title itself, as under `1994`, puts
it in round zero. These are different grounds for the same answer.

### Why does the bound work for every finite body?

[Closure.Horn](../../agda/Closure.agda) already gives finite trees and
a criterion for distributing closure over document unions.
[KnowledgeOrder.Semantics](../../agda/KnowledgeOrder.agda) characterizes
derivability by truth in all models. Neither result bounds when a sign
appears. [Rounds](../../agda/Recovery.agda) uses the very same Horn
trees and proves a stronger statement than eventual agreement.

For fixed grants, selection and positive ground rules on atoms (including
independent signed literals), membership at round *n* is equivalent to
a tree of depth at most *n*. Round zero contains the selected facts.
Each successor keeps previous signs and fires rules using only the
previous stage. Every body is a finite list. There is no requirement
that all atoms or rules can be enumerated.

* `forward` uses the depth bound at each premise. A leaf can wait
  through any number of rounds. `schedule` takes any finite tree to
  its own depth.
* `backward` drops waiting steps and builds a rule node from all its
  children. The depth is one plus their maximum, with empty maximum
  zero. `branch` and `bound` split and recombine this inequality.
* `stable` says that if every sign at the next stage already belongs
  to this one, every finite tree lands here. Induction uses that
  inclusion once at each rule node. Without it, round one above
  shows why failure to find a sign yet cannot certify absence.

In the hypothetical `Cycle`, only a denial is granted and the sole
rule requires the very affirmation it concludes. Round zero already
absorbs its successor. `noTree` and `noRound` exclude the affirmation
at every depth. This example changes no registered rule.

The [regression](../../tests/test_foundations_certificates.py) computes
simultaneous rounds to the first unchanged stage. Across 150 replayed
judgments the two certificate roots per question give 97 direct proofs,
25 of depth one, three of depth two and 175 absences. All three
depth-two proofs establish the title. Answer 29 uses the letter.
Answers 93 and 95 [pool the speakers’ grants](../../sources/10-premises/dialogue.txt#L8-L13).
A’s denial changes SUPPORTED to BOTH while the affirmative tree
keeps its depth. Each **selected proof** attains the first round in
which its sign is available. This optimality is a finding about the
emitted roots. The theorem guarantees a proof within the bound without
prescribing which proof a search procedure will select.

What might a depth of zero conceal? In the [`1994` declaration, Union
and Marian titles](../../sources/04-ephesus/case.json#L37-L49), the
editor records together the title, the Word’s human birth and his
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

With the five grants above, the [scan regression](../../tests/test_foundations_certificates.py)
records each addition in the interpreter. Both orders finish with the
same seven signs, including both denials. Each takes one further scan
without additions to detect that it has finished. Omitting `title`
altogether also gives an unchanged scan, this time with only six signs.
The difference explains why a stopping test needs a guarantee about
which rules the interpreter has visited.

The depth theorem alone cannot account for the first pass, since a
scan can cross several depths. [Recovery.Rounds](../../agda/Recovery.agda)
now takes a finite ordered list of rules. A visit retains every sign
already present and admits the rule’s head when all its premises hold
at that point. Two inclusions explain what order can change.

* A **complete** list contains every rule at least once. Any premise
  present at the start survives until its rule is visited, and the
  resulting head survives to the end. Thus `completeScan` includes
  the simultaneous successor and `byScan` puts every sign from round
  *n* within reach by scan *n*.
* In the other direction, `visitProof` builds a finite tree from the
  proofs already available for the premises. This works after any
  prefix, even with incomplete coverage. Hence `fromScan` recovers a
  proof for every sign found. In the Marian example `scanAgrees` and
  `reverseAgrees` recover the very proof emitted for answer 29, while
  `reverseTooEarly` excludes the title after one reverse pass.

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
grants. The precision of the Marian example goes further than the
general result, which concerns membership and allows different proofs
of the same sign.

### Whose testimony explains the answer?

In the [Latin excerpt from Leo’s Letter 28 to Flavian, V, opening
paragraph](../../sources/catalog.json#L141-L155), the phrase
*Filius Dei crucifixus dicitur* raises a difficulty for anyone asking
whether the Word suffered.
The catalog gloss gives “the Son of God is said to have been crucified”.
If *dicitur* merely reports what others say, Leo’s fragment alone would
leave the question OPEN. The [local reading of `Leo28`](../../sources/04-ephesus/README.md#god-suffered)
accepts the attribution, identifies the Son with the Word and takes the
human respect from the accompanying contrast. On that reading the editor
grants crucifixion alone. The inference from crucifixion to suffering
belongs to the rule `cross`.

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
commitments or readings. The last question pools the premises of the
two letters, bringing Leo’s later testimony into the comparison.

```text
A uses 431
B uses Leo28
A ? suffered(word,human)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

All three answers are SUPPORTED. Even after deleting the two individual
questions, the pooled explanation cites only Cyril. Both rules already
have their premises when the scan begins, and the interpreter keeps
the first proof it finds. Exchanging just `passion` and `cross` among
the 61 rules gives Leo sole credit while preserving all 15 signed
consequences of the pool. Each speaker alone still gives the original
argument. Adding the separate `Cyril12` confession as a third document
would settle the question before either rule ran, since the editor
grants human suffering there directly. The order of discovery therefore
cannot tell us whether Leo meant to endorse the attribution.

The distinction matters even when we know [which sets of grants
suffice](../research/hidden-bridges.md). That information identifies
available arguments, while `eventual` tells us when both scans contain
the answer. Neither decides which argument a reader sees.
In [Recovery.Rounds](../../agda/Recovery.agda) a `FirstVisit` can introduce
a proof only if its head was absent just before the visit. The proof
already stored for any sign survives every later visit (`unchanged`).
Forgetting this restriction gives an ordinary scan. Conversely,
`firstComplete` recovers membership whenever we can decide at each
visit whether its head is present. If present, its earlier proof suffices.

For a fixed traversal, `deterministic` shows that agreement on the initial
proofs suffices for agreement at every step. Changing the traversal asks
more. Suppose each initial sign has a unique selected grant, so any ties
among documentary sources have already been settled. Suppose also that
for each **ungranted** sign at most one rule concluding it has all its
premises provable from the selection. This test includes rules that
become available on later passes. Then `orderIndependent` identifies
the rule and every ordered branch down to the grant at each leaf for
any sign reached in both traversals. Indeed the two last rules must
coincide, and the argument repeats at each premise. Agreement ignores
the evidence used to check absence. The condition suffices even for
incomplete lists, though these may reach different signs.

The Marian fragment satisfies both hypotheses, which explains why the
delay in finding the title leaves its proof intact. In `Recovery.Suffering`
the two rules compete for an ungranted head. With the three affirmative
premises and Cyril’s divine denial, either visit order already gives the
whole closure of this smaller fragment. Yet `forced` fixes the winner
for each order, and `differentProofs` distinguishes the resulting
[council derivations](../../agda/Councils.agda#L326-L333). Their leaves
are clauses 1 and 7 of `431` or clause 1 of `Leo28`. This is a separate
Agda example. The [regression](../../tests/test_foundations_certificates.py)
uses the complete documents and traversal.

### Can every enabled rule supply the first proof?

Each letter supplies all the premises of its own argument before
the first visit. The title *Theotokos* presents a harder case because
`title` needs the result of `birth`. Suppose, purely as a test, that a
second rule licensed the title from the Word’s divinity alone. Visiting
`title` first would give it no advantage. Its missing premise would
let the shortcut win even if `birth` came next. Visiting `birth` and
then `title` before the shortcut reverses the result. What guarantees
that preparing a rule’s premises can leave its conclusion undecided?

A decreasing rank gives that guarantee. Each signed claim receives a
natural number, with every premise strictly below its rule’s conclusion.
In the Marian argument, the grants can take rank zero,
the Word’s human birth rank one and the title rank two. In the smaller
suffering example, human suffering of the Word alone needs rank one.
The proof also requires a finite list visiting every rule and a way to
decide at each visit in any finite traversal whether the conclusion is
already present. A covering traversal may repeat rules, including whole
passes.

Under these assumptions `realize` shows that **any** rule with provable
premises and an ungranted conclusion can supply the retained root.
Starting with proofs of its premises, the construction visits the rules
of each proof after preparing their own premises. Earlier discoveries
remain available as the construction moves to the next branch. Every
rule visited so far concludes something strictly lower than the intended
claim, which therefore remains absent. The chosen rule can now introduce
it. Appending the covering list preserves that proof, as would any
further passes needed to reach the whole closure.

Applying this construction twice gives two covering traversals. If
their trees agree at the common conclusion, their roots must be the
same rule. Thus `converse` shows that agreement across all covering
traversals requires at most one enabled rule per ungranted conclusion. With fixed
grant witnesses, `orderIndependent` supplies the other direction.
For the letters, `competingRoots` gives a traversal for each of
`passion` and `cross`. Either can supply the root because the reading
of *dicitur* has already admitted Leo’s premise. With the report-only
reading, no change of order could restore that route.

The qualification about rank matters even for one claim. In the
hypothetical `SelfDependency` example, nothing is granted. One rule
concludes the claim without premises and another repeats it from
itself. Once the first has fired, both have provable premises. Yet
the repetition would need the claim present as a premise and absent
as a new conclusion at the very same visit. The proof `onlyBase`
therefore fixes the first rule as the root in every traversal that
reaches the claim. Here the trees agree despite the two enabled rules.
The repetition would require a rank strictly below itself. It belongs
only to this control, outside the registered calculus.

```sh
python3.12 -B -m unittest tests.test_foundations_certificates
(cd agda && agda --no-libraries --safe --without-K All.agda)
```

## Limits and checks

A proof of absence can cease to hold as grants grow. The theorem concerns
script endpoints. It cannot carry a temporary assumption out of `within`.
Python document replacement can remove grants, and changing readings can
change the signed question. Neither is generally covered.

Run `python3.12 -B -m unittest tests.test_law_conversation` at the root and
`agda --no-libraries All.agda` in `agda/`. The tests compare signed closures
at six queries per example. Forward closure and backward certificate search share
the mapped inputs. [Python closure](../../casaubon/dialogue.py) can reuse
a new head within a scan. [Certificate search](../../casaubon/certify.py)
rejects an active cyclic dependency. Agda checks emitted contexts and
the hand-written proofs. The theorem verifies neither Python algorithm,
the translation of every rule, nor the mapping from transcripts to worlds.
