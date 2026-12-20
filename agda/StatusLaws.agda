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

module VerdictDecisions where
  data Decision (P : Set) : Set where
    yes : P → Decision P
    no  : (P → ⊥) → Decision P

  Decisions : (Grant → Set) → Signed → Set
  Decisions Γ s = Decision (Derive Γ s) × Decision (Derive Γ (opposite s))

  record Certificate (Γ : Grant → Set) (s : Signed) : Set where
    constructor certify
    field
      verdict : Verdict
      evidence : Status Γ s verdict
  open Certificate public

  toCertificate : ∀ {Γ s} → Decisions Γ s → Certificate Γ s
  toCertificate (yes p , no nq)  = certify supported (p , nq)
  toCertificate (no np , yes q)  = certify opposed (np , q)
  toCertificate (no np , no nq)  = certify unsettled (np , nq)
  toCertificate (yes p , yes q)  = certify both (p , q)

  fromCertificate : ∀ {Γ s} → Certificate Γ s → Decisions Γ s
  fromCertificate (certify supported (p , nq))  = yes p , no nq
  fromCertificate (certify opposed (np , q))   = no np , yes q
  fromCertificate (certify unsettled (np , nq)) = no np , no nq
  fromCertificate (certify both (p , q))       = yes p , yes q

  agrees : ∀ {Γ s} (d : Decisions Γ s) (c : Certificate Γ s) →
           verdict (toCertificate d) ≡ verdict c
  agrees d c = status-unique _ _ (evidence (toCertificate d)) (evidence c)

  roundTrip : ∀ {Γ s} (c : Certificate Γ s) →
              verdict (toCertificate (fromCertificate c)) ≡ verdict c
  roundTrip c = agrees (fromCertificate c) c

  -- Even with the first sign impossible, the second can encode any P.
  question : Signed
  question = affirm (p-suffered t-word t-divine)

  data Trial (P : Set) : Grant → Set where
    object : P → Trial P (local (opposite question))

  noAffirmation : ∀ {P} → Derive (Trial P) question → ⊥
  noAffirmation (given ())

  recover : ∀ {P} → Derive (Trial P) (opposite question) → P
  recover (given (object p)) = p
  recover (from-431-8 ())
  recover (from-Nestorius-2 ())
  recover (from-451-1 ())
  recover (from-Gregory101-4 ())

  decideGrant : ∀ {P} → Certificate (Trial P) question → Decision P
  decideGrant c with fromCertificate c
  ... | _ , yes q = yes (recover q)
  ... | _ , no nq = no (λ p → nq (given (object p)))

  trialCertificate : ∀ {P} → Decision P → Certificate (Trial P) question
  trialCertificate (yes p) = toCertificate (no noAffirmation , yes (given (object p)))
  trialCertificate (no np) = toCertificate (no noAffirmation , no (λ q → np (recover q)))
