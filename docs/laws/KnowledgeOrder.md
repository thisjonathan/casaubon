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
