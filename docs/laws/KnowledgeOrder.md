# Adding grants preserves signed evidence

In [KnowledgeOrder.agda](../../agda/KnowledgeOrder.agda), let Γ and Δ be
predicates on grants. `Inclusion Γ Δ` supplies a function `∀ {g} → Γ g → Δ g`.
It need only retain access to each grant. Different proofs of access may
map to the same proof.

```agda
transport : ∀ {Γ Δ} → Inclusion Γ Δ → Transport Γ Δ

status-monotone-inclusion : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                            Inclusion Γ Δ → Status Γ s v → Status Δ s w → v ⊑ w
```

For any signed question, `transport` maps a derivation in Γ to one in Δ.
It applies inclusion to each local assumption and book grant and recursively
rebuilds every rule from its premises. A new constructor in
[Councils](../../agda/Councils.agda) needs a corresponding case here.
The corollary supplies this function to the existing `status-monotone`.
It preserves derivations of both the question and its opposite. A proof
of impossibility in Γ may fail in Δ. The caller still supplies both
status certificates for the same signed question.

For instance, with the names in `KnowledgeOrder.Example`, the following
term uses the local grant inclusion `keep`.

```agda
supported-to-both : supported ⊑ both
supported-to-both = status-monotone-inclusion question supported both keep before after
```

## Try a derived claim

Start `python3.12 -B dialogue.py` from the repository root with an empty
session. This hypothetical trial uses explicit formulas and no readings.

```text
use 431
A ? theotokos(mary)
A - theotokos(mary)
A ? theotokos(mary)
```

The [local mapping](../../sources/04-ephesus/case.json) for `431`,
“Cyril II, union and birth”, grants the identity, human birth of the child
and divinity of the Word. The rules `birth` and `title` give **SUPPORTED**.
`Example.transport-title` checks by reduction that transporting this proof
uses the retained book grant at all three leaves. The denial is **OPPOSED**
before commitment. Adding it yields **BOTH** at the clash and final query.
The signed denial belongs to A alone. It supplies no proof that the title
is underivable.

The [reply](../../sources/04-ephesus/README.md) under `Nestorius` grants
`christotokos(mary)` and lacks the required birth premise. Replacing
`431` with that book alone in the initial context gives **OPEN** in this
fragment. Replacement can lose grants, and a change of reading can change
the question. Neither operation in general meets the theorem's hypotheses.

Run `python3.12 -B -m unittest tests.test_law_knowledgeorder` for the trial
and `agda --no-libraries All.agda` from the Agda directory for the proofs.
Forward closure and backward certificates share the mapped inputs. Agda
checks the emitted contexts and these general laws. The passage mapping,
transcript elaboration and correspondence of Python closure to Agda
derivability remain outside the proof.

## Can a new count change an old answer?

If Cairo distinguishes a personal will, does that change the count of
natural wills? [Case 07](../../sources/07-wills/dialogue.txt) deliberately
gives both speakers the same council clauses. From a fresh session with
no grants or readings, these eight moves retain the four questions about
“one will” in the original order.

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

