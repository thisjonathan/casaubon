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

-- Work over the common relational vocabulary. Each leg chooses which
-- predicates to preserve. A graph need not give every element an image.
module Partial where
  open import Agda.Builtin.Sigma using () renaming (Σ to Exists; _,_ to ⟨_,_⟩; fst to mid; snd to legs)

  record Map {Σ : Signature} (A B : Model Σ) : Set₁ where
    constructor graph
    field
      link : (s : Sort Σ) → D A s → D B s → Set
      functional : ∀ s x {y z} → link s x y → link s x z → y ≡ z

    Across : (r : Rel Σ) → ((i : Port Σ r) → D A (sortAt Σ r i)) →
             ((i : Port Σ r) → D B (sortAt Σ r i)) → Set
    Across r xs ys = ∀ i → link (sortAt Σ r i) (xs i) (ys i)

    Preserves Reflects : Rel Σ → Set
    Preserves r = ∀ xs ys → Across r xs ys → Fact A r xs → Fact B r ys
    Reflects r = ∀ xs ys → Across r xs ys → Fact B r ys → Fact A r xs
  open Map public

  compose : Map B C → Map A B → Map A C
  link (compose {B = B} g f) s x z =
    Exists (D B s) λ y → link f s x y × link g s y z
  functional (compose g f) s x ⟨ y , (p , q) ⟩ ⟨ y′ , (p′ , q′) ⟩
    with functional f s x p p′
  ... | refl = functional g s y q q′

  -- Recover one middle tuple from the witnesses at the ports.
  preserve : {Σ : Signature} {A B C : Model Σ} → (g : Map B C) (f : Map A B) (r : Rel Σ) →
             Preserves g r → Preserves f r → Preserves (compose g f) r
  preserve g f r outer inner xs zs path h =
    outer (λ i → mid (path i)) zs (λ i → snd (legs (path i)))
      (inner xs (λ i → mid (path i)) (λ i → fst (legs (path i))) h)

  reflect : {Σ : Signature} {A B C : Model Σ} → (g : Map B C) (f : Map A B) (r : Rel Σ) →
            Reflects g r → Reflects f r → Reflects (compose g f) r
  reflect g f r outer inner xs zs path h =
    inner xs (λ i → mid (path i)) (λ i → fst (legs (path i)))
      (outer (λ i → mid (path i)) zs (λ i → snd (legs (path i))) h)

module Delegation where
  open Partial
  open import Agda.Builtin.Maybe using (Maybe; just; nothing)
  open import Agda.Builtin.Sigma using () renaming (_,_ to ⟨_,_⟩)

  data Role : Set where principal recipient task : Role
  data Relation : Set where delegates needs denies : Relation

  S : Signature
  S = record { Sort = ⊤ ; Name = ⊥ ; kind = λ ()
             ; Rel = Relation ; Port = λ _ → Role ; sortAt = λ _ _ → tt }

  -- Each predicate can occur only on the displayed triple.
  scene : {X : Set} → (Role → X) → (Relation → Set) → Model S
  scene {X} row table = model (λ _ → X) (λ ()) λ r xs →
    table r × (∀ i → xs i ≡ row i)

  flight confusion trial : Relation → Set
  flight delegates = ⊤
  flight needs = ⊥
  flight denies = ⊥
  confusion delegates = ⊤
  confusion needs = ⊥
  confusion denies = ⊤
  trial delegates = ⊤
  trial needs = ⊤
  trial denies = ⊥

  -- nothing represents the rational part, outside the assigned work.
  source = scene just flight
  roles = scene (λ i → i) flight

  forget : Map source roles
  link forget _ x y = x ≡ just y
  functional forget _ _ refl refl = refl

  module Target (table : Relation → Set) (given : table delegates) where
    target = scene (λ i → i) table
    read : Map roles target
    read = graph (λ _ x y → x ≡ y) (λ _ _ p q → trans (sym p) q)

    via = compose read forget

    delegated : Preserves via delegates
    delegated = preserve read forget delegates
      (λ _ _ path h → given , λ i → trans (sym (path i)) (snd h i))
      (λ _ _ path h → tt , λ i → functional forget tt _ (path i) (snd h i))

    outside : ∀ y → link via tt nothing y → ⊥
    outside y ⟨ _ , (() , _) ⟩

    back : (r : Relation) → Reflects via r → table r → flight r
    back r pull h = fst (pull just (λ i → i) (λ i → ⟨ i , (refl , refl) ⟩)
                              (h , λ _ → refl))

    -- On these scenes the only possible extra fact is on the image.
    lift-back : (r : Relation) → (table r → flight r) → Reflects via r
    lift-back r pull xs ys path (h , row) = pull h , match
      where
        match : ∀ i → xs i ≡ just i
        match i with path i
        ... | ⟨ y , (p , q) ⟩ = trans p (cong just (trans q (row i)))

    same-delegation : Reflects via delegates
    same-delegation = lift-back delegates (λ _ → tt)

  module Trial = Target trial tt
  module Control = Target confusion tt

  no-reflection : Reflects Trial.via needs → ⊥
  no-reflection pull = Trial.back needs pull tt

  no-denial-reflection : Reflects Control.via denies → ⊥
  no-denial-reflection pull = Control.back denies pull tt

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

