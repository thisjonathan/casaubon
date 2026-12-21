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

  module Inherited {Σ : Signature} {A B C : Model Σ} (r : Retract C (A ⊗ B)) where
    left : C ⇒ A
    left = π₁ {B = B} ∘ᵐ include r

    right : C ⇒ B
    right = π₂ {A = A} ∘ᵐ include r

    record Mediator {P : Model Σ} (f : P ⇒ A) (g : P ⇒ B) : Set where
      constructor via
      field
        arrow : P ⇒ C
        first : (left ∘ᵐ arrow) ≈ f
        second : (right ∘ᵐ arrow) ≈ g

      included : (include r ∘ᵐ arrow) ≈ pair f g
      included = unique (include r ∘ᵐ arrow) f g first second

      -- Projecting the forced pair recovers the original arrow.
      determined : arrow ≈ (project r ∘ᵐ pair f g)
      determined s x = trans (sym (round-trip r s (run arrow s x)))
                              (cong (run (project r) s) (included s x))

    open Mediator

    mediator-unique : {P : Model Σ} {f : P ⇒ A} {g : P ⇒ B} →
                      (m n : Mediator f g) → arrow m ≈ arrow n
    mediator-unique m n s x = trans (determined m s x) (sym (determined n s x))

    mediator-fixes : {P : Model Σ} {f : P ⇒ A} {g : P ⇒ B} →
                     Mediator f g → (fold r ∘ᵐ pair f g) ≈ pair f g
    mediator-fixes m s x =
      trans (cong (run (include r) s) (sym (determined m s x))) (included m s x)

    mediate-fixed : {P : Model Σ} (f : P ⇒ A) (g : P ⇒ B) →
                    (fold r ∘ᵐ pair f g) ≈ pair f g → Mediator f g
    mediate-fixed f g agree = via (project r ∘ᵐ pair f g)
      (λ s x → cong fst (agree s x)) (λ s x → cong snd (agree s x))

    Universal : Set₁
    Universal = {P : Model Σ} (f : P ⇒ A) (g : P ⇒ B) → Mediator f g

    -- Pairing the product's own projections computes to identity on elements.
    universal→identity : Universal → fold r ≈ idᵐ
    universal→identity all =
      mediator-fixes (all (π₁ {B = B}) (π₂ {A = A}))

    identity→universal : fold r ≈ idᵐ → Universal
    identity→universal agree f g = mediate-fixed f g (λ s x → agree s (run (pair f g) s x))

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

module SwapProduct where
  swap : (A B : Model Σ) → A ⊗ B ⇒ B ⊗ A
  swap A B = pair (π₂ {A = A} {B = B}) (π₁ {A = A} {B = B})

  first : (A B : Model Σ) →
          (π₁ {A = B} {B = A} ∘ᵐ swap A B) ≈ π₂ {A = A} {B = B}
  first A B = left-law (π₂ {A = A} {B = B}) (π₁ {A = A} {B = B})

  second : (A B : Model Σ) →
           (π₂ {A = B} {B = A} ∘ᵐ swap A B) ≈ π₁ {A = A} {B = B}
  second A B = right-law (π₂ {A = A} {B = B}) (π₁ {A = A} {B = B})

  involutive : (A B : Model Σ) → (swap B A ∘ᵐ swap A B) ≈ idᵐ
  involutive A B s x = refl

  mapFactors : {A B X Y : Model Σ} → (A ⇒ X) → (B ⇒ Y) → A ⊗ B ⇒ X ⊗ Y
  mapFactors {A = A} {B} f g = pair (f ∘ᵐ π₁ {B = B}) (g ∘ᵐ π₂ {A = A})

  natural : {A B X Y : Model Σ} (f : A ⇒ X) (g : B ⇒ Y) →
            (swap X Y ∘ᵐ mapFactors f g) ≈ (mapFactors g f ∘ᵐ swap A B)
  natural f g s x = refl

-- One assignment supplies every occurrence of each variable.
module Conjunctive (S : Signature) (V : Sort S → Set) where
  infixr 4 _∧_
  data Query : Set where
    truth : Query
    atom  : (r : Rel S) → ((i : Port S r) → V (sortAt S r i)) → Query
    equal : {s : Sort S} → V s → V s → Query
    named : (n : Name S) → V (kind S n) → Query
    _∧_   : Query → Query → Query

  Env : Model S → Set
  Env M = (s : Sort S) → V s → D M s

  Holds : (M : Model S) → Env M → Query → Set
  Holds M ρ truth = ⊤
  Holds M ρ (atom r xs) = Fact M r (λ i → ρ (sortAt S r i) (xs i))
  Holds M ρ (equal {s} x y) = ρ s x ≡ ρ s y
  Holds M ρ (named n x) = ρ (kind S n) x ≡ val M n
  Holds M ρ (p ∧ q) = Holds M ρ p × Holds M ρ q

  record Witness (M : Model S) (q : Query) : Set where
    constructor witness
    field
      assign : Env M
      valid  : Holds M assign q
  open Witness public

  private
    variable
      M N : Model S

  image : (M ⇒ N) → Env M → Env N
  image f ρ s x = run f s (ρ s x)

  preserve : (f : M ⇒ N) (ρ : Env M) (q : Query) →
             Holds M ρ q → Holds N (image f ρ) q
  preserve f ρ truth h = tt
  preserve f ρ (atom r xs) h = keep f r (λ i → ρ (sortAt S r i) (xs i)) h
  preserve f ρ (equal {s} x y) h = cong (run f s) h
  preserve f ρ (named n x) h = trans (cong (run f _) h) (fixed f n)
  preserve f ρ (p ∧ q) (u , v) = preserve f ρ p u , preserve f ρ q v

  transport : (M ⇒ N) → {q : Query} → Witness M q → Witness N q
  transport f {q} (witness ρ h) = witness (image f ρ) (preserve f ρ q h)

  open ProductRetract.Retract

  -- Only the return law needs the equation between the maps.
  equivalent : ProductRetract.Retract N M → (q : Query) →
               (Witness M q → Witness N q) × (Witness N q → Witness M q)
  equivalent k q = transport (project k) , transport (include k)

  returns : (k : ProductRetract.Retract N M) {q : Query} (w : Witness N q) →
            ∀ s x → assign (transport (project k) (transport (include k) w)) s x
                  ≡ assign w s x
  returns k w s x = round-trip k s (assign w s x)

