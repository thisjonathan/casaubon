# What can a denial of healing tell us?

Gregory’s [Letter 101](../../sources/12-gregory/README.md) says that
whatever the Word, God’s Son, did not assume remains unhealed. If the
Word took no human mind when he became human, what becomes of the
reader’s hope that the human intellect is healed?

Suppose an account of a debate tells us only that the reader had
grounds both to affirm and to deny the healing of the intellect.
Could we conclude that someone had raised the objection about
the mind? A direct challenge to the reader’s hope would explain
the clash just as well.

In Casaubon’s dialogue we can trace the affirmation back to the
reader’s own premise. To trace the denial we need to distinguish
what the reader granted from what followed by Gregory’s maxim.
We can sometimes make that distinction even when two speakers
divide the argument between them. We then ask how much further
the reader’s hope takes us if denying a claim means refuting it.

## Two ways to get the same clash

The reader grants the maxim for the intellect (`requires(intellect)`)
and affirms its healing. A `+` records an affirmation and a `-` a
denial. Between `push` and `pop` the reader temporarily admits
the objection about the mind. Once `pop` restores the two
starting grants, the reader tries denying healing directly. Each time,
`?` asks what follows about healing and then about the mind.

```text
Reader + requires(intellect)
Reader + healed(intellect)
push
Reader - mind(word)
Reader ? healed(intellect)
Reader ? mind(word)
pop
Reader - healed(intellect)
Reader ? healed(intellect)
Reader ? mind(word)
```

| Added denial | Healing | Mind | Evidence for `!healed(intellect)` |
| --- | --- | --- | --- |
| None (original baseline) | SUPPORTED | OPEN | None |
| `!mind(word)` | BOTH | OPPOSED | `healing` applied to the maxim and objection |
| `!healed(intellect)` | BOTH | OPEN | Local grant |

In the first **BOTH** row the reader denies that the Word took a
human mind. Applying the maxim to the very faculty the Word is
supposed to have left out gives the reader a reason to deny its
healing. In the second **BOTH** row the reader grants that conclusion
directly. The mind question stays **OPEN** because the reader’s
premises and the rules now warrant neither answer.

The timing matters when we read the exchange. Since the reader
already affirms healing, Casaubon marks the direct denial **OPPOSED**
before admitting it. **BOTH** records the evidence afterwards.

To replay these hypothetical trials, start `python3.12 -B dialogue.py`
from the repository root with no books, commitments, or readings.
The first trial keeps lines 3, 4, 7, 8, 10, and 12 of the
[original dialogue](../../sources/12-gregory/dialogue.txt) and adds
the mind question before `pop`.

## Where did the affirmation come from?

Even pooling all 22 books without local grants leaves healing
**OPEN** in the [Python check](../../tests/test_theorem_positive_healing.py).
The editor credits the wider letter with the affirmation that the
Word assumed a human mind and applies the maxim to the intellect.
Inferring healing from those grants would treat a necessary
condition as sufficient.

