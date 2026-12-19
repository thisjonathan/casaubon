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

Run `python3.12 -B -m unittest tests.test_law_healing` for the transcript
and all 16 subsets of the two starting grants and two denials, without
documents. Run `agda --no-libraries All.agda` in a clean Agda copy for
the proof. Forward closure and backward certificates share inputs. Agda
checks emitted contexts and the hand-written examples. The correspondence
to Python, transcript elaboration and historical mapping remains informal.
