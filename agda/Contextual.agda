{-# OPTIONS --safe --without-K #-}
module Contextual where

open import Base using (_≡_; refl; cong; trans; sym)

-- A state may itself be a set of grants. Equality of states need not
-- be propositional equality of functions. We only use observational laws.
module Pool {State Answer : Set}
            (_+_ : State → State → State) (unit : State) (v : State → Answer)
            (assoc : ∀ a b x → v ((a + b) + x) ≡ v (a + (b + x)))
            (swap : ∀ a b x → v ((a + b) + x) ≡ v ((b + a) + x))
            (empty : ∀ a → v (a + unit) ≡ v a) where
  infix 4 _≈_
  _≈_ : State → State → Set
  a ≈ b = ∀ x → v (a + x) ≡ v (b + x)

  same : ∀ {a} → a ≈ a
  same x = refl

  reverse : ∀ {a b} → a ≈ b → b ≈ a
  reverse eq x = sym (eq x)

  chain : ∀ {a b c} → a ≈ b → b ≈ c → a ≈ c
  chain f g x = trans (f x) (g x)

  answer : ∀ {a b} → a ≈ b → v a ≡ v b
  answer {a} {b} eq = trans (sym (empty a)) (trans (eq unit) (empty b))

  extend : ∀ {a b} → a ≈ b → ∀ c → (a + c) ≈ (b + c)
  extend {a} {b} eq c x =
    trans (assoc a c x) (trans (eq (c + x)) (sym (assoc b c x)))

  pool : ∀ {a b c d} → a ≈ b → c ≈ d → (a + c) ≈ (b + d)
  pool {a} {b} {c} {d} left right x =
    trans (extend left c x)
      (trans (swap b c x) (trans (extend right b x) (swap d b x)))

  -- Even asymmetric deterministic encoders cannot merge distinct rows.
  lower : ∀ {A B : Set} (send : State → A) (other : State → B)
          (decode : A → B → Answer)
          → (∀ a b → decode (send a) (other b) ≡ v (a + b))
          → ∀ {a b} → send a ≡ send b → a ≈ b
  lower send other decode correct {a} {b} eq x =
    trans (sym (correct a x))
      (trans (cong (λ msg → decode msg (other x)) eq) (correct b x))
