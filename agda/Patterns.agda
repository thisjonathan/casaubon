{-# OPTIONS --safe --without-K #-}
module Patterns where

open import Base

-- Constants have sorts. Each relation symbol has its own set of argument
-- positions, each with a sort. A joint origin can be a ternary predicate.
record Signature : Set₁ where
  field
    Sort Name   : Set
    kind        : Name → Sort
    Rel         : Set
    Port        : Rel → Set
    sortAt      : (r : Rel) → Port r → Sort
open Signature public

record Model (Σ : Signature) : Set₁ where
  constructor model
  field
    D    : Sort Σ → Set
    val  : (n : Name Σ) → D (kind Σ n)
    Fact : (r : Rel Σ) → ((i : Port Σ r) → D (sortAt Σ r i)) → Set
open Model public

private
  variable
    Σ : Signature
    A B C P : Model Σ

-- A pattern is itself a model. Its elements act as variables. Reading
-- P ⇒ A as a judgment, the term supplies a simultaneous assignment in A.
infix 1 _⇒_
record _⇒_ {Σ : Signature} (P A : Model Σ) : Set where
  constructor hom
  field
    run   : (s : Sort Σ) → D P s → D A s
    fixed : (n : Name Σ) → run (kind Σ n) (val P n) ≡ val A n
    keep  : (r : Rel Σ) (xs : (i : Port Σ r) → D P (sortAt Σ r i)) →
            Fact P r xs → Fact A r (λ i → run (sortAt Σ r i) (xs i))
open _⇒_ public

idᵐ : A ⇒ A
idᵐ = hom (λ _ x → x) (λ _ → refl) (λ _ _ h → h)

infixr 7 _∘ᵐ_
_∘ᵐ_ : (B ⇒ C) → (A ⇒ B) → A ⇒ C
g ∘ᵐ f = hom (λ s x → run g s (run f s x))
              (λ n → trans (cong (run g _) (fixed f n)) (fixed g n))
              (λ r xs h → keep g r _ (keep f r xs h))

-- We compare assignments on elements. No equality of proof terms or
-- function extensionality is needed.
infix 4 _≈_
_≈_ : (A ⇒ B) → (A ⇒ B) → Set
f ≈ g = ∀ s x → run f s x ≡ run g s x

-- Change the inner assignment first, then the outer one at its new input.
∘ᵐ-cong : {g g′ : B ⇒ C} {f f′ : A ⇒ B} →
          g ≈ g′ → f ≈ f′ → (g ∘ᵐ f) ≈ (g′ ∘ᵐ f′)
∘ᵐ-cong {g = g} {f′ = f′} outer inner s x =
  trans (cong (run g s) (inner s x)) (outer s (run f′ s x))

infixr 5 _⊗_
_⊗_ : Model Σ → Model Σ → Model Σ
A ⊗ B = model (λ s → D A s × D B s)
              (λ n → val A n , val B n)
              (λ r xs → Fact A r (λ i → fst (xs i)) ×
                        Fact B r (λ i → snd (xs i)))

π₁ : A ⊗ B ⇒ A
π₁ = hom (λ _ → fst) (λ _ → refl) (λ _ _ → fst)

π₂ : A ⊗ B ⇒ B
π₂ = hom (λ _ → snd) (λ _ → refl) (λ _ _ → snd)

pair≡ : {X Y : Set} {x x′ : X} {y y′ : Y} →
        x ≡ x′ → y ≡ y′ → (x , y) ≡ (x′ , y′)
pair≡ refl refl = refl

pair : (P ⇒ A) → (P ⇒ B) → P ⇒ A ⊗ B
pair f g = hom (λ s x → run f s x , run g s x)
               (λ n → pair≡ (fixed f n) (fixed g n))
               (λ r xs h → keep f r xs h , keep g r xs h)

left-law : (f : P ⇒ A) (g : P ⇒ B) → (π₁ {A = A} {B = B} ∘ᵐ pair f g) ≈ f
left-law f g s x = refl

right-law : (f : P ⇒ A) (g : P ⇒ B) → (π₂ {A = A} {B = B} ∘ᵐ pair f g) ≈ g
right-law f g s x = refl

unique : (h : P ⇒ A ⊗ B) (f : P ⇒ A) (g : P ⇒ B) →
         (π₁ {A = A} {B = B} ∘ᵐ h) ≈ f → (π₂ {A = A} {B = B} ∘ᵐ h) ≈ g → h ≈ pair f g
unique h f g u v s x = pair≡ (u s x) (v s x)

-- For finite structures, endomorphism injectivity certifies a core.
-- No finiteness assumption is needed for the lower bound below.
Injective : (A ⇒ B) → Set
Injective f = ∀ s {x y} → run f s x ≡ run f s y → x ≡ y

record CoreOf {Σ : Signature} (C M : Model Σ) : Set where
  constructor certificate
  field
    embed   : C ⇒ M
    reduce  : M ⇒ C
    retract : (reduce ∘ᵐ embed) ≈ idᵐ
    minimal : (e : C ⇒ C) → Injective e

  -- Every homomorphically equivalent presentation accommodates an
  -- injection from C on each sort.
  bound : {K : Model Σ} → (f : C ⇒ K) → (K ⇒ C) → Injective f
  bound f g s eq = minimal (g ∘ᵐ f) s (cong (run g s) eq)

  -- Passing to the core preserves existence of assignments both ways.
  compress : {Q : Model Σ} → (Q ⇒ M) → Q ⇒ C
  compress f = reduce ∘ᵐ f

  expand : {Q : Model Σ} → (Q ⇒ C) → Q ⇒ M
  expand f = embed ∘ᵐ f

  -- A witness starting in C returns with every variable unchanged.
  compress-expand : {Q : Model Σ} (f : Q ⇒ C) → compress (expand f) ≈ f
  compress-expand f =
    ∘ᵐ-cong {g = reduce ∘ᵐ embed} {g′ = idᵐ} {f = f} {f′ = f}
            retract (λ _ _ → refl)

module ProductRetract where
  -- The first three fields of CoreOf suffice, even for infinite models.
  record Retract {Σ : Signature} (C A : Model Σ) : Set where
    constructor split
    field
      include : C ⇒ A
      project : A ⇒ C
      round-trip : (project ∘ᵐ include) ≈ idᵐ

    fold : A ⇒ A
    fold = include ∘ᵐ project

    idempotent : (fold ∘ᵐ fold) ≈ fold
    idempotent s x = cong (run include s) (round-trip s (run project s x))

  open Retract

  from-core : CoreOf C A → Retract C A
  from-core k = split (CoreOf.embed k) (CoreOf.reduce k) (CoreOf.retract k)

  combine : {L R A B : Model Σ} →
            Retract L A → Retract R B → Retract (L ⊗ R) (A ⊗ B)
  combine {L = L} {R} {A} {B} l r = split up down back
    where
      up : L ⊗ R ⇒ A ⊗ B
      up = pair (include l ∘ᵐ π₁ {B = R}) (include r ∘ᵐ π₂ {A = L})

      down : A ⊗ B ⇒ L ⊗ R
      down = pair (project l ∘ᵐ π₁ {B = B}) (project r ∘ᵐ π₂ {A = A})

      back : (down ∘ᵐ up) ≈ idᵐ
      back s (x , y) = pair≡ (round-trip l s x) (round-trip r s y)

  -- A square also retracts along its diagonal, ignoring the second input.
  diagonal : Retract A (A ⊗ A)
  diagonal {A = A} = split (pair idᵐ idᵐ) (π₁ {B = A}) (λ _ _ → refl)

  square-not-core : {A : Model Σ} (s : Sort Σ) {x y : D A s} →
                    x ≢ y → CoreOf (A ⊗ A) (A ⊗ A) → ⊥
  square-not-core {A = A} s {x} {y} distinct k =
    distinct (cong snd (CoreOf.minimal k (fold (diagonal {A = A}))
                          s {x , x} {x , y} refl))

-- A change of brackets keeps the three observations in their original order.
module AssociateProduct {Σ : Signature} (A B C : Model Σ) where
  L = (A ⊗ B) ⊗ C
  R = A ⊗ (B ⊗ C)

  leftA : L ⇒ A
  leftA = π₁ {B = B} ∘ᵐ π₁ {B = C}

  leftB : L ⇒ B
  leftB = π₂ {A = A} ∘ᵐ π₁ {B = C}

  leftC : L ⇒ C
  leftC = π₂ {A = A ⊗ B}

  rightA : R ⇒ A
  rightA = π₁ {B = B ⊗ C}

  rightB : R ⇒ B
  rightB = π₁ {B = C} ∘ᵐ π₂ {A = A}

  rightC : R ⇒ C
  rightC = π₂ {A = B} ∘ᵐ π₂ {A = A}

  forward : L ⇒ R
  forward = pair leftA (pair leftB leftC)

  backward : R ⇒ L
  backward = pair (pair rightA rightB) rightC

  back-forward : (backward ∘ᵐ forward) ≈ idᵐ
  back-forward s x = refl

  forward-back : (forward ∘ᵐ backward) ≈ idᵐ
  forward-back s x = refl

  observe-A : ((rightA ∘ᵐ forward) ≈ leftA) × ((leftA ∘ᵐ backward) ≈ rightA)
  observe-A = left-law leftA (pair leftB leftC) , left-law rightA rightB

  observe-B : ((rightB ∘ᵐ forward) ≈ leftB) × ((leftB ∘ᵐ backward) ≈ rightB)
  observe-B = left-law leftB leftC , right-law rightA rightB

  observe-C : ((rightC ∘ᵐ forward) ≈ leftC) × ((leftC ∘ᵐ backward) ≈ rightC)
  observe-C = right-law leftB leftC , right-law (pair rightA rightB) rightC
