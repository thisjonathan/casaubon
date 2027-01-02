# What can a denial of healing tell us?

Gregory of Nazianzus says in [Letter 101](../../sources/12-gregory/README.md)
that whatever the Word, God’s Son, did not assume remains unhealed.
Suppose a reader hopes that the human intellect is healed and takes
Gregory’s maxim to apply to that faculty. If the reader grants that
the Word became human without taking a human mind, the maxim gives
the reader grounds to deny that the intellect is healed.

Could we retrace the argument from a report that the reader had
grounds both to affirm and to deny healing? Someone might have
challenged the reader’s hope directly without ever raising the
objection about the mind.

In Casaubon’s dialogue we can trace the affirmation to the reader.
To recover the objection we need more evidence. When two speakers
divide the argument between them, their separate replies can
sometimes rule out a direct denial. We then ask whether the reader
could prove that the Word took a human mind by refuting the objection.

## Two ways to get the same clash

The reader grants the maxim for the intellect (`requires(intellect)`)
and affirms its healing (`healed(intellect)`). We vary what the reader
denies. If the replies about healing agree, can we tell the trials
apart by asking whether the Word took a human mind (`mind(word)`)?

A `+` records an affirmation, a `-` a denial, and a `?` a question.
Between `push` and `pop` the reader admits the objection about the
mind. Once `pop` restores the two starting grants, the reader denies
healing directly. The table marks a denial with `!`.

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

Even if only the replies survive, the mind question distinguishes
the two **BOTH** rows. In the first trial the objection gives us
**OPPOSED** on the mind. In the second, denying healing directly
leaves the mind question **OPEN** because the premises and rules
of this fragment warrant neither answer.

The dialogue checks the proposed denial *before* adding it. That
is why the direct denial of healing appears as **OPPOSED** while
the reader still has only the affirmation. **BOTH** records the
evidence after the commitment.

To replay these hypothetical trials, start `python3.12 -B dialogue.py`
from the repository root with no books, commitments, or readings.
The first trial keeps lines 3, 4, 7, 8, 10, and 12 of the
[original dialogue](../../sources/12-gregory/dialogue.txt) and adds
the mind question before `pop`.

## Where did the affirmation come from?

Could the reader have drawn the affirmation from Gregory’s letter?
Even pooling all 22 books without local grants leaves healing
**OPEN** in the [Python check](../../tests/test_theorem_positive_healing.py).
Inferring healing from the maxim and the Word’s assumption of a
human mind would treat a necessary condition as sufficient.

