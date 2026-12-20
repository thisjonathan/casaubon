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
by hand. The reply under `Nestorius` grants `christotokos(mary)` and lacks
the birth premise. In isolation it leaves the title question OPEN in this
fragment. Only the repository mapping was consulted.

## Two routes to the title

Start a fresh `python3.12 -B dialogue.py` session with no commitments or
readings. In this hypothetical exchange only A adopts `431`. B first
affirms the title directly and then objects to it.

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

## Limits and checks

A proof of absence can cease to hold as grants grow. The theorem concerns
script endpoints. It cannot carry a temporary assumption out of `within`.
Python document replacement can remove grants, and changing readings can
change the signed question. Neither is generally covered.

Run `python3.12 -B -m unittest tests.test_law_conversation` at the root and
`agda --no-libraries All.agda` in `agda/`. The tests compare signed closures
at six queries per example. Forward closure and backward certificate search share
the mapped inputs. Agda checks emitted contexts and the hand-written
proofs. The mapping from transcript to worlds and the correspondence of
Python closure with derivability remain informal.
