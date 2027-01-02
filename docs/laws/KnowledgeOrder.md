# Adding grants preserves signed evidence

At the close of his second letter to Nestorius, Cyril of Alexandria
denies that the Word’s divinity took its beginning from Mary. How,
then, can he call her *Theotokos*, Mother of God? The indexed excerpt
gives us the denial. To reconstruct the argument for the title, we
draw on the local account of the wider letter. On that reading,
Cyril attributes a human birth to Mary’s child, identifies the child
with the Word, the Son of God, and affirms that the Word is God.
He can therefore call Mary the mother of God without making her
the source of divinity.

Suppose a reader accepts all three premises and, for the sake of
argument, denies the title. Has the reader found a flaw in Cyril’s
argument? We can still take every step that led to the title. What
we can no longer say is that the evidence speaks **only for** it.
The reader’s objection concerns Mary’s title. Cyril’s denial concerns
the origin of divinity.

Casaubon records affirmation and denial as separate *signs*. Either
can be a premise or a conclusion. Asking which signs we can derive
gives us a way to compare answers, the **knowledge order**. For two
verdicts v and w, we write `v ⊑ w` if w retains every sign in v.
The change from **SUPPORTED** to **BOTH** goes up in this order
because we gain a denial and keep the affirmation. In **OPPOSED**
we would have the denial alone.
Neither one-sided verdict includes the other. Both stand above **OPEN**,
where neither sign follows from the selected premises and rules.

We first trace Cyril’s argument to see why adding a premise under
fixed rules preserves each step. The dispute over Christ’s will then
shows how easily we can change the question while keeping its wording.
When two readers agree that the Word suffered, we ask what each can
prove and whether they could make the same argument. To answer that
last question we trace the proofs back to the books each reader needs.

Call each document or local assumption available to a reader a *grant*.
One document can supply several premises. In
[KnowledgeOrder.agda](../../agda/KnowledgeOrder.agda), Γ and Δ are
predicates describing access to grants before and after a change.
For each grant g, `Inclusion Γ Δ` lets us turn evidence of access in Γ
into evidence of access to **that same grant** in Δ. We write this
as `∀ {g} → Γ g → Δ g`. Different proofs of access may map to the
same proof.

```agda
transport : ∀ {Γ Δ} → Inclusion Γ Δ → Transport Γ Δ

status-monotone-inclusion : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                            Inclusion Γ Δ → Status Γ s v → Status Δ s w → v ⊑ w
```

The first declaration tells us how to carry any derivation from Γ
to Δ. At each leaf of the proof tree, inclusion gives us access to
the book or local assumption used there. Once we have recovered the
proofs of a rule’s premises, we can apply the same rule again. The
induction behind `transport` covers every way of building a proof in
[Councils](../../agda/Councils.agda). A new constructor there needs
a corresponding case in the induction.

Why do we need a second declaration? A certificate of **SUPPORTED**
does two jobs. It gives a proof of the claim and rules out every
proof of its denial from the available grants. Only the first part
is a derivation we can carry forward. To compare verdicts we supply
two certificates (`Status`), one for each context, for **the same
signed question under the same rules**. For each sign present in the
first verdict, `status-monotone` carries its proof forward and uses
the second certificate to show that the later verdict includes it.
The earlier verdict alone cannot tell us which new signs will appear.

In `KnowledgeOrder.Example` the reader grants directly that the Word
suffered in his humanity. The certificate `before` rules out a denial
on that grant alone. When the reader adds the denial, `keep` retains
the original grant, so `after` can exhibit proofs of both signs.

```agda
supported-to-both : supported ⊑ both
supported-to-both = status-monotone-inclusion question supported both keep before after
```

## Try a derived claim

Can a reader deny Mary the title *Theotokos*, Mother of God, and
still derive it from Cyril’s second letter to Nestorius? In the
[local mapping](../../sources/04-ephesus/case.json) for `431`,
“Cyril II, union and birth”, Mary gives birth to the child in his
humanity, the child is the Word, and the Word is God. The rule
`birth` uses the first two premises to attribute the human birth to
the Word. The rule `title` combines that conclusion with the third
premise to yield *Theotokos*.

As long as the reader retains the letter, the same proof works with
any additional grants. In `Example.transport-title` Agda checks by
reduction that carrying the proof forward gives exactly the proof
we would build by citing the letter again at all three leaves.

In this hypothetical exchange, A asks about the title (`?`) before
and after committing to its denial (`-`).
To try it, start `python3.12 -B dialogue.py` at the repository root
with no grants or readings. The first move (`use`) supplies Cyril’s letter.

```text
use 431
A ? theotokos(mary)
A - theotokos(mary)
A ? theotokos(mary)
```

The first answer is **SUPPORTED** because neither the mapped letter nor any
rule supplies a denial. The intervening **OPPOSED** answers a
different question. The dialogue evaluates A’s proposed *denial*
**before** adding it, when Cyril’s argument already counts against
it. Once A commits, both the clash and the repeated question give **BOTH**.

Could we cite Nestorius for A’s objection? In the
[reply](../../sources/04-ephesus/README.md) as mapped under `Nestorius`,
his preference for Mother of Christ gives us `christotokos(mary)`.
It supplies no denial of *Theotokos*. If we replace `431` with the
reply, we also lose the human birth premise needed for the title.
The initial question is then **OPEN** in this fragment. We have
withdrawn a grant, so inclusion no longer guarantees the old proof.

To judge whether Nestorius’s preference warrants a stronger inference,
we must return to the letter. The forward calculation of closure and
the backward construction of certificates share the same mapped inputs.
Agda checks the general laws and the proofs in the contexts as
emitted. It cannot tell us whether we transcribed
the passage faithfully or chose the right premises. Nor do these proofs
verify the translation of dialogue moves into contexts or establish
that Python closure agrees with Agda derivability in general.

Run `python3.12 -B -m unittest tests.test_law_knowledgeorder` for the trial
and `agda --no-libraries All.agda` from the Agda directory for the proofs.

## Can a new count change an old answer?

When two readers ask whether Christ has “one will”, one may be counting
natural faculties and the other the will of the acting subject.
[Case 07](../../sources/07-wills/dialogue.txt) deliberately gives both
speakers the same clauses from Constantinople III (`681`). We first
vary the reading of *will*, then hold B’s reading fixed while B adds
the Cairo agreement (`2014`). These eight moves retain the four
questions about one will in order, starting without grants or readings.

```text
use 681
A ? one will
A read will natural
A ? one will
B read will personal
B ? one will
B uses 2014
B ? one will
```

