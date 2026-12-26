{-# OPTIONS --safe --without-K #-}
module Sensitivity where

open import Agda.Builtin.List using (List; []; _∷_)
open import Base using (_≡_; refl; _≢_; fst; snd; ⊥-elim)
open import Councils
open import KnowledgeOrder using (Inclusion; transport)
open import GrantSupports using
  (Scope; In; head; tail; Dec; yes; no; Minimal; minimum; proof; needed;
   module Deletion; module Passion)

-- Membership forgets positions. Removing g excludes every copy of g.
Without : Scope → Grant → Scope
Without Γ g h = Γ h × (h ≢ g)

module Support (P : Scope → Set) where
  Essential : Scope → Set
  Essential Γ = ∀ {g} → Γ g → P (Without Γ g) → ⊥

  -- Strict inclusion has a witness: an available grant missing from Δ.
  record MinimalSupport (Γ : Scope) : Set₁ where
    constructor minimal
    field
      supports : P Γ
      excludes : ∀ {Δ g} → Inclusion Δ Γ → Γ g → (Δ g → ⊥) → P Δ → ⊥
  open MinimalSupport public

  singleDeletions : ∀ {Γ} → MinimalSupport Γ → Essential Γ
  singleDeletions {Γ} m {g} x =
    excludes m {Without Γ g} fst x (λ y → snd y refl)

  Monotone = ∀ {Γ Δ} → Inclusion Γ Δ → P Γ → P Δ

  noProperSupport : Monotone → ∀ {Γ} → P Γ → Essential Γ → MinimalSupport Γ
  noProperSupport up d tests = minimal d λ i x missing e →
    tests x (up (λ y → i y , (λ { refl → missing y })) e)

  -- Recover positive membership when the competitor admits a lookup.
  recover : ∀ {Γ Δ} → MinimalSupport Γ → Inclusion Δ Γ → P Δ →
            (∀ g → Dec (Δ g)) → Inclusion Γ Δ
  recover m i e lookup {g} x with lookup g
  ... | yes y = y
  ... | no absent = ⊥-elim (excludes m i x absent e)

module SignedSupport (s : Signed) where
  open Support (λ Γ → Derive Γ s) public

  fromMinimum : ∀ {Γ} → Minimal Γ s → MinimalSupport Γ
  fromMinimum m = minimal (proof m) λ i x missing e → missing (needed m i e x)

  -- The existing sweep lemma searches the proof's leaves even if Δ
  -- itself has no lookup. Its enclosing module takes both decisions.
  minimumFromTests : (equal : (g h : Grant) → Dec (g ≡ h)) →
    (decide : (ys : List Grant) → Dec (Derive (In ys) s)) →
    ∀ {xs} → Derive (In xs) s → Essential (In xs) → Minimal (In xs) s
  minimumFromTests equal decide d tests =
    minimum d λ i e x → Deletion.indispensable equal s decide (tests x) i e

module PassionExample where
  open Passion
  open SignedSupport event

  grants = local identity ∷ local identity ∷ local suffering ∷ []

  -- Dropping the first occurrence still leaves a complete argument.
  afterOneCopy : Derive (In (local identity ∷ local suffering ∷ [])) event
  afterOneCopy = rule-passion (given head) (given (tail head))

  original : Derive (In grants) event
  original = transport tail afterOneCopy

  intoPair : Inclusion (In grants) Separate
  intoPair head = GrantSupports.left GrantSupports.here
  intoPair (tail head) = GrantSupports.left GrantSupports.here
  intoPair (tail (tail head)) = GrantSupports.right GrantSupports.here

  repeatedIdentity : Essential (In grants)
  repeatedIdentity x e =
    snd (bothNeeded (λ y → intoPair (fst y)) e (intoPair x)) refl

  pairMinimum : MinimalSupport (In grants)
  pairMinimum = noProperSupport (λ i d → transport i d) original repeatedIdentity
