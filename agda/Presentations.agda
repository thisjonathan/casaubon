{-# OPTIONS --safe --without-K #-}
module Presentations where

open import Base using (_≡_; refl; _×_; _,_; fst; snd)
open import Agda.Builtin.List using (List)
open import Closure using (_∈_; module Horn)

-- A presentation is a predicate on signs. Equivalence means equality
-- of the complete answers, expressed by maps in both directions.
module Sets (Atom : Set) where
  Pred = Atom → Set

  infix 4 _⊆_ _≈_
  _⊆_ : Pred → Pred → Set
  A ⊆ B = ∀ {p} → A p → B p

  _≈_ : Pred → Pred → Set
  A ≈ B = (A ⊆ B) × (B ⊆ A)

  data Join (A X : Pred) (p : Atom) : Set where
    first : A p → Join A X p
    other : X p → Join A X p

  infixr 6 _∩_
  _∩_ : Pred → Pred → Pred
  (A ∩ X) p = A p × X p

  -- Extensivity and extension of proofs present a closure operator.
  module Operator (C : Pred → Pred)
                  (unit : ∀ {A} → A ⊆ C A)
                  (extend : ∀ {A B} → A ⊆ C B → C A ⊆ C B) where
    pool : ∀ {A B X} → C A ⊆ C B → C (Join A X) ⊆ C (Join B X)
    pool step = extend λ where
      (first a) → extend (λ b → unit (first b)) (step (unit a))
      (other x) → unit (other x)

    pool-equivalent : ∀ {A B X} → C A ≈ C B → C (Join A X) ≈ C (Join B X)
    pool-equivalent (ab , ba) = pool ab , pool ba

-- Use one "document" per possible grant. A selection is then precisely
-- a set of input signs. All signs, including rule heads, may be granted.
module Program {Atom Rule : Set} (body : Rule → List Atom) (head : Rule → Atom) where
  open Sets Atom
  open Horn (λ (a p : Atom) → a ≡ p) body head using (Proof; read; fire)

  unit : ∀ {A} → A ⊆ Proof A
  unit a = read a refl

  extend : ∀ {A B} → A ⊆ Proof B → Proof A ⊆ Proof B
  extend f (read a refl) = f a
  extend f (fire r premises) = fire r (λ i → extend f (premises i))

  open Operator Proof unit extend public

  module Comparison (X : Pred) where
    Stable : Set₁
    Stable = ∀ {A B} → Proof A ≈ Proof B → Proof (A ∩ X) ≈ Proof (B ∩ X)

    Body : Rule → Pred
    Body r p = p ∈ body r

    Test : Set
    Test = (r : Rule) → X (head r) → Proof (Body r ∩ X) (head r)

    restrict : Test → ∀ {A p} → Proof A p → X p → Proof (A ∩ X) p
    restrict test (read a refl) x = unit (a , x)
    restrict test (fire r premises) x =
      extend (λ z → restrict test (premises (fst z)) (snd z)) (test r x)

    transport : Test → ∀ {A B} → Proof A ⊆ Proof B → Proof (A ∩ X) ⊆ Proof (B ∩ X)
    transport test step = extend λ z → restrict test (step (unit (fst z))) (snd z)

    sufficient : Test → Stable
    sufficient test (ab , ba) = transport test ab , transport test ba

    necessary : Stable → Test
    necessary stable r x =
      snd (stable {A = Body r} {B = Proof (Body r)}
                  (unit , extend (λ d → d)))
          (unit (fire r (λ i → unit i) , x))
