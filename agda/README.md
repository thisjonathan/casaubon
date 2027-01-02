# What does a proof establish?

A reader might accept every premise in an argument for calling
Mary *Theotokos*, Mother of God, and still wonder who was in a
position to make that argument. In [one of the dialogues](../docs/studies/10-premises.md),
A grants that Mary gave birth to the child in his humanity. B
identifies the child with the Word and affirms the Word’s divinity.
Only when we bring the two accounts together can we derive the title.

A proof in Agda lets us check exactly where each premise enters.
If we want to know what a single writer contributes, we can follow
[Augustine’s Latin](../docs/README.md#how-does-evidence-travel-from-a-passage-to-a-proof)
from the words of a passage to the premise on which a conclusion
depends. If we want to know how an argument changes in the course
of a conversation, the [guide to the proofs](../docs/laws/README.md)
takes up an objection to Gregory and follows the speakers’ replies.

The table offers two ways into the proofs. A reader interested in a particular
dispute can start with the reading guide and follow the argument back to its
premises. The formal development shows which steps depend on those premises. In
either direction we eventually reach a question that the proof leaves to the
reader. Does the text warrant the editor’s reading?

| Question | Formal development | Reading guide |
| --- | --- | --- |
| When can equal conclusions replace equal premises? | [Presentations](Presentations.agda) | [Pooling and comparison](../docs/research/theory.md#when-is-a-particular-comparison-safe) |
| What if a reader withholds an inference? | [Agreement](Agreement.agda) | [Two records of Cyril](#what-if-a-reader-withholds-an-inference) |
| What makes a question well typed? | [Vocabulary and inference rules](Councils.agda) | [Types and readings](../docs/language.md) |
| How can a speaker lack either answer? | [Transcript certificates](Sessions.agda) and [four verdicts](Fourfold.agda) | [Evidence for each sign](../docs/laws/Fourfold.md) |
| Which conclusions survive a move? | [Conversation](Conversation.agda) and [knowledge order](KnowledgeOrder.agda) | [Grant inclusion](../docs/laws/KnowledgeOrder.md) · [Who keeps which grants?](../docs/laws/Conversation.md) |
| Do the separate answers predict the joint verdict? | [Pooling](Pooling.agda) | [Two open questions](../docs/laws/Conversation.md#can-two-open-answers-predict-a-joint-verdict) |
| Which readings remain distinguishable after a loss? | [Separation](Separation.agda) | [One will, two witnesses](#which-distinctions-survive-one-loss) |
| Can one copying error obscure the reading? | [Separation](Separation.agda) | [Two explanations for one record](#which-answer-was-copied-wrongly) |
| Can healing establish assumption? | [Gregory's maxim](Healing.agda) | [Two accounts of negation](../docs/laws/Healing.md) |
| Do two activities require two wills? | [Independence](Independence.agda) | [Maps between faculties](#do-two-activities-require-two-wills) · [Agreement](#must-two-wills-agree) |
| When does renaming preserve distinct sources? | [Trinity](Trinity.agda) | [Repeated participants](#when-does-renaming-preserve-distinct-sources) |
| What persists across different witnesses? | [Patterns](Patterns.agda) | [How maps compose](../docs/laws/Patterns.md) |
| Which observations determine a response law? | [Manifestation](Manifestation.agda) | [One context suffices](#which-single-context-suffices) |
| Which verdicts can share a label? | [Manifestation](Manifestation.agda) | [A coarsest report](#can-every-harmless-merger-be-made-at-once) |
| Can a verdict reveal a direct grant? | [Manifestation](Manifestation.agda) | [Leo and Cyril](#can-a-report-recover-what-a-passage-grants-directly) |
| When does disclosure recover a reading? | [Manifestation](Manifestation.agda) | [Copies and editorial choices](#when-does-naming-the-editors-choice-resolve-a-tie) |

Three general proofs connect these examples. [Closure](Closure.agda)
characterizes when pooling whole documents creates a new consequence.
[Contextual](Contextual.agda) studies how much each speaker must report.
[Counting](Counting.agda) compares finer and coarser criteria of identity.
[The research guide](../docs/research/theory.md) gives the statements,
applications and hypotheses.

The [boundary of the check](#what-the-check-establishes) matters for
historical claims. A certificate depends on the editorial premises
chosen for a passage. The type checker cannot choose the best reading.

From this directory, `agda --no-libraries All.agda` checks the
[collection](All.agda). A single module name limits the check to that
argument and its imports. The modules use `--safe --without-K`, Agda's
built-ins and local files. The original examples were tested with Agda 2.6.4.3.

## From a sentence to a proof

The [case 10 transcript](../sources/10-premises/dialogue.txt) distributes
the grants that [Conversation.agda](Conversation.agda) treats separately.

* `Scope = Grant → Set` classifies the available documents and local commitments. A world assigns a scope to each speaker.
* `Script Γ Δ` records a transition between worlds. Committing a claim extends a speaker’s grants. Reporting it leaves the world unchanged. `within` discharges a local change.
* `privateToSpeaker` proves that an extension at one voice supplies no new grant to a different voice.
* `pooled` proves the Marian title from a distributed set of grants. `neither` rules out a proof for either voice separately. See also `cairo` for two simultaneous counts under different readings of “will.”

[Councils.agda](Councils.agda) contains the common vocabulary. For example, `p-suffered` takes a person and a nature. The term for a painted icon cannot occupy the person argument. A well-formed claim can be affirmed or denied. `Derive Γ s` is the type of proofs of the signed claim `s` from grants `Γ`. The two signs are independent.

[Sessions.agda](Sessions.agda) contains the judgments for the checked-in transcripts. Search by folder and line, for example `04-ephesus/dialogue.txt line 10`. Each answer has type `Status Grants s v`. To construct a verdict we need evidence for two obligations.

| Verdict | For `s` | For `opposite s` |
| --- | --- | --- |
| Supported | Derivation | Map any derivation to the empty type |
| Opposed | Map any derivation to the empty type | Derivation |
| Open | Map any derivation to the empty type | Map any derivation to the empty type |
| Both | Derivation | Derivation |

An impossibility proof considers every possible last constructor. A document premise may require a book absent from the context. A rule may require another premise that itself admits no derivation. Agda checks these eliminations for coverage. Failing to derive `s` and deriving the opposite of `s` are different obligations.

### Changing the sign of a question

[StatusLaws.agda](StatusLaws.agda) works for any grant predicate and signed claim.
`opposite-involutive` says that changing the sign twice restores the question.
`status-unique` says that two certificates for the same grants and question
must agree on the verdict. It does not decide whether a certificate exists
for arbitrary grants or require that derivations be unique.

`status-opposite` exchanges the two columns of evidence above. Supported and
opposed trade places. Both and unsettled (Python’s `open`) stay fixed.
For example, a derivation of a denial becomes positive evidence for the
denied literal. Ruling out a derivation of the affirmation still requires
a separate proof. Open concerns only the chosen fragment.

The module imports the generated interface in `Councils`. The four Python
examples in [test_status_laws.py](../tests/test_status_laws.py) exercise
the interpreter independently. The theorem does not verify Python closure.

### When can a verdict change?

[KnowledgeOrder.agda](KnowledgeOrder.agda) orders verdicts by the evidence
they retain for a fixed signed question. In `v ⊑ w`, each sign present in
`v` must also be present in `w`. The negative coordinate counts a derivation
of the opposite. A proof that the question has no derivation adds no sign.

| Starting verdict | Possible verdicts above it, including itself |
| --- | --- |
| unsettled | unsettled, supported, opposed, both |
| supported | supported, both |
| opposed | opposed, both |
| both | both |

`⊑-refl`, `⊑-trans` and `⊑-antisym` establish a partial order.
`⊑-opposite` preserves the order when both questions change sign.
In `Example`, a local affirmation of `suffered(word,human)` starts
supported. Keeping it and adding its denial yields both. The original
derivation survives while the old impossibility proof no longer applies.

What must a reader supply to show that the proof survives? For a fixed
signed question `s`, both versions of the theorem take certificates
`Status Γ s v` and `Status Δ s w` and conclude `v ⊑ w`. They differ in
what the reader must prove about the change of context.

* `status-monotone` takes a `Transport`, a function
  `∀ {t} → Derive Γ t → Derive Δ t` for **every** signed claim. It uses
  the function at both `s` and `opposite s`.
* `status-monotone-inclusion` takes an `Inclusion`, a function
  `∀ {g} → Γ g → Δ g` retaining each book or local grant. It supplies
  `transport lift` to the first theorem, where `lift` is this inclusion.

The definition of `transport` reads
`transport lift = Semantics.preserve (Semantics.weaken lift)`.
A model of Δ accepts the facts supplied by its grants and is closed under
the rules. Since every grant of Γ remains available, `Semantics.weaken`
makes that same valuation a model of Γ. To turn this restriction of models
into a forward map of proofs, `Semantics.preserve` chooses derivability in
Δ as the model (`canonical`). By `least`, every derivation in Γ holds in
that model, which gives exactly the required derivation in Δ.

The [worked book example](../docs/laws/KnowledgeOrder.md#try-a-derived-claim)
follows `Example.transport-title` through both rules to all three leaves.
Inclusion suffices even though it is not necessary. In the
[mapped excerpts](../sources/04-ephesus/README.md), Leo’s letter lacks
the book key for Cyril’s twelfth anathema (`Letters.different-keys`).
Yet `Letters.replace-book` transports every derivation from `Cyril12`
to `Leo28`, using crucifixion to recover the human suffering that Cyril
grants directly.
The [Python test](../tests/test_knowledge_order.py) checks all 16 ordered
pairs using local grants independently of the Agda proof.

### What if a reader withholds an inference?

The substitution of Leo for Cyril depends on a step that Cyril’s own
wording lets a reader avoid. In Anathema XII the object of the required
confession includes both *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ*.
The repeated *σαρκὶ* in the [local Greek excerpt](../sources/catalog.json#L126-L139)
gives the editor reason to specify a human respect for each event.
Accordingly [`Cyril12`](../sources/04-ephesus/case.json#L51-L60)
grants both suffering (P) and crucifixion (K) of the Word in his
humanity. The [linked Greek edition](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
was not consulted.

An editor might keep only K because the rule `cross` recovers P.
The [pooling theorem](Presentations.agda) explains just how far this
economy goes. Since the two records have equal closure under the
editor’s rules, adding any further grants to both preserves that
equality. The rules stay fixed throughout the proof.

Now let two readers take the shorter record and let only one accept
`cross`. Pooling their grants and permissions supplies the inference,
but a [comparison on common grounds](../docs/research/theory.md#what-if-the-inference-itself-is-in-dispute)
has to do without it. Like the reader who withheld the rule, the pair
can establish neither sign of P. The answer is OPEN in this fragment.
With the full record both readers can cite the first participle directly.
The compression thus costs them an independent warrant for suffering.
Both the shorter record and the choices about `cross` are hypothetical.

How can we count permission among the premises when a reader actually
chooses which rules to use? [`Permissions.Program.equivalent`](Agreement.agda)
translates finite proofs in both directions. In `Restricted`, each
available rule name carries evidence of acceptance. In `Static.Guarded`,
an application requires a separate permission premise. At every step
`Static.insert` moves the evidence from the name to that premise.
Since only inputs can supply permission, `invert` recovers acceptance
and `erase` rebuilds the restricted proof. This preserves derivability
of every ordinary atom, without identifying proofs or their minimal
grounds. Rule bodies are finite lists, possibly empty.

Suppose instead that ordinary premises can issue a permission. Insertion
still works. At fixed grants and acceptances the reverse translation
works for all ordinary atoms exactly when the restricted closure respects
every rule whose permission has a guarded proof. Necessity follows by
inserting the body proofs, applying the rule and translating back.
For sufficiency, induction recovers each body premise in the restricted
closure, where any route to the head suffices (`Explicit.necessary`
and `Explicit.sufficient`).

We can test this condition using the restricted closure alone. For each
producer, whenever that closure contains both the producer’s premises
and the licensed rule’s premises, it must contain the head. The producer
would then supply a permission (`inspect`). Conversely, induction on
the two sets of premise proofs recovers the head by this test (`recover`).
For example, if K itself licenses `cross`, both sets require just K.
The shorter record with `cross` withheld fails the test because it lacks P
(`Permissions.XII.failure`). The full record passes by the direct grant
(`Permissions.XII.harmless`). A new permission can leave every answer intact.

### Can both readers keep their answers while their common answer changes?

Suppose the reader who withholds `cross` keeps both participles of
Anathema XII, while the reader who accepts it keeps only crucifixion.
Each can now affirm suffering. The first cites *παθόντα σαρκὶ* and
the second infers suffering from crucifixion. Yet the first reader
cannot offer the inference as common ground, and the second cannot
offer the direct grant. Intersecting their grants and accepted rules
before drawing conclusions leaves only K in play. Neither P nor its
denial follows, so the common answer is OPEN.

If K itself licenses `cross`, the same shared premise supplies both
permission and the evidence needed to use it. The common answer becomes
SUPPORTED even though neither reader gains a single conclusion
(`Permissions.XII.individual`, `common-open` and `common-supported`).
Pooling would already have supplied both routes to P and concealed
the change. The experiment leaves the reading of Cyril’s words fixed.
It shows why preserving each reader’s answers gives an editor too
little reason to treat an inference as common ground.

The one-context test above applies directly to the intersection. What
can the two individual tests contribute? In
[`Permissions.Comparison.transfer`](Agreement.agda), a producer is
conservative for a reader if every conclusion obtainable with it already
has a restricted proof. Consider any producer whose premises and whose
licensed rule body have restricted proofs on common grounds. Projecting
each grant and each rule acceptance in those proofs to either reader
lets that reader apply the individual test. Thus `separate` supplies
two restricted proofs of the head, possibly by entirely different routes.

Under these individual hypotheses, common conservativity is equivalent
to recovering **one proof from common inputs** for each such head
(`Reconcile`). Necessity follows from the test at the intersection
alone. Conversely, applying this recovery to the two proofs just
obtained supplies precisely the common test that `recover` needs.
There is no obligation to reconcile other conclusions the readers
happen to share. In XII the obligation arises for P itself, and
`no-reconciliation` proves that it cannot be met. The impossibility
of a proof here supplies no signed denial of suffering.

The Agda example isolates `cross`. The [executable comparison](../tests/test_grounds_common_rule.py)
keeps the other registered rules available across all sixteen ordered
pairs formed from the two records and two acceptance choices. Both
individual closures stay fixed in nine pairs. Only the two orders of
the pair above change their common closure among those nine. Permissions
and the trial producer stay outside the dialogue certificates. From the
repository root the checks run with

```sh
python3.12 -B -m unittest tests.test_grounds_common_rule
(cd agda && agda --safe --without-K --no-libraries All.agda)
```

### What survives a temporary agreement?

In [Conversation.agda](Conversation.agda) the reader supplies a
`Script Γ Δ` and a voice. Now even the inclusion follows from the script.
For that voice, `scriptInclusion` keeps earlier grants with `old` across
`commit` and `adopt`, composes inclusions in sequence and uses the identity
for a report, an answer, a joint query or a whole `within` block.
`preserveSpeaker` applies transport to this inclusion. Applying it to each
voice’s own proof gives `preserveShared`. Either proof would suffice for
the pool, so `sharedToPool` chooses A’s. A proof that already draws on
both speakers needs a different construction. `preservePool` keeps the
supplier `via s` at each leaf and moves its grant by that voice’s inclusion.

Consider a shortened [case 10](../sources/10-premises/dialogue.txt).
The [mapping of Cyril’s second letter](../sources/04-ephesus/case.json#L8-L15)
(`431`, “Cyril II, union and birth”) gives the child’s human birth,
identity with the Word and the Word’s divinity together. This hypothetical
trial divides them between two speakers. It starts in a fresh session of
`python3.12 -B dialogue.py` at the repository root with no books, local
grants or readings.

```text
use none
A + born(child,mary,human)
B + god(word)
push
B + sameperson(child,word)
B ? theotokos(mary)
A ? theotokos(mary)
A&B ? theotokos(mary)
A - theotokos(mary)
A&B ? theotokos(mary)
pop
A&B ? theotokos(mary)
```

Both private answers are OPEN. Only the pool can use B’s identification
to attribute the birth affirmed by A to the Word (`birth`), then use B’s
divinity premise to derive the title (`title`). Its SUPPORTED becomes
BOTH when A denies the title. The denial adds a sign while the pooled
proof survives. A proof that the title was impossible would instead
take that very derivation to the empty type.

After `pop` the pool returns to OPEN in this fragment. The inclusion for
the whole block relates its entry to its exit. It gives no map from the
interior back out. [Omitting B’s identity commitment](../tests/test_proof_guide_transport.py)
leaves both private replies unchanged, but the pool now goes from OPEN
to OPPOSED inside the block. A’s denial alone cannot supply the missing
affirmation.

This difference limits what two answers can tell us. Given the two
inclusions into a common context and all three certificates,
`VerdictJoin.joint-bound` applies monotonicity twice. The join of the
private verdicts is a **lower bound** on the joint verdict. Two OPEN
answers give the weakest bound in the table. In [Pooling.agda](Pooling.agda),
`noVerdictCombiner` compares the empty world with the three grants above
before A’s denial. The same pair of answers would have to predict both
OPEN and SUPPORTED, contradicting uniqueness of the pooled verdict in
each world. The [conversation guide](../docs/laws/Conversation.md)
shows which additional observations recover the argument.

### Which distinctions survive one loss?

Could either of two documents disappear without obscuring the difference
between the readings of “one will”? The [local mapping](../sources/07-wills/case.json)
gives two natural wills in both the Exposition on natural volitions
(`681`) and Cairo §8 (`2014`). The exact count rule therefore opposes
one natural will in each fragment. Only Cairo grants one personal will.

| Observer taken alone | Natural | Personal |
| --- | --- | --- |
| `681` | OPPOSED | OPEN |
| `2014` | OPPOSED | SUPPORTED |

Either row distinguishes the readings if any difference in verdict counts.
If we require explicit opposition against support, only Cairo qualifies.
OPEN records the absence of both signs in the selected fragment. It leaves
the council’s position on the personal count undecided.

[ResilientObservations.Deletion.classification](Separation.agda) proves the
criterion used in [Which witnesses distinguish the readings?](../docs/research/witnesses.md).
For one phrase, fix finite lists of readings and selected observers and a
function giving each observer’s answer to each reading. With decidable
equality of observer keys, the following conditions are equivalent.

* Every pair of distinct readings has a distinguishing observer initially
  and after deletion of any one selected key.
* Every such pair has two distinguishing observers with distinct keys.

The two witnesses can vary by pair. Repeating a key adds no protection
because deletion excludes all its occurrences. Given an initial witness,
`recover` deletes its key and takes the survivor as the second witness.
This direction needs no decision procedure. Conversely, `delete` compares
the first key with the lost key and uses the second if they coincide.
Neither direction tests equality of readings or answers. The caller supplies
the inequalities as evidence.

For a nonempty selection, `inhabited` recovers initial separation from
the survivors of any one deletion. With no observers there is no deletion
to try. [OneWill.vacuous and OneWill.missing](Separation.agda) show why the
deletion test alone then fails to guarantee two witnesses. With zero or
one distinct reading there are no pairs to separate, so both conditions hold.

`OneWill.certified` proves a `Status` for each cell from the corresponding
book alone. This distinction matters because B’s final context in
[case 07](../sources/07-wills/dialogue.txt) includes both books.
`OneWill.resilient` uses the table to exhibit a survivor for either loss. The
[Python test](../tests/test_theorem_resilient_observations.py) recomputes
the rows from separate closures and checks the equivalence on all binary
tables with zero through three readings and zero through three observers.
Applying the theorem phrase by phrase keeps the same selection throughout.
The [search for five documents](../tests/test_research_witnesses.py)
is a separate finite calculation. The proof neither certifies that minimum
nor predicts what pooling the grants would derive.

### Which answer was copied wrongly?

Suppose a reader recorded **(OPPOSED, SUPPORTED)** for “one will” in
the order `681`, `2014`. If the reader marks Cairo’s entry as unreliable,
the council’s OPPOSED identifies the natural reading. If the mark falls
on the council, Cairo’s SUPPORTED identifies the personal reading. A
known blank works the same way. OPEN, by contrast, is an answer we can
copy correctly or incorrectly.

Without the mark, either explanation fits. [OneWill.collision](Separation.agda)
uses `OneWill.certified` to supply the true verdicts from each book alone.
The natural reading requires one substitution at Cairo, where OPPOSED
became SUPPORTED. The personal reading requires one at the council,
where OPEN became OPPOSED. Each explanation proves the indicated
discrepancy and rules out a second erroneous key.

What would suffice to identify the reading? For a fixed table,
[ResilientObservations.uniqueReading](Separation.agda) takes three
distinguishing keys per distinct pair of readings. A copy assigns one
answer to each key. `Compatible` says that any two discrepancies for
one candidate have equal keys. This includes a flawless copy. Repeating
a key supplies neither a new witness nor a second error.

Suppose two distinct candidates fit. Wherever the second matches the
copy among the three witnesses, the first must differ. Two such matches
would therefore exceed the first candidate’s allowance. Even one match
would force errors at both remaining keys for the second candidate.
That rules out a match at each witness and hence contradicts the second
allowance. This argument (`incompatible`) needs no equality decisions.
Decidable equality of **readings** lets `uniqueReading` return an equality
of labels. Neither keys nor answers need decidable equality. The result
guarantees at most one compatible reading and supplies no existence test.

Why can’t two distinguishing keys give the same guarantee? Suppose we
can name keys `a` and `b` that cover every disagreement between two
readings. [ResilientObservations.sharedCopy](Separation.agda) takes the
first reading’s answer at `a` and the second’s everywhere else. The
second reading can fault only `a`. Any error for the first must be a
disagreement away from `a`, which the cover places at `b`. The result
packages this copy with both proofs of compatibility. Taking the council
as `a` and Cairo as `b` gives precisely **(OPPOSED, SUPPORTED)** above.

The construction needs a decision only on whether a key equals `a`.
It compares neither answers nor readings. A single disagreement permits
the same name twice, and repeated occurrences of a key receive the same
answer. When there are no disagreements, the empty cover (`none`) lets
us copy the first reading throughout, even with no keys to name. This
converse requires evidence of a cover. Merely refuting the existence of
three witnesses does not supply the names or the decision procedure.

The [regression](../tests/test_theorem_resilient_observations.py) finds
exactly one other collision, **(OPEN, OPPOSED)**, among all 16 records.
For zero through five binary keys it checks uniqueness on tables of up
to three readings by generating every unchanged and single-bit copy.
For each pair it also tries every binary record, with the keys listed
once and then twice. A shared copy exists exactly when the readings
disagree on two or fewer distinct keys.

### Does a second count protect the reading?

Cairo §8 grants both one personal will and two natural wills. A reader
could therefore answer SUPPORTED twice by changing the sense of “will”
between questions. To recover a single reading, we have to suppose that
the reader kept the same sense for both questions in both documents.
[JointWill.certifiedAnswer](Separation.agda) gives the answers in the
order **(one will, two wills)** from each book alone.

| Document | Natural | Personal |
| --- | --- | --- |
| `681` | (OPPOSED, SUPPORTED) | (OPEN, OPEN) |
| `2014` | (OPPOSED, SUPPORTED) | (SUPPORTED, OPPOSED) |

The identical natural answers come from a count of two in each book.
On the personal reading, Cairo’s count of one excludes two. If one
acting subject already implied one personal will, the council’s answers
would match Cairo’s on this reading too. The [selected council clauses](../sources/07-wills/README.md)
and rules leave both personal questions open.

All four positions distinguish the readings. [JointWill.uniqueAnswerReading](Separation.agda)
uses three of them, both council answers and Cairo’s first, to instantiate
`uniqueReading`. Thus even with one unmarked substitution, at most one
reading fits. The two council answers can serve as distinct keys because
the allowance concerns a single copied answer, even though the answers
depend on the same passage.

Suppose instead that a copyist could replace a whole row. A copy with
(OPPOSED, SUPPORTED) for the council and (SUPPORTED, OPPOSED) for Cairo
retains the natural reader’s council and the personal reader’s Cairo.
[JointWill.blockCollision](Separation.agda) uses the same two-key cover
as `OneWill.collision`, now copying a pair of verdicts at each key.
Each explanation requires changing two answers in just one document. The second
question added a distinction within each row without giving us a third
document. The regression checks all 256 copies under both allowances,
including the reverse mixture. The [collection-wide study](../docs/research/error-correction.md)
explains why the other twenty fragments leave the result unchanged.

```sh
python3.12 -B -m unittest tests.test_theorem_resilient_observations
(cd agda && agda --no-libraries Separation.agda)
```

### Gregory’s maxim

Gregory argues that what Christ did not assume he did not heal. If we grant
that the human intellect was healed, can we conclude that Christ assumed it?
[Healing.agda](Healing.agda) compares two ways of reading the denial in
Gregory’s maxim.

In `Reports`, the terms `Reports.undecided`, `Reports.conflict`, and
`Reports.author` distinguish a conditional, a trial objection, and Gregory’s
direct assertion. In `Constructive`, $A$ stands for assumption of the intellect
and $H$ for its healing. The maxim has type $(\neg A \to \neg H)$. Given $H$,
any denial of $A$ would give a denial of $H$, so we obtain $\neg\neg A$. The
last two definitions prove that recovering $A$ for arbitrary $A,H$ from these
inputs is equivalent to double-negation elimination. [Case
12](../sources/12-gregory/README.md) explains the change of logic.

### What forces two natural wills?

In [Chalcedon’s final confession](../docs/studies/07-wills.md#from-a-phrase-to-a-count)
(`451`), the numeral in *ἐν δύο φύσεσιν* counts natures. Why should it
also settle how many natural wills there are? Even if each nature has
a will, the two might share one. A stronger reading requires that the
will itself identify its nature of origin. A shared will would then
have to give two different answers.

[Independence.agda](Independence.agda) fixes one subject and gives each
nature one slot for a will and one for an activity. For either faculty,
$q(n)$ denotes the value assigned to the slot of nature $n$. The model
allows the two slots to share a value. It also supplies a **section**
that chooses, for each value, a slot mapped to it. A **reader** $r$
must recover the original nature from the value of either slot.
For the divine and human natures $D,H$, `recoverNature` and `readBack` give

$$
q(D)\ne q(H)\quad\Longleftrightarrow\quad
\exists r\;\forall n,\ r(q(n))=n.
$$

When the images differ, taking the nature of the chosen slot gives
a reader (`NatureReader.canonical`). Could another choice change the
answer? For every value $x$, the section supplies a nature $n$ with
$q(n)=x$ (`represents`). Every reader therefore returns $r(x)=r(q(n))=n$.
In `Independence.At`, `NatureReader.unique` proves this pointwise
agreement for any two readers of the same split quotient. Their
read-back laws already imply distinct images.

The section matters because it rules out unused values. Suppose the
two slots reach `first` and `second` in a carrier that also contains
`spare`. Both readers in `NatureReader.Unused` recover the right nature
on each slot, yet one returns divine at `spare` and the other human
(`NatureReader.Unused.disagree`). The [finite check](../tests/test_theorem_reader_unique.py)
enumerates all assignments and readers on carriers of one to three values.

Requiring recoverable origins for both faculties would force two wills
and two activities. With only the subject and natures fixed, `allFour`
realizes all four count pairs. Since the numeral in the confession
supplies no such test of origin, the [mapping of Chalcedon](../sources/05-chalcedon/README.md)
leaves both faculty counts open.

### Do two activities require two wills?

The [mapping of Constantinople III](../sources/07-wills/case.json#L16-L21)
(`681`, *Exposition*, natural volitions and action) grants both counts
directly. Suppose we knew only the activity count. What extra premise
would let us recover the will count?

Write $W(n)$ and $E(n)$ for the images of the will and activity slots
of nature $n$. The proposed premise is a function on **will images** with
$f(W(n)) = E(n)$ for each of the divine and human inputs. Pairing the
raw slots by nature is always possible. After identification, a shared
will must have a single output. Thus two distinct activities force two
distinct wills (`reflectsTwo`). Two wills can still map to one activity.

In [Independence.At](Independence.agda), `FacultyMap.classification` gives
the witnesses and obstruction for the canonical quotients. Its arguments
are the source and target faculties. The table keeps the counts in the
same order even when the arrow reverses.

| Natural wills | Activities | Will → activity | Activity → will |
| --- | --- | --- | --- |
| 1 | 1 | yes | yes |
| 1 | 2 | no | yes |
| 2 | 1 | yes | no |
| 2 | 2 | yes | yes |

Do these four rows exhaust the possibilities even if we change the
names of the faculty values? A section picks an occurrence for each
value. Its nature tag (`origin`) tells us how to find that value again,
since each nature has just one slot of the given kind. Thus if the
chosen tags for $q(D)$ and $q(H)$ agree, sending the common representative
back gives both values, so they coincide. Conversely, equal values must
receive the same tag from a single function. Comparing the two tags
therefore decides the count without assuming decidable equality on the
carrier. Either nature can represent a shared value. Choosing the human
slot in place of the divine one changes both tags together.

`FacultyMap.classify` returns the count with evidence for it. The
`only` proof excludes a second answer because it would make the same
images both equal and distinct. To see why this puts every quotient in
the table, we also need maps that preserve the two named inputs.

For any two split quotients of these slots, a map exists exactly when
identifying the source images implies identifying the target images
(`preserves` and `factor`).
Each nature has one occurrence per faculty, so the source section picks
a representative whose nature determines the output. If the other nature
represents the same input, the implication makes the outputs equal.
The target section supplies a preimage for every output (`split`).
That choice can fail to respect both natures, as the third row shows.
When compatible maps exist both ways, `roundTrip` proves they are inverse
on each element.

For a quotient and its canonical representative the counts agree by
construction. At one, both targets identify the images. At two, neither
source can identify them. In either case `factor` supplies both maps
(`Canonical.forward` and `Canonical.backward`). The two applications of
`roundTrip`, `backForward` and `forwardBack`, recover each original value
and each canonical value respectively. This explains why the first and
last rows both admit maps in both directions despite their different
counts.

The reader question is a special case of this comparison. Sending each
will to the tagged slot of its recovered nature gives a compatible map
to the two distinct slots. Projecting the tags after `FacultyMap.unique`
gives agreement of the readers. Both proofs use a more general fact,
`FacultyMap.determinedByImages`. For any output type, prescribing the
output on each $W(n)$ determines the function on the whole carrier
if a compatible function exists.
The prescription is $n$ for a reader and $E(n)$ for a faculty map.
If the inputs coincide, only the latter can work, and only when
$E(D)=E(H)$. Agreement is pointwise, without any claim of equality
between functions or between proof records.

The example computes the count for two distinct wills. In the third row
every compatible map from those wills to the single activity agrees with
`merge` even though there is no compatible return map.
On the will side, every reader agrees with the nature of the chosen slot.

```agda
{-# OPTIONS --safe --without-K #-}
module FacultyExample where

open import Base
open import Trinity
open import Independence
open At (standard sole)
open FacultyMap

willCount : Quotient volition → Count
willCount Q = Canonical.count (classify Q)

twoWills : willCount (quotient volition two) ≡ two
twoWills = refl

merge : CountMap volition activity two one
merge = fst (snd (snd (classification volition activity)))

noReturn : CountMap activity volition one two → ⊥
noReturn = fst (snd (classification activity volition))

agrees : (f : CountMap volition activity two one) (x : Occ volition) →
         Map.apply f x ≡ Map.apply merge x
agrees f = unique f merge

W : Quotient volition
W = quotient volition two

readsWill : (r : Occ volition → Nature₂) → NatureReader.Reads (image W) r →
            (x : Occ volition) → r x ≡ origin W x
readsWill r law = NatureReader.unique W r (origin W) law
                    (NatureReader.canonical W (counts volition two))
```

The [Python check](../tests/test_theorem_faculty_map.py) enumerates every
function on the four pairs of image sets in both directions. It also
checks both round trips for each choice of shared representative and
each labeling of a two-element carrier. The theorem classifies a given
assignment of natural faculties. Since all four rows retain the same
acting subject, its unity cannot select the last row. The mapping of
the *Exposition* supplies those two counts directly, while the
[personal will in Cairo §8](../docs/studies/07-wills.md) belongs to a
separate count. Neither passage needs the hypothetical map for the
dialogue to reach its verdicts.

### Must two wills agree?

In the [local account of the *Exposition*](../sources/07-wills/README.md)
the human will follows the divine. If the same person acts in both
natures, what does “follows” add? The [mapping for `681`](../sources/07-wills/case.json#L8-L21)
records one subject, two natural wills and two activities. It also grants
`concord` and the signed denial `!opposition` separately.

Consider just one decision. Suppose each will selects one of two
alternatives, left or right. In [`FixedCounts.witnesses`](Independence.agda)
the divine will selects left in both models. Changing the human choice
from left to right breaks agreement while leaving the acting subject
and both faculty counts untouched. The second model therefore tests
what the numerical clauses alone can establish. Equality of choices
cannot even tell us **which** will follows the other.

One might understand unity of agency more strongly. Suppose the subject
alone determines the choice. For a will $W(n)$ belonging to nature $n$,
write $o(W(n))$ for its choice and $s(n)$ for its subject. The stronger
reading requires **one** function $r$ from persons to choices satisfying

$$
o(W(n)) = r(s(n)) \qquad (n = D,H).
$$

Since both natures have the same subject, the right side gives the
same answer twice (`VolitionalAgreement.throughSubject`). Allowing a
different function for each nature would admit the split choice again.
For any split quotient of wills and any output type, the section lets
`FacultyMap.determinedByImages` extend this conclusion to every will
in the carrier (`VolitionalAgreement.common`).

Conversely, if the choices agree, assigning their common value to every
person supplies such a function (`VolitionalAgreement.fromAgreement`).
The [finite check](../tests/test_theorem_agreement_map.py) shows why
this construction explains so little about the other persons. With
three persons and two alternatives, four functions fit each agreeing
pair because the two persons outside the decision can answer freely.
Factorization thus expresses exactly agreement on this decision. It
supplies neither a direction of following nor a count of personal wills,
and adds no rule to the dialogue.

## Relational comparison

Two accounts can disagree about who stands in a relation and still exhibit a
common pattern. The [mathematical study](../docs/patterns/README.md) works
through examples. The order below takes us from the simplest diagrams, a fork
and a chain, to the maps that let us compare them and the limits of what we can
recover.

| Module | Definitions or results |
| --- | --- |
| [Base](Base.agda) | Positions, fork, chain and equality lemmas |
| [Trinity](Trinity.agda) | `Tri`, [compatibility of origin tables](#can-one-model-admit-both-accounts-of-procession), `noUnit`, the incarnational family and tagged slots |
| [Origins](Origins.agda) | A relational procession witness and an obstruction to a common source constructor |
| [Patterns](Patterns.agda) | Many-sorted signatures, homomorphisms, product, pairing, pointwise uniqueness and `CoreOf.bound` |
| [Comparisons](Comparisons.agda) | Cores of size 2, 4, 9 and 3, with path and disjunction counterexamples |
| [Nine](Nine.agda) | Injectivity lemma for the product with coordinatewise apartness |
| [Fourfold](Fourfold.agda) | Boundary witnesses and the missing middle role |
| [Manifestation](Manifestation.agda) | Factorization through response laws and a limit on recovering origins |

### Can one model admit both accounts of procession?

In the [Spirit clause attributed to Constantinople I](../sources/catalog.json#L79-L94)
(`381`), the Son appears alongside the Father in the account of worship.
Does naming the Father in the preceding account of procession exclude a
joint source? The [Florence dialogue](../sources/09-florence/README.md)
reads “from the Father” inclusively. On that reading both documents
support it, although only the mapping of *Laetentur caeli* (`1439`)
supplies joint origin. The stronger reading “from the Father alone”
would give the first speaker grounds to deny what the second affirms.

The [two tables](../docs/patterns/README.md#a-source-can-have-two-participant-positions)
let us isolate the force of that exclusion. Both record the generation
of the Son. For procession to the Spirit, `sole` lists a single source,
the Father, while `jointPrinciple` lists one joint source with places
for Father and Son. A profile requires its model to realize each listed
row (`admits`). It also requires every origin on the named positions
to occur in the table (`only`). This second condition makes the list
exhaustive.

In [Trinity.ProfileConflict](Trinity.agda), `determines` shows that if
every procession to the Spirit listed by one reading occurs with the
same source in the other, the readings are equal. The single source
alone distinguishes them in one direction, as `jointIsNotUnary` shows.
In the reverse direction the sole table has no place for the joint
source. On a fixed `Tri`, admission by the first profile followed by
closure under the second gives precisely this inclusion. Since the
readings are distinct, `incompatible` rules out both profiles on that
model. Either table's closure suffices when both sets of rows are
required. The argument needs no appeal to the distinctness of persons.

When both lists may be incomplete, `admitsBoth` realizes them together
in `unionModel`. The three persons remain distinct and eternal with one
essence. The model allows both procession rows, so the label `sole`
has lost its exclusive force. This [finite check](../tests/test_theorem_profile_conflict.py)
varies just the three rows. The resulting model differs from the
[product comparison](Origins.agda), where a single witness pairs the
two sources across separate models. Neither construction adds a denial
to the creed. Exclusivity remains `OPEN` for the selected `381` fragment.

### When does renaming preserve distinct sources?

In [Augustine, *De Trinitate* V.14.15](../sources/13-procession/README.md),
Father and Son are one principle relative to the Spirit. What would we
lose by representing that unity with a single name? The [case 13
mapping](../sources/13-procession/case.json) records the count of one
separately from the claim that Father and Son act together as origin.
On a narrower reading that grants only the count, two principles would
still be excluded. But procession from the Son would remain open in
this fragment because the rule `jointson` would lack its premise.

The [source type](Trinity.agda) lets us isolate the effect of changing
names. A source has either one participant or two ordered places in a
single expression. If a map sends both Father and Son to `x`, then
`joint a b` and `joint a a` both become `joint x x`. The latter still
differs from `single x`. Repetition is legal in the type even though the
[closed procession table](../docs/patterns/README.md#a-source-can-have-two-participant-positions)
for `jointPrinciple` admits only `joint a b` as the Spirit’s source.

For any function between person types in Agda’s `Set`, `lift` applies
the function in each place. By `SourceFunctor.identity` and
`SourceFunctor.composition`, leaving names unchanged preserves each
expression, and two successive changes give the same result as their
composite. Both laws compare values at each source.

Where [`splitInjective`](Origins.agda) recovers a source from two
projections together, `SourceFunctor.preserves` and
`SourceFunctor.reflects` tell us when one map suffices. Its lift is
injective exactly when the person map is injective. Equality of the
images then forces equality in each place. Conversely, even restricting the test to
`joint p p` suffices (`SourceFunctor.repeated`), since identifying
two people also identifies their repeated joints.

In either closed profile, `Profile.distinct` separates the three names.
Hence `SourceFunctor.profileSources` separates every source built from
them, including expressions absent from the table. This leaves the
reading of Augustine fixed. Neither the number of principles nor the
truth of an origin claim follows from the distinctness of expressions.
The [finite check](../tests/test_theorem_source_functor.py) tests all
27 maps of three people to themselves on all 12 sources.

## Which single context suffices?

In [Cyril’s second letter and Leo’s Letter 28](../sources/04-ephesus/README.md#god-suffered),
asking whether the Word suffered in the flesh yields `SUPPORTED`
for both fragments. The [other reading of “God suffered”](../docs/language.md#what-a-document-can-settle)
distinguishes them. The mapping of Cyril’s §2 (`431`) includes a denial
of suffering in the divinity, while the editor takes Leo’s contrast
in the opening paragraph of V (`Leo28`) to specify the human respect
of the crucifixion. Asked whether the Word suffered in his divinity,
the two fragments therefore yield `OPPOSED` for Cyril and `OPEN` for Leo.
For these two documents and these two questions, keeping just the
divine question preserves every distinction in the verdicts. Reading
Leo’s contrast as a denial too would remove the distinction before
we chose which question to keep.

Here each document is an origin, each question a context and each
verdict a response. The proof takes this table as given. It cannot decide
which reading of Leo to adopt, and equal verdicts can conceal different
grounds. For Cyril the attribution of suffering in the flesh depends
on the identity of the child and the Word. For Leo it follows from
the crucifixion.

### What makes a selection lossless?

Fix a ground in any `Lambda` system. A map `pick : I → C` selects
contexts, possibly with repetitions. Two origins are `Same` if their
responses agree at every context and `Tied` if they agree at every
`pick i`. By [ContextRestriction.coarsen](Manifestation.agda), every
pair already alike remains tied. Dropping columns can merge rows but
can never separate them.

The selection is **lossless** when every tie also implies `Same`.
[ContextRestriction.criterion](Manifestation.agda) gives an equivalent
test. Every question `ask : O → R` that gives one answer per full row
must still give one answer per selected row. Losslessness guarantees
this because tied origins have the same full row. Conversely, evaluation
at any omitted context is itself such a question. If even one omitted
answer varies within a tie, it witnesses the loss.

A split surjection supplies a uniform guarantee. Given a section
`s : C → I` with `pick (s c) ≡ c` for every `c`, the observation at
`s c` settles agreement at `c` for any law
([ContextRestriction.splitSuffices](Manifestation.agda)). Whether a
particular law needs that much coverage depends on what its columns
can distinguish.

### Can a context be omitted entirely?

In the [two-bit example](../docs/patterns/README.md#a-different-universal-question),
an origin is a pair of bits. At ground `tt` in `demo`, the first bit
chooses a response law. The second bit can vary freely in either row.

| First bit | Response at `lo` | Response at `hi` |
| --- | --- | --- |
| `lo` | `lo` | `lo` |
| `hi` | `lo` | `hi` |

Suppose two origins give the same answer at `hi`. They must then agree
everywhere, since every origin answers `lo` at `lo`. This is the argument
of `fromHi`. Conversely, `restrict` takes pointwise agreement (`Same`)
to agreement on any finite list of contexts (`Agree`).

[FiniteAdequacy.classification](Manifestation.agda) proves that a list
is adequate for **every pair of origins** exactly when it contains
`hi`. In the necessity proof, each leading `lo` can be discarded because
its equality holds for every pair. If the list runs out, the origins
`(lo , lo)` and `(hi , lo)` agree on every listed observation yet differ
at `hi`. The same pair witnesses both
[FiniteAdequacy.emptyFails](Manifestation.agda) and
[FiniteAdequacy.loFails](Manifestation.agda).

Thus [FiniteAdequacy.singleton](Manifestation.agda) gives the unique
shortest list. With a single index sent to `hi`, the same argument
proves [DemoRestriction.hiLossless](Manifestation.agda). No section
can supply an index for `lo` ([DemoRestriction.hiNotSplit](Manifestation.agda)).
Sending the index to `lo` instead merges the two rows
([DemoRestriction.loLoses](Manifestation.agda)).

An arbitrary index type may offer no way to search for an occurrence
of `hi`. [DemoRestriction.classification](Manifestation.agda) gives the
exact condition even then. It must be impossible that every index
selects `lo`. Otherwise the pair above would be tied. Conversely, if
tied origins differed at `hi`, each selected context would have to be
`lo`. Since equality of bits is decidable, ruling out that difference
establishes agreement at `hi` without producing an index. Even the full
law leaves `(hi , lo)` and `(hi , hi)` indistinguishable (`Example.hidden`),
so a record of the answers can dispense with the second bit.

### What if the record keeps only affirmations?

Even a copy that preserves both questions about suffering can make
Cyril and Leo look alike. Suppose a copyist places a mark beside a
question whenever the fragment supports the claim and leaves a blank
otherwise. Both copies carry a mark for suffering in the flesh and
a blank for suffering in the divinity. Cyril’s signed
denial has become indistinguishable from the absence of either sign
in the selected passage of Leo. A copy marking denials instead would
distinguish the two at once. Both conventions discard information
about verdicts, yet only the first loses a distinction between these
two rows. The readings and their consequences stay fixed throughout.

While `pick` selects the questions, a map `f : R → S` changes how
the answers are reported. At a fixed ground, the same map applies at
every selected context. By [Postprocessing.preserve](Manifestation.agda), origins
that agree at every `pick i` still agree after applying `f`. No change
of labels can recover a distinction lost by omitting a question.
If `f u ≡ f v` implies `u ≡ v` for all states, then
[Postprocessing.reflect](Manifestation.agda) recovers agreement at each
selected context. Taking `pick` to be the identity gives both directions
for the full response laws. The denial marks above show why injectivity
can be more than a particular comparison needs.

In the two-bit table, however, the rows differ at just one place.
[DemoPostprocessing.classification](Manifestation.agda) proves that
the reported rows determine the full laws exactly when the selection
is lossless and the state map is injective. Each bit occurs at `hi`
and the responses at `lo` already agree, so merging the bits leaves
no other context to distinguish them. Even with both contexts retained,
sending both bits to `lo` gives identical copies for `(lo , lo)` and
`(hi , lo)` ([DemoPostprocessing.eraseLoses](Manifestation.agda)).
[DemoPostprocessing.noDecoder](Manifestation.agda) rules out any
function of that copy which always returns the original answer at
`hi`. This loss concerns the first bit, which a reader could previously
recover. The second was hidden from the start.

### Can every harmless merger be made at once?

In Cyril’s second letter (§2), a denial of divine suffering accompanies
an affirmation of suffering in the flesh. Either answer distinguishes
his fragment from the [close of Arius’s letter to Eusebius](../sources/01-nicaea/README.md)
(Theodoret, *Church History* I.4), where the selected claims concern
the Son’s generation and existence. The two questions about suffering
remain open there. If we need only to tell these fragments apart, which
distinction can we afford to lose?

| Fragment | `suffered(word,human)` | `suffered(word,divine)` |
| --- | --- | --- |
| Cyril (`431`) | SUPPORTED | OPPOSED |
| `Arius` | OPEN | OPEN |
| Leo (`Leo28`) | SUPPORTED | OPEN |

For the first two rows, giving OPEN the same label as SUPPORTED leaves
the divine question decisive ([Suffering.mergeSupport](Manifestation.agda)).
Giving it the same label as OPPOSED leaves the human question decisive
([Suffering.mergeDenial](Manifestation.agda)). A report that allowed both
mergers would make the rows identical ([Suffering.incompatible](Manifestation.agda)).
Although two labels suffice, no lossless report accommodates every
lossless choice of which answers to identify
([Suffering.noCoarsest](Manifestation.agda)). Counting labels cannot
decide this question. The [study of translation loss](../docs/research/translation-loss.md)
fixes two labels and asks how few distinctions between cells must be
lost. Here the unit of comparison is a whole row.

More generally, a report is **lossless** when agreement on its selected,
recoded answers implies agreement on the original answers everywhere.
It is **coarsest** when it is lossless and its equality relation on states
contains that of every lossless report for the same selection. The bit
example forces injectivity. For other tables we can test a proposed
lossless report one pair at a time.

Given decidable equality on response states, [Recoding.merge](Manifestation.agda)
replaces `u` by `v` and fixes everything else. A single merger needs only
a test for equality with `u`. A coarsest report must identify the pair
whenever this replacement is lossless ([Recoding.necessary](Manifestation.agda)).
Conversely, suppose any lossless report gives `u` and `v` the same label.
Replacing `u` by `v` before applying that report changes none of its
answers, so the replacement alone is lossless
([Recoding.isolate](Manifestation.agda)). Thus a lossless report covering
all such pairs already contains every competitor’s equalities
([Recoding.sufficient](Manifestation.agda)). The argument needs no
decision procedure for equality of labels or for losslessness.

Why does Leo change the result? In the [reading of Letter 28, V, opening
paragraph](../sources/04-ephesus/README.md#god-suffered), crucifixion in
the flesh entails human suffering by `cross`. Cyril reaches the same
answer by `passion`, identifying Mary’s child with the Word. Only the
divine answer separates them, while only the human answer separates Leo
from Arius. OPEN must therefore remain distinct from both signed answers.
Combining SUPPORTED with OPPOSED still distinguishes all three rows by
the positions of their open answers. That merger gives the unique
coarsest partition of the three occurring verdicts. It preserves the
distinctions between rows even though a single mark no longer tells
the reader which sign was present.

Reading Leo’s contrast with divinity as a denial would duplicate Cyril’s
row and restore the original obstruction. On the [registered reading](../docs/language.md#what-a-document-can-settle),
the contrast locates the crucifixion in the human nature. Neither sign
of divine suffering follows in this fragment. Even with that reading
fixed, the qualification *occurring* matters.

Suppose the report must also assign a label to BOTH, the verdict for
a claim whose two signs are derivable. No cell here contains it. Giving
BOTH the label of OPEN therefore leaves every answer intact, as does
giving it the label of SUPPORTED instead. A coarsest report would have
to allow both choices at once. It would then give OPEN and SUPPORTED
the same label, erasing the one difference between Leo and Arius.

The [finite comparison](../tests/test_theorem_coarsening.py) takes the
same three rows from separate closures in each calculation. Of the five
partitions of the occurring verdicts, two preserve the rows and one is
greatest. Of the fifteen partitions of all four verdicts, seven preserve
the rows and none is greatest. The seven arise because BOTH can stand
alone or join any existing block. That gives four extensions of the
three separate verdicts and three of the partition combining the signs.
Agda reaches the same two decisions on the displayed rows
([RecodingChecks.occurringStates](Manifestation.agda) and
[RecodingChecks.unusedState](Manifestation.agda)). The correspondence
between those rows and the passages still depends on the readings above.

### When does a coarsest report exist?

With the human question alone, the decision again rules out a coarsest
report ([RecodingChecks.inadequate](Manifestation.agda)), but for a
different reason. Omitting the divine question already makes Cyril and
Leo indistinguishable, so [Postprocessing.necessary](Manifestation.agda)
rules out **every** lossless report. With both questions retained,
reporting each verdict unchanged works. The difficulty with BOTH arises
only when we ask for one report that admits every harmless merger.

In fact, given decidable state equality, if any state is absent from
all selected answers, a coarsest report exists **exactly when all
original rows agree pointwise**. Suppose such a report exists. Its
losslessness guarantees that the selection itself suffices, so replacing
the absent state by any other state is harmless. The report must give
every state the absent state’s label. All reported rows now agree, and
losslessness forces agreement at every original context
([Unused.agreement](Manifestation.agda)). Conversely, if all original
rows agree, [Unused.constant](Manifestation.agda) supplies a coarsest
report with one label. The common row may still vary from one question
to another. This argument needs no finite bound.

Consider three copies of Cyril’s row, with all four verdicts available.
Each copy affirms human suffering and denies divine suffering. Giving
both answers one label erases the contrast within each copy, yet it
loses no distinction between copies. [RecodingChecks.identicalRows](Manifestation.agda)
checks that the decision returns the constant report sending every
verdict to SUPPORTED, the first state listed. Here SUPPORTED serves as
a label. Cyril’s denial remains in the original row.

This example suggests a shortcut that works even when every state
occurs. For a nonempty enumeration, [FiniteRecoding.decide](Manifestation.agda)
first tests the report that sends every state to the first one listed.
If it is lossless, it is already coarsest because it identifies every
pair of states. The choice of first state affects only the name of the
label. An empty covering enumeration leaves no state to choose and no
pairs to merge, so the identity on the empty type suffices
([RecodingChecks.emptyStates](Manifestation.agda)).

When the original rows differ, the constant report fails. The decision
then checks whether the unchanged selection suffices. If it does,
we still need to find which mergers can coexist. Starting with separate states,
[FiniteRecoding.candidate](Manifestation.agda)
joins the current classes of each pair whose **isolated** merger passes
[FiniteRecoding.decideLossless](Manifestation.agda). Testing the pair
against the original table matters. If we tested it after earlier
mergers, we could keep the first harmless choice for Cyril and Arius
and silently discard the second.

The resulting partition contains every required pair
([FiniteRecoding.coversPairs](Manifestation.agda)). It also makes the
fewest identifications consistent with those requirements. At each
join, any report covering the pairs already gives the two representatives
the same label, so the join preserves its answer for every state
([FiniteRecoding.least](Manifestation.agda)). If the candidate loses a
row distinction, every prospective coarsest report loses it too.
Otherwise the pair criterion certifies the candidate itself.

With covering enumerations of origins, original contexts, selected
indices and states, and a decision procedure for state equality, the
Agda application is

```agda
FiniteRecoding.decide M g pick origins contexts indices states _≟_
```

The pair construction considers all ordered pairs of listed states
before testing the combined report. Each losslessness test checks
whether any two origins agree on the recoded selection yet differ at an
original context. Repetitions are allowed. The result supplies a report
using states as labels or rules out a coarsest report into **any** small
label type, even one without decidable equality.

### Can a report recover what a passage grants directly?

In Cyril’s twelfth anathema the two participles *παθόντα σαρκὶ* and
*ἐσταυρωμένον σαρκὶ* put suffering and crucifixion together in the
confession required of the reader. Leo’s *crucifixus dicitur ac sepultus*
pairs crucifixion with burial. The [catalog excerpts](../sources/catalog.json)
(`cyril-cross` and `leo-cross`) help explain why the
[editorial mapping](../sources/04-ephesus/README.md#god-suffered)
grants human suffering directly for `Cyril12` but derives it from
crucifixion for `Leo28`. What would a reader of the verdicts alone
be able to tell about that choice?

| Fragment | Human suffering | Divine suffering | Direct grant of `suffered(word,human)` |
| --- | --- | --- | --- |
| Cyril’s second letter (`431`) | SUPPORTED by `passion` | OPPOSED | No |
| `Arius` | OPEN | OPEN | No |
| `Leo28` | SUPPORTED by `cross` | OPEN | No |
| `Cyril12` | SUPPORTED directly | OPEN | Yes |

Only the two verdicts enter the report. The notes on their grounds
explain why the last two rows coincide even though the direct grants
differ. Each row comes from closing one document separately. In
particular, the denial in the second letter does not carry over to the
anathema. OPEN records the absence of both signs in the selected
fragment, and a “No” in the last column records absence from the grants.
Neither supplies a signed denial.

With **both verdicts** as the target, duplicating Leo’s row changes
nothing. Of the five partitions of the three occurring verdicts,
the discrete partition and the one combining the two signs still
suffice. The latter is greatest ([TargetChecks.bothAnswers](Manifestation.agda)).
But suppose the reader needs **only the human verdict**. Both columns
remain available as evidence. OPPOSED can now share a label with OPEN
because the distinction between the second letter and Leo no longer
matters. The partition combining the signs still works too. A greatest
report would have to accept both mergers, thereby identifying SUPPORTED
with OPEN and losing the distinction between Leo and Arius. Weakening
the target has increased the number of adequate partitions to three
while destroying the greatest one ([TargetChecks.humanAnswer](Manifestation.agda)).

For **direct attribution** even the unchanged verdicts fail
([TargetChecks.directGrant](Manifestation.agda)). Every uniform change
of labels leaves Leo and the anathema tied
([TargetChecks.collision](Manifestation.agda)). The same difficulty
would persist if a reader could ask about every consequence of these
two grants, since `cross` already supplies the only grant Leo lacks
([pooling and comparison](../docs/research/theory.md#which-distinctions-between-presentations-matter-under-which-operations)).

In Leo, Letter 28, V, opening paragraph, the
[source notes](../sources/04-ephesus/README.md#god-suffered) take the
suffering phrase to identify the human respect. Counting it also as
a direct assertion would give the last two rows the same attribution
without changing either verdict. On these four documents that trial
reading makes the direct grant recognizable by the combination of
SUPPORTED for human suffering and OPEN for divine suffering.
The [partition test](../tests/test_theorem_coarsening.py)
then finds the same two adequate partitions as for both answers.
The Latin excerpt alone does not decide how to read the following contrast.

### Which distinctions must a report preserve?

[TargetRecovery.targetCriterion](Recovery.agda) asks which questions
suffice for a target within a budget. Here the selection stays fixed
and one map relabels the answers across all selected questions. A
report is **adequate** if every pair of origins tied on those reported
answers satisfies a specified relation `Agree x y`. For a value to
be recovered, this means `target x ≡ target y`. For an entire response
law it means pointwise agreement, exactly `At.Same` in the earlier
proof. No equality of functions is required.

The merger argument now explains all three cases. Any identification
made by an adequate report is safe in isolation, since applying the
original report after that merger leaves every label unchanged
([TargetRecoding.isolate](Manifestation.agda)). Hence an adequate
report is greatest exactly when it identifies every individually
safe pair ([TargetRecoding.necessary](Manifestation.agda) and
[TargetRecoding.sufficient](Manifestation.agda)). This criterion
requires decidable state equality. It needs neither a finite table
nor a decision about target agreement.

For a finite table the following application uses covering enumerations
of origins, selected indices and states. Here `compare x y` decides
`Agree x y`. Only the full-law specialization needs an enumeration
of original contexts to implement that comparison by scanning them.

```agda
FiniteTargetRecoding.decide M g pick origins indices states _≟_ Agree compare
```

After the constant shortcut, [FiniteTargetRecoding.decideAdequate](Manifestation.agda)
tests the identity. Its failure rules out every report (`none`), since
a tie survives any relabelling. Otherwise the least partition containing
the safe pairs either passes the same test (`found`, with a greatest
report) or loses a required distinction. In the latter case
[FiniteTargetRecoding.decide](Manifestation.agda) returns `noGreatest`
with the identity’s adequacy proof and a refutation of every proposed
greatest report. The original `FiniteRecoding.decide` specializes this
decision to full laws and returns `impossible` for both negative cases.
The Agda examples check the displayed inputs by reduction. The Python
test independently reads the grants and computes the two verdicts for
each document. Neither check adjudicates the reading of Leo.

### How many states must a record distinguish?

[Minimal.twoStates](Manifestation.agda) stores the response at `hi` as
a single bit. To answer a later question at context `c`, the decoder
returns the response of `(b , lo)` at `c`, where `b` is the stored bit.
This representative agrees with the original at `hi`, so `fromHi`
proves the decoder exact at both contexts.

Suppose another exact presentation encodes origins in a type `L`.
What determines a map from its states to these two rows?

* [Minimal.From.recover](Manifestation.agda) shows that evaluating a
  reachable state `encode o` at `hi` gives exactly the bit stored by
  `twoStates`.
* [Minimal.From.onto](Manifestation.agda) gives a preimage for each bit
  `b`, namely `encode (b , lo)`.
* [Minimal.From.unique](Manifestation.agda) proves that every map
  satisfying the recovery equation agrees pointwise with evaluation
  at `hi` on those states reached by **any** origin.

[Minimal.From.noSingleton](Manifestation.agda) rules out a single state.
It would identify the encodings of `(lo , lo)` and `(hi , lo)`, forcing
their different answers at `hi` to agree. Two states therefore suffice
and are necessary.

### When does the row recover the encoded state?

[Minimal.From.section](Manifestation.agda) sends `b` to `encode (b , lo)`.
By `onto`, projecting this state always returns `b`. In the other direction,
[Minimal.From.inverseCriterion](Manifestation.agda) proves that the following
conditions are equivalent for any exact presentation of `demo` at `tt`.

* For every origin `o`, `section (project (encode o)) ≡ encode o`.
* For all origins `x` and `y`, `Same x y` implies `encode x ≡ encode y`.

Origins with the same responses project to the same bit. If the round
trip fixes both encodings, both equal the state chosen for that bit.
Conversely, the chosen representative agrees with the origin at `hi`
and hence everywhere. The second condition then identifies their encodings.
These equations are pointwise on reachable states. They require neither
equality of functions nor any equation at an unused state.

What if the encoder keeps both bits? [Minimal.bothBits](Manifestation.agda)
stores the origin itself, so every state is reachable and evaluation
is exact. Yet `(hi , hi)` projects to `hi` and returns as `(hi , lo)`.
[Minimal.hiddenFails](Manifestation.agda) refutes the inverse in this case.
By contrast, adding an unused third label to the two-state presentation
leaves both reachable states fixed, whatever responses that label gives.

### When does naming the editor’s choice resolve a tie?

In [Vincent’s analogy of soul and flesh](../sources/catalog.json#L285-L301)
(*Commonitorium* XIV), does *non confundendo* warrant the technical
denial `!fusion`? The [mapping of Vincent14](../sources/05-chalcedon/case.json)
says yes. An editor might keep union and the denial of change while
withholding that identification. The difference matters to a reader
trying to recover which sense of “one nature” a lost heading named.

Under the registered readings, Vincent and [Cairo §§4–5](../sources/07-wills/case.json)
oppose fusion directly. [Constantinople III, Exposition following the five
synods](../sources/07-wills/case.json) instead counts two natures, which
excludes exactly one. The [comparison of copies](../docs/research/README.md#what-if-the-copy-omits-the-editors-decision)
asks what survives if an editor withholds one of these premises. To test
whether naming the withdrawal gives away the answer, we allow **both**
readings under each withdrawal. Each entry reports what follows from
that fragment alone. OPEN means that neither sign follows.

| Premise withheld | Lost heading | Vincent14 | 681 | 2014 |
| --- | --- | --- | --- | --- |
| Vincent’s denial | Fusion | OPEN | OPEN | OPPOSED |
| Vincent’s denial | Number | OPEN | OPPOSED | OPEN |
| Council’s count | Fusion | OPPOSED | OPEN | OPPOSED |
| Council’s count | Number | OPEN | OPEN | OPEN |

With Cairo erased, the first and last rows agree. One lost a denial
that would have answered the fusion question, the other a count that
would have answered the numerical one. A reader who knows that Vincent’s
denial was withheld can still use the council’s answer to distinguish
the first two rows. If the council’s count was withheld, Vincent does
the same work in the last two. Thus disclosure restores recovery even
though the name of the withdrawal alone never identifies the reading.

Suppose instead that both editors withheld Vincent’s denial and one
entry could be wrong at an unknown position. A [copy reporting opposition
at both the council and Cairo](../docs/research/error-correction.md#which-copies-fit-two-readings-after-each-withdrawal)
fits fusion if the council entry is wrong and number if Cairo’s is wrong.
Even a complete account of the withdrawal leaves that tie intact.

In `Reception` a world is an admissible explanation with an editorial
assignment and a target, here the intended reading. The relation
`possible x r` describes which records could arrive from world `x`.
It can admit several copies. The editor discloses a label computed
from the assignment. [Reception.Disclosure.criterion](Manifestation.agda)
says that a decoder exists exactly when any two worlds admitting the
same record and carrying equal labels have equal targets.

Why can the decoder use a witness that a record actually occurs?
It returns the target of the witnessing world. The condition proves
that changing the witness, even to one from a different world, cannot
change the answer for equal records and labels. Conversely, an exact
decoder that respects these equalities forces the two targets to agree.
That argument applies even to infinite families. It leaves a practical
difficulty when the reader has only the copy and the editor’s label.

### How does a reader find an answer from the copy alone?

For the first two rows, the surviving pair OPEN, OPEN identifies fusion.
The pair OPPOSED, OPEN with the same Vincent label cannot occur at all.
This impossibility differs from the ambiguity of the damaged three-entry
copy above, which has two explanations. [Reception.Disclosure.Finite.classify](Manifestation.agda)
distinguishes all three outcomes. It searches the admissible worlds for
a match to the given record and label. If there is none, `missing`
certifies absence. Otherwise the first match supplies a candidate target.
A second pass either confirms that target for every match or returns
a `clash` with two realizations of this key and a proof that their
targets differ. Repeated realizations of one answer cause no difficulty.

[Reception.Disclosure.Finite.search](Manifestation.agda) checks every
record against the label of every world. A collision ends the search.
If all checks succeed, they establish the earlier separation condition,
since any offending label would occur on one of the two worlds.
[Reception.Disclosure.Finite.lookupCriterion](Manifestation.agda) then
gives the stronger conclusion. Separation is equivalent to having a
`Lookup` whose only arguments are the received record and the disclosed
label. For the returned function `get`, `read (get r l)` gives the target
on every realization ([Reception.Disclosure.correct](Manifestation.agda))
and `nothing` on impossible keys, including unused labels. A collision
would force one answer to equal two provably different targets
([Reception.Disclosure.exclusive](Manifestation.agda)).

The inputs are lists covering the worlds and records, a decision for
each possible reception and equality tests for labels and targets.
With W world entries and R record entries, the search makes at most
R × W classifications, each scanning at most 2W entries. It needs
neither an enumeration of labels nor equality of functions. These
bounds concern the scans, excluding the cost of the supplied tests.
The choice of admissible worlds remains editorial. Recovery under these
two withdrawals cannot settle what Vincent meant by *non confundendo*.

### Which conflicts can disclosure resolve?

[Reception.Disclosure.graphCriterion](Manifestation.agda) puts the
assignments at the vertices of a graph. Each shared record joins its
two assignments by an edge carrying the two targets. Equal vertex
labels must imply equal endpoint targets on every edge. Keeping only
edges with provably different targets gives the familiar coloring
problem. A conflict loop defeats every labeling ([Reception.Disclosure.loop](Manifestation.agda)),
as in the second copy above. A proper coloring rules out unequal
targets at equal labels. To deduce equality from this double negation,
[Reception.Disclosure.coloringCriterion](Manifestation.agda) assumes
stable target equality, which follows if equality of readings is decidable.
The graph with both targets retained needs no such assumption.

The earlier selection problem returns when every origin has the same
label and a record agrees pointwise with its selected responses.
Two origins can then produce a common record exactly when they are
tied, since either selected row can witness a tie.
[ContextRestriction.decoderCriterion](Manifestation.agda) proves that
the selection is lossless precisely when every question invariant on
full rows has such a decoder. In particular, an omitted answer can
itself be the target.

### Finite checks of the examples

The [independent Python check](../tests/test_theorem_finite_adequacy.py)
uses bit multiplication and compares all 16 ordered pairs on every list
of length zero through three. The Agda proof allows any finite length.
The test also enumerates every encoder and decoder for one and two
labeled states. None of the four one-state candidates is exact. The two
exact pairs among 256 two-state candidates exchange the state labels.
With three labels the test checks all 81 encoders against all 64 decoders.
Of 5,184 pairs, 36 are exact. The 24 using two labels satisfy both
conditions. The 12 using all three distinguish two origins in one row
and fail both conditions.

The [context restriction check](../tests/test_theorem_context_restriction.py)
varies the response law across all 256 binary tables on four origins
and two contexts. For each of seven maps from zero, one or two indices,
it compares ties, invariant bit-valued questions and possible sections.
When the two columns report the two coordinates separately, keeping
only `hi` loses the first coordinate.

The [state map check](../tests/test_theorem_coarsening.py) pairs those
seven selections with all nine maps from two bits to three labels in
the demo. It also computes the two suffering verdicts for each letter
and compares the marks for affirmative and negative evidence.

The context restriction test also compares a Python model of the search
and the graph criterion with every binary answer function on realized
record and label pairs. It checks both endpoints of each collision and every
entry of each successful lookup. Four worlds have
assignments A, A, B and C. Across 256 relations to two records and
16 binary targets, hiding every assignment permits recovery in 1,454
cases. Distinguishing A alone raises that count to 2,500, while
distinguishing B or C alone gives 2,224 each. A occurs in two worlds,
so disclosing A separates more pairs. Full disclosure succeeds in
3,200 of the 4,096 cases. In every remaining case the two worlds at
A can yield the same record with different targets.

From the repository root the checks run with

```sh
python3.12 -B -m unittest tests.test_theorem_finite_adequacy
python3.12 -B -m unittest tests.test_theorem_context_restriction
python3.12 -B -m unittest tests.test_theorem_coarsening
(cd agda && agda --no-libraries Manifestation.agda)
```

## What the check establishes

The [interpreter](../casaubon/dialogue.py) starts from the premises and applies
rules to find their consequences. The [certificate
generator](../casaubon/certify.py) works backwards from a judgment to the
premises that support it. The searches use the same premises and rules, so both
could agree even if the editor had misread the source.

Agda checks the proof of each verdict against its emitted context. Historical
attribution, selection of passages, translation into grants, parsing, and
correspondence between a transcript and its emitted contexts remain human or
software responsibilities. The hand-written `Script` examples establish laws
for their own calculus. They do not verify the entire interpreter.

To compare the proofs on disk with those generated from the current
[case mappings](../sources/README.md), we can run `python3 -m casaubon check`
from the repository root. This comparison leaves the files untouched.
The command `python3 -m casaubon generate` rewrites exactly
`Councils.agda` and `Sessions.agda`.

The Python graph search is also independent. Agda proves the stated examples and structural laws. The [study](../docs/patterns/README.md#verification-and-scope) marks which arguments are given only in prose.