The [general account of a single sufficient grant](../../agda/GrantSupports.agda#L642-L655)
asks when one grant suffices on its own and occurs in every context
in which the claim follows. No book affirms healing, and the rule
named `healing` concludes only its denial.
**For any collection Γ of grants, even conflicting ones, healing follows
exactly when someone grants it locally**, meaning directly in the dialogue.

In [Healing.PositiveHealing](../../agda/Healing.agda), every proof of
`Derive Γ healing` must therefore end in `given`. Applying `localGrant`
to `given g` returns the very witness g of `Γ (local healing)`.
Conversely, `given` turns any such witness into a proof, and `rebuild`
shows that reconstructing a proof from its extracted witness returns
the original proof. We need never identify different witnesses.

What becomes of the clash if we withhold every witness of that
one grant and keep all others? A direct denial survives because it
is a separate grant. An inferred denial also survives because it
needs only a local denial that the Word took a human mind and a
maxim supplied locally or by `Gregory101`. These two cases explain
why `retainDenial` preserves every denial of healing. Since no
affirmation of healing survives, `withoutHope` takes any **BOTH**
verdict on healing to **OPPOSED**. The proof `trial` applies this
result to the original clash, `Reports.conflict`.

## The exact extra premise

If the record preserves the premises but omits the argument for
denying healing, can we still recover the objection about the mind?
Any proof by the [healing rule](../../agda/Councils.agda#L317-L319)
contains a proof of the objection. Only a direct denial of healing
leaves us to find independent grounds for the objection.

In [Healing.Inversion](../../agda/Healing.agda) we fix a grant
predicate Γ specifying which books and local premises we admit.
N stands for the signed denial of healing and M for the signed
denial that the Word assumed a human mind. D(s) means we can
derive s (`Derive Γ s`), while G(s) means someone grants it
locally (`Γ (local s)`).

* `Reverse Γ` means D(N) → D(M).
* `LocalCase Γ` means G(N) → D(M).

The first arrow asks us to produce a proof of M from *any* proof
of N in the same context. The second asks us to do so only when
someone grants N directly. To see why the second suffices, we look
at the last step of a proof of N. Under the current rules there
are only two possibilities. If the proof ends in the healing rule,
`invert` returns the proof of M used in that step. If it ends in
`given`, `invert` applies the function supplied by our hypothesis
`LocalCase Γ` to the local grant of N.

Conversely, `necessary` takes a local grant of N and turns it into
a proof of N with `given`. The function supplied by `Reverse Γ` then
yields a proof of M. Thus every sufficient condition for `Reverse Γ`
implies `LocalCase Γ`. Neither an affirmation of healing nor the
maxim is a separate premise of this equivalence.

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

Anyone who denies healing directly can already derive that denial
alone. If it first appears when we pool two speakers’ premises,
we know it must come from the healing rule. Which speaker supplies
which premise?

In a fresh session without books, grants, or readings, A takes the
reader’s premises from lines 3–4 of case 12, and B raises the
hypothetical objection from line 8. We ask about healing first
separately and then with their premises pooled (`A&B`).

```text
A + requires(intellect)
A + healed(intellect)
B - mind(word)
A ? healed(intellect)
B ? healed(intellect)
A&B ? healed(intellect)
```

A can affirm healing but lacks the objection needed to deny it.
B raises that objection but lacks the maxim. Collecting A’s
**SUPPORTED** and B’s **OPEN** would give only **SUPPORTED**.
Pooling their premises lets A’s maxim apply to B’s objection, so
the pool answers **BOTH**.

We can isolate what each speaker contributes by withholding A’s
affirmation of healing. Both speakers now answer **OPEN** while
the pool answers **OPPOSED**. If we remove either remaining premise,
all three answers become **OPEN**.

The [general pooling criterion](../research/theory.md#one-theorem-about-all-selections)
explains how a rule can add a conclusion when speakers pool their grants.
For this particular conclusion, [Healing.JointClash](../../agda/Healing.agda)
also identifies the suppliers. In any two-voice world where neither
speaker derives `!healed(intellect)`, the pool derives it **exactly when
one speaker derives the maxim and the other locally grants the denial
of assumption**. In the trial above, `separate` excludes each individual
denial of healing and `joint` witnesses the pooled clash.

Once `recover` rules out a direct denial, the pooled proof must
end in the healing rule. Only a local grant can supply `!mind(word)`,
and the maxim comes from one speaker’s grant or book. If the same
speaker supplied both, that speaker could apply the rule alone,
contrary to our hypothesis.

Conversely, `combine` brings the premises together regardless of
what either speaker can prove alone. The [dialogue check](../../tests/test_theorem_joint_clash.py)
replays the exchange and shows why `recover` needs the restriction.
With just `B - healed(intellect)`, B and the pool both answer
**OPPOSED** without any objection about the mind.

```sh
python3.12 -B -m unittest tests.test_theorem_joint_clash
```

## Where the reading matters

In the trial without the reader’s hope, A has only the maxim.
What changes if A accepts the wider passage of Gregory’s letter?
With B’s objection still in place, replacing A’s lone maxim with
`A uses Gregory101` leaves healing **OPPOSED** in the pool. Yet A
now affirms that the Word took a human mind, the very claim B denies.

The [catalog entry for Gregory101, Letter 101](../../sources/catalog.json#L191-L205),
“Maxim following the objection about a mindless human”, gives
“Τὸ γὰρ ἀπρόσληπτον, ἀθεράπευτον”. The local gloss is “For what is
unassumed is unhealed.” The words do not name the mind. The editor
applies the maxim to the intellect (`requires(intellect)`). The
[mapping of the wider passage](../../sources/12-gregory/case.json#L8-L11),
“Ep. CI, against a Christ without a human mind”, also grants
`mind(word)` directly and supplies neither denial. The linked
[Early Church Texts edition](https://earlychurchtexts.com/main/gregoryofnaz/apollinarianism_critique_01.shtml)
and [letter at New Advent](https://www.newadvent.org/fathers/3103a.htm) were unconsulted.

A’s affirmation puts the speakers at odds over the mind but leaves
B’s objection available to the rule. Suppose A keeps the affirmation
but takes the maxim to concern humanity only as a whole. The speakers
still disagree about the mind, but without the application to the
intellect B’s objection no longer warrants denying its healing.

Could the reader’s hope establish that the Word took a human mind
without the wider passage? So far a denial can stand alongside the
claim it challenges. On a constructive reading, to deny a proposition
P is to refute it by showing how any proof of it would lead to an
impossibility, written ⊥. Thus ¬P means P → ⊥. We now use A for the
proposition that the Word assumed a human intellect and H for the
proposition that the intellect is healed. The maxim becomes ¬A → ¬H.

To see the difference, suppose A and H mean that the original
`Reader` can derive the respective affirmations. Before either
objection the reader has only the maxim and the affirmation of
healing. Neither supplies a proof of the mind claim, and no rule
concludes it. We can therefore refute A, yet the reader’s grant
proves H. A constructive maxim would turn our refutation of A
into a refutation of H, contradicting that proof.
So `noConstructiveMaxim` rules out this instance even though
`given premise` supplies the signed maxim. Neither reading commits
Gregory to a particular logic.

## Does one assumption require a general classical principle?

Suppose now that we do have a constructive maxim m of type ¬A → ¬H
and a proof h of healing. How close do they bring us to a proof
of assumption? Any proposed refutation n of A yields a refutation
m n of H. Applying it to h gives the impossibility m n h. We have
refuted every refutation of A. This is the double negation ¬¬A
proved by `cannotOmit`.

To conclude A we still need the step from ¬¬A to A, called
*stability* of A. Do we need that step for every proposition
or just for the one we want to prove? In
[Healing.StableAssumption](../../agda/Healing.agda) we first fix
A in Agda’s `Set` and let H vary over the same universe. We compare
stability with the ability to recover A for every choice of H.

* `Stable A` means ¬¬A → A.
* `Recovery A` means that for every H in `Set`, (¬A → ¬H) → H → A.

Stability suffices because `stableImpliesRecovery` can apply it
directly to the result of `cannotOmit`. To see why it is necessary,
we start with a proof d of ¬¬A and use recovery to obtain A.
We can choose for H the unit type, which has a single witness
`tt`. Given a refutation n of A and any unit witness, our maxim
returns the impossibility d n. Recovery with this maxim and
`tt` gives A. This is `recoveryImpliesStable`. Only if we require
recovery uniformly in A as well do we obtain the general law of
double-negation elimination, `DNE`.

A negation, for example, is stable without that general law.
When A = ¬P, stability asks us to derive ¬P from ¬¬¬P. Suppose
someone offers a proof p of P. Applying any refutation of P to p
would give an impossibility, so p lets us refute ¬P, contradicting
¬¬¬P. This proves `stableNegation`, so `recoverNegation` works
without deciding P. If B means assumption and P = ¬B, the conclusion
is ¬¬B. Recovering B still requires stability of B.

### What if healing means just the healing of the intellect?

If H stands for the healing of the intellect throughout, we
lose the freedom to choose the unit type. For fixed A and H,
`FixedRecovery`, (¬A → ¬H) → H → A, is equivalent to
`H → Stable A`. We need stability only when we have a proof of
healing. The same proof h of H lets us pass in either direction.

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

For the original reader before either objection, we can prove
stability. Here A is `Derive Reader mind`. Since `noAffirmation`
refutes A, applying any proof of ¬¬A to `noAffirmation` would give
an impossibility, from which A follows. That proves `readerStable`
even though the mind question is **OPEN**. Ruling out a derivation
of the affirmation supplies no signed denial.

If `SignedRecovery` promised an affirmation in every context given
stability, the signed maxim, and a proof of healing, the reader
could supply all three. The resulting proof of A would contradict
`noAffirmation`. This is `noSignedRecovery`. The missing premise
here is the constructive maxim.

An independent [Python check](../../tests/test_theorem_stable_assumption.py)
illustrates the other difficulty. Even *with* a constructive
maxim, recovery can fail when the target is unstable. In a model
with two stages of knowledge, a proposition holds nowhere (0),
only later (1), or everywhere (2). At A = 1 and H = 2, the maxim
and healing hold everywhere, yet assumption holds only later.
If we change H to 1, healing becomes available only where A
already holds. That is why the same unstable A poses no obstacle
in the second example.

The check computes implication x → y as the greatest z with
min(x, z) ≤ y. For example, at A = 1, ¬A has value 0 and ¬¬A
has value 2, so stability has value 1. Recovery takes values
2, 2, and 1 as H ranges over 0, 1, and 2. Across all nine
assignments fixed recovery agrees with `H → Stable A`. For each
A the minimum over all three H agrees with stability and with
recovery at H = 2.

The command below also checks the two speakers’ answers in the
original dialogue. The reader’s two grants leave the mind question
**OPEN**. For the author the wider letter settles it by affirming
assumption directly, while healing remains **OPEN**.

```sh
python3.12 -B -m unittest tests.test_theorem_stable_assumption
```

To check the two routes to a denial, run
`python3.12 -B -m unittest tests.test_law_healing`. It replays
the first transcript and checks all 16 subsets of the two starting
grants and two denials without documents. To check the general
proofs, run `agda --no-libraries All.agda` in a clean Agda copy.

Forward closure in Python and backward search for certificates use
the same premises and rules. Agda checks each registered verdict
against the context emitted for it and checks the hand-written
proofs in `Healing`. We still have to check informally that the
context faithfully records the dialogue and that the proofs describe
what Python does. To judge whether Gregory’s words warrant applying
the maxim to the intellect, we have to return to the letter.