-- Both arrows have the same predicate. Only the source has a name.
module SourceFork where
  data Side : Set where src dst : Side
  S : Signature
  S = record { Sort = ⊤ ; Name = ⊤ ; kind = λ _ → tt
             ; Rel = ⊤ ; Port = λ _ → Side ; sortAt = λ _ _ → tt }

  data Two : Set where root leaf : Two
  data Edge : Two → Two → Set where edge : Edge root leaf

  large small : Model S
  large = model (λ _ → Three) (λ _ → a) (λ _ t → Fork (t src) (t dst))
  small = model (λ _ → Two) (λ _ → root) (λ _ t → Edge (t src) (t dst))

  up : small ⇒ large
  run up _ root = a
  run up _ leaf = b
  fixed up _ = refl
  keep up _ t h = lift h
    where
      lift : ∀ {x y} → Edge x y → Fork (run up tt x) (run up tt y)
      lift edge = ab

  down : large ⇒ small
  run down _ a = root
  run down _ b = leaf
  run down _ c = leaf
  fixed down _ = refl
  keep down _ t h = lower h
    where
      lower : ∀ {x y} → Fork x y → Edge (run down tt x) (run down tt y)
      lower ab = edge
      lower ac = edge

  ends : {X : Set} → X → X → Side → X
  ends x y src = x
  ends x y dst = y

  target : ∀ {x y} → Edge x y → y ≡ leaf
  target edge = refl

  core : CoreOf small large
  core = certificate up down (λ { _ root → refl ; _ leaf → refl }) minimal
    where
      fixes : (e : small ⇒ small) → e ≈ idᵐ
      fixes e tt root = fixed e tt
      fixes e tt leaf = target (keep e tt (ends root leaf) edge)

      minimal : (e : small ⇒ small) → Injective e
      minimal e s {x} {y} eq = trans (sym (fixes e s x)) (trans eq (fixes e s y))

  data Var : Set where x y z : Var
  module Q = Conjunctive S (λ _ → Var)
  open Q

  fork : Query
  fork = named tt x ∧ atom tt (ends x y) ∧ atom tt (ends x z)

  original : Witness large fork
  original = witness (λ { _ x → a ; _ y → b ; _ z → c }) (refl , ab , ac)

  compressed : Witness small fork
  compressed = fst (equivalent (ProductRetract.from-core core) fork) original

  merged : Witness small (fork ∧ equal {tt} y z)
  merged = witness (assign compressed) (valid compressed , refl)

  distinct : assign original tt y ≢ assign original tt z
  distinct ()

  no-distinct : (w : Witness small fork) → assign w tt y ≢ assign w tt z → ⊥
  no-distinct (witness ρ (_ , p , q)) neq = neq (trans (target p) (sym (target q)))

  lost : assign (transport up compressed) tt z ≢ assign original tt z
  lost = distinct

module RetractComposition where
  open ProductRetract using (Retract; split; from-core; diagonal)
  open Retract

  compose : Retract A B → Retract B C → Retract A C
  compose r t = split (include t ∘ᵐ include r) (project r ∘ᵐ project t)
    (λ s x → trans (cong (run (project r) s) (round-trip t s (run (include r) s x)))
                   (round-trip r s x))

  -- A choice in C must survive both the outer fold and the fold in B.
  module Stages {Σ : Signature} {A B C : Model Σ}
                (r : Retract A B) (t : Retract B C) (s : Sort Σ) (z : D C s) where
    y = run (project t) s z

    Fixed = run (fold (compose r t)) s z ≡ z
    Both = (run (fold t) s z ≡ z) × (run (fold r) s y ≡ y)

    fixed→stages : Fixed → Both
    fixed→stages eq = trans (cong (run (include t) s) (sym inner)) eq , inner
      where
        inner : run (fold r) s y ≡ y
        inner = trans (sym (round-trip t s (run (fold r) s y)))
                      (cong (run (project t) s) eq)

    stages→fixed : Both → Fixed
    stages→fixed (outer , inner) = trans (cong (run (include t) s) inner) outer

  open SourceFork using (small; large; core)

  square-to-edge : Retract small (large ⊗ large)
  square-to-edge = compose (from-core core) (diagonal {A = large})

  changed : run (fold square-to-edge) tt (c , c) ≢ (c , c)
  changed ()
