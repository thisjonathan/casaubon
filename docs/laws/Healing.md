# What can a denial of healing tell us?

In [case 12](../../sources/12-gregory/README.md), the reader grants the
maxim and healing. Denying assumption makes healing **BOTH**. Can we
recover the objection just by seeing that clash?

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

The last commitment is **OPPOSED** before it is added. Both signs survive
afterward. **OPEN** means neither sign follows in this fragment.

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

On the constructive reading, the maxim maps A → ⊥ to H → ⊥.
With healing H this yields ¬¬A. Try taking A and H to mean affirmative
derivability in the original `Reader`. There is a proof A → ⊥ and a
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
