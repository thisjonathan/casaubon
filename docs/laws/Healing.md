# What can a denial of healing tell us?

Gregory’s maxim in [Letter 101](../../sources/12-gregory/README.md)
rules out healing for what the Word left unassumed. A reader who takes
the human intellect to be healed therefore has a reason to resist the
objection that the Word assumed no human mind. But when the reader
admits the objection for the sake of argument, the calculus records
both signs of healing. How much of the argument can we recover from
that clash? Its two sides tell us very different things.

## Two ways to get the same clash

Start `python3.12 -B dialogue.py` from the repository root in a fresh
session with no books, commitments or readings. These trials are hypothetical.
The first branch reduces the [original dialogue](../../sources/12-gregory/dialogue.txt)
to lines 3, 4, 7, 8, 10 and 12, adding a mind query before discharge.
The second replaces the objection after restoring the same two grants.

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

In the last row the reader already affirms healing, so the proposed
denial is **OPPOSED** before the commitment. Once admitted, it produces
the same clash as the objection to assumption, although the mind
question remains **OPEN**. Neither sign of that claim follows in this
fragment.

## Where did the affirmation come from?

The two objections leave one fact about the reader equally certain.
**In any grant context Γ, the intellect’s healing is derivable exactly
when Γ grants it locally.** The [general account of a single sufficient
grant](../../agda/GrantSupports.agda#L642-L655) asks which grant can
explain every successful context. Here we can identify it even in the
presence of arbitrary books and conflicting commitments, and recover
the very evidence used.

In [Healing.PositiveHealing](../../agda/Healing.agda), `localGrant`
takes a proof of `Derive Γ healing` back to `Γ (local healing)`.
Only `given` can end such a proof. No book affirms healing, and the
rule named `healing` concludes its denial. In the other direction
`given` accepts any such grant. Extracting the grant from `given g`
returns g, and `rebuild` proves that giving the extracted grant back
recovers the original derivation. Different witnesses need never be
identified.

In the original trial, removing the reader’s hope leaves the maxim
and the objection intact. Even where neither premise is present,
**every denial of healing survives** the removal. A direct denial
is a separate grant. An inferred denial needs a local objection to
assumption and a maxim supplied either locally or by `Gregory101`.
Both remain available wherever they supported the inference.
Thus `retainDenial` preserves the negative
evidence while the positive proof becomes impossible. By `withoutHope`
the verdict changes from **BOTH** to **OPPOSED**. The witness `trial`
applies this result to the original `Reports.conflict`.

The [Python check](../../tests/test_theorem_positive_healing.py)
also takes all 22 books together. Even though the letter supplies both
the maxim and the affirmation of assumption, withholding hope leaves
healing **OPEN** in this pool. Assumption is a necessary condition
in the reader’s interpretation. Treating it as sufficient would let
the letter itself establish healing. What, then, can we infer about
assumption when the answer on healing includes a denial?

## The exact extra premise

For any grant predicate Γ in [Healing.Inversion](../../agda/Healing.agda),
write D(s) for `Derive Γ s` and G(s) for `Γ (local s)`. Let N be the
signed denial of healing and M the signed denial of assumption.

* `Reverse Γ` means D(N) → D(M).
* `LocalCase Γ` means G(N) → D(M).

`invert` proves sufficiency by inspecting the last constructor. The
[healing rule](../../agda/Councils.agda#L317-L319) already carries D(M).
Only `given` needs the local case. Conversely, `necessary` applies any
reverse implication to `given` of the local grant. Thus every sufficient
condition implies this one, for the current constructors. Neither positive
healing nor the maxim is needed as a separate input to inversion.

Forbidding local N suffices, as in `trialDenial`. It is stronger than
needed. If both denials are granted, the local case can always return
the given M, even when the displayed proof of N is direct. This establishes
availability of evidence, without claiming that a particular proof used M.
In `Direct`, `directConflict` supplies both signs of healing, but `noDenial`
rules out D(M). Hence `noReverse` refutes the reverse implication there.

## Who supplies the objection when neither speaker denies healing?

The reader can deny healing either directly or by invoking the maxim.
Can we distinguish those routes if the denial emerges only when two
speakers pool their premises? In a fresh session without books, grants
or readings, A takes the reader’s two premises from lines 3–4 of case 12
while B raises the hypothetical objection from line 8.

```text
A + requires(intellect)
A + healed(intellect)
B - mind(word)
A ? healed(intellect)
B ? healed(intellect)
A&B ? healed(intellect)
```

A answers **SUPPORTED** and B **OPEN**. Even the union of their answers
would give only **SUPPORTED**, yet the pool answers **BOTH** because
A’s maxim now applies to B’s objection. Removing the affirmation of
healing makes the difference sharper. Both speakers answer **OPEN**
while the pool answers **OPPOSED**. Removing either remaining premise
then leaves all three answers **OPEN**.

The [general pooling criterion](../research/theory.md#one-theorem-about-all-selections)
explains how a rule can add a conclusion when speakers pool their grants.
For this particular conclusion, [Healing.JointClash](../../agda/Healing.agda)
also identifies the suppliers. In any two-voice world where neither
speaker derives `!healed(intellect)`, the pool derives it **exactly when
one speaker derives the maxim and the other locally grants the denial
of assumption**. In the trial above, `separate` excludes each individual
denial of healing and `joint` witnesses the pooled clash.

Why must the objection be local? A direct denial of healing would already
give its supplier the very conclusion we excluded. That leaves the healing
rule, and only a local grant can supply its premise `!mind(word)` in this
calculus. Whoever supplies the maxim must be a different speaker, since
otherwise that speaker could apply the rule alone. This is what `recover`
establishes. Conversely, `combine` brings the premises together even
without the restriction on individual answers. The
[dialogue check](../../tests/test_theorem_joint_clash.py) shows why the
restriction matters for recovery. With just `B - healed(intellect)`,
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
Neither denial comes from that passage. The linked
[edition](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [letter](https://www.newadvent.org/fathers/3103a.htm) were unconsulted.

Unlike the objection, the maxim need not be local. Replacing A’s lone
maxim in the reduced trial with `A uses Gregory101` still gives **OPPOSED**
in the pool. The letter’s affirmation of assumption survives alongside
B’s denial, which remains available to the rule. A reading that applies
the maxim only to humanity as a whole would withhold the premise about
the intellect and leave this inference without its warrant.

On the constructive reading, A now denotes the proposition that the Word
assumed a human intellect and H that the intellect is healed. The maxim
maps A → ⊥ to H → ⊥, so a witness of H gives ¬¬A. What happens if A and
H mean affirmative derivability in the original `Reader`? There is a proof A → ⊥ and a
witness of H, so `noConstructiveMaxim` refutes that instance of the
constructive maxim even though `given premise` supplies the signed maxim.
This separates the readings without attributing a logic to Gregory.

## Does one assumption require a general classical principle?

Suppose A means that the Word assumed a human intellect. What would
justify recovering **this A** from the constructive maxim and healing,
whatever proposition H expresses healing? In
[Healing.StableAssumption](../../agda/Healing.agda), the two conditions are

* `Stable A` means ¬¬A → A.
* `Recovery A` means that for every H in `Set`, (¬A → ¬H) → H → A.

Here ¬P abbreviates P → ⊥. Given a maxim m and healing h, any refutation
n of A would yield the contradiction m n h. Thus `cannotOmit` gives ¬¬A,
and `stableImpliesRecovery` applies stability once, at A alone.

Why is stability necessary? The quantifier over H includes the unit type
with its witness `tt`. Given d of type ¬¬A, the function sending n and
any unit witness to d n serves as the maxim. Recovery applied to this
function and `tt` yields A. This is `recoveryImpliesStable`.
Only requiring recovery uniformly in A as well gives the earlier `DNE` law.

A constructive example is A = ¬P. Given ¬¬¬P and a proposed p of type P,
evaluation at p refutes ¬P, contradicting ¬¬¬P. This proves
`stableNegation`, so `recoverNegation` works for every P without a
decision procedure. For example, if B means assumption and P = ¬B,
the conclusion is ¬¬B. Recovering B from that conclusion would still
require stability of B.

### What if healing means just the healing of the intellect?

With both A and H fixed, `FixedRecovery` takes the form
(¬A → ¬H) → H → A. Its exact condition is `H → Stable A`.

* Given h of type H, `conditionalStableImpliesFixedRecovery` uses h
  twice. It obtains stability at A from the condition and ¬¬A from
  the maxim by `cannotOmit`. Applying the first to the second yields A.
* Conversely, `fixedRecoveryImpliesConditionalStable` takes h and a
  proof d of ¬¬A. For any refutation n of A, d n is already a
  contradiction, so `λ n _ → d n` serves as the maxim. Recovery with
  this maxim and h yields A.

If H is inhabited, applying the condition to its witness gives
`Stable A` outright. If H is empty, recovery holds vacuously for any A
because the required h is impossible. The reader's signed grant of
healing raises a further question about which maxim is available.

### What if the reader's target is already stable?

In the original trial, `readerStable` proves stability for
A = `Derive Reader mind`. Any ¬¬A contradicts `noAffirmation`, so the
empty type eliminates into A. Yet the reader has the signed maxim and
healing while the mind question stays **OPEN**. Applying a proposed
`SignedRecovery` to these very witnesses contradicts `noAffirmation`
again. This is `noSignedRecovery`. The missing premise is precisely the
constructive maxim ruled out above. A signed denial would be a separate
piece of evidence. The wider letter mapping supplies the affirmation
directly, leaving healing **OPEN** for the author alone.

An independent [Python check](../../tests/test_theorem_stable_assumption.py)
uses two ordered worlds. A proposition holds nowhere (0), only later (1)
or everywhere (2). Implication x → y takes the greatest z with
min(x, z) ≤ y. On all nine assignments fixed recovery agrees with
`H → Stable A`. At A = 1, stability has value 1, while recovery has
values 2, 2, 1 as H ranges over 0, 1, 2. At H = 1 healing holds only
later, where A already holds. For each A the minimum recovery value over all three H
agrees with stability and with recovery at H = 2. At A = 1 and H = 2,
the maxim and healing hold everywhere, while A holds only later. This
finite countercase illustrates why the stability hypothesis matters.
The signed trial uses the dialogue engine separately.

```sh
python3.12 -B -m unittest tests.test_theorem_stable_assumption
```

Run `python3.12 -B -m unittest tests.test_law_healing` for the transcript
and all 16 subsets of the two starting grants and two denials, without
documents. Run `agda --no-libraries All.agda` in a clean Agda copy for
the proof. Forward closure and backward certificates share inputs. Agda
checks emitted contexts and the hand-written examples. The correspondence
to Python, transcript elaboration and historical mapping remains informal.