In both transcripts **AMBIGUOUS** asks A to specify what to count.
The [certificates](../../agda/Sessions.agda#L819-L908) for the full
dialogue cover the three later uses of the phrase. According to the
[local notes](../../sources/07-wills/README.md) and
[mapping](../../sources/07-wills/case.json), the
[Exposition on natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`) counts two natural wills. That rules out one for A
(**OPPOSED**) but leaves B’s personal count **OPEN** in this fragment.
No evidence has gone missing. The speakers are counting different things.

B alone adds [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`), which repeats the natural count and gives the acting subject
one personal will. The linked editions were not consulted.

Between B’s two questions the reading and the rules stay fixed.
The personal count is a new premise. No rule lets B infer it from
the council’s count of natural wills. The change from **OPEN**
to **SUPPORTED** respects the knowledge order, yet
adding Cairo is not *conservative* over the whole registered language.
A conservative addition would leave every old answer intact, and B
could already ask about the personal count.

### Could an objection reverse B’s answer?

B asks whether Christ has one personal will. The Cairo agreement
supports that claim. In this continuation B grants two
personal wills for argument’s sake, first keeping Cairo and then
withdrawing it.

```text
B + count(personalwills,two)
B ? one will
B ? !count(personalwills,one)
B uses none
B ? one will
```

Under the [exact-count rule](../../casaubon/corpus.py), a count of
two excludes one only when the counts concern the same thing. B’s
objection therefore supplies a denial of one personal will while
Cairo still supplies the affirmation. The question and its opposite
each receive **BOTH**. Withdrawing Cairo leaves the objection and
the shared council clauses in place.
Only then does the answer about one personal will become **OPPOSED**.

**Every pair in the knowledge order occurs for this single question.**
The [proof in `GrantTransitions`](../../agda/SignSymmetry.agda) keeps
`681` throughout and varies Cairo and the objection independently.
Only Cairo supplies the affirmation. A denial requires two or three,
and only B’s hypothetical two is available. Within this family each
choice therefore controls one sign.

For any pair in the order, `realize` selects the grants for the signs
at each end and certifies both verdicts. In this construction, keeping
each sign keeps its grant. There are four choices from **OPEN**,
two from each one-sided answer, and only one from
**BOTH**, including unchanged answers. Conversely, `impossible` uses
`status-monotone-inclusion` to exclude every loss of a sign for
*any* fixed signed question. In the [checked instance](../../agda/All.agda)
`SignTransitions`, the special case `noReversal` rules out a move
from **SUPPORTED** to **OPPOSED**.

Asking for the denial swaps **SUPPORTED** and **OPPOSED** at both
ends while preserving **OPEN**, **BOTH**, and the inclusion of grants
(`oppositeChange`). Since swapping twice restores the original verdict,
`realizeOpposite` gives all nine pairs for the denial too. The
[finite check](../../tests/test_theorem_sign_transitions.py) tests
all sixteen ordered pairs of contexts for inclusion and compares the
questions on the nine that pass. Ordered answers alone cannot show
that readers retained their grants. The two documents alone cannot
realize all nine pairs either, since neither supplies the objection.

### Which rules can reach the old language?

Suppose the original language let us count only natural wills.
B’s question would then be new. Would adding a way to count
personal wills change **A’s** answer about natural wills?

In the hypothetical `Wills` example, `count(axis, number)` records
what we count and how many. We begin with a grant of two natural
wills and a rule that lets us deny one on that evidence. We keep
the natural axis, both numbers, the grant, and the rule. We then add
a personal axis, a grant of one personal will, and a rule that lets
us deny two personal wills on that ground.

[Grant inclusion](../../agda/KnowledgeOrder.agda) tells us why proofs
survive when only the grants grow. Here we can still derive the old
denial because we kept the rule as well as its premise. To keep
**OPPOSED** we must also exclude a new proof of one natural will.
One way would be to translate the entire extension back, fixing old
terms on the round trip ([Ground.Retract](Fourfold.md#what-has-to-move-with-a-term)).
But the personal axis would have to map back to natural. Keeping the
number one would then require a missing grant of one natural will
(`noRetraction`).

We need only bring back proofs that answer old questions.
[Interpretations.Extension](../../agda/Interpretations.agda) checks
how each such proof could end. The two `Ground` presentations share
sorts, predicates, argument sorts, and signs. The map $i$ translates
each argument within its sort, axis to axis and number to number.
An embedding keeps distinct terms of each sort apart. The proof
also works for maps that merge terms if we check **every preimage**,
each old claim that gives the same translation.

1. A `Map` carries each old grant to a grant and each old rule to a
   rule with its conclusion and ordered premises translated together.
2. For each old signed claim $p$, a direct grant of $i(p)$ in the
   larger language requires an old grant of $p$ (`oldGrant`).
3. For each rule concluding $i(p)$, an old rule must conclude $p$
   using only premises whose translations occur among that rule’s
   premises (`oldRule`). A `Cover` supplies the old rule and locates
   each translated premise. Extra premises, reordering, and reuse are
   harmless. A rule with no premises requires an old one with none.
   Conclusions outside the image of $i$ face no such restriction.

For finite decidable tables we can check the declarations alone.
The first condition carries proofs forward. Coming back, `reflect`
uses the second for grants. At a rule, `select` recursively recovers
the premise proofs specified by the third. Once `assemble` restores
their order, the old rule applies. This recursion follows finite
proof trees and needs no search bound.

The theorem `conservative` pairs forward transport with `reflect`.
Reflection protects **absence** because a new proof of an excluded
sign would yield an old proof of it. Applying both directions
to both signs carries every status certificate either way.

The conditions suffice without being necessary. For example, adding a
direct grant of an old derived conclusion can fail `oldGrant` even when
each use of that grant can be replaced by its original proof.

### Where would a rival reading enter?

Suppose we use **both** counts from Cairo §8, one personal will and
two natural wills, to deny one natural will. This hypothetical rule
passes the test for old conclusions because its second premise, two
natural wills, already suffices under the old rule. We recover the
denial without translating the personal count, and the answer
remains **OPPOSED**.

A rival interpretation might let the unity of personal willing in §8
settle the number of natural faculties. Adding just the hypothetical
rule “one personal implies one natural” keeps the embedding, grants, and
old rules intact. No old rule concludes that affirmation. Now the old
denial survives alongside a new affirmation, giving **BOTH**
(`failsReflection`). Neither this bridge nor the redundant two-premise
rule belongs to the registry. The proof concerns signed closure for a
chosen mapping. It cannot decide which readings are admissible, and
agreement on one observed answer would not establish the theorem.

The [offline test](../../tests/test_foundations_conservative.py) compares
all four old signs for each of 256 subsets of the eight signed literals,
restricting initial grants to the old axis on the source side. All agree
without the bridge. With it, precisely the 64 selections containing one
personal will and lacking the affirmation of one natural will gain that
affirmation. This finite check is independent of the Agda induction.

```sh
python3.12 -B -m casaubon run 07
python3.12 -B -m unittest tests.test_foundations_conservative
(cd agda && agda --no-libraries --safe --without-K All.agda)
```

## Which valuations count as models?

Cyril of Alexandria asks readers to confess that the Word suffered
in the flesh and was crucified in the flesh. In Leo’s letter to
Flavian we can infer suffering from crucifixion. If we replace
Cyril’s passage with Leo’s, we lose a grant. Do we lose any
conclusions? The [local catalog](../../sources/catalog.json#L126-L155)
lets us distinguish the wording of each passage from the premises
we take it to supply.

* In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
  (`Cyril12`, `cyril-cross`), the required confession includes both
  *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ*. The mapping takes both events
  directly, with flesh specifying the human respect.
* In [Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
  (`Leo28`, `leo-cross`), the catalog takes *Filius Dei crucifixus dicitur*
  to attribute crucifixion to the Son of God, whom it identifies
  with the Word. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
  draw the human respect from the ensuing contrast. The [mapping](../../sources/04-ephesus/case.json)
  supplies crucifixion alone. The rule `cross` supplies suffering.

We rely here on the catalog and local notes. The linked editions
were not consulted. On these readings, any account that accepts the
premises of one book and follows the rules must also accept the
premises of the other. In the language of the proof, **the two books
have the same models for every signed question**.

### From one step to all consequences

A *valuation* V specifies what counts as evidence for each signed
claim. It gives the affirmation and denial separate entries, so both
can have evidence or both can lack it. For a signed claim s, `V s`
is the type of evidence V assigns to s.

Let Γ specify which books and local assumptions a reader grants.
`Step Γ V s` describes a single permitted step with conclusion s.
[Semantics](../../agda/KnowledgeOrder.agda) calls V a *model* of Γ
if it supplies evidence for the conclusion of every such step.

```agda
Model Γ V = ∀ {s} → Step Γ V s → V s
Entails Γ s = (V : Valuation) → Model Γ V → V s
```

A grant licenses a step through `Fact`, which connects a local grant
to its sign and each book to its mapped clauses. For a rule, `Enabled`
asks whether V supplies its premises. A model may contain more than
we can derive. For example, even if no grant mentions the Word’s
crucifixion, a model that admits it must also admit his suffering
by the rule `cross`. Does what holds in **every** model (`Entails`)
coincide with what we can derive from Γ?

* **Soundness.** `least` interprets every [Derive](../../agda/Councils.agda)
  constructor. A leaf gives a grant step. At a rule the induction
  hypotheses supply its premises in V. The model then supplies evidence
  for the rule’s conclusion. Thus `sound` sends a derivation to
  evidence in every model.
* **Completeness.** For every Γ, `canonical` makes `Derive Γ` itself a
  model. Each grant step yields the corresponding leaf and each enabled
  rule builds the corresponding derivation. By soundness this model is
  least under pointwise implication. Applying universal evidence to this
  one model gives `complete`.

These are constructive implications for arbitrary predicates, with no
decision procedure or consistency assumption. Universal evidence is
uniform in V. The argument establishes neither uniqueness of proofs nor
a decision for every question. The [general Horn theorem](../research/theory.md)
studies when whole-document closure distributes over pooling. Its
[proof type](../../agda/Closure.agda) is separate. Here the induction
covers the actual generated judgment.

### When can one book replace another?

When we replace a book, let Γ describe the grants before the change
and Δ the grants afterwards. Can we turn every proof from Γ into a
proof of the same signed claim from Δ? This is what `Transport Γ Δ`
requires. A model accepts the claims its grants supply and follows
every rule. Transport holds exactly when every model of Δ is a model
of Γ.

Why do the models go the other way? Given transport, `restrict` starts
with a model of Δ. Each clause granted in Γ has a proof there, hence
also in Δ, so the model accepts it. The rules are unchanged. Conversely,
if every model of Δ satisfies Γ, so does the model whose evidence is
precisely the proofs from Δ. Interpreting Γ proofs in this model gives
`preserve`. Keeping every grant suffices, as `transport` shows. The same
criterion applies to [substitution](../../agda/Attribution.agda) even
when a local premise is replaced by a proof.

On the local readings, Cyril’s Anathema 12 and Leo’s Letter 28, V,
both attribute crucifixion to the Word in his humanity. That is all
Leo’s mapping requires (`Letters.leo-model`). Cyril also requires
suffering, which follows from Leo’s premise by `cross`
(`Letters.cyril-model`).
Neither reader needs the other’s book key. The two books therefore
have the same *closure*, the full set of signed conclusions. The proof
still records the route. In `Letters.changed-proof` Agda checks by
reduction that replacing Cyril with Leo turns the direct suffering
claim into an inference.

That equivalence depends on whether Leo’s *dicitur* licenses the
attribution to the Son. If Leo merely reports what others say, we
lose his only premise. With no other grants the empty valuation
would satisfy every rule, since every rule requires at least one
premise. It would fail Cyril’s requirements, and human suffering would
be **OPEN** for Leo in this fragment. Counting Leo’s suffering phrase
as a further direct assertion would change the proof but preserve the
models. Neither hypothetical reading changes the registry.

### Why allow a model to contain both signs?

Starting without grants or readings, A accepts Leo’s letter and
then, for argument’s sake, denies that the Word suffered in his humanity.

```text
use Leo28
A ? suffered(word,human)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

As with Mary’s title, the denial meets **OPPOSED** before commitment
because the human event is **SUPPORTED**. The clash and repeated human
question give **BOTH**. Deleting both human queries leaves the clash
and the final question intact.

```text
use Leo28
A - suffered(word,human)
A ? suffered(word,divine)
```

Why does divine suffering stay **OPEN**? Every model must accommodate
both proofs about human suffering. Forbidding simultaneous signs would
leave no model at all (`ChallengedLeo.no-consistent-model`). Then even
divine suffering would hold in every model, simply because none remained
to test it against. Allowing the conflict keeps the least model in view.
It lacks both divine signs, as `ChallengedLeo.unrelated` rules out
both derivations in this fragment.

The [offline test](../../tests/test_foundations_models.py) compares the
one-step types against one local schema, 114 book clauses, and 61 rules.
It also checks all 64 subsets of the six signs for human crucifixion,
human suffering, and divine suffering, holding all other signs absent.
For either book 16 valuations satisfy the rules and grants, falling to
8 with the objection. Requiring consistency reduces these counts to
3 and 0. These finite counts check a slice of the semantics. The general
proof uses no such bound. The Python engines share the registry and Agda
checks the emitted contexts. Their correspondence remains outside this law.

From the root, the focused check is
`python3.12 -B -m unittest tests.test_foundations_models`.
In a disposable copy of the [Agda directory](../../agda/README.md),
`agda --no-libraries --safe --without-K All.agda` checks the proofs.

## When does a verdict certificate exist?

Does Leo deny that the Word suffered in his divinity when he locates
the crucifixion in Christ’s humanity? To certify **OPEN** on divine
suffering we have to exclude proofs of both signs. The
[local notes on `Leo28`](../../sources/04-ephesus/README.md#god-suffered)
read [Letter 28 to Flavian, V, opening paragraph](https://www.newadvent.org/fathers/3604028.htm)
as locating the crucifixion in the human nature. The
[mapping](../../sources/04-ephesus/case.json) grants only
`crucified(word,human)`, yielding human suffering by `cross`.
The linked edition was not consulted. Starting without commitments
or readings, A tries the stronger reading as a local denial.

```text
use Leo28
A ? suffered(word,divine)
A - suffered(word,divine)
A ? suffered(word,divine)
```

Before A commits, even the proposed denial receives **OPEN**.
Once A grants it, the denial has a proof. To certify **OPPOSED**
we still have to rule out the affirmation with the new grant in
place. Neither the letter nor the objection affirms divine suffering,
and no rule concludes it. Deleting the commitment leaves both
questions **OPEN** in this fragment.

### What must a caller supply?

In [StatusLaws.VerdictDecisions](../../agda/StatusLaws.agda), fix any
grant predicate `Γ : Grant → Set` and signed question `s : Signed`.
A `Certificate Γ s` packages a verdict `v` with a witness of
`Status Γ s v`. Such a package exists exactly when both `Derive Γ s`
and `Derive Γ (opposite s)` admit constructive decisions.
For each type `P`, a decision supplies either evidence of `P` or a
function `P → ⊥` showing that any such evidence would lead to a
contradiction. A proof of the opposite sign can coexist with a proof
of s. A function `Derive Γ s → ⊥` rules out that proof.

| Decision for s | Decision for its opposite | Verdict |
| --- | --- | --- |
| yes | no | `supported` |
| no | yes | `opposed` |
| no | no | `unsettled` (OPEN) |
| yes | yes | `both` |

`VerdictDecisions.toCertificate` retains the witnesses for both columns,
and `VerdictDecisions.fromCertificate` recovers both decisions.
For any such pair and any certificate for the same Γ and s,
`VerdictDecisions.agrees` applies `status-unique` to their evidence.
In particular, `VerdictDecisions.roundTrip` recovers the verdict,
with no claim that the proof terms are equal.

### Could one decision always suffice?

When A denies that the Word suffered in his divinity, the affirmation
remains unprovable, but the denial becomes provable. How could a
decision about the affirmation alone tell us which verdict to give?
The Agda example `Trial P` isolates A’s move by omitting **all** books.
Its only grant is the local denial, available exactly given a term of
an arbitrary `P : Set`. The affirmation is impossible (`noAffirmation`).
Every proof of the denial must use the grant, since the four possible
document clauses all require absent books. Thus `VerdictDecisions.decideGrant`
extracts a decision of P from a certificate. Conversely,
`VerdictDecisions.trialCertificate` takes a witness of P to an opposed
certificate and a refutation of P to an unsettled one. A uniform way to
finish from the first decision alone would decide every P. The conversions
assume no such principle and require no general test for grant membership.

The [Python check](../../tests/test_theorem_decisions.py) runs with
`python3.12 -B -m unittest tests.test_theorem_decisions`. It checks all
four local sign combinations over `Leo28` and the trial above. Separately,
it models constructive evidence at two ordered worlds. If the denial
holds only later, the earlier world can neither establish it nor rule it
out. Even with the affirmation impossible, no verdict is available there.
This differs from **OPEN**, which requires two refutations. The worlds
model logical information, not dialogue moves. Agda checks the abstract
trial and the general laws. The Leo session is a Python illustration.

### How much does agreement on suffering tell us?

A reader who accepts the crucifixion in
[Leo’s Letter 28, V](#which-valuations-count-as-models) can infer
human suffering. How much of that argument must another reader accept
to give the same answer? In this hypothetical exchange both start
without grants or readings. A accepts the mapped letter and B concedes
just the suffering.

```text
use none
A uses Leo28
B + suffered(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
A ? crucified(word,human)
B ? crucified(word,human)
```

B’s concession is **OPEN** before commitment. Afterwards both readers
answer **SUPPORTED** about suffering. Even if we delete those two
queries, crucifixion distinguishes them. A answers **SUPPORTED** and
B **OPEN** because `cross` runs only from crucifixion to suffering.
In [GrantEquivalence.Event](../../agda/StatusLaws.agda), `agree`
proves the first agreement and `noTransport` uses the second question
to rule out carrying every proof from A to B.

For any grant predicates Γ and Δ, fix a signed question s and a
certificate of v in Γ. **Δ can certify v exactly when proofs of s and
proofs of its opposite each travel both ways.** These maps need only
produce proofs. They need not undo one another or preserve a proof’s
source. In the trial, B can replace any argument for suffering by the
concession, while A can always supply the inference from crucifixion.

The need for a return map is clearest with **SUPPORTED**. We send
the proof of s forward, but must bring any proposed proof of its
opposite **back** to Γ where the certificate excludes it. A new
denial of suffering would defeat this step, giving **BOTH** even
though every earlier proof survives. **OPPOSED** reverses the roles
of the signs, **OPEN** needs both return maps, and **BOTH** only the
forward ones. Transferring from Δ to Γ reverses the directions.

`GrantEquivalence.transfer` specializes
[`SignSymmetry.carry`](../../agda/SignSymmetry.agda) to the generated
judgment. Conversely, for each sign in equal certified verdicts,
`GrantEquivalence.recoverMaps` uses the receiving reader’s proof if
the sign is present. Otherwise the sender’s refutation excludes any
input to the map. Without an initial certificate, agreement whenever
both readers can answer could be vacuous.

By uniqueness, `GrantEquivalence.sameVerdict` identifies the transferred
verdict with any independently certified answer. Two transports covering
**every** signed conclusion supply the maps at each question
(`GrantEquivalence.allQuestions`). This recovers the equality argument
for [repeated grants](../../agda/Attribution.agda) and also applies to
the [two letters](#when-can-one-book-replace-another), even though
neither book key grants access to the other.

```agda
open import Base using (_≡_)
open import Councils
open import StatusLaws using (module GrantEquivalence)
open import KnowledgeOrder using (module Letters; module Semantics; module VerdictMeet)
open VerdictMeet.Passion using (Cyril; Leo)

letters-agree : ∀ s v w → Status Cyril s v → Status Leo s w → v ≡ w
letters-agree = GrantEquivalence.allQuestions
  Letters.replace-book (Semantics.preserve Letters.leo-model)
```

Adding suffering directly to Leo would therefore preserve every
certifiable verdict. The report-only reading of *dicitur* removes
crucifixion itself, a choice the theorem leaves open.

The [independent check](../../tests/test_theorem_grant_equivalence.py)
compares all 64 ordered pairs of local selections from crucifixion,
suffering, and the denial of suffering. Of the 20 pairs that agree on
suffering, eight still differ over crucifixion. The check runs with
`python3.12 -B -m unittest tests.test_theorem_grant_equivalence`.

### What would B learn by accepting Leo’s letter?

Suppose B already concedes that the Word suffered in his humanity.
What does Leo add to that concession? If
*dicitur* in [Letter 28, V, opening paragraph](../../sources/catalog.json#L141-L155)
merely reports what others say, crucifixion will remain **OPEN**.
On the [local reading of `Leo28`](../../sources/04-ephesus/case.json),
Leo attributes crucifixion to the Word. We ask B about both events
before and after adding the letter. B starts without books, commitments,
or readings and ends by trying a personal objection.

```text
B + suffered(word,human)
B ? suffered(word,human)
B ? crucified(word,human)
B uses Leo28
B ? suffered(word,human)
B ? crucified(word,human)
B - suffered(word,human)
B ? suffered(word,human)
```

Crucifixion moves from **OPEN** to **SUPPORTED** because B now has a
first argument for it. Suffering stays **SUPPORTED** because B can
replace the new inference through `cross` with the original concession.
The final objection makes suffering **BOTH**. This time the denial has
no earlier proof to take its place.

That test for a replacement works whenever we have certificates
`Status Γ s v` and `Status Δ s w` for one signed question s and know
`v ⊑ w`. **The verdicts are equal exactly when both signs reflect.**
In other words, for any proof of either sign in Δ we can supply a proof
of that sign in Γ. We need neither recover its premises nor answer any
other question.

In the [proof](../../agda/KnowledgeOrder.agda),
`VisibleExtension.forward` finds the sign of an earlier proof in v,
uses the order to locate it in w, and takes the later proof from w’s
certificate. This supplies the forward half of the agreement theorem
even without grant inclusion. Reflection supplies the rest, and equal
certified answers in turn recover the maps
(`VisibleExtension.equal-iff-reflected`). Without the order, withdrawing
Leo would take crucifixion back to **OPEN** while both return maps held
vacuously.

In B’s case `VisibleExtension.strict` rules out returning the book grant
itself. Yet `VisibleExtension.unchanged` identifies any certified answer
about suffering after the addition with the earlier one, while
`VisibleExtension.changed` rules out reflection for crucifixion.
The [dialogue check](../../tests/test_theorem_visible_extension.py)
also drops B’s initial concession and the final objection. Both
questions then move from **OPEN** to **SUPPORTED** when B accepts Leo.
The same passage can settle one question or two depending on what
the reader already grants.

## Can two open answers settle where honour goes?

Does honour directed to an icon reach the Word? The [local mapping for
`787`](../../sources/08-images/case.json) puts two premises together under
[Definition, honour of a Christ icon](https://www.papalencyclicals.net/councils/ecum07.htm).
The editor chooses an image of the Word and records permission to venerate
it. The [rule `honour`](../../casaubon/corpus.py) uses both premises.
Permission alone leaves the identity of the prototype unspecified.
Neither premise reports an act of veneration. Only the repository mapping
and [source notes](../../sources/08-images/README.md) were consulted here.

Starting without books or readings, A and B each grant one premise.
Their joint question (`A&B`) draws on the pool of all grants available
to either reader.

```text
use none
A + represents(icon,word)
B + permitted(veneration,icon)
A ? honourreaches(icon,word)
B ? honourreaches(icon,word)
A&B ? honourreaches(icon,word)
```

A and B each get **OPEN** in this fragment. Neither can supply both
premises, and neither has a denial. Their joint answer is **SUPPORTED**.
Deleting either commitment leaves all three answers **OPEN**. The two
individual questions still declare the speakers, so the pool remains legal.

### What information survives in the two answers?

An **OPEN** answer about honour could come from a reader who grants
only that the icon depicts the Word or one who grants only permission
to venerate it. What can the two verdicts alone guarantee about the pool?
For a fixed signed question, their *join* (`VerdictJoin.join`) keeps
every sign present in **either**. A proof of impossibility contributes
no sign.

The first three [laws of the join](../../agda/KnowledgeOrder.agda)
make it the least upper bound for any two verdicts, independently
of the grants.

| Declaration | Result |
| --- | --- |
| `VerdictJoin.left` | `v ⊑ join v w` |
| `VerdictJoin.right` | `w ⊑ join v w` |
| `VerdictJoin.least` | `v ⊑ u → w ⊑ u → join v w ⊑ u` |
| `VerdictJoin.swap-join` | `swap (join v w) ≡ join (swap v) (swap w)` |

Comparable answers have the larger answer as their join. If A supports
the claim and B opposes it, they share no sign, yet any upper bound
must retain A’s affirmation and B’s denial. This forces `both`.
Reversing the question exchanges the two coordinates by [`status-opposite`](../../agda/StatusLaws.agda).
Since this exchange preserves inclusion and is its own inverse, the
least upper bound goes to the least upper bound. Changing a reading
can change the underlying claim and falls outside this argument.

Suppose Ω retains every grant of Γ and of Δ. Given certificates for
the same question with verdicts v in Γ, w in Δ, and u in Ω, transport
puts every sign from either reader into Ω. Since the join is the least
verdict containing all those signs, `VerdictJoin.joint-bound` gives
`join v w ⊑ u`.

Even an exact pool can exceed that bound. In `VerdictJoin.SplitHonour`,
`alone₁` and `alone₂` certify answers whose join reduces to `unsettled`.
Yet `pooled` applies `rule-honour` to one grant from each reader.
The terms `lower` and `strict` prove the bound and refute its converse.
The [two pools in the dispute over Mary’s title](Conversation.md#can-two-open-answers-predict-a-joint-verdict)
show why no function of the two verdicts can predict every joint answer.

The [Python check](../../tests/test_theorem_join.py) runs with
`python3.12 -B -m unittest tests.test_theorem_join`. It checks all 16
ordered pairs of direct sign sets against the four candidate bounds,
reverses the question, and replays the split trial and its deletions.

## Can two letters agree without sharing a premise?

The icon readers could prove more by pooling. Suppose instead that
two readers can each prove that the Word suffered in his humanity.
How much could they establish from premises they share? We use the
local [catalog](../../sources/catalog.json), glosses, and mappings.
The linked editions and translations were not consulted.

* **Gregory101.** In Letter 101 to Cledonius, the contrast of flesh and
  divinity (`gregory-passion`, [Early Church Texts, extract from PG 37,
  cols. 177–189](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml))
  reads “παθητὸν σαρκί, ἀπαθῆ θεότητι”. The catalog gloss concerns
  capacity. The [mapping of Ep. CI, attribution of the passion and the
  Marian title](../../sources/12-gregory/case.json) takes a further step.
  It directly grants the event `suffered(word,human)` and separately
  denies suffering in divinity. On a capacity reading, withholding just
  the human event grant leaves that question **OPEN** even with the
  other four grants. A denial about divinity cannot supply a human event.
* **Leo28.** In Letter 28 to Flavian, V, opening paragraph
  (`leo-cross`, [Latin Wikisource](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)),
  “Filius Dei crucifixus dicitur” names the Son. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
  take *dicitur* to license attribution to the Son, identified with the
  Word, and locate the event in humanity from the following contrast.
  The [mapping](../../sources/04-ephesus/case.json) grants only
  `crucified(word,human)`. The [rule `cross`](../../casaubon/corpus.py)
  derives suffering. A report-only reading would withhold crucifixion
  and leave the question **OPEN**. Granting suffering directly as well
  would preserve the answer but give the letters a common premise.

A reads Gregory and B reads Leo. To see how far their common grounds
will take them, we give a third reader, C, only the grants A and B
share. We start without commitments or readings. Their books differ,
so C receives none.

```text
use none
A uses Gregory101
B uses Leo28
A ? suffered(word,human)
B ? suffered(word,human)
C ? suffered(word,human)
```

A and B each get **SUPPORTED**, but C gets **OPEN** throughout.
Deleting either selection changes only its reader’s answer to **OPEN**.
The order of operations explains the difference. With both books,
`python3.12 -B dialogue.py --common Gregory101 Leo28` draws conclusions
separately and finds exactly `suffered(word,human)` in common.
Intersecting Gregory’s five direct claims with Leo’s one *before*
inference leaves nothing. Pooling would keep even the crucifixion
premise that Gregory lacks.

### Which signs do the answers share?

For a fixed signed question, `VerdictMeet.meet` keeps a sign exactly
when both verdicts contain it. Comparable verdicts give the smaller one.
For `supported` and `opposed`, neither sign survives, giving `unsettled`.
The [proof](../../agda/KnowledgeOrder.agda) makes this the greatest
lower bound in the knowledge order.

| Declaration | Result |
| --- | --- |
| `VerdictMeet.left` | `meet v w ⊑ v` |
| `VerdictMeet.right` | `meet v w ⊑ w` |
| `VerdictMeet.greatest` | `u ⊑ v → u ⊑ w → u ⊑ meet v w` |
| `VerdictMeet.swap-meet` | `swap (meet v w) ≡ meet (swap v) (swap w)` |

Reversing the question exchanges the signs and preserves both inclusions.
Applying the exchange twice gives the converse bound.

How does this comparison bear on what C can prove? Suppose C’s
grants Ω are available to A in Γ and to B in Δ. Let v, w, and u
be certified answers to the same signed question in Γ, Δ, and Ω,
respectively. Every proof C can give travels to **each** reader,
so u is a lower bound for v and w. Since the meet is the greatest lower bound,
`VerdictMeet.common-bound` gives `u ⊑ meet v w`.

In `VerdictMeet.Passion`, `direct` and `inferred` certify the two singleton
book contexts. Their meet reduces to `supported`. A grant in `Common`
would have to be the very same book on both sides. The proof `disjoint`
rules that out, and `empty` eliminates every possible derivation of
either sign. Thus `lower` holds and `strict` refutes its converse.
The [regression tests](../../tests/test_theorem_join.py) separately
check disjointness of the mapped claims, which does not follow from
distinct book keys alone. They test comparison against all four
candidate lower bounds for each of the 16 ordered verdict pairs.

### Can both signs survive comparison?

A can cite Gregory’s Letter 101 for the Word’s human suffering and B
can infer it from the crucifixion in Leo’s Letter 28. A third reader,
C, has access only to their common grants and so lacks both letters.
Could the readers share grounds for **denying** the very claim they affirm?
Neither letter supplies that denial. Gregory’s mapped denial
concerns **divinity**.

Suppose both readers grant the denial for the sake of argument.
Each keeps the selected letter, so each can still prove the
affirmation. If we heard only the pooled answer, could we tell
that **both** readers had objected?

```text
use none
A uses Gregory101
B uses Leo28
A - suffered(word,human)
B - suffered(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

Each denial is **OPPOSED** before commitment. In each row we start
without grants or readings, keep both book selections, and vary the
objections. The comparison takes the meet of A’s and B’s answers.
In the next column we calculate what C could prove from their
common grants. Only A and B speak in this exchange.

| Local objections | A | B | Comparison | Common grants closed | Pool |
| --- | --- | --- | --- | --- | --- |
| Both | BOTH | BOTH | BOTH | OPPOSED | BOTH |
| Delete A’s | SUPPORTED | BOTH | SUPPORTED | OPEN | BOTH |
| Delete B’s | BOTH | SUPPORTED | SUPPORTED | OPEN | BOTH |

One objection suffices for the pool, but it takes **two** to make
the denial common. Even then C can repeat only the denial. Each
reader’s proof of the event still depends on a letter C lacks.

For arbitrary grant predicates Γ and Δ, fix a signed question s
and verdicts v and w. Given `Status Γ s v` and `Status Δ s w`,
a sign in the meet is equivalent to a pair of proofs, one from
each reader’s grants.

| Theorem | Sign present | Independent evidence |
| --- | --- | --- |
| `VerdictMeet.shared-sign` | `Positive (meet v w)` | `Derive Γ s × Derive Δ s` |
| `VerdictMeet.shared-opposite` | `Positive (swap (meet v w))` | One derivation of `opposite s` in each context |

The certificates let us recover both proofs from a shared sign.
Conversely, two proofs of s make `supported` a lower bound, so the
greatest lower bound contains that sign. Reversing s gives the second
row. In `VerdictMeet.Passion`, `shared-event` recovers the different
event proofs and `shared-objection` turns the local denials into the
second shared sign. Neither requires identical grounds.

Why can C recover only the denial?
`VerdictMeet.Passion.CommonChallenge` requires the same grant in
`Challenged Gregory` and `Challenged Leo`. The book keys differ,
leaving only the readers’ denial (`VerdictMeet.Passion.only-objection`).
`VerdictMeet.Passion.common-opposed` derives it from the two objections
and separately excludes the affirmation. There is no direct attribution,
no suffering of the child for `passion`, and no crucifixion for `cross`.

Projecting each shared grant to either reader lets
`VerdictMeet.common-bound` give `VerdictMeet.Passion.challenged-lower`,
or `opposed ⊑ meet both both`. The converse would carry the affirmation
into `opposed`, which `VerdictMeet.Passion.challenged-strict` rules out.

The [Python check](../../tests/test_theorem_greatest_lower.py) expands
each book into its mapped direct claims, adds that reader’s local
commitments, then intersects the two sets before closure. The five
Gregory claims and the one Leo claim are disjoint, so this calculation
also leaves just the denial when both object. The distinction matters
on the alternative reading that grants suffering directly in Leo.
The mapped claims would then share the event even though the Agda
book grants would still have different keys. The three trials run with
`python3.12 -B -m unittest tests.test_theorem_greatest_lower`.

### Can different books grant the same event directly?

Suppose A and B both deny for argument’s sake that the Word suffered
in his humanity. A reads Gregory’s Letter 101, which we take to affirm
that very event. B could infer it from crucifixion in Leo’s Letter 28.
If B reads Cyril instead, can both readers cite the event directly
despite their objections?

In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
the [catalog entry `cyril-cross`](../../sources/catalog.json#L126-L139)
places both *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* in the required
confession about the Word. The [local reading](../../sources/04-ephesus/README.md#god-suffered)
takes flesh as the human respect in each phrase. Thus `Cyril12` grants
suffering directly, even though its crucifixion grant would also suffice
by `cross`. The linked edition was not consulted.

We start without grants or readings. To see what the readers share,
we compare their books, the claims each grants directly, and the
conclusions each can draw.

```text
use none
A uses Gregory101
B uses Cyril12
A - suffered(word,human)
B - suffered(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

| What is intersected? | Shared evidence for the question | Verdict |
| --- | --- | --- |
| Book keys and local commitments | Only the readers’ denial | **OPPOSED** |
| Mapped direct claims and local commitments | Human suffering and its denial | **BOTH** |
| Consequences after each reader reasons separately | Both signs | **BOTH** |

Why do the last two rows agree? Of Cyril’s two direct claims,
`suffered(word,human)` occurs among Gregory’s five. Crucifixion has
no match, and Gregory’s mapped denial concerns divinity. The readers
therefore share the event before either makes an inference. With Leo
they shared it only after B applied `cross`.

`VerdictMeet.Passion.gregory-both` and `VerdictMeet.Passion.cyril-both`
certify the individual answers. At the level of book keys,
`VerdictMeet.Passion.CyrilChallenge` still requires the same grant on
both sides. Only the objection qualifies
(`VerdictMeet.Passion.cyril-only-objection`), so
`VerdictMeet.Passion.cyril-opposed` derives it and excludes the event.

For the second row, `VerdictMeet.Passion.Expanded` replaces each book
with its direct claims, adds the reader’s objection, and pairs matching
local grants. `VerdictMeet.Passion.only-signs` maps every pair into
`Example.Extended`, which contains just the human event and its denial.
Conversely, `VerdictMeet.Passion.both-signs` pairs the two attributions
and the two objections, giving both signs directly in
`VerdictMeet.Passion.expanded-both`.

The [Python test](../../tests/test_theorem_greatest_lower.py) checks the
two Agda premise lists against the registry. Agda checks the specified
contexts. A hypothetical deletion shows why the order matters. If B
retains only crucifixion and the objection, `cross` still gives B the
event. The second row falls to **OPPOSED** while the third stays **BOTH**.

With the registered claims restored, deleting either reader’s objection
leaves the first row **OPEN** in this fragment and the next two
**SUPPORTED**. The pool still gives **BOTH** until both objections are gone.

The result depends on two editorial choices. A reading of flesh as
bodily tissue alone could withhold both Cyril grants because the language
lacks that distinction. Or we could read Gregory as speaking only of the capacity
to suffer and withhold the event. Either change removes the shared direct claim, leaving just
the readers’ denial in the second row with both objections present.

### Does capacity alone establish that the Word suffered?

In Gregory’s Letter 101 the catalog gloss of *παθητὸν σαρκί* concerns
what the Word could undergo. Can we still establish that he actually
suffered if we withhold the editor’s attribution of the event?
`VerdictMeet.Passion.Capacity` keeps four [Gregory101 grants](../../sources/12-gregory/case.json).
Against the view that Christ lacked a human mind, Gregory affirms
that the Word assumed one. We apply Gregory’s maxim to the intellect.
If the Word did not assume it, he did not heal it. The Marian title remains,
as does the denial of divine suffering, a separate editorial choice.

Starting without grants or readings, A enters the four premises
separately because choosing the whole letter would restore the disputed
event. B keeps Leo’s Letter 28 so we can compare A’s answer with the
inference from crucifixion.

```text
use none
A + mind(word)
A + requires(intellect)
A - suffered(word,divine)
A + theotokos(mary)
B uses Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

A’s human question is **OPEN** (`capacity-human`). No grant supplies
either sign, and the two routes to the affirmation lack the child’s
suffering for `passion` and crucifixion for `cross`. On divine suffering,
`capacity-divine` gives **OPPOSED** by combining the local denial with
a separate exclusion of the affirmation.

Leo still gives B (`inferred`) and the pool **SUPPORTED**. Comparison
gives `unsettled`, the meet of `unsettled` and `supported`
(`capacity-meet`), matching the empty intersection of direct claims.
Inserting `A + suffered(word,human)` before `B uses Leo28` restores
all five claims locally. Only A’s human answer changes, yet now the
readers share a conclusion beyond their common premises.

### Does impassibility supply a denial of the event?

The [catalog entry for Gregory101](../../sources/catalog.json) treats
*ἀπαθῆ θεότητι* as a description of the Word’s impassibility in
divinity. Does this description of capacity warrant a denial that
the Word suffered in his divinity? The preceding trial assumed it did.
To withhold both judgments about the event,
`VerdictMeet.Passion.WithoutPassion` drops only the move
`A - suffered(word,divine)` from that trial. Again the session starts
without grants or readings.

```text
use none
A + mind(word)
A + requires(intellect)
A + theotokos(mary)
B uses Leo28
A ? suffered(word,human)
A ? suffered(word,divine)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

Only A’s divine answer changes, from **OPPOSED** to **OPEN**.
Transport explains most of the result. Any proof from three grants
would work with four, so `without-human` excludes both human signs
and `without-divine` excludes the divine affirmation as before.
Only the missing denial needs a fresh argument. Neither a local
grant nor a book now supplies it.

Leo’s crucifixion premise still gives B and the pool **SUPPORTED**
by `cross`. The readers share no signed conclusion in either trial.
With no predicate for capacity, the calculus leaves the force of
Gregory’s adjectives to the reader.

## How many books does a proof need?

How many independent grounds for suffering do we have in
[Cyril’s Anathema 12](#can-different-books-grant-the-same-event-directly)?
We can cite the event directly or infer it from crucifixion. If we
count books, withdrawing Cyril’s book defeats both proofs at once.
If we can withdraw its claims separately, either suffering or
crucifixion alone suffices. Each then forms a *minimal support*, a
collection of grants from which we can remove nothing and still prove
the claim.

[GrantSupports.agda](../../agda/GrantSupports.agda) supplies the step
between the [leaf bound](../research/hidden-bridges.md) and the
[search by subsets](../supports/README.md). For a fixed signed question
and the registered rules, **the sufficient contexts are exactly those
containing the leaf set of some finite derivation**. Thus their
inclusion-minimal elements coincide with the inclusion-minimal realized
leaf sets. Several incomparable minima may exist.

`transport` carries proofs from fewer grants to more. How can we
use it when we want to **remove** books? We first build a proof
using only the grants cited at the leaves of the original proof.
From there we can go forward again to any collection that retains
those grants.

We apply the [one-step model theorem](#from-one-step-to-all-consequences)
to a model that records the leaves along with the proof they support.
In the model `collect`, a local assumption contributes its signed grant
and a documentary clause its book key. A rule joins the premise trees
and transports their proofs into the union. The tree records repeated
uses of a grant, but the grants available by membership are the same
up to mutual inclusion however often it occurs. The witnesses of
membership may differ.

* For any proof, `inside` places its leaves in the original context.
  The model also gives a proof on those leaves alone. Hence `rebuild`
  works in any context containing them.
* If Γ is minimal, every proof whose leaves lie in Γ uses all of Γ
  by `exhausts`. Otherwise its replay would suffice on fewer grants.
  Applying this to Γ’s own proof gives `toLeaves`.
* Conversely, suppose Γ presents a realized minimal leaf set. Its
  witness replays in Γ. Any sufficient subcontext has a proof with
  leaves inside it, so those leaves must cover Γ. This gives
  `toPremises`, even if the original witness came from a larger pool.

Here inclusion means a map of access witnesses for each grant.
Minimality requires the reverse inclusion for every sufficient
subcontext. No decision procedure, unique proof, or
[additivity of whole documents](../research/theory.md) is assumed.
The registered rules all have premises, so even the first leaf of
a proof witnesses that a successful singleton is minimal. This last
argument would fail with an unconditional rule. The theorem concerns
one sign at a time. A derivation of a denial differs from a proof
that an affirmation is impossible.

### Can a used book be dispensable?

For `suffered(word,human)`, the [Ephesus mapping](../../sources/04-ephesus/case.json)
and [Chalcedon mapping](../../sources/05-chalcedon/case.json) give five
ways to prove that the Word suffered in his humanity from the four
selected books. Could we still prove the event if we withdrew one
of the books a proof cites?

| Last step | Book occurrences in premise order | Minimal set? |
| --- | --- | --- |
| Direct suffering | Cyril12 | Yes |
| `cross` | Cyril12 | Yes, the same set |
| `cross` | Leo28 | Yes |
| `passion` | 431, 431 | Yes, one book |
| `passion` | 451, 431 | No |

The last two rows differ only in who supplies the identity.
In the last, [451, Definition, final confession](https://www.papalencyclicals.net/councils/ecum04.htm)
identifies Mary’s child with the Word and
[431, Cyril II, suffering](https://www.papalencyclicals.net/councils/ecum03.htm)
attributes human suffering to the child. The rule `passion` transfers
that attribution to the Word in the same respect. Yet the
[mapping of Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L18)
already grants `sameperson(child,word)`. Drawing both premises from
`431` gives the fourth row. Thus `redundant` shows how a proof can cite
Chalcedon even when its conclusion survives without that book.

That replacement depends on how we read Cyril. The local Greek
excerpts on [the origin of divinity](../../sources/catalog.json#L95-L110)
and [the four adverbs](../../sources/catalog.json#L157-L175)
do not themselves supply the two identity grants. Those come from the
broader passage mappings. If a reader provisionally withheld identity
from Cyril’s union and birth clause while retaining the child’s suffering,
the mixed argument would still work, but the fourth row would disappear.
Chalcedon would become indispensable within this pair of books. Deleting
`431` altogether would also remove the very suffering that needs a subject.

The hypothetical context of `twoGrants` isolates the distinction. A
speaker grants only `sameperson(child,word)` and `suffered(child,human)`
as separate local premises. With no book to replace either premise and
no crucifixion premise for `cross`, every proof requires both grants.
Agda checks this necessity for arbitrary subcontexts. Of the four
subsets only the pair succeeds.

What about the first three rows? The [local catalog](../../sources/catalog.json#L126-L155)
reads both events in Cyril’s required confession as human. Withholding
Cyril’s direct suffering claim alone would remove the first row and
leave the singleton intact. Reading *dicitur* in [Leo28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
as mere report would instead remove Leo’s crucifixion grant and his
singleton. Both trials leave the full pool **SUPPORTED**. This observation
cannot choose between the [editorial readings](../../sources/04-ephesus/README.md#god-suffered).
Only local excerpts and mappings were consulted. The linked editions
remain unconsulted.

### Does each premise have to survive?

Suppose a reader records Cyril’s identification of the child with the
Word twice alongside the child’s suffering. Crossing out the first
entry leaves the argument intact. Does that make identity dispensable?
The second entry still licenses the attribution. In
[Sensitivity.agda](../../agda/Sensitivity.agda), `afterOneCopy` gives
the surviving proof by `passion`, while `repeatedIdentity` shows that
withdrawing either **grant** defeats every proof from this list.
Repetition changes the record without supplying another ground.

For any list that supports a claim, **inclusion minimality is equivalent
to losing support on each single grant withdrawal**, provided support
persists under grant inclusion. A list presents the grants available
by membership (`In`). A proper subset must omit some identifiable grant,
and withdrawing it excludes every occurrence. Each withdrawal therefore
gives a proper subset, which proves `singleDeletions`. Conversely, any
successful proper subset would still succeed if we restored everything
except one grant it omits. That contradicts the corresponding failed
test (`noProperSupport`). The argument works for arbitrary grant
predicates. Finiteness bounds the tests by the number of distinct grants.
Even an empty list must establish the claim before it counts as minimal.

There is a constructive distinction here. Ruling out a missing grant
need not produce a witness of its presence. For a competing list with
decidable membership, `recover` looks up the grant and rules out the
negative answer. For signed derivability the proof itself supplies a
finite list to search, even when the competing context has no such
lookup. This is what lets the extraction procedure below establish the
stronger reverse inclusion required by `Minimal`.

The [independent check](../../tests/test_theorem_indispensable.py)
adds the option of granting crucifixion. Five of the eight selections
establish the Word’s suffering. Only the original pair and crucifixion
alone are minimal, though they differ in size. A different observation
shows why monotonicity matters. Suppose we ask whether the evidence
treats affirmation and denial alike. A reader who grants both the
Word’s human suffering and its denial has evidence for both signs
(**BOTH**). Withdrawing either breaks the symmetry, yet withdrawing
both restores it (**OPEN** in this fragment). The two single tests
would wrongly certify the pair as minimal for that observation.

### Which support survives a single pass?

In the proof that draws on two books, Chalcedon (`451`) identifies
Mary’s child with the Word and Cyril (`431`) supplies the child’s
suffering. Withdrawing `431` first leaves Chalcedon without a premise
for the child’s suffering. We need never retry that
failed deletion. If we could prove the event without either book,
transport would give us a proof with Chalcedon alone, the very
possibility we just ruled out (`staysFailed`). We can safely drop
Chalcedon because Cyril’s letter supplies both premises. In either order only
`431` survives.

Where `rebuild` and `exhausts` characterize a minimal support, `Deletion`
finds one. It assumes we can decide grant equality and derivability of
the chosen sign on each finite list. Following a schedule, `sweep` tries
deleting **all** occurrences of each grant in turn. Success supplies a
new proof, possibly by another route. Failure rules out derivability
without the grant and says nothing about the opposite sign.

If the schedule covers the starting list, every survivor has such a
refutation in the final context. To see why that suffices, consider
any proof in a smaller context, even one whose membership we cannot
decide. The lemma `indispensable` looks for a survivor in the finite
leaves of this proof. Finding it gives access in the smaller context.
If it were absent, the proof could be rebuilt without it, contradicting
the refutation. Under the same decision hypotheses, `minimumFromTests`
uses this lemma for any supporting list with failed withdrawals, however
the tests were obtained. For a completed sweep, `extract` returns the
`Minimal` certificate with its derivation. For an arbitrary initial
proof, `fromProof` uses its leaf occurrences as both pool and schedule.
A repeated entry can repeat a test but cannot restore a deleted grant.

Conversely, `orderComplete` constructs an order for **every** minimum
contained in a sufficient finite pool. We can recognize membership in
the target by inspecting its own proof, since `exhausts` makes the
leaves cover the target. The construction places all outside occurrences first,
preserving the order within each group. Each of these deletions must
succeed because the desired proof remains available. The rest of the
pass can only shrink the pool further, and minimality forces the final
set to cover the target. The two agree by mutual inclusion. This is
inclusion minimality, with no comparison of the sizes of incomparable
supports.

Applied to the mixed proof, `onProof` can recover only minima among
its leaves. With all four books available, whichever of `431`, `Cyril12`,
and `Leo28` comes last survives, giving eight of the 24 orders to each.
The [whole-document theorem](../research/theory.md) explains why these
book minima are singletons. Deletion also handles the two separate
local premises, which survive in either order. One pass finds one
support, while the subset search below checks all the book supports.

### What can a reader check in the dialogue?

Which books can A give up and still prove that the Word suffered in
his humanity? We keep the question fixed across three trials, each
starting without grants or readings.

```text
use 431
A uses 451 Cyril12 Leo28
A ? suffered(word,human)
```

Deleting A’s three personal selections leaves the shared book `431`.
Cyril identifies Mary’s child with the Word and attributes suffering
to the child. These two premises of `passion` preserve **SUPPORTED**.

```text
use 431
A ? suffered(word,human)
```

Replacing Cyril with Chalcedon (`451`) keeps the identity but loses
the child’s suffering. With no other route to either sign, the answer
is **OPEN** within this fragment.

```text
use 451
A ? suffered(word,human)
```

The [offline test](../../tests/test_foundations_supports.py) follows
every alternative backwards until grants or exhausted rules in this
acyclic slice. It checks forward closure on all 16 subsets, including
the empty one. Exactly 14 prove the event and none proves its denial.
Five proofs give four distinct leaf sets and three minima. The calculation
checks this instance independently of Agda. It does not verify the
Python implementation for arbitrary inputs.

```sh
python3.12 -B -m unittest tests.test_foundations_supports
python3.12 -B -m unittest tests.test_theorem_indispensable
python3.12 -B -m casaubon.supports 'suffered(word,human)' \
  --doc 431 --doc 451 --doc Cyril12 --doc Leo28 --max-checks 16
(cd agda && agda --no-libraries --safe --without-K All.agda)
```

### When does agreement require common grounds?

Two readers agree that the Word suffered in his humanity. Can they
prove it from premises they both accept? Both identify Mary’s child
with the Word. A uses that identity to attribute the child’s suffering
to the Word. B can start with the Word’s crucifixion instead.

In this hypothetical exchange the readers select individual premises.
A takes both premises from the [mapping of `431`](../../sources/04-ephesus/case.json),
“Cyril II, union and birth” and “Cyril II,
suffering”. B accepts the identity and adds the
[crucifixion mapped from `Leo28`, V](../../sources/catalog.json#L141-L155).
Both start without books, commitments, or readings.

```text
use none
A + sameperson(child,word)
A + suffered(child,human)
B + sameperson(child,word)
B + crucified(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
```

Both answers are **SUPPORTED**, A’s through `passion` and B’s through
`cross`. Identity alone says nothing about what happened to the child,
so their common premise leaves the question **OPEN** in this fragment.
If B withdraws the grant of identity, the readers share no premise,
yet each can still prove the event. If B keeps the identity and adds
the child’s suffering, the two answers stay the same but the shared
premises now prove the event. B can still argue from crucifixion.
What matters is whether B *could* use A’s grounds.

[EvidenceLattice.agda](../../agda/EvidenceLattice.agda) explains why
A’s grounds decide this example. Let Γ and Δ describe the grants
available to the two readers. Their intersection Γ ∩ Δ consists of
the grants available to both. Write C(Γ) for all signed conclusions
derivable from Γ. For arbitrary grant predicates, `intersection-sound`
gives

$$
C(Γ ∩ Δ) ⊆ C(Γ) ∩ C(Δ).
$$

Each premise used in the intersection is available to either reader,
so `transport` carries the proof to each. Conversely, for each
sign both readers derive, `common-support` identifies precisely what
would recover it on the left. There must be a finite proof whose leaves
are available to both. A proof in the intersection yields such a tree
by the preceding support theorem, and the tree replays there. This is
the [common route criterion](../research/common-ground.md#can-the-last-step-predict-survival)
for arbitrary contexts. A book grant still counts as one key unless
its clauses are explicitly supplied as local premises.

A’s pair is a minimal support. Neither premise alone proves the
Word’s suffering, and A lacks the crucifixion premise for `cross`.
Since the intersection is a subset of A’s pair, it could prove the
event only by retaining **both** premises. In the original exchange
B lacks the child’s suffering. The witness `passion-gap` in
`PassionGap` combines the two independent proofs with this
impossibility argument. It supplies no signed denial. On the report-only
reading of Leo’s *dicitur*, B would lose the attribution of crucifixion
and answer **OPEN**. The gap would disappear because the readers
ceased to share the conclusion.

The same argument settles a question about **all** pairs. Suppose M
is a minimal support for a given sign within a stock Ω of available
grants. Intersecting grants computes shared derivability
of the sign for every pair of subcontexts of Ω **exactly when M is
least**, meaning that every sufficient subcontext contains M.
The proof of `exact-implies-least` intersects M with an arbitrary
sufficient subcontext. Exactness makes the intersection sufficient,
so minimality forces it to retain all of M. Conversely, when M is
least, any two readers who derive the sign have all of M in common.
Its proof therefore works in their intersection (`least-implies-exact`).

With just Cyril’s two local premises available, the pair is least.
Adding the option of Leo’s crucifixion leaves the pair minimal but
takes away its claim to be least. The [independent check](../../tests/test_theorem_intersection_gap.py)
finds six failures among the 64 ordered pairs of subsets of the three
premises. In each, one reader has exactly Cyril’s pair and the other
has crucifixion with at most one member of that pair.

The theorem assumes a minimal support for the necessity argument.
If no context proves the sign, equality for it is vacuous. Equality
of the entire closures requires the test sign by sign, including
denials. Unlike the [test for mixed expressions](../research/theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer),
this result needs no decision procedure for individual answers and
makes no prediction about pooling.

```sh
python3.12 -B -m unittest tests.test_theorem_intersection_gap
```

### When must one speaker already have the pooled conclusion?

What if A grants only that Mary’s child is the Word and B grants
only that the child suffered in his humanity? The
[mapping of Cyril’s second letter to Nestorius](../../sources/04-ephesus/case.json#L8-L19)
stays fixed, but a reader can accept “Cyril II, union and birth”
and “Cyril II, suffering” selectively. Taking `431` as a whole would
give either reader both premises.

The speakers begin without documents, commitments, or readings.
We ask whether the Word suffered, keeping the human respect fixed.

```text
A + sameperson(child,word)
B + suffered(child,human)
A ? suffered(word,human)
B ? suffered(word,human)
A&B ? suffered(word,human)
```

The two private answers are **OPEN** and the pool answers **SUPPORTED**.
Deleting either commitment leaves all three answers **OPEN**. The two
private questions still introduce the speakers. An observer who hears
only the private verdicts therefore cannot distinguish this pair of
indispensable premises from an empty exchange.

The [intersection result above](#when-does-agreement-require-common-grounds)
asks when two successful readers share sufficient grounds. Here we
ask when a successful pool must have a *supplier*, a reader who can
prove the sign alone, possibly by another route.

Fix a stock of independently selectable grants and one signed conclusion.
Suppose we can extract a minimal support inside every sufficient context.
Then **every successful binary pool has a private supplier exactly when
every minimal support for the sign is a singleton**.

The proof in [PrivateSupply](../../agda/GrantSupports.agda) starts
with a minimum and replays its proof on the tree of grants. At a fork,
one speaker gets the left subtree and the other the right. If private
supply always holds, one of these smaller trees suffices for the
original conclusion. Repeating the split reaches a single leaf.
Minimality forces that leaf to cover the entire minimum, even if the
grant occurred several times. This direction, `toSingle`, needs no
decisions. It uses the fact that every registered proof has a leaf.

Conversely, `fromSingle` extracts a minimum inside the pool. Its sole
grant came from some speaker, who can therefore replay the proof.
The equivalence `criterion` takes extraction as a hypothesis.
The preceding deletion theorem supplies it through `byDeletion` given
decidable grant equality and decidable derivability of this sign on
finite lists. No test of membership in an arbitrary speaker’s context
is needed. If the entire stock cannot prove the sign, neither can
any smaller pool. Both conditions then hold vacuously, since there
is no minimum to count.

### Why do six conclusions escape private supply?

Which conclusions can two readers prove together when neither can
prove them alone? One of the six is a denial about the healing of
the human intellect. In the
[Greek excerpt from Letter 101](../../sources/catalog.json#L192-L204),
Gregory of Nazianzus gives a maxim about what goes unhealed if it
is unassumed, “Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον”. The
[mapping of Ep. CI](../../sources/12-gregory/case.json) specializes
the maxim to the intellect. Gregory affirms the assumption
of a human mind. The denial required to apply the conditional belongs
to a [temporary objection](../../sources/12-gregory/README.md), so the
letter alone leaves healing **OPEN**. A reader who merely withholds
assent to assumption still supplies no denial. Granting the objection
explicitly alongside the maxim yields **OPPOSED** on healing. This is
a signed conclusion. On the [constructive reading](Healing.md),
by contrast, negation is a map to absurdity. The maxim and a witness
to healing then yield double negation of assumption. Only the local
excerpts and mappings were consulted for these letters. The linked
[edition of the maxim](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
remains unconsulted.

The table gives all seven minimal supports with more than one local
grant. Mary’s title has two such supports. Each row is a separate
hypothetical exchange. The entries on each side together specify
that speaker’s entire commitment.

| Pooled sign | A grants | B grants |
| --- | --- | --- |
| `!healed(intellect)` | `requires(intellect)` | `!mind(word)` |
| `born(word,mary,human)` | `sameperson(child,word)` | `born(child,mary,human)` |
| `suffered(word,human)` | `sameperson(child,word)` | `suffered(child,human)` |
| `united` | `union` | `!fusion`, `!divided` |
| `theotokos(mary)` | `god(word)` | `born(word,mary,human)` |
| `theotokos(mary)` | `god(word)`, `sameperson(child,word)` | `born(child,mary,human)` |
| `honourreaches(icon,word)` | `represents(icon,word)` | `permitted(veneration,icon)` |

In the first title argument B already names the Word as the one born.
The second must establish that attribution before divinity can support
the title. Withdrawing identity defeats only the second argument.
In the same way, a reader who grants crucifixion can infer suffering
privately through `cross`. Since neither reader in the suffering row
grants crucifixion, that shorter proof leaves their pair minimal. The criterion
requires **every** minimum to be a singleton.

Agda checks a stronger counterexample than six separate failures.
Combining all rows except the first title route, column by column,
gives the single world `Split`. Neither speaker can establish either
sign of any of the six questions. The pool proves exactly the indicated
side of each (`separate`, `together`, `failure`). Including B’s premise
from the first title argument would spoil the example because B would
already prove the Word’s birth. In the control world `emptyVoice`
and `emptyPool` certify **OPEN**
for every question. These certificates concern the specified grants.

For every other sign, `recover` follows the last inference. A local
grant or documentary clause retains its supplier. Each unary rule
can be applied by the supplier of its premise, since none of those
premises is exceptional. This covers the six procession rules and
all 48 exclusions between distinct counts on one axis. Every rule
requiring several premises has one of the six heads above. The argument
also covers signs outside the rule vocabulary and allows books alongside
local grants. It generalizes the [title denial proof](../../agda/Pooling.agda).

The [finite check](../../tests/test_foundations_supports.py) computes
minimal supports to a fixed point over the 73 signs in the 61 rules
and checks each row by forward closure on every subset. When only
whole documents are selectable, the [supplier theorem](../research/theory.md)
applies instead to the 22 sets of mapped claims. For each sign, pooling
all books that lack it individually still fails to prove it. Every
smaller pool without a supplier must therefore fail too. All 177
documentary minima are singletons. In particular, no book supplies
the objection to Gregory, whereas Cyril’s book supplies both sides
of the suffering argument. In one case the inference
cannot begin, while in the other a single reader can finish it. Both
explain why pooling whole documents adds nothing to the union of
their individual conclusions.

### When does one grant decide the answer?

One book can supply both premises needed to establish that honour
paid to an icon reaches the Word. In the
[local account of Nicaea II](../../sources/08-images/README.md),
the first anathema affirms that Christ can be depicted in his humanity.
It supplies neither premise about this particular image. Under “Definition, honour
of a Christ icon” the [mapping for 787](../../sources/08-images/case.json)
identifies the Word as the prototype and permits veneration while
excluding adoration.
The [rule of honour](../../casaubon/corpus.py) needs both representation
and permission. The [linked edition](https://www.papalencyclicals.net/councils/ecum07.htm)
was not consulted.

Of the 22 fragments in the
[study of whole documents](../research/theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer),
only `787` supplies either premise. No union or intersection of the
fragments’ direct grants can separate the pair, so either premise
predicts the conclusion. In the dialogue A and B can separate them.
They start without books or readings.

```text
A + represents(icon,word)
B + permitted(veneration,icon)
A ? honourreaches(icon,word)
B ? honourreaches(icon,word)
A&B ? honourreaches(icon,word)
```

If representation alone sufficed, A could already answer **SUPPORTED**.
Instead both private answers are **OPEN**. Only the pool reaches
**SUPPORTED**, and deleting either commitment leaves all three answers
**OPEN**. We have kept the reading of the Definition fixed. The
rule still leaves open whether anyone venerated the image.

What matters here is which grants readers can choose separately.
Suppose a stock of independently selectable grants proves a given
sign. **Pooling and intersection both preserve the answer exactly
when one available grant is necessary
and sufficient for that sign.** The answer here is one bit of the
closure, whether the sign follows. Pooling takes the union of the
inputs and should give OR of the two bits. Intersection keeps only
the grants held in common and should give AND. Comparing conclusions
after inference would conceal any failure of the second law.

The earlier intersection theorem starts with a minimal support, while
the pooling criterion uses extraction for its converse. Neither
hypothesis is needed here. In [PrivateSupply](../../agda/GrantSupports.agda),
`findLeaf` starts with any proof from the stock. At each fork of its
finite tree of grants, private supply gives a proof of the original
sign on one branch. Although the new proof might be longer, the
branch is smaller. Eventually a single grant suffices.

Now intersect that singleton with any successful selection. By the
second law the intersection still proves the sign. Every proof uses
at least one grant, so the selection must contain the singleton’s
only member. This establishes necessity in `toPrincipal`. Conversely,
the required grant in a successful pool came from one speaker, who
can therefore prove the sign (`principalSupplies`). If both speakers
prove it, they retain the grant in their intersection
(`principalIntersects`). Grant inclusion supplies the other directions
of OR and AND. No decision about derivability enters the argument.
For an unreachable sign both laws hold vacuously (`vacuous` and
`vacuousIntersection`), but a sufficient grant would contradict
unreachability (`noPrincipal`).

The [finite check](../../tests/test_foundations_supports.py) takes
the 46 distinct direct signs in the collection as independently
selectable local grants. It follows every rule backwards to these
leaves and discards strict supersets. A single minimal support makes
intersection exact because every successful selection contains it.
Two distinct minima lose the sign on intersection. Pooling instead
depends on the size of each minimum, since splitting a composite
minimum leaves both parts insufficient.

| Laws preserved | Reachable signs | Minimal supports |
| --- | ---: | --- |
| Both | 58 | One singleton each |
| Pooling alone | 2 | Several singletons for each of `proceeds(spirit,father)` and `proceeds(spirit,word)` |
| Intersection alone | 2 | One composite support each for `united` and `honourreaches(icon,word)` |
| Neither | 3 | Competing routes including a composite for `born(word,mary,human)`, `suffered(word,human)` and `theotokos(mary)` |

Why do the two middle rows preserve opposite laws? A reader can grant
procession from the Father directly while another infers it from
joint origin. Each has a sufficient grant, yet they need share none.
For the icon, any two successful readers must share both premises,
even though the dialogue shows how two unsuccessful readers can
supply them between them. Among unions and intersections of the 22
fragments, 60 signs pass both tests. Allowing readers to separate
the icon premises costs us one of those signs. Separating the premises
for `united` costs us the other, leaving 58.

Gregory’s example marks the boundary of the stock. The 65 reachable
signs exclude `!healed(intellect)`. Adding only the hypothetical
objection `!mind(word)` makes that denial of healing reachable by
one route, together with `requires(intellect)`. Like the icon argument
it preserves intersection and fails pooling. All 65 earlier answers
retain their classifications. The trial changes no grant of
`Gregory101` and adds no rule.
