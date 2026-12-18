{-# OPTIONS --safe --without-K #-}
module StatusLaws where

open import Base using (_≡_; refl; ⊥-elim)
open import Councils

opposite-involutive : (s : Signed) → opposite (opposite s) ≡ s
opposite-involutive (affirm p) = refl
opposite-involutive (deny p) = refl

-- Distinct verdicts disagree about at least one derivation.
-- Apply the impossibility proof on that side to the other witness.
status-unique : ∀ {Γ s} (v w : Verdict) → Status Γ s v → Status Γ s w → v ≡ w
status-unique supported supported _ _ = refl
status-unique supported opposed (p , _) (noP , _) = ⊥-elim (noP p)
status-unique supported unsettled (p , _) (noP , _) = ⊥-elim (noP p)
status-unique supported both (_ , noQ) (_ , q) = ⊥-elim (noQ q)
status-unique opposed supported (noP , _) (p , _) = ⊥-elim (noP p)
status-unique opposed opposed _ _ = refl
status-unique opposed unsettled (_ , q) (_ , noQ) = ⊥-elim (noQ q)
status-unique opposed both (noP , _) (p , _) = ⊥-elim (noP p)
status-unique unsettled supported (noP , _) (p , _) = ⊥-elim (noP p)
status-unique unsettled opposed (_ , noQ) (_ , q) = ⊥-elim (noQ q)
status-unique unsettled unsettled _ _ = refl
status-unique unsettled both (noP , _) (p , _) = ⊥-elim (noP p)
status-unique both supported (_ , q) (_ , noQ) = ⊥-elim (noQ q)
status-unique both opposed (p , _) (noP , _) = ⊥-elim (noP p)
status-unique both unsettled (p , _) (noP , _) = ⊥-elim (noP p)
status-unique both both _ _ = refl

swap : Verdict → Verdict
swap supported = opposed
swap opposed = supported
swap unsettled = unsettled
swap both = both

status-opposite : ∀ {Γ} (s : Signed) (v : Verdict) →
                  Status Γ s v → Status Γ (opposite s) (swap v)
status-opposite (affirm _) supported (p , noQ) = noQ , p
status-opposite (affirm _) opposed (noP , q) = q , noP
status-opposite (affirm _) unsettled (noP , noQ) = noQ , noP
status-opposite (affirm _) both (p , q) = q , p
status-opposite (deny _) supported (p , noQ) = noQ , p
status-opposite (deny _) opposed (noP , q) = q , noP
status-opposite (deny _) unsettled (noP , noQ) = noQ , noP
status-opposite (deny _) both (p , q) = q , p