module RetractImage {Σ : Signature} {C A : Model Σ} (r : ProductRetract.Retract C A) where
  open ProductRetract.Retract r public
  open import Agda.Builtin.Sigma using () renaming (Σ to Exists; _,_ to ⟨_,_⟩)

  Preimage : (s : Sort Σ) → D A s → Set
  Preimage s z = Exists (D C s) λ x → run include s x ≡ z

  image→fixed : ∀ s z → Preimage s z → run fold s z ≡ z
  image→fixed s _ ⟨ x , refl ⟩ = cong (run include s) (round-trip s x)

  fixed→image : ∀ s z → run fold s z ≡ z → Preimage s z
  fixed→image s z eq = ⟨ run project s z , eq ⟩

module Diagonal {Σ : Signature} (A : Model Σ) where
  open RetractImage (ProductRetract.diagonal {A = A})

  section : ((π₁ {B = A} ∘ᵐ include) ≈ idᵐ) × ((π₂ {A = A} ∘ᵐ include) ≈ idᵐ)
  section = round-trip , right-law {P = A} {A = A} {B = A} idᵐ idᵐ

  -- A single preimage must account for both coordinates.
  coordinates : ∀ s (z : D (A ⊗ A) s) → Preimage s z → fst z ≡ snd z
  coordinates s z hit = cong snd (image→fixed s z hit)

  repeat-first : ∀ s (z : D (A ⊗ A) s) → fst z ≡ snd z → Preimage s z
  repeat-first s z eq = fixed→image s z (pair≡ refl eq)

  Onto Subsingleton : Sort Σ → Set
  Onto s = ∀ z → Preimage s z
  Subsingleton s = (x y : D A s) → x ≡ y

  criterion : ∀ s → (Onto s → Subsingleton s) × (Subsingleton s → Onto s)
  criterion s = (λ onto x y → coordinates s (x , y) (onto (x , y))) ,
                (λ same z → repeat-first s z (same (fst z) (snd z)))

module DiagonalFork where
  open SourceFork using (large; distinct)
  open RetractImage (ProductRetract.diagonal {A = large})

  reverse-fails : run fold tt (b , c) ≢ (b , c)
  reverse-fails eq = distinct (cong snd eq)

  missed : Preimage tt (b , c) → ⊥
  missed hit = reverse-fails (image→fixed tt (b , c) hit)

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

