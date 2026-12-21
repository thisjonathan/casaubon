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

module GrantEquivalence where
  import SignSymmetry as Signs

  Maps : (Grant → Set) → (Grant → Set) → Signed → Set
  Maps Γ Δ s = (Derive Γ s → Derive Δ s) ×
               (Derive Γ (opposite s) → Derive Δ (opposite s))

  -- On either sign, witnesses go forward. To refute a target witness,
  -- first send it back to the source refutation.
  transfer : ∀ {Γ Δ s v} → Maps Γ Δ s → Maps Δ Γ s →
             Status Γ s v → Status Δ s v
  transfer {Γ} {Δ} {s} {v} (f , g) (b , c)
    rewrite Signs.agrees Γ s v | Signs.agrees Δ s v = Signs.carry f b g c v

  private
    move : ∀ {Γ Δ s} (v : Verdict) → Status Γ s v → Status Δ s v →
           Derive Γ s → Derive Δ s
    move supported _ (p , _) _ = p
    move opposed (np , _) _ p = ⊥-elim (np p)
    move unsettled (np , _) _ p = ⊥-elim (np p)
    move both _ (p , _) _ = p

  -- A common certified verdict suffices, even with unrelated proof trees.
  recoverMaps : ∀ {Γ Δ s} (v : Verdict) → Status Γ s v → Status Δ s v →
                Maps Γ Δ s
  recoverMaps {s = s} v left right =
    move v left right ,
    move (swap v) (status-opposite s v left) (status-opposite s v right)

  sameVerdict : ∀ {Γ Δ s} (v w : Verdict) → Maps Γ Δ s → Maps Δ Γ s →
                Status Γ s v → Status Δ s w → v ≡ w
  sameVerdict v w f b left right =
    status-unique v w (transfer {v = v} f b left) right

  allQuestions : ∀ {Γ Δ} →
                 (∀ {p} → Derive Γ p → Derive Δ p) →
                 (∀ {p} → Derive Δ p → Derive Γ p) →
                 (s : Signed) (v w : Verdict) →
                 Status Γ s v → Status Δ s w → v ≡ w
  allQuestions f b s v w = sameVerdict {s = s} v w (f , f) (b , b)

  module Event where
    suffering = affirm (p-suffered t-word t-human)
    crucifixion = affirm (p-crucified t-word t-human)

    data Letter : Grant → Set where
      leo : Letter (book d-Leo28)

    data Concession : Grant → Set where
      event : Concession (local suffering)

    different : Concession (book d-Leo28) → ⊥
    different ()

    toLetter : Maps Concession Letter suffering
    toLetter = (λ _ → rule-cross (from-Leo28-1 leo)) , λ { (given ()) }

    toConcession : Maps Letter Concession suffering
    toConcession = (λ _ → given event) , λ { (given ()) }

    direct : Status Concession suffering supported
    direct = given event , λ { (given ()) }

    inferred : Status Letter suffering supported
    inferred = transfer {v = supported} toLetter toConcession direct

    agree : ∀ v w → Status Letter suffering v → Status Concession suffering w → v ≡ w
    agree v w = sameVerdict v w toConcession toLetter

    missing : Status Concession crucifixion unsettled
    missing = absent , λ { (given ()) }
      where
      absent : Derive Concession crucifixion → ⊥
      absent (given ())
      absent (from-Cyril12-2 ())
      absent (from-Leo28-1 ())
      absent (from-553-14 ())

    noTransport : (∀ {p} → Derive Letter p → Derive Concession p) → ⊥
    noTransport f = Base.fst missing (f (from-Leo28-1 leo))