Both transcripts give **AMBIGUOUS** before a reading, **OPPOSED** for A,
then **OPEN** and **SUPPORTED** for B. The first response asks for a
reading. The [certificates](../../agda/Sessions.agda#L819-L908) cover the
three typed answers. Only B adds Cairo. The personal question already
exists in the registered language, so its change of answer rules out
conservativity over that *whole* language.

The [local notes](../../sources/07-wills/README.md) and
[mapping](../../sources/07-wills/case.json) distinguish two direct grants.
The [Exposition on natural volitions and action](https://www.papalencyclicals.net/councils/ecum06.htm)
(`681`) gives two natural wills. [Cairo §8, p. 5](https://www.anglicancommunion.org/wp-content/uploads/2026/02/anglican-oriental-orthodox-agreed-statement-on-christology-cairo-2014.pdf#page=5)
(`2014`) repeats that count and gives the acting subject one personal will.
The linked editions were not consulted. OPEN leaves the personal count
undecided within the selected council fragment.

### Could an objection reverse B’s answer?

Suppose B accepts Cairo and then grants, for argument’s sake, that
there are two personal wills. Would B now have to answer **OPPOSED**
to the question about one? The council’s two natural wills gave A
just that answer. But A had no evidence for one natural will, whereas
B still has Cairo’s affirmation of one personal will. The difference
is visible in this hypothetical continuation of the eight moves above.

```text
B + count(personalwills,two)
B ? one will
B ? !count(personalwills,one)
B uses none
B ? one will
```

The [exact-count rule](../../casaubon/corpus.py) excludes one on the
same axis as two. Both questions therefore receive **BOTH** while
B retains Cairo. Only after B withdraws that supplement does the
answer about one become **OPPOSED**. The shared council clauses
remain available throughout. Attributing the objection to the council
would transfer its numeral to a different axis and close the very
question that B found open.

Varying the two premises independently settles a converse left open
by grant monotonicity.
**Every pair in the knowledge order occurs for this single question.**
A change here consists of two scopes, a way of retaining each grant
of the first in the second, and a certified verdict in each. The
[proof in `GrantTransitions`](../../agda/SignSymmetry.agda) keeps
`681` in both scopes. Within this family the only possible proof of
one comes from Cairo. A proof against one must come from two or
three, and the only available route is B’s hypothetical grant of two.
Thus each of two independent choices of grant controls exactly one
of the observed signs, even though Cairo adds many other consequences.

For any ordered pair, `realize` selects the grants for the signs
present at each end. Inclusion follows because each sign present at
the start is still present at the end. This accounts for four choices
from **OPEN**, two from each one-sided answer and only one from
**BOTH**, including unchanged answers. Conversely, `impossible` uses
`status-monotone-inclusion` to exclude every loss of a sign for
*any* fixed signed question. In the [checked instance](../../agda/All.agda)
`SignTransitions`, the special case `noReversal` rules out a move
from **SUPPORTED** to **OPPOSED**.

Asking for the denial exchanges **SUPPORTED** and **OPPOSED** at
both ends while leaving **OPEN** and **BOTH** fixed. The proof
`oppositeChange` keeps the very same scopes and inclusion.
Since exchanging twice restores the original verdict, `realizeOpposite`
also gives all nine pairs for the denial. The [finite check](../../tests/test_theorem_sign_transitions.py)
tests all sixteen ordered pairs of scopes for inclusion and compares
the two questions on the nine that pass. Ordered answers alone cannot
establish that particular readers retained their grants. Nor could
the two documents alone produce all nine pairs, since neither
supplies the objection.

The objection works because the competing counts share an axis.
To see whether a personal count could ever disturb an answer about
natural wills, we need to examine the rules that connect the two.

### Which rules can reach the old language?

[Grant inclusion](../../agda/KnowledgeOrder.agda) gives the forward
implication in a fixed calculus. For a change of terms and rules,
[Ground.Retract](Fourfold.md#what-has-to-move-with-a-term) gives both
implications if the entire target maps back and the composite fixes old
terms. A genuinely new grant can prevent that return. Can we check just
the ways a proof of an old conclusion could end?

[Interpretations.Extension](../../agda/Interpretations.agda) uses the
same `Ground` presentations. Sorts, predicates, argument sorts and signs
stay fixed. Write $i$ for a sort-preserving map on terms, extended
argument by argument to literals. An embedding is injective on each
sort. The proof works even without injectivity if the following checks
hold **for every preimage**.

1. A `Map` carries each initial grant to a grant and every rule to a
   rule with its head and ordered premise list translated together.
2. For each old signed literal $p$, every target grant of $i(p)$ comes
   from a grant of $p$ (`oldGrant`).
3. For each target rule concluding $i(p)$, some source rule concluding
   $p$ has every translated premise in that target body (`oldRule`).
   A `Cover` gives the rule and an occurrence for each premise. Extra
   premises, reordering and reuse are harmless. An empty target body
   requires an empty source body. Heads outside the image are unrestricted.

These are checks on declarations alone for finite decidable tables.
`conservative` pairs forward transport with `reflect`. Transport rebuilds
each proof using the translated declarations. In reverse, a grant uses
the second check. At an inference, `select` follows the indicated
occurrences into the premise proofs and recursively reflects them.
`assemble` restores the source order. Applying the covering rule finishes
the proof. This induction on finite proof trees needs no search bound.
Applying both maps to both signs carries every status certificate either
way. A signed denial supplies evidence for the opposite. An impossibility
proof instead takes a putative derivation to the empty type.

The conditions suffice without being necessary. For example, adding a
direct grant of an old derived conclusion can fail `oldGrant` even when
each use of that grant can be replaced by its original proof.

### Where would a rival reading enter?

In the hypothetical `Wills` projection, the only predicate is
`count(axis, number)`. The sole old axis maps to natural, and one and
two map to themselves. The old grant is two natural wills. The old rule
uses it to deny one natural will. The extension adds the personal axis,
grants one personal will and uses it to deny two personal wills.
Even a further rule requiring **both** grants to deny one natural will
passes the test. Its second premise already suffices. The old answer
remains **OPPOSED**. Yet `noRetraction` shows why the earlier theorem
cannot supply this result. Sending the personal axis back to the only
old axis while fixing one would require a grant of one natural will.

A rival interpretation might let the unity of personal willing in §8
settle the number of natural faculties. Adding just the hypothetical
rule “one personal implies one natural” keeps the embedding, grants and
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

Does a reader of Leo have to accept everything a reader of Cyril can
derive? The [local catalog](../../sources/catalog.json#L126-L155) gives
two different grounds for human suffering.

* In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml)
  (`Cyril12`, `cyril-cross`), the required confession includes both
  *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ*. The mapping takes both events
  directly, with flesh specifying the human respect.
* In [Letter 28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
  (`Leo28`, `leo-cross`), *Filius Dei crucifixus dicitur* supplies the
  attribution on the catalog reading. The [source notes](../../sources/04-ephesus/README.md#god-suffered)
  draw the human respect from the ensuing contrast. The [mapping](../../sources/04-ephesus/case.json)
  supplies crucifixion alone. The rule `cross` supplies suffering.

The evidence here is the catalog and the local notes. The linked editions
were not consulted. On these readings **the two books have the same models
for every signed question**. A proof can still tell us which route a
reader took.

### From one step to all consequences

[Semantics](../../agda/KnowledgeOrder.agda) takes any grant predicate Γ
and any valuation V assigning a type of evidence to each signed claim.
An affirmation and its denial have separate entries. Both may be inhabited
or both empty. A model supplies a function for each sign s.

```agda
Model Γ V = ∀ {s} → Step Γ V s → V s
Entails Γ s = (V : Valuation) → Model Γ V → V s
```

A step either uses a grant in Γ or fires a rule. `Fact` relates a local
grant to its sign and each book to its mapped clauses. `Enabled` asks V
for each signed premise of a declared rule. This defines satisfaction
without asking whether anyone can derive the premises. A model can
contain additional signs.

* **Soundness.** `least` interprets every [Derive](../../agda/Councils.agda)
  constructor. A leaf gives a grant step. At a rule the induction
  hypotheses supply its premises in V. Applying the model function gives
  its head. Thus `sound` sends a derivation to evidence in every model.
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

`Transport Γ Δ` holds exactly when every model of Δ is a model of Γ.
For `restrict`, a Γ grant yields a derivation that transports to Δ and
therefore holds in its models. Rule steps are unchanged. Conversely,
`preserve` interprets Γ proofs in the canonical Δ model. Grant inclusion
is one sufficient condition, recovering `transport` above. The same
criterion applies to [substitution](../../agda/Attribution.agda) even
when a local premise is replaced by a proof.

In `Letters.leo-model`, Cyril already supplies Leo’s crucifixion.
In `Letters.cyril-model`, Leo supplies Cyril’s other clause by `cross`.
Neither reader needs the other's book key. `Letters.changed-proof`
checks by reduction that replacing Cyril with Leo turns the direct
suffering leaf into that inference. The conclusion concerns closure.
It leaves the source attribution and the choice of reading intact.

Taking *dicitur* as report alone would withhold Leo’s only premise.
With no other grants the empty valuation then satisfies every rule,
since every body is nonempty. It fails Cyril’s requirements. Human
suffering would be **OPEN** in that fragment. Conversely, counting
Leo’s suffering phrase as an additional direct assertion would change
the available proof without changing the models. Neither hypothetical
assignment changes the registry.

### Why allow a model to contain both signs?

In a fresh `python3.12 -B dialogue.py` session with no grants or readings,
A adds a hypothetical objection to the human event.

```text
use Leo28
A ? suffered(word,human)
A - suffered(word,human)
A ? suffered(word,human)
A ? suffered(word,divine)
```

The first answer is **SUPPORTED**. The proposed denial is **OPPOSED**
before commitment. The clash and repeated human question give **BOTH**.
The divine question stays **OPEN** in this fragment. Deleting the two
human queries preserves the clash and the final question.

```text
use Leo28
A - suffered(word,human)
A ? suffered(word,divine)
```

`ChallengedLeo.no-consistent-model` uses both proofs of the human conflict.
Any valuation forbidding simultaneous signs would exclude every model of
these grants. Under that restriction even divine suffering follows
vacuously. Yet `ChallengedLeo.unrelated` excludes derivations of both
divine signs, so the least model lacks both. A signed objection to human
suffering is distinct from a function ruling out its derivation.

The [offline test](../../tests/test_foundations_models.py) compares the
one-step types against one local schema, 114 book clauses and 61 rules.
It also checks all 64 subsets of the six signs for human crucifixion,
human suffering and divine suffering, holding all other signs absent.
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

Does Leo deny that the Word suffered in his divinity? The [local notes
on `Leo28`](../../sources/04-ephesus/README.md#god-suffered) read the
contrast in [Letter 28 to Flavian, V, opening paragraph](https://www.newadvent.org/fathers/3604028.htm)
as locating the crucifixion in the human nature. The [mapping](../../sources/04-ephesus/case.json)
grants only `crucified(word,human)`. The rule `cross` yields human
suffering. A stronger reading would also exclude divine suffering.
Here A tries that denial as a local commitment. The linked edition
was not consulted.

This hypothetical session starts in `python3.12 -B dialogue.py` with no
local commitments or phrase readings.

```text
use Leo28
A ? suffered(word,divine)
A - suffered(word,divine)
A ? suffered(word,divine)
```

The first question is **OPEN** in this fragment. The denial itself is
also **OPEN** before commitment. The last answer is **OPPOSED**.
Deleting the commitment leaves both questions **OPEN**. The affirmation
has no derivation in either context. That fact alone cannot distinguish
the answers.

### What must a caller supply?

In [StatusLaws.VerdictDecisions](../../agda/StatusLaws.agda), fix any
`Γ : Grant → Set` and `s : Signed`. A `Certificate Γ s` packages a verdict
`v` with a witness of `Status Γ s v`. Such a package exists exactly when
both `Derive Γ s` and `Derive Γ (opposite s)` admit constructive decisions.
For each type `P`, a decision carries either a term of `P` or a function
`P → ⊥`. A derivation of a signed denial can coexist with a derivation
of the affirmation. A function from the latter to ⊥ cannot.

| Decision for s | Decision for its opposite | Verdict |
| --- | --- | --- |
| yes | no | `supported` |
| no | yes | `opposed` |
| no | no | `unsettled` (OPEN) |
| yes | yes | `both` |

`VerdictDecisions.toCertificate` reads each row from left to right,
retaining the witnesses. `VerdictDecisions.fromCertificate` recovers
the decisions from the verdict and its evidence. Given *any* such pair
of decisions and any certificate for the same Γ and s,
`VerdictDecisions.agrees` applies `status-unique` to their evidence.
In particular, `VerdictDecisions.roundTrip` recovers the original verdict.
This equality says nothing about equality of proof terms.

### Could one decision always suffice?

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

In [Leo’s Letter 28, V](#which-valuations-count-as-models), the attribution
of crucifixion gives a reader grounds for affirming human suffering.
Someone who concedes the suffering may still withhold judgment about
crucifixion. How much of Leo’s argument must the second reader accept
to give the very same answer about suffering?

In this hypothetical exchange both readers start without grants or
readings. A accepts the mapped letter. B concedes just the event.

```text
use none
A uses Leo28
B + suffered(word,human)
A ? suffered(word,human)
B ? suffered(word,human)
A ? crucified(word,human)
B ? crucified(word,human)
```

B’s concession is **OPEN** before commitment. After it, both readers
answer **SUPPORTED** about suffering. Deleting those two questions
leaves the difference over crucifixion intact. A answers **SUPPORTED**
and B answers **OPEN** in this fragment because `cross` runs only from
crucifixion to suffering. In [GrantEquivalence.Event](../../agda/StatusLaws.agda),
`agree` proves agreement on the first question and `noTransport` uses
the second to rule out a map carrying every proof from A to B.

For any grant predicates Γ and Δ, fix a signed question s and a
certificate of v in Γ. **Δ can certify v exactly when proofs of s and
proofs of its opposite each travel both ways.** These maps need only
produce proofs. They need not undo one another or preserve a proof’s
source. In the trial, B can replace any argument for suffering by the
concession, while A can always supply the inference from crucifixion.

Why require a return map? To carry a SUPPORTED certificate from Γ to Δ,
the forward map supplies the proof of s. Any proposed proof of the
opposite in Δ must travel **back** to Γ, where the original certificate
rules it out. For OPPOSED the return map instead carries a proposed
proof of s. OPEN needs both return maps and BOTH uses only the forward
ones. When transferring a certificate from Δ to Γ these roles reverse.
Adding a local denial of suffering to A’s grants preserves every old
derivation but changes SUPPORTED to BOTH. The new denial cannot travel
back to the original letter.

`GrantEquivalence.transfer` specializes
[`SignSymmetry.carry`](../../agda/SignSymmetry.agda) to the generated
judgment. Conversely, given the same certified verdict on both sides,
`GrantEquivalence.recoverMaps` can supply the receiving reader’s proof
whenever the sign is present. When it is absent, the sending reader’s
refutation excludes any input to the map. Applying the argument to the
opposite question covers the other sign. Without an initial certificate,
agreement whenever both readers can answer could be vacuous.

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

Thus granting suffering directly in Leo alongside crucifixion would
change the available grounds without changing any certifiable verdict.
The report-only reading of *dicitur* would remove the crucifixion
premise itself. The theorem leaves that editorial choice open.
The [independent check](../../tests/test_theorem_grant_equivalence.py)
compares all 64 ordered pairs of local selections from crucifixion,
suffering and the denial of suffering. Of the 20 pairs that agree on
suffering, eight still differ over crucifixion. The check runs with
`python3.12 -B -m unittest tests.test_theorem_grant_equivalence`.

### What would B learn by accepting Leo’s letter?

If B already concedes that the Word suffered in his humanity, the answer
about suffering cannot tell us whether B accepts Leo’s attribution of
crucifixion. The word *dicitur* in [Letter 28, V, opening paragraph](../../sources/catalog.json#L141-L155)
matters all the same. On the [local reading of `Leo28`](../../sources/04-ephesus/case.json),
B gains a second argument for suffering and a first for crucifixion.
Taking the phrase as mere report would leave crucifixion **OPEN** in
this fragment. The question about suffering would miss that editorial
difference entirely.

Here B starts again without books, commitments or readings. The last
two moves try an objection of B’s own.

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

The concession makes suffering **SUPPORTED**. When B adds the letter,
crucifixion moves from **OPEN** to **SUPPORTED**, while suffering stays
**SUPPORTED**. B can replace the new argument through `cross` with the
original concession. No such replacement works for crucifixion. The
objection then makes suffering **BOTH**. This time it is the denial
that has no earlier proof, even though the affirmation still has one.

This gives a precise test for what a question can reveal. Fix a signed
question s and certificates `Status Γ s v` and `Status Δ s w`. Suppose
`v ⊑ w`, so every sign present at the start remains available.
**The verdicts are equal exactly when both signs reflect**, meaning
that any proof in Δ of s can be replaced by a proof in Γ of s, and
likewise for its opposite. The return maps need only supply a proof
of the same sign. They need neither recover its premises nor work on
other questions.

The [proof](../../agda/KnowledgeOrder.agda) uses the preceding agreement
theorem. Given an earlier proof, `VisibleExtension.forward` reads off
its coordinate in v. The order carries that coordinate to w, whose
certificate supplies the later proof. This gives the forward half of
agreement even without grant inclusion. The return maps now suffice
for equality, and equal certified answers recover them in turn
(`VisibleExtension.equal-iff-reflected`). The direction of the order
matters. Withdrawing Leo would take crucifixion back to **OPEN**.
Both return maps would then hold vacuously despite the loss.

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

What if each speaker grants just one premise? This hypothetical trial runs
in a fresh `python3.12 -B dialogue.py` session without books or readings.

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

For one fixed signed question, `VerdictJoin.join` retains every sign
derivable by **either** speaker. A comparison for common conclusions
retains only signs derivable by **each**. For example, if A supports
the question and B opposes it, their join is `both` and they share no sign.
A denial supplies the opposite sign. A proof that a derivation is
impossible contributes no sign.

In [KnowledgeOrder.agda](../../agda/KnowledgeOrder.agda), the following
laws hold for arbitrary verdicts, independently of any grants.

| Declaration | Result |
| --- | --- |
| `VerdictJoin.left` | `v ⊑ join v w` |
| `VerdictJoin.right` | `w ⊑ join v w` |
| `VerdictJoin.least` | `v ⊑ u → w ⊑ u → join v w ⊑ u` |
| `VerdictJoin.swap-join` | `swap (join v w) ≡ join (swap v) (swap w)` |

Comparable answers have the larger answer as their join. For the
incomparable pair, any upper bound must retain the affirmation from
one and the denial from the other. This forces `both`. Reversing the
question exchanges the two coordinates by [`status-opposite`](../../agda/StatusLaws.agda).
Since this exchange preserves inclusion and is its own inverse, the
least upper bound goes to the least upper bound. Changing a reading
can change the underlying claim and falls outside this argument.

`VerdictJoin.joint-bound` requires certificates for the same signed
question in Γ, Δ and Ω, with verdicts v, w and u respectively, and
grant inclusions from Γ and Δ into Ω. Monotonicity makes u an upper
bound, so `join v w ⊑ u`. Even when Ω contains exactly the pooled grants,
equality can fail. In `VerdictJoin.SplitHonour`, `alone₁` and `alone₂`
certify the separate answers. Their join reduces to `unsettled`.
The proof `pooled` uses one grant from each side in a single application
of `rule-honour`. The terms `lower` and `strict` establish the inclusion
and rule out its converse. Joining answers loses the premises needed to
reconstruct that step. The [title example](Conversation.md#can-two-open-answers-predict-a-joint-verdict)
shows why changing the function on verdict pairs cannot solve this problem.

The [Python check](../../tests/test_theorem_join.py) runs with
`python3.12 -B -m unittest tests.test_theorem_join`. It checks all 16
ordered pairs of direct sign sets against the four candidate bounds,
reverses the question and replays the split trial and its deletions.

## Can two letters agree without sharing a premise?

Did the Word suffer in his humanity? The [catalog](../../sources/catalog.json)
preserves two different starting points for this question. The excerpts,
editorial glosses and case mappings were consulted locally. The linked
editions and translations were not consulted.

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

The hypothetical trial below starts in a fresh `python3.12 -B dialogue.py`
session with no commitments or readings. C has the empty set of grants
common to A and B. C supplies a control for this particular pair.

```text
use none
A uses Gregory101
B uses Leo28
A ? suffered(word,human)
B ? suffered(word,human)
C ? suffered(word,human)
```

A and B each get **SUPPORTED**. Deleting either book selection changes
only its reader’s answer to **OPEN**. C always gets **OPEN**, meaning
neither sign follows within this fragment. With both selections present,
`python3.12 -B dialogue.py --common Gregory101 Leo28` returns exactly
`suffered(word,human)`. It closes each fragment separately before
intersecting the signed conclusions. Intersecting the five direct claims
with the one direct claim first leaves nothing to close. Pooling would
also retain Leo’s crucifixion premise, which Gregory’s fragment lacks.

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
Applying the exchange twice gives the converse bound. For certificates
of the same question in Γ, Δ and Ω with verdicts v, w and u,
`VerdictMeet.common-bound` uses inclusions Ω into Γ and Ω into Δ to
obtain `u ⊑ meet v w` by monotonicity and greatestness.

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

Suppose each reader objects to the attribution of human suffering while
keeping the selected letter. The objections in this hypothetical trial
belong to the readers. Gregory’s mapped denial concerns **divinity**.
Neither letter supplies the denial below.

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

Each denial is **OPPOSED** before commitment. The three final answers
are **BOTH**. To see what the pool conceals, each row below starts a
fresh session without grants or readings and keeps both book selections.

| Local objections | A | B | Comparison | Common grants closed | Pool |
| --- | --- | --- | --- | --- | --- |
| Both | BOTH | BOTH | BOTH | OPPOSED | BOTH |
| Delete A’s | SUPPORTED | BOTH | SUPPORTED | OPEN | BOTH |
| Delete B’s | BOTH | SUPPORTED | SUPPORTED | OPEN | BOTH |

The readers share the event through different proofs. Only the denial
can be a common initial grant, and it takes **two** commitments to make
it common. One suffices for the pool. With either deletion, the common
grants leave both signs underivable in this fragment.

For arbitrary grant predicates Γ and Δ, the only inputs beyond a fixed
signed question s and verdicts v and w are `Status Γ s v` and
`Status Δ s w`. Each row gives implications in both directions.

| Theorem | Sign present | Independent evidence |
| --- | --- | --- |
| `VerdictMeet.shared-sign` | `Positive (meet v w)` | `Derive Γ s × Derive Δ s` |
| `VerdictMeet.shared-opposite` | `Positive (swap (meet v w))` | One derivation of `opposite s` in each context |

The projections recover the two witnesses using the certificates.
Conversely, two proofs of s make `supported` a lower bound, so the
greatest lower bound contains that sign. Reversing s gives the second
row. Neither implication requires identical proofs or a common premise.
A derivation of the opposite can coexist with a proof of s, whereas a
function `Derive Γ s → ⊥` rules out such a proof in Γ.

In `VerdictMeet.Passion`, `shared-event` recovers both event proofs and
`shared-objection` takes the two local denials back to the second sign.

**What survives if we intersect the grants first?** In the first row,
`VerdictMeet.Passion.CommonChallenge` pairs evidence for the same grant
in `Challenged Gregory` and `Challenged Leo`. The books have different
keys. By `VerdictMeet.Passion.only-objection`, any shared grant must
therefore be the local denial of human suffering. Both readers supply it.

`VerdictMeet.Passion.common-opposed` derives that denial from the pair
of objections. It separately rules out the affirmation. Without a book
or a local affirmation, there is no direct route to the event, no
suffering of the child for `passion` and no crucifixion for `cross`.
Projecting the pair into each reader’s context lets `VerdictMeet.common-bound`
give `VerdictMeet.Passion.challenged-lower`, or `opposed ⊑ meet both both`.
The converse would carry the affirmation into `opposed`, which
`VerdictMeet.Passion.challenged-strict` rules out.

The [Python check](../../tests/test_theorem_greatest_lower.py) expands
each book into its mapped direct claims, adds that reader’s local
commitments, then intersects the two sets before closure. The five
Gregory claims and the one Leo claim are disjoint, so this calculation
also leaves just the denial in the first row. The distinction matters
on the alternative reading that grants suffering directly in Leo.
The mapped claims would then share the event even though the Agda
book grants would still have different keys. The three trials run with
`python3.12 -B -m unittest tests.test_theorem_greatest_lower`.

### Can different books grant the same event directly?

What changes if B keeps the objection but reads Cyril instead of Leo?
In [Anathema 12](https://earlychurchtexts.com/main/cyrilofalex/twelve_anathemas.shtml),
the [catalog entry `cyril-cross`](../../sources/catalog.json#L126-L139)
places both *παθόντα σαρκὶ* and *ἐσταυρωμένον σαρκὶ* in the required
confession about the Word. The [local reading](../../sources/04-ephesus/README.md#god-suffered)
takes flesh as the human respect in each phrase. Thus `Cyril12` grants
suffering directly, even though its crucifixion grant would also suffice
by `cross`. The linked edition was not consulted.

In a fresh hypothetical session with no grants or readings, only B’s
book selection changes from the preceding trial.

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

`VerdictMeet.Passion.gregory-both` and `VerdictMeet.Passion.cyril-both`
certify the individual answers. In `VerdictMeet.Passion.CyrilChallenge`
the same grant must occur on both sides. Neither book qualifies.
`VerdictMeet.Passion.cyril-only-objection` identifies the sole possible
grant. `VerdictMeet.Passion.cyril-opposed` supplies it from the two
objections and excludes every proof of the event in that intersection.

Why does the second row recover the event? `VerdictMeet.Passion.Expanded`
replaces each book with its direct claims as local premises, adds each
reader’s objection and pairs grants at the same index. Of Cyril’s two
claims, only `suffered(word,human)` occurs among Gregory’s five.
Crucifixion has no match. Gregory’s own denial concerns divinity.

`VerdictMeet.Passion.only-signs` therefore maps every shared grant into
`Example.Extended`, the context containing just the human event and its
denial. In the other direction, `VerdictMeet.Passion.both-signs` pairs
the two direct attributions and pairs the two readers’ objections.
`VerdictMeet.Passion.expanded-both` uses those pairs to derive both
signs directly.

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
lacks that distinction. Or Gregory’s capacity reading below could withhold
the event. Either change removes the shared direct claim, leaving just
the readers’ denial in the second row with both objections present.

### Does capacity alone establish that the Word suffered?

The catalog gloss of *παθητὸν σαρκί* concerns what the Word could
undergo. What changes if the reader stops short of affirming the event?
`VerdictMeet.Passion.Capacity` keeps four [Gregory101 grants](../../sources/12-gregory/case.json)
as local hypotheses. The mind and the maxim come from the argument
against a Christ without a human mind. The divine denial and the Marian
title remain as mapped. Retaining the denial is a separate editorial
choice. This trial changes only the human attribution and introduces
no predicate for capacity.

In a fresh `python3.12 -B dialogue.py` session with no grants or readings,
A supplies the four hypotheses individually. Selecting the whole letter
would restore the very premise at issue.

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

The first two questions give **OPEN** and **OPPOSED**. In
`capacity-human`, neither sign follows in A’s fragment. The rule
`passion` would need the child’s suffering and `cross` would need
crucifixion. Neither premise is available. In `capacity-divine`,
the minus move supplies a signed denial. The proof separately excludes
a derivation of the affirmation.

B still gets **SUPPORTED** by `inferred`. The pooled question also
gets **SUPPORTED** because it can use Leo’s premise. Comparison gives
a different answer. By `capacity-meet`, the meet of A’s `unsettled`
and B’s `supported` is `unsettled`, matching the empty intersection
of direct claims. Inserting `A + suffered(word,human)` before
`B uses Leo28` restores the five mapped claims locally. Only A’s human
answer changes among the four questions, and the shared conclusion
returns. That single attribution accounts for strictness in this pair.

### Does impassibility supply a denial of the event?

The [catalog entry for Gregory101](../../sources/catalog.json) treats
both adjectives as descriptions of capacity. A reader might take
*ἀπαθῆ θεότητι* as sufficient grounds to deny that the Word suffered
in divinity, as the four-grant trial does. What if the reader withholds
both judgments about the event?

In this hypothetical reading, `VerdictMeet.Passion.WithoutPassion`,
the only further deletion is `A - suffered(word,divine)`. A fresh
session starts without grants or readings. A keeps the human mind,
the maxim about healing and the Marian title.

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
Any proof from these three grants would also work in the four-grant
context. Thus `without-human` rules out both signs as before, and
`without-divine` rules out the affirmation. The latter proof checks
the denial separately. A has neither a local denial nor a book that
supplies one. Both questions are open within this fragment.

Leo’s crucifixion premise still gives B and the pool **SUPPORTED**
through `cross`. The two readers share no signed conclusion in either
trial. The calculus has no predicate for capacity, so these trials
leave the force of Gregory’s adjective to the reader.

## How many books does a proof need?

Does the second route through [Cyril’s Anathema 12](#can-different-books-grant-the-same-event-directly)
count as another support? The answer depends on what can be withdrawn.
When a whole book is the unit, both routes lose the same grant.
When the two mapped claims are offered separately as local premises,
either one suffices for human suffering. Each is then a different
minimal support.

[GrantSupports.agda](../../agda/GrantSupports.agda) supplies the step
between the [leaf bound](../research/hidden-bridges.md) and the
[search by subsets](../supports/README.md). For a fixed signed question
and the registered rules, **the sufficient contexts are exactly those
containing the leaf set of some finite derivation**. Thus their
inclusion-minimal elements coincide with the inclusion-minimal realized
leaf sets. Several incomparable minima may exist.

The nearest result, `transport`, moves a proof along an inclusion.
It does not identify a smaller context to start from. The
[one-step model theorem](#from-one-step-to-all-consequences) gives a way
to find one. In the model `collect`, a local assumption contributes its
signed grant and a documentary clause contributes its book key. A rule
combines the trees of all its premises and transports each premise proof
into their union. A tree records occurrences. Its membership predicate
contracts repeated grants under mutual inclusion, without identifying
the witnesses of membership.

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
subcontext. No decision procedure, unique proof or
[additivity of whole documents](../research/theory.md) is assumed.
The registered rules all have premises, so even the first leaf of
a proof witnesses that a successful singleton is minimal. This last
argument would fail with an unconditional rule. The theorem concerns
one sign at a time. A derivation of a denial differs from a proof
that an affirmation is impossible.

### Can a used book be dispensable?

For `suffered(word,human)`, the [Ephesus mapping](../../sources/04-ephesus/case.json)
and [Chalcedon mapping](../../sources/05-chalcedon/case.json) give five
ways through the four selected books.

| Last step | Book occurrences in premise order | Minimal set? |
| --- | --- | --- |
| Direct suffering | Cyril12 | Yes |
| `cross` | Cyril12 | Yes, the same set |
| `cross` | Leo28 | Yes |
| `passion` | 431, 431 | Yes, one book |
| `passion` | 451, 431 | No |

The last two rows attribute the same suffering to the same subject.
Why can the last proof afford to lose a book? In that argument
[451, Definition, final confession](https://www.papalencyclicals.net/councils/ecum04.htm)
identifies Mary’s child with the Word, while
[431, Cyril II, suffering](https://www.papalencyclicals.net/councils/ecum03.htm)
attributes suffering to the child in his humanity. The rule `passion`
transfers the attribution to the Word without changing the respect in
which he suffered. The [mapping of Cyril II, union and birth](../../sources/04-ephesus/case.json#L8-L18)
already grants that very identity, `sameperson(child,word)`. Replacing
the first premise’s source therefore gives the fourth row. Both leaves
now draw on one book. This is how `redundant` refutes the necessity of
Chalcedon even in an argument that actually cites it.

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

The [local catalog](../../sources/catalog.json#L126-L155) reads both
events in the required confession as human. Withholding Cyril’s direct
suffering claim alone would remove the first row and leave the singleton
intact. Reading *dicitur* in [Leo28, V, opening paragraph](https://la.wikisource.org/wiki/Epistola_ad_Flavianum)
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

In the mixed proof, trying to withdraw `431` first leaves Chalcedon
without a premise for the child’s suffering. Once that attempt fails,
can losing Chalcedon make it worth trying again? Any proof available
after both withdrawals would already have worked without `431` at the
first attempt. This is `staysFailed`, an application of transport.
In either order only `431` survives.

The same argument gives an extraction procedure even where no single
book suffices. The earlier `rebuild` and `exhausts` characterize a
minimum once we have one. To find one, the `Deletion` module assumes
decidable grant equality and a decision for derivability of the chosen
sign on each finite list. At each entry in a schedule, `sweep` tries
removing **all** occurrences of that grant from the current list.
A successful test supplies a new derivation, which may use a different
argument. A failed test supplies a refutation of derivability without
the grant. This refutation says nothing about derivability of the
opposite sign.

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

The starting pool matters. Applied to the mixed proof, `onProof` can
only recover minima among its leaves. With all four books available,
each of `431`, `Cyril12` and `Leo28` suffices alone. Whichever of these
three comes last survives, giving eight of the 24 orders to each.
Both orders of the separate local premises retain the pair. The
[whole-document theorem](../research/theory.md) explains why the
book minima here are singletons. The deletion argument uses monotonicity,
finite proof leaves and the stated decisions, so it also handles the local
pair. One pass finds one support. The subset search below checks all
of them for the books.

### What can a reader check in the dialogue?

Each transcript starts in a fresh `python3.12 -B dialogue.py` session
with no grants or readings. A pools the shared book with three personal
selections. The question uses an explicit formula.

```text
use 431
A uses 451 Cyril12 Leo28
A ? suffered(word,human)
```

Deleting the middle move preserves **SUPPORTED** through `passion`.

```text
use 431
A ? suffered(word,human)
```

Replacing the remaining book gives **OPEN** within this fragment.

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

Suppose two readers agree that Mary’s child is the Word. Does that
give them enough in common to establish that the Word suffered in his
humanity? For a reader of Cyril’s second letter, identity makes it
possible to attribute the child’s suffering to the Word. In Leo’s
account the Son is already the subject of the crucifixion. A reader
who accepts that attribution can concede the identity without ever
using it in the argument.

In this hypothetical exchange A takes two premises from the
[mapping of `431`](../../sources/04-ephesus/case.json), identity from
“Cyril II, union and birth” and the child’s suffering from “Cyril II,
suffering”. B borrows the identity premise from A and adds the
[crucifixion mapped from `Leo28`, V](../../sources/catalog.json#L141-L155).
Both start without books, local commitments or readings.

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
`cross`. Yet their common premise leaves the question **OPEN** in this
fragment. Deleting B’s concession preserves the gap even with nothing
in common. By contrast, if B also concedes the child’s suffering, the
two answers stay the same but the shared premises now prove the event.
B can still argue from crucifixion. What matters is whether B *could*
use A’s grounds.

[EvidenceLattice.agda](../../agda/EvidenceLattice.agda) explains why
A’s grounds decide this example. Write C(Γ) for all signed conclusions
derivable from grants Γ. For arbitrary grant predicates, `intersection-sound`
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

Here A’s pair is minimal. If the intersection sufficed, it would be a
sufficient subcontext of that pair and would therefore contain **both**
premises. B lacks the child’s suffering. The witness `passion-gap`
in `PassionGap` combines the two independent proofs with this
impossibility argument. It supplies no signed denial. On the report-only
reading of Leo’s *dicitur* discussed above, B would lose crucifixion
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
finds six failures among the 64 ordered pairs drawn from the three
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

Cyril’s two passages pose a further difficulty. If one reader accepts
the identification of Mary’s child with the Word and another accepts
that the child suffered, **neither reader need yet attribute suffering
to the Word**. Joining their answers loses precisely the connection
that pooling their premises restores. The difference arises even
though the [mapping of the second letter](../../sources/04-ephesus/case.json#L8-L19)
stays fixed. Here the readers can accept “Cyril II, union and birth”
and “Cyril II, suffering” selectively. Anyone who takes the whole
fragment `431` has both premises already.

In this hypothetical exchange the speakers begin without documents,
commitments or readings. The formula keeps the human respect fixed.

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
explains why two proofs can lack common grounds. Pooling raises a
different question. When do we need both speakers to prove a sign?
For any fixed stock of independently selectable grants and one signed
conclusion, **every binary pool proving the sign has a private supplier
exactly when every minimal support for it is a singleton**, provided
a minimal support can be extracted inside each sufficient context.
A supplier can have a different proof. The statement concerns the
existence of an argument available to one speaker, even if the argument
we saw used grants from both.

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

Gregory’s conditional shows why the sign matters. The
[Greek excerpt from Letter 101](../../sources/catalog.json#L192-L204),
“Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον”, concerns what goes unhealed
if it is unassumed. The [mapping of Ep. CI](../../sources/12-gregory/case.json)
specializes the maxim to the intellect. Gregory affirms the assumption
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
grant. Each row is a separate hypothetical exchange. The entries on
each side together specify that speaker’s entire commitment.

| Pooled sign | A grants | B grants |
| --- | --- | --- |
| `!healed(intellect)` | `requires(intellect)` | `!mind(word)` |
| `born(word,mary,human)` | `sameperson(child,word)` | `born(child,mary,human)` |
| `suffered(word,human)` | `sameperson(child,word)` | `suffered(child,human)` |
| `united` | `union` | `!fusion`, `!divided` |
| `theotokos(mary)` | `god(word)` | `born(word,mary,human)` |
| `theotokos(mary)` | `god(word)`, `sameperson(child,word)` | `born(child,mary,human)` |
| `honourreaches(icon,word)` | `represents(icon,word)` | `permitted(veneration,icon)` |

The first title argument already names the Word as the one born.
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
side of each (`separate`, `together`, `failure`). Including the named
birth would spoil the example because B would already prove the Word’s
birth. In the control world `emptyVoice` and `emptyPool` certify **OPEN**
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

If an image depicts Christ, does that fact alone tell us where honour
paid to the image goes? In the [local account of Nicaea II](../../sources/08-images/README.md),
the Definition moves from the figures that may be depicted to the
honour accorded their images. The [mapping for 787](../../sources/08-images/case.json)
chooses an image of the Word as its instance. Under “Definition, honour
of a Christ icon” it grants both that the image represents the Word
and that veneration of the image is permitted. Representation identifies
the prototype, while permission distinguishes veneration from the
adoration the mapping explicitly excludes. Only with both premises
does the [rule of honour](../../casaubon/corpus.py) carry honour to
the person depicted.
Reading the first anathema as a claim about Christ’s depictability in
his humanity supplies neither an identification of this particular
image nor permission to venerate it. The [linked edition](https://www.papalencyclicals.net/councils/ecum07.htm)
was not consulted.

The distinction matters as soon as two readers can assent to different
parts of the argument. In a fresh dialogue with no books or readings,
the following exchange separates the two grants.

```text
A + represents(icon,word)
B + permitted(veneration,icon)
A ? honourreaches(icon,word)
B ? honourreaches(icon,word)
A&B ? honourreaches(icon,word)
```

Both private answers are **OPEN** in this fragment. Only the pool
answers **SUPPORTED**. With either commitment deleted all three answers
are **OPEN**. A rule carrying honour to the prototype on representation
alone would already give A the conclusion. The registered inference
concerns the direction of permitted veneration and leaves whether
anyone actually venerated the image undecided.

How, then, can either premise predict the conclusion in the
[document study](../research/theory.md#when-can-a-single-grant-predict-every-pooled-and-shared-answer)?
Among the 22 fragments only `787` supplies either premise, and it
supplies both. Taking unions and intersections of their direct grants
can never separate the pair. Consequently either premise tracks the
answer throughout that study, even though neither suffices alone.
Allowing every subset of the direct grants admits the two private
positions above. What changes is the range of choices open to a
reader. The interpretation of the Definition stays fixed.

There is a sharper result for these independent choices. Fix a stock
of grants that proves a given sign. **Pooling and intersection both
preserve the answer exactly when one available grant is necessary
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

The two middle rows reverse the difficulty. A reader can grant
procession from the Father directly while another infers it from
joint origin. Each has a sufficient grant, yet they need share none.
For the icon, any two successful readers must share both premises,
even though the dialogue shows how two unsuccessful readers can
supply them between them. This explains why the number passing both
tests falls from 60 to 58 when the grants of the documents can be
separated. The other loss is `united`.

Gregory’s example marks the boundary of the stock. The 65 reachable
signs exclude `!healed(intellect)`. Adding only the hypothetical
objection `!mind(word)` makes that denial of healing reachable by
one route, together with `requires(intellect)`. Like the icon argument
it preserves intersection and fails pooling. All 65 earlier answers
retain their classifications. The trial changes no grant of
`Gregory101` and adds no rule.