module FinitePowers {Σ : Signature} (C : Model Σ) where
  open import Agda.Builtin.List using (List; []; _∷_)
  open import Agda.Builtin.Nat using (Nat; zero; suc)
  open import Closure using (_∈_; here) renaming (later to there)

  -- A nonempty composition tree records the exponent by its leaf count.
  data Positive (f : C ⇒ C) : (C ⇒ C) → Set where
    one : Positive f f
    join : ∀ {g h} → Positive f g → Positive f h → Positive f (g ∘ᵐ h)

  private
    variable
      f g h : C ⇒ C

  collision : Positive f g → ∀ s {x y} →
              run f s x ≡ run f s y → run g s x ≡ run g s y
  collision one s eq = eq
  collision (join {g} p q) s eq = cong (run g s) (collision q s eq)

  private
    flatten : Positive f g → Positive g h → Positive f h
    flatten p one = p
    flatten p (join q r) = join (flatten p q) (flatten p r)

    Stable : (C ⇒ C) → (s : Sort Σ) → D C s → Set
    Stable f s x = run f s (run f s x) ≡ run f s x

    -- A property closed under f holds at every positive iterate
    -- as soon as it holds at the first one.
    along : Positive f g → ∀ s (P : D C s → Set) →
            (∀ y → P y → P (run f s y)) → ∀ x → P (run f s x) → P (run g s x)
    along one s P step x px = px
    along (join {h = h} p q) s P step x px =
      along p s P step (run h s x) (step _ (along q s P step x px))

    persists : Positive f g → ∀ s x → Stable f s x → Stable g s x
    persists {f} {g} p s x eq = trans (cong (run g s) (at x refl))
      (trans (at (run f s x) eq) (sym (at x refl)))
      where
        at : ∀ y → run f s y ≡ run f s x → run g s y ≡ run f s x
        at = along p s (λ y → y ≡ run f s x)
                   (λ y e → trans (cong (run f s) e) eq)

    commute : Positive f g → ∀ s x → run g s (run f s x) ≡ run f s (run g s x)
    commute one s x = refl
    commute (join {g} {h} p q) s x =
      trans (cong (run g s) (commute q s x)) (commute p s (run h s x))

    -- If h stabilizes f x, it stabilizes h x as well, so h² stabilizes x.
    earlier : Positive f h → ∀ s x → Stable h s (run f s x) → Stable (h ∘ᵐ h) s x
    earlier {f} {h} p s x eq = trans (cong (run h s) twice) twice
      where
        step : ∀ y → Stable h s y → Stable h s (run f s y)
        step y e = trans (commute (join p p) s y)
                         (trans (cong (run f s) e) (sym (commute p s y)))

        twice : Stable h s (run h s x)
        twice = along p s (Stable h s) step x eq

    data Either (X Y : Set) : Set where
      left : X → Either X Y
      right : Y → Either X Y

    cancel : ∀ {m n} → suc m ≡ suc n → m ≡ n
    cancel refl = refl

    size : ∀ {X : Set} → List X → Nat
    size [] = zero
    size (_ ∷ xs) = suc (size xs)

    -- Removing a slot either leaves a witness in the shorter list
    -- or identifies its value with the point just visited.
    module Slots {X : Set} where
      drop : ∀ {x : X} {xs} → x ∈ xs → List X
      drop {xs = _ ∷ xs} here = xs
      drop {xs = y ∷ _} (there i) = y ∷ drop i

      shorter : ∀ {x : X} {xs} (i : x ∈ xs) → size xs ≡ suc (size (drop i))
      shorter here = refl
      shorter (there i) = cong suc (shorter i)

      locate : ∀ {x y : X} {xs} (i : x ∈ xs) → y ∈ xs → Either (y ∈ drop i) (y ≡ x)
      locate here here = right refl
      locate here (there j) = left j
      locate (there i) here = left here
      locate (there i) (there j) with locate i j
      ... | left k = left (there k)
      ... | right eq = right eq

  record Finite : Set where
    field
      sorts : List (Sort Σ)
      listed : ∀ s → s ∈ sorts
      values : (s : Sort Σ) → List (D C s)
      covers : ∀ s x → x ∈ values s

  private
    module Orbit (f : C ⇒ C) (s : Sort Σ) where
      X = D C s
      open Slots {X}

      -- A stop records an earlier point on the current path. A hit
      -- carries the nonempty return path, unless we are already there.
      data Result (Stop : X → Set) (x : X) : Set where
        now : Stop x → Result Stop x
        hit : ∀ {h} → Positive f h → Stop (run h s x) → Result Stop x
        done : ∀ {h} → Positive f h → Stable h s x → Result Stop x

      resume : ∀ {stop : X → Set} {x h} → Positive f h →
               Either (run h s x ≡ x) (stop (run h s x)) → Result stop x
      resume {h = h} p (left eq) = done p (cong (run h s) eq)
      resume p (right exit) = hit p exit

      walk : (n : Nat) (xs : List X) → size xs ≡ n →
             (Stop : X → Set) → (∀ y → Either (y ∈ xs) (Stop y)) →
             (x : X) → Result Stop x
      walk zero [] _ stop cover x with cover x
      ... | left ()
      ... | right exit = now exit
      walk (suc n) xs len stop cover x with cover x
      ... | right exit = now exit
      ... | left i with walk n (drop i) (cancel (trans (sym (shorter i)) len))
                             (λ y → Either (y ≡ x) (stop y)) rest (run f s x)
        where
          rest : ∀ y → Either (y ∈ drop i) (Either (y ≡ x) (stop y))
          rest y with cover y
          ... | right exit = right (right exit)
          ... | left j with locate i j
          ...   | left k = left k
          ...   | right eq = right (left eq)
      ...   | now exit = resume one exit
      ...   | hit p exit = resume (join p one) exit
      ...   | done p eq = done (join p p) (earlier p s x eq)

  record Power (f : C ⇒ C) (P : (C ⇒ C) → Set) : Set where
    constructor power
    field
      map : C ⇒ C
      exponent : Positive f map
      holds : P map

  private
    -- First satisfy the tail, then take a power of its solution for
    -- the head. Each earlier constraint survives this refinement.
    module Together {X : Set} (P : X → (C ⇒ C) → Set)
                    (keepP : ∀ x {f g} → Positive f g → P x f → P x g) where
      All : List X → (C ⇒ C) → Set
      All xs f = ∀ x → x ∈ xs → P x f

      collect : (∀ x f → Power f (P x)) → ∀ xs f → Power f (All xs)
      collect solve [] f = power f one (λ x ())
      collect solve (x ∷ xs) f with collect solve xs f
      ... | power g p tail with solve x g
      ...   | power h q head = power h (flatten p q)
        (λ { .x here → head ; y (there i) → keepP y q (tail y i) })

    module Build (finite : Finite) where
      open Finite finite
      At : (s : Sort Σ) → D C s → (C ⇒ C) → Set
      At s x f = Stable f s x

      point : ∀ s x f → Power f (At s x)
      point s x f with Orbit.walk f s (size (values s)) (values s) refl
                         (λ _ → ⊥) (λ y → left (covers s y)) x
      ... | Orbit.now ()
      ... | Orbit.hit _ ()
      ... | Orbit.done {h} p eq = power h p eq

      SortStable : Sort Σ → (C ⇒ C) → Set
      SortStable s f = ∀ x → Stable f s x

      per-sort : ∀ s f → Power f (SortStable s)
      per-sort s f with Together.collect (At s) (λ x p → persists p s x)
                           (point s) (values s) f
      ... | power g p ok = power g p (λ x → ok x (covers s x))

      combined = Together.collect SortStable (λ s p ok x → persists p s x (ok x))
                                  per-sort sorts

  Idempotent : (C ⇒ C) → Set
  Idempotent e = (e ∘ᵐ e) ≈ e

  idempotent-power : Finite → (f : C ⇒ C) → Power f Idempotent
  idempotent-power finite f with Build.combined finite f
  ... | power g p ok = power g p (λ s → ok s (Finite.listed finite s))

  OnlyIdentity : Set
  OnlyIdentity = (e : C ⇒ C) → Idempotent e → e ≈ idᵐ

  identity→minimal : Finite → OnlyIdentity → (f : C ⇒ C) → Injective f
  identity→minimal finite unique-idem f s {x} {y} eq with idempotent-power finite f
  ... | power g p idem = trans (sym (unique-idem g idem s x))
                               (trans (collision p s eq) (unique-idem g idem s y))

  minimal→identity : ((f : C ⇒ C) → Injective f) → OnlyIdentity
  minimal→identity minimal e idem s x = minimal e s (idem s x)

  -- A moved value witnesses a proper fold. Even the
  -- negative formulation suffices because coverage picks a slot for
  -- each value, and slot indices have decidable equality.
  NoProperFold : Set
  NoProperFold = (e : C ⇒ C) → Idempotent e → (e ≈ idᵐ → ⊥) → ⊥

  private
    module Index {X : Set} where
      index : ∀ {x : X} {xs} → x ∈ xs → Nat
      index here = zero
      index (there i) = suc (index i)

      compare : ∀ {x y : X} {xs} (i : x ∈ xs) (j : y ∈ xs) →
                Either (x ≡ y) (index i ≢ index j)
      compare here here = left refl
      compare here (there j) = right (λ ())
      compare (there i) here = right (λ ())
      compare (there i) (there j) with compare i j
      ... | left eq = left eq
      ... | right neq = right (λ eq → neq (cancel eq))

  no-fold→identity : Finite → NoProperFold → OnlyIdentity
  no-fold→identity finite exclude e idem s x
    with Index.compare (Finite.covers finite s (run e s x)) (Finite.covers finite s x)
  ... | left eq = eq
  ... | right neq = ⊥-elim (exclude e idem λ same →
    neq (cong (λ y → Index.index (Finite.covers finite s y)) (same s x)))

  no-fold→minimal : Finite → NoProperFold → (f : C ⇒ C) → Injective f
  no-fold→minimal finite exclude = identity→minimal finite (no-fold→identity finite exclude)

  minimal→no-fold : ((f : C ⇒ C) → Injective f) → NoProperFold
  minimal→no-fold minimal e idem different = different (minimal→identity minimal e idem)

  certify : Finite → NoProperFold → {M : Model Σ} → ProductRetract.Retract C M → CoreOf C M
  certify finite exclude r = certificate include project round-trip (no-fold→minimal finite exclude)
    where open ProductRetract.Retract r