The [general account of a single sufficient grant](../../agda/GrantSupports.agda#L642-L655)
asks when one grant suffices on its own and occurs in every successful
context. No book affirms healing and the rule named `healing`
concludes only its denial.
**For any collection Γ of grants, even conflicting ones, healing follows
exactly when someone grants it locally**, meaning directly in the dialogue.

In [Healing.PositiveHealing](../../agda/Healing.agda), every proof of
`Derive Γ healing` must therefore end in `given`. Applying `localGrant`
to `given g` returns the very witness g of `Γ (local healing)`.
Conversely, `given` turns any such witness into a proof, and `rebuild`
shows that reconstructing a proof from its extracted witness returns
the original proof. We need never identify different witnesses.

Withhold every witness of that one grant and keep all others.
A direct denial survives because it is a separate grant. An inferred
denial also survives because it needs only a local objection to
assumption and a maxim supplied locally or by `Gregory101`.
So `retainDenial` preserves every denial. Since no affirmation of
healing survives, `withoutHope` takes any **BOTH** verdict on healing
to **OPPOSED**. The proof `trial` applies this result to the original
clash, `Reports.conflict`.

## The exact extra premise

Suppose we still have the reader’s premises but have lost the
argument for denying healing. Can we at least establish that the
objection about the mind was available to the reader? If the reader
used the [healing rule](../../agda/Councils.agda#L317-L319), the
objection was one of its two premises. If the reader simply granted
the denial of healing, we need independent grounds for the objection
in the same context.

Fix any grant predicate Γ in [Healing.Inversion](../../agda/Healing.agda).
It specifies which books and local premises we admit. Write N for
the signed denial of healing and M for the signed denial that the
Word assumed a human mind. D(s) means we can derive s (`Derive Γ s`),
while G(s) means someone grants it locally (`Γ (local s)`).

* `Reverse Γ` means D(N) → D(M).
* `LocalCase Γ` means G(N) → D(M).

The first arrow asks us to produce a proof of M from *any* proof
of N in the same context. The second asks us to do so only when
someone grants N directly. Why does it suffice to settle this one
case? Under the current rules every proof of N ends in one of two
ways. If it ends in the healing rule, `invert` returns the proof
of M used in that step. If it ends in `given`, `invert` applies
the function supplied by our hypothesis `LocalCase Γ` to the
local grant of N.

Conversely, any solution to the first problem must solve the
second. From a local grant of N, `given` builds a proof of N, to
which `necessary` applies the function supplied by `Reverse Γ`.
Thus every sufficient condition for `Reverse Γ` implies
`LocalCase Γ`. Neither an affirmation of healing nor the maxim
is a separate premise of this equivalence.

In the first trial no one grants N directly, so `trialDenial` can
recover M from the only possible argument for N. In the second
trial, `Direct`, the reader grants N but has no grounds for M.
Although `directConflict` supplies both signs of healing, `noDenial`
rules out D(M), so `noReverse` refutes `Reverse Γ` there.

Now suppose the reader grants both denials. We can cite the grant
of M even if the proof of N cites only the grant of N itself.
This is why forbidding direct denials of healing would ask too much.
**Recovering an available objection need not tell us which argument
the reader used.**

## Who supplies the objection when neither speaker denies healing?

When two speakers pool their premises, their separate answers can
sometimes rule out a direct denial of healing. Anyone who granted
that denial could already establish it alone. In a fresh session
without books, grants, or readings, A takes the reader’s premises
from lines 3–4 of case 12, and B raises the hypothetical objection
from line 8.

```text
A + requires(intellect)
A + healed(intellect)
B - mind(word)
A ? healed(intellect)
B ? healed(intellect)
A&B ? healed(intellect)
```

Collecting A’s **SUPPORTED** and B’s **OPEN** would give only
**SUPPORTED**. Pooling their premises lets A’s maxim apply to B’s
objection, so the pool answers **BOTH**. Without A’s affirmation
of healing both speakers answer **OPEN** while the pool answers
**OPPOSED**. Remove either remaining premise and all three answers
become **OPEN**.

The [general pooling criterion](../research/theory.md#one-theorem-about-all-selections)
explains how a rule can add a conclusion when speakers pool their grants.
For this particular conclusion, [Healing.JointClash](../../agda/Healing.agda)
also identifies the suppliers. In any two-voice world where neither
speaker derives `!healed(intellect)`, the pool derives it **exactly when
one speaker derives the maxim and the other locally grants the denial
of assumption**. In the trial above, `separate` excludes each individual
denial of healing and `joint` witnesses the pooled clash.

The proof `recover` excludes a direct denial of healing because
its supplier would already have it alone. That leaves the rule.
Only a local grant can supply `!mind(word)`, and the maxim comes
from one speaker’s grant or book. If the same speaker supplied
both, that speaker could apply the rule alone.

Conversely, `combine` brings the premises together regardless of
what either speaker can prove alone. The [dialogue check](../../tests/test_theorem_joint_clash.py)
shows why recovery needs the restriction. With just `B - healed(intellect)`,
B and the pool both answer **OPPOSED** without any objection to assumption.

```sh
python3.12 -B -m unittest tests.test_theorem_joint_clash
```

## Where the reading matters

[Gregory101, Letter 101](../../sources/catalog.json#L191-L205), “Maxim
following the objection about a mindless human”, transcribes
“Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον”. The local gloss is “For what is
unassumed is unhealed.” The catalog specializes this to `requires(intellect)`.
The [wider mapping](../../sources/12-gregory/case.json#L8-L11), “Ep. CI,
against a Christ without a human mind”, also grants `mind(word)` directly.
The quoted words do not mention the mind. Neither denial figures
among the grants for the passage. The linked
[edition](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [letter](https://www.newadvent.org/fathers/3103a.htm) were unconsulted.

Unlike the objection, the maxim need not be local. Replacing A’s lone
maxim in the reduced trial with `A uses Gregory101` still gives **OPPOSED**
in the pool. A now affirms that the Word took a human mind, but
B’s denial remains available to the rule. A reading that applies
the maxim only to humanity as a whole would withhold the premise about
the intellect and leave this inference without its warrant.

Could the reader’s hope in turn establish assumption? On a constructive
reading, A now means that the Word assumed a human intellect and H
that the intellect is healed. To refute a proposition P is to show
how any proof of it would lead to an impossibility, written ⊥.
Thus ¬P means P → ⊥ and the maxim takes the form ¬A → ¬H.

Try taking A and H to mean that the original `Reader` can derive the
respective affirmations. Even before either objection we can rule out
every proof of the mind claim, yet the reader can prove healing.
The proposed maxim would turn the first result into a refutation of
the second. So `noConstructiveMaxim` rules out this instance even though
`given premise` supplies the signed maxim. Neither reading commits
Gregory to a particular logic.

## Does one assumption require a general classical principle?

Given a constructive maxim m and a proof h of healing, any proposed
refutation n of assumption yields a refutation m n of healing.
Applying it to h gives the impossibility m n h. We have refuted
every refutation of A. This is the double negation ¬¬A proved by
`cannotOmit`.

The step from ¬¬A to A is called stability. Fix A in Agda’s `Set`
and let H vary. [Healing.StableAssumption](../../agda/Healing.agda)
compares two requirements on this one A.

* `Stable A` means ¬¬A → A.
* `Recovery A` means that for every H in `Set`, (¬A → ¬H) → H → A.

Stability suffices because `stableImpliesRecovery` can apply it
directly to the result of `cannotOmit`. To see why it is necessary,
choose for H the unit type, which has a single witness `tt`.
Given a proof d of ¬¬A, we can supply a maxim that takes n and
any unit witness and returns d n. Recovery with this maxim and
`tt` gives A. This is `recoveryImpliesStable`. Only if we require
recovery uniformly in A as well do we obtain the general law of
double-negation elimination, `DNE`.

Take A = ¬P. Given ¬¬¬P, suppose someone offers a proof p of P.
Applying any refutation of P to p would give an impossibility,
so p refutes ¬P, contradicting ¬¬¬P. This proves `stableNegation`,
so `recoverNegation` works without deciding P. If B means assumption
and P = ¬B, the conclusion is ¬¬B. Recovering B still requires
stability of B.

### What if healing means just the healing of the intellect?

Fixing H as well removes our freedom to choose the unit type.
Now `FixedRecovery`, (¬A → ¬H) → H → A, requires exactly
`H → Stable A`. We need stability only when we have healing.

* Given h of type H, `conditionalStableImpliesFixedRecovery` uses h
  twice. It obtains stability at A from the condition and ¬¬A from
  the maxim by `cannotOmit`. Applying the first to the second yields A.
* Conversely, `fixedRecoveryImpliesConditionalStable` takes h and a
  proof d of ¬¬A. For any refutation n of A, d n is already a
  contradiction, so `λ n _ → d n` serves as the maxim. Recovery with
  this maxim and h yields A.

If H is inhabited, applying the condition to its witness gives
`Stable A` outright. If H is empty, recovery holds vacuously for any A
because no one can supply h.

### What if the reader's target is already stable?

Return to the reader before either objection. Here A is
`Derive Reader mind`. Since `noAffirmation` refutes A, any proof of
¬¬A would give an impossibility, from which A follows. That proves
`readerStable` even though the mind question is **OPEN**. A signed
denial would require separate evidence.

Any `SignedRecovery` that promised the affirmation in every context
given stability, the signed maxim, and healing would now contradict
`noAffirmation`. This is `noSignedRecovery`.

An independent [Python check](../../tests/test_theorem_stable_assumption.py)
illustrates what can go wrong even *with* a constructive maxim
when stability fails. Consider two stages of knowledge. A proposition
holds nowhere (0), only later (1), or everywhere (2).
At A = 1 and H = 2 the maxim and healing hold everywhere,
yet assumption holds only later. Change H to 1 and healing becomes
available only where A already holds.

The check computes implication x → y as the greatest z with
min(x, z) ≤ y. Across all nine assignments fixed recovery agrees
with `H → Stable A`. At A = 1, stability has value 1 and recovery
takes values 2, 2, 1 as H ranges over 0, 1, 2. For each A the
minimum over all three H agrees with stability and with recovery
at H = 2.

For the original reader the obstacle was the missing constructive
maxim. In the separate dialogue check the wider letter settles the
mind question by affirming assumption directly, while healing remains
**OPEN** for the author alone.

```sh
python3.12 -B -m unittest tests.test_theorem_stable_assumption
```

Run `python3.12 -B -m unittest tests.test_law_healing` for the transcript
and all 16 subsets of the two starting grants and two denials, without
documents. Run `agda --no-libraries All.agda` in a clean Agda copy for
the proof.

Forward closure in Python and backward search for certificates use
the same premises and rules. Agda checks each registered verdict
against the context emitted for it and checks the hand-written
proofs in `Healing`. We still have to check informally that the
context faithfully records the dialogue and that the proofs describe
what Python does. To judge whether Gregory’s words warrant applying
the maxim to the intellect, we have to return to the letter.
