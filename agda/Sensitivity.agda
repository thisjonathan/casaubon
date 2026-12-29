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

import Presentations

-- Compare the SAME intervention I on A and on its new presentation T A.
-- The only place we need T to preserve closure is at I A.
module Intervention (Atom : Set) where
  open Presentations.Sets Atom

  module Law (C : Pred → Pred)
             (unit : ∀ {A} → A ⊆ C A)
             (extend : ∀ {A B} → A ⊆ C B → C A ⊆ C B)
             (I T : Pred → Pred) (A : Pred) where
    Recover : Pred → Pred → Set
    Recover X Y = (X ⊆ C Y) × (Y ⊆ C X)

    Neutral = Recover (T (I A)) (I A)
    Commutes = Recover (I (T A)) (T (I A))
    EqualFinal = C (I (T A)) ≈ C (I A)

    sufficient : Neutral → Commutes → EqualFinal
    sufficient (f , g) (h , k) =
      (λ d → extend f (extend h d)) , (λ d → extend k (extend g d))

    necessary : Neutral → EqualFinal → Commutes
    necessary (f , g) (h , k) =
      (λ x → extend g (h (unit x))) , (λ y → k (f y))

    exact : Neutral → I (T A) ≈ T (I A) → EqualFinal
    exact n (f , g) = sufficient n ((λ x → unit (f x)) , (λ y → unit (g y)))

    -- An observation must ignore which proof supplied each sign.
    observe : ∀ {V : Set} (O : Pred → V) →
              (∀ {X Y} → X ≈ Y → O X ≡ O Y) →
              Neutral → Commutes → O (C (I (T A))) ≡ O (C (I A))
    observe O respects n square = respects (sufficient n square)

-- Two deletions commute even when the first destroys the warrant for
-- the second. Use only the acyclic K → P fragment.
module Withdrawal where
  open import Agreement using (module Permissions)
  open Permissions.XII using (K; P; Step; cross; module Full)
  open import Base using (tt)
  open import Closure using (module Horn; here; later)
  open Presentations.Sets Signed

  body : Step → List Signed
  body cross = K ∷ []

  open Horn (λ (a p : Signed) → a ≡ p) body (λ _ → P) using (Proof; read; fire)
  open Presentations.Program body (λ _ → P) using (unit; extend)

  A = Full.Grants
  I T : Pred → Pred
  I X p = X p × (p ≢ K)
  T X p = X p × (p ≢ P)
  open Intervention.Law Signed Proof unit extend I T A

  baseline : Proof (T A) ≈ Proof A
  baseline = extend (λ x → unit (fst x)) , extend recover
    where
    recover : A ⊆ Proof (T A)
    recover Full.crucified = unit (Full.crucified , λ ())
    recover (Full.suffered _) = fire cross λ where
      here → unit (Full.crucified , λ ())
      (later ())

  square : I (T A) ≈ T (I A)
  square = (λ { ((a , p) , k) → (a , k) , p }) ,
           (λ { ((a , k) , p) → (a , p) , k })

  survives : Proof (I A) P
  survives = unit (Full.suffered tt , λ ())

  lost : Proof (I (T A)) P → ⊥
  lost (read ((_ , p) , _) refl) = p refl
  lost (fire cross d) with d here
  ... | read (_ , k) refl = k refl

  different : EqualFinal → ⊥
  different eq = lost (snd eq survives)

  no-neutrality : Neutral → ⊥
  no-neutrality n = different (exact n square)
