{-# OPTIONS --safe --without-K #-}
module KnowledgeOrder where

open import Base using (⊤; tt; ⊥-elim; _≡_; refl)
open import Councils
open import StatusLaws using (swap; status-opposite)

-- The two coordinates of v are Positive v and Positive (swap v).
Positive : Verdict → Set
Positive supported = ⊤
Positive opposed   = ⊥
Positive unsettled = ⊥
Positive both      = ⊤

infix 4 _⊑_
record _⊑_ (v w : Verdict) : Set where
  constructor include
  field
    positive : Positive v → Positive w
    negative : Positive (swap v) → Positive (swap w)

⊑-refl : ∀ {v} → v ⊑ v
⊑-refl = include (λ p → p) (λ q → q)

⊑-trans : ∀ {u v w} → u ⊑ v → v ⊑ w → u ⊑ w
⊑-trans (include f g) (include h k) = include (λ p → h (f p)) (λ q → k (g q))

⊑-antisym : ∀ {v w} → v ⊑ w → w ⊑ v → v ≡ w
⊑-antisym {supported} {supported} _ _ = refl
⊑-antisym {supported} {opposed} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {supported} {unsettled} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {supported} {both} _ (include _ g) = ⊥-elim (g tt)
⊑-antisym {opposed} {supported} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {opposed} {opposed} _ _ = refl
⊑-antisym {opposed} {unsettled} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {opposed} {both} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {unsettled} {supported} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {unsettled} {opposed} _ (include _ g) = ⊥-elim (g tt)
⊑-antisym {unsettled} {unsettled} _ _ = refl
⊑-antisym {unsettled} {both} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {both} {supported} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {both} {opposed} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {both} {unsettled} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {both} {both} _ _ = refl

swap-involutive : ∀ v → swap (swap v) ≡ v
swap-involutive supported = refl
swap-involutive opposed = refl
swap-involutive unsettled = refl
swap-involutive both = refl

⊑-opposite : ∀ {v w} → v ⊑ w → swap v ⊑ swap w
⊑-opposite {v} {w} (include f g) = include g back
  where
  back : Positive (swap (swap v)) → Positive (swap (swap w))
  back rewrite swap-involutive v | swap-involutive w = f

private
  witness : ∀ {Γ s} (v : Verdict) → Status Γ s v → Positive v → Derive Γ s
  witness supported (p , _) _ = p
  witness opposed _ ()
  witness unsettled _ ()
  witness both (p , _) _ = p

  classify : ∀ {Γ s} (v : Verdict) → Status Γ s v → Derive Γ s → Positive v
  classify supported _ _ = tt
  classify opposed (noP , _) p = noP p
  classify unsettled (noP , _) p = noP p
  classify both _ _ = tt

-- Transport is a hypothesis. We do not construct it from grant inclusion.
Transport : (Grant → Set) → (Grant → Set) → Set
Transport Γ Δ = ∀ {s} → Derive Γ s → Derive Δ s

status-monotone : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                  Transport Γ Δ → Status Γ s v → Status Δ s w → v ⊑ w
status-monotone {Γ} {Δ} s v w move old new =
  include (preserve s v w old new)
          (preserve (opposite s) (swap v) (swap w)
                    (status-opposite s v old) (status-opposite s w new))
  where
  preserve : ∀ t x y → Status Γ t x → Status Δ t y → Positive x → Positive y
  preserve t x y before after p =
    classify {Δ} {t} y after (move (witness {Γ} {t} x before p))

module Example where
  question = affirm (p-suffered t-word t-human)

  data Initial : Grant → Set where
    yes : Initial (local question)

  data Extended : Grant → Set where
    keep : ∀ {g} → Initial g → Extended g
    objection : Extended (local (opposite question))

  before : Status Initial question supported
  before = given yes , λ { (given ()) }

  after : Status Extended question both
  after = given (keep yes) , given objection

  supported-to-both : supported ⊑ both
  supported-to-both = include (λ p → p) (λ ())
