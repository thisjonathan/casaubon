{-# OPTIONS --safe --without-K #-}
module Recovery where

open import Agda.Builtin.Nat using (Nat; zero; suc)
open import Agda.Builtin.List using (List; []; _∷_)
open import Base using (_≡_; refl; _×_; _,_; ⊥; ⊤; tt)
open import Closure using (module Horn; _∈_; here; later)
open import Councils
import Sessions

infix 4 _≤_
data _≤_ : Nat → Nat → Set where
  base : ∀ {n} → zero ≤ n
  up : ∀ {m n} → m ≤ n → suc m ≤ suc n

same : ∀ n → n ≤ n
same zero = base
same (suc n) = up (same n)

more : ∀ {m n} → m ≤ n → m ≤ suc n
more base = base
more (up h) = up (more h)

maximum : Nat → Nat → Nat
maximum zero n = n
maximum (suc m) zero = suc m
maximum (suc m) (suc n) = suc (maximum m n)

join : ∀ {m n k} → m ≤ k → n ≤ k → maximum m n ≤ k
join base b = b
join (up a) base = up a
join (up a) (up b) = up (join a b)

split : ∀ m n {k} → maximum m n ≤ k → (m ≤ k) × (n ≤ k)
split zero n h = base , h
split (suc m) zero h = h , base
split (suc m) (suc n) (up h) with split m n h
... | a , b = up a , up b

-- Positions distinguish even repeated premises.
module _ {A : Set} where
  All : (A → Set) → List A → Set
  All V xs = ∀ {p} → p ∈ xs → V p

  Heights : List A → Set
  Heights = All (λ _ → Nat)

  deepest : (xs : List A) → Heights xs → Nat
  deepest [] f = zero
  deepest (p ∷ xs) f = maximum (f here) (deepest xs (λ i → f (later i)))

  bound : ∀ xs (f : Heights xs) {n} →
          (∀ {p} (i : p ∈ xs) → f i ≤ n) → deepest xs f ≤ n
  bound [] f h = base
  bound (p ∷ xs) f h = join (h here) (bound xs (λ i → f (later i)) (λ i → h (later i)))

  branch : ∀ xs (f : Heights xs) {n} → deepest xs f ≤ n →
           ∀ {p} (i : p ∈ xs) → f i ≤ n
  branch (p ∷ xs) f h i with split (f here) (deepest xs (λ j → f (later j))) h
  ... | a , b with i
  ...   | here = a
  ...   | later j = branch xs (λ k → f (later k)) b j

module Rounds {D A R : Set} (grant : D → A → Set)
              (body : R → List A) (head : R → A) (S : D → Set) where
  open Horn grant body head public using (Proof; fire; read)

  data Seed (p : A) : Set where
    start : ∀ {d} → S d → grant d p → Seed p

  data Step (V : A → Set) : A → Set where
    keep : ∀ {p} → V p → Step V p
    apply : (r : R) → All V (body r) → Step V (head r)

  round : Nat → A → Set
  round zero = Seed
  round (suc n) = Step (round n)

  depth : ∀ {p} → Proof S p → Nat
  depth (read _ _) = zero
  depth (fire r f) = suc (deepest (body r) (λ i → depth (f i)))

  data Tree (n : Nat) (p : A) : Set where
    bounded : (t : Proof S p) → depth t ≤ n → Tree n p

  tree : ∀ {n p} → Tree n p → Proof S p
  tree (bounded t _) = t

  forward : ∀ {n p} → Tree n p → round n p
  forward {zero} (bounded (read s g) _) = start s g
  forward {suc n} (bounded (read s g) _) = keep (forward {n} (bounded (read s g) base))
  forward {suc n} (bounded (fire r f) (up h)) =
    apply r (λ i → forward {n} (bounded (f i) (branch (body r) (λ j → depth (f j)) h i)))

  backward : ∀ {n p} → round n p → Tree n p
  backward {zero} (start s g) = bounded (read s g) base
  backward {suc n} (keep x) with backward {n} x
  ... | bounded t h = bounded t (more h)
  backward {suc n} (apply r f) = bounded (fire r children) (up
    (bound (body r) (λ i → depth (children i)) fits))
    where
    children : All (Proof S) (body r)
    children i = tree (backward {n} (f i))

    fits : ∀ {p} (i : p ∈ body r) → depth (children i) ≤ n
    fits i with backward {n} (f i)
    ... | bounded t h = h

  schedule : ∀ {p} (t : Proof S p) → round (depth t) p
  schedule t = forward (bounded t (same (depth t)))

  -- Once a stage absorbs its successor it already contains every proof.
  stable : ∀ n → (∀ {p} → round (suc n) p → round n p) →
           ∀ {p} → Proof S p → round n p
  stable n closed (read s g) = forward (bounded (read s g) base)
  stable n closed (fire r f) = closed (apply r (λ i → stable n closed (f i)))

module Marian where
  open Sessions.Scope-9 using (Grants; read-431; answer-29)

  identity childBirth deity wordBirth title noDivineBirth noOrigin : Signed
  identity = affirm (p-sameperson t-child t-word)
  childBirth = affirm (p-born t-child t-mary t-human)
  deity = affirm (p-god t-word)
  wordBirth = affirm (p-born t-word t-mary t-human)
  title = affirm (p-theotokos t-mary)
  noDivineBirth = deny (p-born t-word t-mary t-divine)
  noOrigin = deny (p-originates t-mary t-divine)

  data Clause : Grant → Signed → Set where
    first : Clause (book d-431) identity
    second : Clause (book d-431) deity
    third : Clause (book d-431) childBirth
    fourth : Clause (book d-431) noDivineBirth
    fifth : Clause (book d-431) noOrigin

  data Rule : Set where birth name : Rule

  body : Rule → List Signed
  body birth = identity ∷ childBirth ∷ []
  body name = wordBirth ∷ deity ∷ []

  head : Rule → Signed
  head birth = wordBirth
  head name = title

  open Rounds Clause body head Grants

  embed : ∀ {p} → Proof Grants p → Derive Grants p
  embed (read g first) = from-431-1 g
  embed (read g second) = from-431-2 g
  embed (read g third) = from-431-3 g
  embed (read g fourth) = from-431-4 g
  embed (read g fifth) = from-431-5 g
  embed (fire birth f) = rule-birth (embed (f here)) (embed (f (later here)))
  embed (fire name f) = rule-title (embed (f here)) (embed (f (later here)))

  two : round 2 title
  two = apply name λ where
    here → apply birth λ where
      here → start read-431 first
      (later here) → start read-431 third
    (later here) → keep (start read-431 second)

  blocked : ∀ r → All Seed (body r) → head r ≡ title → ⊥
  blocked birth f ()
  blocked name f refl with f here
  ... | start _ ()

  firstRound : ∀ {q} → round 1 q → q ≡ title → ⊥
  firstRound (keep (start _ g)) refl = noGrant g
    where
    noGrant : ∀ {d} → Clause d title → ⊥
    noGrant ()
  firstRound (apply r f) eq = blocked r f eq

  tooEarly : round 1 title → ⊥
  tooEarly x = firstRound x refl

  recovered : Derive Grants title
  recovered = embed (tree (backward {2} two))

  rescheduled : round 2 title
  rescheduled = schedule (tree (backward {2} two))

  agrees : recovered ≡ Base.fst answer-29
  agrees = refl

-- A hypothetical dependency, outside Councils. Even granting the
-- opposite sign cannot supply a first proof of the looping sign.
module Cycle (p : Claim) where
  open Rounds {D = ⊤} {A = Signed} {R = ⊤}
    (λ _ q → q ≡ deny p) (λ _ → affirm p ∷ []) (λ _ → affirm p) (λ _ → ⊤)

  denial : round 0 (deny p)
  denial = start tt refl

  empty : round 0 (affirm p) → ⊥
  empty (start _ ())

  closed : ∀ {q} → round 1 q → round 0 q
  closed (keep x) = x
  closed (apply _ f) = f here

  noTree : Proof (λ _ → ⊤) (affirm p) → ⊥
  noTree t = empty (stable 0 closed t)

  noRound : ∀ n → round n (affirm p) → ⊥
  noRound n x = noTree (tree (backward {n} x))
