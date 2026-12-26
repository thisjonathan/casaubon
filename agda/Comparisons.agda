{-# OPTIONS --safe --without-K #-}
module Comparisons where

open import Base
open import Patterns
import Nine
import Trinity as T

-- A one-sort instance of the general language. Use N for the type of
-- names and L for the type of binary relation symbols.
data Side : Set where src dst : Side

sig : (N L : Set) → Signature
sig N L = record
  { Sort = ⊤ ; Name = N ; kind = λ _ → tt
  ; Rel = L ; Port = λ _ → Side ; sortAt = λ _ _ → tt }

graph : {N L : Set} (X : Set) → (N → X) → (L → X → X → Set) → Model (sig N L)
graph X names R = model (λ _ → X) names (λ r xs → R r (xs src) (xs dst))

noNames : {X : Set} → ⊥ → X
noNames ()

self : {X : Set} → X → X
self x = x

ends : {X : Set} → X → X → Side → X
ends x y src = x
ends x y dst = y

-- In particular, the fork is a reduct of the sole-source fragment.
-- The maps are identity on carriers. They change only the origin evidence.
native namedFork namedChain : Model (sig Three ⊤)
native     = graph Three self (λ _ → T.Unary T.sole)
namedFork  = graph Three self (λ _ → Fork)
namedChain = graph Three self (λ _ → Chain)

forget : native ⇒ namedFork
forget = hom (λ _ → self) (λ _ → refl) (λ _ _ → T.erase)

restore : namedFork ⇒ native
restore = hom (λ _ → self) (λ _ → refl) (λ _ _ → T.recover)

-- 1. Without names or a separation relation an edge suffices.
module Plain where
  data Two : Set where u v : Two
  data Single : Two → Two → Set where uv : Single u v

  M C : Model (sig ⊥ ⊤)
  M = graph Three noNames (λ _ → Fork) ⊗ graph Three noNames (λ _ → Chain)
  C = graph Two noNames (λ _ → Single)

  ins : Two → Three × Three
  ins u = a , a
  ins v = b , b

  out : Three → Two
  out a = u
  out b = v
  out c = v

  inc : C ⇒ M
  run inc _ = ins
  fixed inc ()
  keep inc _ xs = lift (xs src) (xs dst)
    where
      lift : (x y : Two) → Single x y →
             Fork (fst (ins x)) (fst (ins y)) × Chain (snd (ins x)) (snd (ins y))
      lift _ _ uv = ab , step₁

  proj : M ⇒ C
  run proj _ z = out (fst z)
  fixed proj ()
  keep proj _ xs h = fold (fst h)
    where
      fold : ∀ {i j} → Fork i j → Single (out i) (out j)
      fold ab = uv
      fold ac = uv

  force : ∀ {i j} → Single i j → (i ≡ u) × (j ≡ v)
  force uv = refl , refl

  fixes : (e : C ⇒ C) → e ≈ idᵐ
  fixes e tt u = fst (force (keep e tt (ends u v) uv))
  fixes e tt v = snd (force (keep e tt (ends u v) uv))

  two : CoreOf C M
  two = certificate inc proj (λ { _ u → refl ; _ v → refl })
        (λ e s {x} {y} eq → trans (sym (fixes e s x)) (trans eq (fixes e s y)))

-- 2. With all three constants, a fourth element w supplies a witness.
module Named where
  data Four : Set where α β γ w : Four
  data E : Four → Four → Set where
    first : E α β
    last  : E w γ

  name : Three → Four
  name a = α
  name b = β
  name c = γ

  M C : Model (sig Three ⊤)
  M = namedFork ⊗ namedChain
  C = graph Four name (λ _ → E)

  ins : Four → Three × Three
  ins α = a , a
  ins β = b , b
  ins γ = c , c
  ins w = a , b

  out : Three → Three → Four
  out a b = w
  out a a = α
  out a c = α
  out b j = name j
  out c j = name j

  inc : C ⇒ M
  run inc _ = ins
  fixed inc a = refl
  fixed inc b = refl
  fixed inc c = refl
  keep inc _ xs = lift (xs src) (xs dst)
    where
      lift : (x y : Four) → E x y →
             Fork (fst (ins x)) (fst (ins y)) × Chain (snd (ins x)) (snd (ins y))
      lift _ _ first = ab , step₁
      lift _ _ last  = ac , step₂

  proj : M ⇒ C
  run proj _ (i , j) = out i j
  fixed proj a = refl
  fixed proj b = refl
  fixed proj c = refl
  keep proj _ xs (p , q) = fold p q
    where
      fold : ∀ {i j k l} → Fork i j → Chain k l → E (out i k) (out j l)
      fold ab step₁ = first
      fold ac step₁ = first
      fold ab step₂ = last
      fold ac step₂ = last

  fixes : (e : C ⇒ C) → e ≈ idᵐ
  fixes e tt α = fixed e a
  fixes e tt β = fixed e b
  fixes e tt γ = fixed e c
  fixes e tt w = only (keep e tt (ends w γ) last) (fixed e c)
    where
      only : ∀ {x y} → E x y → y ≡ γ → x ≡ w
      only last refl = refl

  four : CoreOf C M
  four = certificate inc proj
    (λ { _ α → refl ; _ β → refl ; _ γ → refl ; _ w → refl })
    (λ e s {x} {y} eq → trans (sym (fixes e s x)) (trans eq (fixes e s y)))

  -- A common existential has no common named witness.
  unnamed : (i : Three) → E (name i) γ → ⊥
  unnamed a ()
  unnamed b ()
  unnamed c ()

-- In the full product, even the fork coordinate of the target may move.
module WitnessImage where
  open Named

  forced : ∀ {x y} → Nine.Edge x y → snd y ≡ c → x ≡ ins w
  forced (ab , step₂) refl = refl
  forced (ac , step₂) refl = refl

  -- Apply the local constraint to the image of the included core edge.
  stays : (f : M ⇒ M) → run f tt (ins w) ≡ ins w
  stays f = forced (keep (f ∘ᵐ inc) tt (ends w γ) last) (cong snd (fixed f c))

  noReplacement : (f : M ⇒ M) (i : Three) → run f tt (ins w) ≢ val M i
  noReplacement f i eq with trans (sym (stays f)) eq
  ... | ()

  -- The existing single-edge retract preserves the other two names.
  fold : Plain.M ⇒ Plain.M
  fold = Plain.inc ∘ᵐ Plain.proj

  releaseC : (run fold tt (val M a) ≡ val M a) ×
             (run fold tt (val M b) ≡ val M b) ×
             (run fold tt (ins w) ≡ val M a) ×
             (run fold tt (val M c) ≡ val M b)
  releaseC = refl , refl , refl , refl

-- Testing a single vertex needs only the two maps of the retract.
module FixedVertex {Σ : Signature} {C M : Model Σ}
                   (r : ProductRetract.Retract C M) (s : Sort Σ) (x : D M s) where
  open ProductRetract.Retract r

  Fixed = (e : M ⇒ M) → run e s x ≡ x
  Maps = (h : C ⇒ M) → run h s (run project s x) ≡ x

  fixed→maps : Fixed → Maps
  fixed→maps all h = all (h ∘ᵐ project)

  maps→fixed : Maps → Fixed
  maps→fixed all e = trans (cong (run e s) (sym (all include))) (all (e ∘ᵐ include))

-- One map must work at every position, even when the sorts differ.
module TupleImage {Σ : Signature} {C M : Model Σ}
                  (r : ProductRetract.Retract C M)
                  {I : Set} (s : I → Sort Σ) (x : (i : I) → D M (s i)) where
  open ProductRetract.Retract r

  record Match (e : M ⇒ M) : Set where
    constructor via
    field
      back : C ⇒ M
      agrees : ∀ i → run back (s i) (run project (s i) (x i)) ≡ run e (s i) (x i)

  Images = (e : M ⇒ M) → Match e

  images→restore : Images → Match idᵐ
  images→restore all = all idᵐ

  restore→images : Match idᵐ → Images
  restore→images (via h eq) e = via (e ∘ᵐ h) (λ i → cong (run e (s i)) (eq i))

  reverse : (h : C ⇒ M) → ∀ i →
            run (h ∘ᵐ project) (s i) (x i) ≡ run h (s i) (run project (s i) (x i))
  reverse h i = refl

-- Keep the same retract and arrows, but require only a and c as names.
module ReleaseB where
  open Named using (Four; α; β; γ; w; E; first; last; ins)
  data NameAC : Set where A C : NameAC

  names : NameAC → Three
  names A = a
  names C = c

  small large : Model (sig NameAC ⊤)
  small = graph Four (λ n → Named.name (names n)) (λ _ → E)
  large = graph Three names (λ _ → Fork) ⊗ graph Three names (λ _ → Chain)

  inc : small ⇒ large
  run inc = run Named.inc
  fixed inc n = fixed Named.inc (names n)
  keep inc = keep Named.inc

  proj : large ⇒ small
  run proj = run Named.proj
  fixed proj n = fixed Named.proj (names n)
  keep proj = keep Named.proj

  retract : ProductRetract.Retract small large
  retract = ProductRetract.split inc proj (CoreOf.retract Named.four)

  alternate : Four → Nine.Cell
  alternate α = ins α
  alternate β = c , b
  alternate γ = ins γ
  alternate w = ins w

  other : small ⇒ large
  run other _ = alternate
  fixed other A = refl
  fixed other C = refl
  keep other _ xs = lift (xs src) (xs dst)
    where
      lift : (x y : Four) → E x y → Nine.Edge (alternate x) (alternate y)
      lift _ _ first = ac , step₁
      lift _ _ last  = ac , step₂

  disagree : run inc tt β ≢ run other tt β
  disagree ()

  forced : (h : small ⇒ large) → run h tt w ≡ ins w
  forced h = WitnessImage.forced (keep h tt (ends w γ) last) (cong snd (fixed h C))

  stays : (e : large ⇒ large) → run e tt (ins w) ≡ ins w
  stays = FixedVertex.maps→fixed retract tt (ins w) forced

  recipient : Side → Nine.Cell
  recipient = ends (b , b) (c , b)

  module Single (j : Side) = TupleImage retract (λ (_ : ⊤) → tt) (λ _ → recipient j)
  module Joint = TupleImage retract (λ _ → tt) recipient

  individual : (j : Side) → Single.Images j
  individual src = Single.restore→images src (Single.via {src} inc (λ _ → refl))
  individual dst = Single.restore→images dst (Single.via {dst} other (λ _ → refl))

  bothImages : (j : Side) →
               (run inc tt (run proj tt (recipient j)) ≡ recipient src) ×
               (run other tt (run proj tt (recipient j)) ≡ recipient dst)
  bothImages src = refl , refl
  bothImages dst = refl , refl

  -- The two maps above realize both cases at either projected position.
  data DiagonalCells : Nine.Cell → Nine.Cell → Set where
    bothB : DiagonalCells (b , b) (b , b)
    bothC : DiagonalCells (c , b) (c , b)

  diagonal : (h : small ⇒ large) →
             DiagonalCells (run h tt (run proj tt (recipient src)))
                      (run h tt (run proj tt (recipient dst)))
  diagonal h = targets (keep h tt (ends α β) first) (fixed h A)
    where
      targets : ∀ {x y} → Nine.Edge x y → x ≡ ins α → DiagonalCells y y
      targets (ab , step₁) refl = bothB
      targets (ac , step₁) refl = bothC

  identityFails : Joint.Match idᵐ → ⊥
  identityFails (Joint.via h eq) = disagree (trans (sym (eq src)) (eq dst))

-- 3. Distinction is a *positive relation*. The product separates
-- precisely the pairs distinguished in both coordinates.
data Label : Set where arrow apart : Label

withApart : (Three → Three → Set) → Model (sig ⊥ Label)
withApart R = graph Three noNames (λ { arrow → R ; apart → _≢_ })

module Separated where
  M : Model (sig ⊥ Label)
  M = withApart Fork ⊗ withApart Chain

  nine : CoreOf M M
  nine = certificate idᵐ idᵐ (λ _ _ → refl) minimal
    where
      minimal : (e : M ⇒ M) → Injective e
      minimal e tt {x} {y} = Nine.injective (run e tt)
        (λ {i} {j} → keep e arrow (ends i j))
        (λ {i} {j} → keep e apart (ends i j)) {x} {y}

-- 4. Allow *nonempty paths in each input* before forming the product.
data Path {X : Set} (E : X → X → Set) : X → X → Set where
  one  : ∀ {x y} → E x y → Path E x y
  more : ∀ {x y z} → E x y → Path E y z → Path E x z

-- Pair the actual walks, including their edge evidence.
module PathProduct {X Y : Set} (E : X → X → Set) (F : Y → Y → Set) where
  open import Agda.Builtin.Nat using (Nat; suc)

  Edge : X × Y → X × Y → Set
  Edge u v = E (fst u) (fst v) × F (snd u) (snd v)

  length : ∀ {A : Set} {R : A → A → Set} {x y} → Path R x y → Nat
  length (one _) = 1
  length (more _ p) = suc (length p)

  left : ∀ {u v} → Path Edge u v → Path E (fst u) (fst v)
  left (one e) = one (fst e)
  left (more e p) = more (fst e) (left p)

  right : ∀ {u v} → Path Edge u v → Path F (snd u) (snd v)
  right (one e) = one (snd e)
  right (more e p) = more (snd e) (right p)

  projection-lengths : ∀ {u v} (p : Path Edge u v) →
                       (length (left p) ≡ length p) × (length (right p) ≡ length p)
  projection-lengths (one _) = refl , refl
  projection-lengths (more _ p) with projection-lengths p
  ... | l , r = cong suc l , cong suc r

  record Lift {x y i j} (p : Path E x y) (q : Path F i j) : Set where
    constructor lift
    field
      walk : Path Edge (x , i) (y , j)
      first : left walk ≡ p
      second : right walk ≡ q

  same-length : ∀ {x y i j} {p : Path E x y} {q : Path F i j} →
                Lift p q → length p ≡ length q
  same-length (lift w refl refl) with projection-lengths w
  ... | l , r = trans l (sym r)

  synchronize : ∀ {x y i j} (p : Path E x y) (q : Path F i j) →
                length p ≡ length q → Lift p q
  synchronize (one e) (one f) _ = lift (one (e , f)) refl refl
  synchronize (one _) (more _ (one _)) ()
  synchronize (one _) (more _ (more _ _)) ()
  synchronize (more _ (one _)) (one _) ()
  synchronize (more _ (more _ _)) (one _) ()
  synchronize (more e p) (more f q) eq with synchronize p q (cancel eq)
    where
      cancel : ∀ {m n} → suc m ≡ suc n → m ≡ n
      cancel refl = refl
  ... | lift w l r = lift (more (e , f) w) (cong (more e) l) (cong (more f) r)

module Reachable where
  M C : Model (sig ⊥ Label)
  M = withApart (Path Fork) ⊗ withApart (Path Chain)
  C = withApart Fork

  shorten : ∀ {i j} → Path Fork i j → Fork i j
  shorten (one p) = p
  shorten (more ab (one ()))
  shorten (more ac (one ()))
  shorten (more ab (more () _))
  shorten (more ac (more () _))

  lengthen : ∀ {i j} → Fork i j → Path Chain i j
  lengthen ab = one step₁
  lengthen ac = more step₁ (one step₂)

  module Chains = PathProduct Chain Chain

  synchronized : Path Chains.Edge (a , a) (c , c)
  synchronized = Chains.Lift.walk (Chains.synchronize (lengthen ac) (lengthen ac) refl)

  diag : C ⇒ M
  run diag _ i = i , i
  fixed diag ()
  keep diag arrow _ p = one p , lengthen p
  keep diag apart _ d = d , d

  proj : M ⇒ C
  run proj _ = fst
  fixed proj ()
  keep proj arrow _ p = shorten (fst p)
  keep proj apart _ d = fst d

  minimal : (e : C ⇒ C) → Injective e
  minimal e tt {x} {y} eq = decide x y (λ d → keep e apart (ends x y) d eq)
    where
      decide : (i j : Three) → ((i ≢ j) → ⊥) → i ≡ j
      decide a a h = refl
      decide b b h = refl
      decide c c h = refl
      decide a b h = ⊥-elim (h (λ ()))
      decide a c h = ⊥-elim (h (λ ()))
      decide b a h = ⊥-elim (h (λ ()))
      decide b c h = ⊥-elim (h (λ ()))
      decide c a h = ⊥-elim (h (λ ()))
      decide c b h = ⊥-elim (h (λ ()))

  three : CoreOf C M
  three = certificate diag proj (λ _ _ → refl) minimal

  -- Taking paths after the product would require the same path length.
  independent : Path Fork a c × Path Chain a c
  independent = one ac , lengthen ac

  noSynchrony : Path Nine.Edge (a , a) (c , c) → ⊥
  noSynchrony (one (_ , ()))
  noSynchrony (more (ab , _) (one (() , _)))
  noSynchrony (more (ac , _) (one (() , _)))
  noSynchrony (more (ab , _) (more (() , _) _))
  noSynchrony (more (ac , _) (more (() , _) _))

-- An exact common theory has a sharp logical boundary. Each input makes
-- the same disjunction true, but no disjunct holds in both. Consequently
-- no ordinary structure can have exactly their common truths even for
-- the three sentences below.
module Disjunction where
  data Either (X Y : Set) : Set where
    inL : X → Either X Y
    inR : Y → Either X Y

  left : Either (Fork a c) (Fork b c)
  left = inL ac

  right : Either (Chain a c) (Chain b c)
  right = inR step₂

  impossible : {X Y : Set} →
               (X → Fork a c × Chain a c) →
               (Y → Fork b c × Chain b c) →
               Either X Y → ⊥
  impossible x y (inL h) with snd (x h)
  ... | ()
  impossible x y (inR h) with fst (y h)
  ... | ()
