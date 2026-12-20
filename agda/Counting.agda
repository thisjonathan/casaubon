{-# OPTIONS --safe --without-K #-}
module Counting where

open import Base using (_≡_; refl; trans; sym; cong)
open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.Sigma using (Σ; fst; snd)

data Fin : Nat → Set where
  first : ∀ {n} → Fin (suc n)
  next : ∀ {n} → Fin n → Fin (suc n)

-- The respect is an index. The domain of eligible bearers may vary with it.
module Relative {Respect Bearer : Set} (eligible : Respect → Bearer → Set) where
  Domain : Respect → Set
  Domain r = Σ Bearer (eligible r)

  record Criterion (r : Respect) : Set₁ where
    field
      relates : Domain r → Domain r → Set
      reflexive : ∀ a → relates a a
      symmetric : ∀ {a b} → relates a b → relates b a
      transitive : ∀ {a b c} → relates a b → relates b c → relates a c
  open Criterion

  record Count {r} (R : Criterion r) (n : Nat) : Set where
    field
      rep : Fin n → Domain r
      cover : ∀ a → Σ (Fin n) (λ i → relates R a (rep i))
      apart : ∀ {i j} → relates R (rep i) (rep j) → i ≡ j
  open Count

  -- Every coarse class picks a representative, then its covering fine class.
  -- Two different coarse classes cannot pick the same fine class.
  module Refinement {r n m} {F C : Criterion r}
                    (weaken : ∀ {a b} → relates F a b → relates C a b)
                    (fine : Count F n) (coarse : Count C m) where
    index : Fin m → Fin n
    index i = fst (cover fine (rep coarse i))

    covered : ∀ i → relates C (rep coarse i) (rep fine (index i))
    covered i = weaken (snd (cover fine (rep coarse i)))

    injective : ∀ {i j} → index i ≡ index j → i ≡ j
    injective {i} {j} eq = apart coarse
      (transitive C (covered i) (transitive C middle (symmetric C (covered j))))
      where
        along : ∀ {a b} → a ≡ b → relates C a b
        along refl = reflexive C _
        middle = along (cong (rep fine) eq)
