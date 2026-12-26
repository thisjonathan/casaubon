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

chain≤ : ∀ {a b c} → a ≤ b → b ≤ c → a ≤ c
chain≤ base _ = base
chain≤ (up i) (up j) = up (chain≤ i j)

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

  -- A visit reads the state left by its predecessors. Membership records
  -- a justification, without requiring a test for whether the head is new.
  data Visit (r : R) (V : A → Set) : A → Set where
    old : ∀ {p} → V p → Visit r V p
    add : All V (body r) → Visit r V (head r)

  scan : List R → (A → Set) → A → Set
  scan [] V = V
  scan (r ∷ rs) V = scan rs (Visit r V)

  infix 4 _⊆_
  _⊆_ : (A → Set) → (A → Set) → Set
  U ⊆ V = ∀ {p} → U p → V p

  retain : ∀ rs {V} → V ⊆ scan rs V
  retain [] x = x
  retain (r ∷ rs) x = retain rs (old x)

  available : ∀ {rs r V} → r ∈ rs → All V (body r) → scan rs V (head r)
  available {rs = _ ∷ rs} here f = retain rs (add f)
  available (later i) f = available i (λ j → old (f j))

  Covers : List R → Set
  Covers rs = ∀ r → r ∈ rs

  completeScan : ∀ {rs U V} → Covers rs → U ⊆ V → Step U ⊆ scan rs V
  completeScan {rs} cover incl (keep x) = retain rs (incl x)
  completeScan cover incl (apply r f) = available (cover r) (λ i → incl (f i))

  visitProof : ∀ r {V} → V ⊆ Proof S → Visit r V ⊆ Proof S
  visitProof r sound (old x) = sound x
  visitProof r sound (add f) = fire r (λ i → sound (f i))

  -- Any prefix suffices for soundness. Only completeness needs coverage.
  scanProof : ∀ rs {V} → V ⊆ Proof S → scan rs V ⊆ Proof S
  scanProof [] sound = sound
  scanProof (r ∷ rs) sound = scanProof rs (visitProof r sound)

  scans : List R → Nat → A → Set
  scans rs zero = Seed
  scans rs (suc n) = scan rs (scans rs n)

  byScan : ∀ {rs} → Covers rs → ∀ n → round n ⊆ scans rs n
  byScan cover zero x = x
  byScan cover (suc n) = completeScan cover (byScan cover n)

  fromScan : ∀ rs n → scans rs n ⊆ Proof S
  fromScan rs zero (start s g) = read s g
  fromScan rs (suc n) = scanProof rs (fromScan rs n)

  -- An unchanged complete scan also justifies stopping before the bound.
  scanStable : ∀ {rs V} → Covers rs → Seed ⊆ V → scan rs V ⊆ V → Proof S ⊆ V
  scanStable cover seeds closed (read s g) = seeds (start s g)
  scanStable cover seeds closed (fire r f) =
    closed (available (cover r) (λ i → scanStable cover seeds closed (f i)))

  size : List R → Nat
  size [] = zero
  size (_ ∷ rs) = suc (size rs)

  -- Reserve one occurrence for the current node. A second use on the
  -- same branch can finish that node directly, discarding the detour.
  -- Comparing positions needs no equality test on atoms or rules.
  private
    delete : ∀ {r rs} → r ∈ rs → List R
    delete {rs = _ ∷ rs} here = rs
    delete {rs = s ∷ _} (later i) = s ∷ delete i

    shorter : ∀ {r rs} (i : r ∈ rs) → size rs ≡ suc (size (delete i))
    shorter here = refl
    shorter (later i) = Base.cong suc (shorter i)

    data Position (r s : R) (rest : List R) : Set where
      reserved : r ≡ s → Position r s rest
      free : s ∈ rest → Position r s rest

    locate : ∀ {r s rs} (i : r ∈ rs) → s ∈ rs → Position r s (delete i)
    locate here here = reserved refl
    locate here (later j) = free j
    locate (later i) here = free here
    locate (later i) (later j) with locate i j
    ... | reserved eq = reserved eq
    ... | free k = free (later k)

    -- For a reserved rule, its continuation accepts a proof of its head
    -- one round above the current budget, returning the final goal X.
    data Slot (X : Set) (rs : List R) (n : Nat) (r : R) : Set where
      unused : r ∈ rs → Slot X rs n r
      used : (round (suc n) (head r) → X) → Slot X rs n r

    reserve : ∀ {X rs n r} (i : r ∈ rs) →
              (round (suc n) (head r) → X) →
              ∀ {s} → Slot X rs (suc n) s → Slot X (delete i) n s
    reserve i finish (used done) = used (λ x → done (keep x))
    reserve i finish (unused j) with locate i j
    ... | reserved refl = used finish
    ... | free k = unused k

    gather : ∀ {X : Set} {V} (xs : List A) →
             (∀ {p} → p ∈ xs → (V p → X) → X) → (All V xs → X) → X
    gather [] child done = done (λ ())
    gather (p ∷ xs) child done = child here λ x →
      gather xs (λ i → child (later i)) λ rest →
        done λ where
          here → x
          (later i) → rest i

    prune : ∀ {X rs n p} → Proof S p → size rs ≡ n →
            (∀ r → Slot X rs n r) → (round n p → X) → X
    prune (read s g) len slots done = done (forward (bounded (read s g) base))
    prune (fire r f) len slots done with slots r
    ... | used finish = gather (body r) (λ i → prune (f i) len slots)
                            (λ children → finish (apply r children))
    ... | unused i with Base.trans (Base.sym len) (shorter i)
    ...   | refl = gather (body r)
                     (λ j → prune (f j) refl (λ s → reserve i done (slots s)))
                     (λ children → done (apply r children))

  -- Uniform stabilization, even for duplicated rules and cyclic bodies.
  finiteRound : ∀ {rs} → Covers rs → Proof S ⊆ round (size rs)
  finiteRound cover t = prune t refl (λ r → unused (cover r)) (λ x → x)

  eventual : ∀ {rs} → Covers rs → ∀ {n} → size rs ≤ n →
             (round n ⊆ scans rs n) × (scans rs n ⊆ round n)
  eventual {rs} cover {n} h = byScan cover n , λ x →
    waitFor h (finiteRound cover (fromScan rs n x))
    where
    waitFor : ∀ {m k} → m ≤ k → round m ⊆ round k
    waitFor {m} le y with backward {m} y
    ... | bounded t b = forward (bounded t (chain≤ b le))

  -- One list can contain many consecutive passes. A second justification
  -- for an existing sign cannot enter this state, even for a direct grant.
  data FirstVisit (r : R) (V : A → Set) : A → Set where
    saved : ∀ {p} → V p → FirstVisit r V p
    fresh : (V (head r) → ⊥) → All V (body r) → FirstVisit r V (head r)

  firstScan : List R → (A → Set) → A → Set
  firstScan [] V = V
  firstScan (r ∷ rs) V = firstScan rs (FirstVisit r V)

  persists : ∀ rs {V} → V ⊆ firstScan rs V
  persists [] x = x
  persists (r ∷ rs) x = persists rs (saved x)

  ordinary : ∀ rs {U V} → U ⊆ V → firstScan rs U ⊆ scan rs V
  ordinary [] incl = incl
  ordinary (r ∷ rs) {U} {V} incl = ordinary rs step
    where
    step : FirstVisit r U ⊆ Visit r V
    step (saved x) = old (incl x)
    step (fresh _ f) = add (λ i → incl (f i))

  -- To replay an ordinary scan it suffices to decide the current head
  -- at each prefix. No decision about equality of derivations is needed.
  data Test (X : Set) : Set where
    found : X → Test X
    absent : (X → ⊥) → Test X

  Tests : List R → (A → Set) → Set
  Tests [] V = ⊤
  Tests (r ∷ rs) V = Test (V (head r)) × Tests rs (FirstVisit r V)

  firstComplete : ∀ rs {U V} → Tests rs V → U ⊆ V → scan rs U ⊆ firstScan rs V
  firstComplete [] _ incl = incl
  firstComplete (r ∷ rs) {U} {V} (test , rest) incl = firstComplete rs rest step
    where
    insert : Test (V (head r)) → All U (body r) → FirstVisit r V (head r)
    insert (found x) f = saved x
    insert (absent no) f = fresh no (λ i → incl (f i))

    step : Visit r U ⊆ FirstVisit r V
    step (old x) = saved (incl x)
    step (add f) = insert test f

  -- A retained rule node can never have been a seed. Remember that
  -- invariant recursively, including at repeated premise positions.
  data Selected : A → Set where
    leaf : ∀ {p} → Seed p → Selected p
    node : (r : R) → (Seed (head r) → ⊥) → All Selected (body r) → Selected (head r)

  forget : Selected ⊆ Proof S
  forget (leaf (start s g)) = read s g
  forget (node r _ f) = fire r (λ i → forget (f i))

  advance : ∀ r {V} → Seed ⊆ V → V ⊆ Selected → FirstVisit r V ⊆ Selected
  advance r seeds chosen (saved x) = chosen x
  advance r seeds chosen (fresh no f) = node r (λ x → no (seeds x)) (λ i → chosen (f i))

  select : ∀ rs {V} → Seed ⊆ V → V ⊆ Selected → firstScan rs V ⊆ Selected
  select [] seeds chosen = chosen
  select (r ∷ rs) seeds chosen = select rs (λ x → saved (seeds x)) (advance r seeds chosen)

  unchanged : ∀ rs {V} (seeds : Seed ⊆ V) (chosen : V ⊆ Selected) {p} (x : V p) →
              select rs seeds chosen (persists rs x) ≡ chosen x
  unchanged [] seeds chosen x = refl
  unchanged (r ∷ rs) seeds chosen x =
    unchanged rs (λ y → saved (seeds y)) (advance r seeds chosen) (saved x)

  retained : ∀ rs → firstScan rs Seed ⊆ Selected
  retained rs = select rs (λ x → x) leaf

  -- Agreement observes the entire ordered tree, ignoring absence
  -- witnesses and comparing functions on premise positions pointwise.
  data Agree : ∀ {p q} → Selected p → Selected q → Set where
    grantSame : ∀ {p} {x : Seed p} → Agree (leaf x) (leaf x)
    ruleSame : ∀ {r a b} {f g : All Selected (body r)} →
               (∀ {p} (i : p ∈ body r) → Agree (f i) (g i)) →
               Agree (node r a f) (node r b g)

  -- With the order fixed even competing rules are harmless.
  Consistent : ∀ {V} → V ⊆ Selected → Set
  Consistent {V} chosen = ∀ {p} (x y : V p) → Agree (chosen x) (chosen y)

  deterministic : ∀ rs {V} (seeds : Seed ⊆ V) (chosen : V ⊆ Selected) →
                  Consistent chosen → Consistent (select rs seeds chosen)
  deterministic [] seeds chosen consistent = consistent
  deterministic (r ∷ rs) {V} seeds chosen consistent =
    deterministic rs (λ x → saved (seeds x)) (advance r seeds chosen) (λ x y → step x y refl)
    where
    step : ∀ {p q} (x : FirstVisit r V p) (y : FirstVisit r V q) → p ≡ q →
           Agree (advance r seeds chosen x) (advance r seeds chosen y)
    step (saved x) (saved y) refl = consistent x y
    step (saved x) (fresh no _) refl = Base.⊥-elim (no x)
    step (fresh no _) (saved y) refl = Base.⊥-elim (no y)
    step (fresh _ f) (fresh _ g) _ = ruleSame (λ i → consistent (f i) (g i))

  UniqueEnabled : Set
  UniqueEnabled = ∀ r s → (Seed (head r) → ⊥) → head r ≡ head s →
                  All (Proof S) (body r) → All (Proof S) (body s) → r ≡ s

  module _ (fixed : ∀ {p} (x y : Seed p) → x ≡ y) (unique : UniqueEnabled) where
    compareTrees : ∀ {p q} (x : Selected p) (y : Selected q) → p ≡ q → Agree x y
    compareTrees (leaf x) (leaf y) refl with fixed x y
    ... | refl = grantSame
    compareTrees (leaf x) (node s no g) refl = Base.⊥-elim (no x)
    compareTrees (node r no f) (leaf y) refl = Base.⊥-elim (no y)
    compareTrees (node r a f) (node s b g) eq
      with unique r s a eq (λ i → forget (f i)) (λ i → forget (g i))
    ... | refl = ruleSame (λ i → compareTrees (f i) (g i) refl)

    orderIndependent : ∀ rs ss {p} (x : firstScan rs Seed p) (y : firstScan ss Seed p) →
                       Agree (retained rs x) (retained ss y)
    orderIndependent rs ss x y = compareTrees (retained rs x) (retained ss y) refl

  -- A covering traversal may repeat rules. Only head membership along
  -- finite prefixes needs to be decidable.
  Decreasing : (A → Nat) → Set
  Decreasing rank = ∀ r {p} → p ∈ body r → suc (rank p) ≤ rank (head r)

  Decisions : (A → Set) → Set
  Decisions V = ∀ rs → Tests rs V

  Root : ∀ {p} → R → Selected p → Set
  Root r (leaf _) = ⊥
  Root r (node s _ _) = r ≡ s

  sameRoot : ∀ {p q r s} {x : Selected p} {y : Selected q} →
             Agree x y → Root r x → Root s y → r ≡ s
  sameRoot grantSame ()
  sameRoot (ruleSame _) a b = Base.trans a (Base.sym b)

  data Win (r : R) {V} (seeds : Seed ⊆ V) (chosen : V ⊆ Selected) : Set where
    wins : (rs : List R) → Covers rs → (x : firstScan rs V (head r)) →
           Root r (select rs seeds chosen x) → Win r seeds chosen

  private
    -- The prefix ends just before the chosen rule first introduces its head.
    data Route (r : R) : (A → Set) → Set₁ where
      readyNow : ∀ {V} → (V (head r) → ⊥) → All V (body r) → Route r V
      before : ∀ {V} s → Route r (FirstVisit s V) → Route r V

    finish : ∀ {rs r V} → Covers rs → Route r V →
             (seeds : Seed ⊆ V) (chosen : V ⊆ Selected) → Win r seeds chosen
    finish {rs} {r} cover (readyNow no f) seeds chosen =
      wins (r ∷ rs) (λ s → later (cover s)) (persists rs (fresh no f))
        (rootAfter (unchanged rs (λ x → saved (seeds x)) (advance r seeds chosen) (fresh no f)) refl)
      where
      rootAfter : ∀ {x y : Selected (head r)} → x ≡ y → Root r y → Root r x
      rootAfter refl h = h
    finish cover (before s path) seeds chosen
      with finish cover path (λ x → saved (seeds x)) (advance s seeds chosen)
    ... | wins rs allRules x h = wins (s ∷ rs) (λ t → later (allRules t)) x h

    -- Sequence subproofs from left to right. Each continuation can still
    -- use every earlier premise, and still lacks the intended conclusion.
    Prepare : R → ((A → Set) → Set) → Set₁
    Prepare r P = ∀ {V} → Seed ⊆ V → Decisions V → (V (head r) → ⊥) →
      (∀ {W} → V ⊆ W → Decisions W → (W (head r) → ⊥) → P W → Route r W) → Route r V

    sequence : ∀ {r} xs → (∀ {p} → p ∈ xs → Prepare r (λ V → V p)) →
               Prepare r (λ V → All V xs)
    sequence [] prep seeds dec no done = done (λ x → x) dec no (λ ())
    sequence (p ∷ xs) prep seeds dec no done =
      prep here seeds dec no λ inc tests missing x →
      sequence xs (λ i → prep (later i)) (λ y → inc (seeds y)) tests missing λ keepV ds n ys →
        done (λ y → keepV (inc y)) ds n λ where
          here → keepV x
          (later i) → ys i

    strict : ∀ {n} → suc n ≤ n → ⊥
    strict (up h) = strict h

    prepare : ∀ {rank} → Decreasing rank → ∀ {r p} → Proof S p →
              suc (rank p) ≤ rank (head r) → Prepare r (λ V → V p)
    prepare dec (read s g) lt seeds tests no done =
      done (λ x → x) tests no (seeds (start s g))
    prepare {rank} dec {r} (fire s f) lt seeds tests no done =
      sequence (body s) (λ i → prepare dec (f i) (chain≤ (more (dec s i)) lt))
        seeds tests no λ inc ds missing children →
          before s (done (λ x → saved (inc x)) (λ rs → Base.snd (ds (s ∷ rs)))
            (avoid lt missing) (insert (Base.fst (ds (s ∷ []))) children))
      where
      avoid : ∀ {W p} → suc (rank (head s)) ≤ rank p → (W p → ⊥) → FirstVisit s W p → ⊥
      avoid _ m (saved x) = m x
      avoid h m (fresh _ _) = strict h

      insert : ∀ {W} → Test (W (head s)) → All W (body s) → FirstVisit s W (head s)
      insert (found x) _ = saved x
      insert (absent n) children = fresh n children

  realize : ∀ {rank rs} → Decreasing rank → Decisions Seed → Covers rs →
            ∀ r → (Seed (head r) → ⊥) → All (Proof S) (body r) → Win r (λ x → x) leaf
  realize dec tests cover r no f = finish cover
    (sequence (body r) (λ i → prepare dec (f i) (dec r i))
      (λ x → x) tests no (λ _ _ missing → readyNow missing)) (λ x → x) leaf

  Independent : Set
  Independent = ∀ rs ss → Covers rs → Covers ss → ∀ {p q} → p ≡ q →
                (x : firstScan rs Seed p) (y : firstScan ss Seed q) →
                Agree (retained rs x) (retained ss y)

  converse : ∀ {rank rs} → Decreasing rank → Decisions Seed → Covers rs →
             Independent → UniqueEnabled
  converse dec tests cover agree r s no eq f g
    with realize dec tests cover r no f | realize dec tests cover s (transport eq no) g
    where
    transport : ∀ {p q} → p ≡ q → (Seed p → ⊥) → Seed q → ⊥
    transport refl n = n
  ... | wins rs cr x a | wins ss cs y b = sameRoot (agree rs ss cr cs eq x y) a b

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

  fixed : ∀ {p} (x y : Seed p) → x ≡ y
  fixed (start read-431 first) (start read-431 first) = refl
  fixed (start read-431 second) (start read-431 second) = refl
  fixed (start read-431 third) (start read-431 third) = refl
  fixed (start read-431 fourth) (start read-431 fourth) = refl
  fixed (start read-431 fifth) (start read-431 fifth) = refl

  unique : UniqueEnabled
  unique birth birth _ _ _ _ = refl
  unique birth name _ ()
  unique name birth _ ()
  unique name name _ _ _ _ = refl

  sameSelection : ∀ rs ss {p} (x : firstScan rs Seed p) (y : firstScan ss Seed p) →
                  Agree (retained rs x) (retained ss y)
  sameSelection = orderIndependent fixed unique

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

  birthFirst titleFirst : List Rule
  birthFirst = birth ∷ name ∷ []
  titleFirst = name ∷ birth ∷ []

  oneScan : scans birthFirst 1 title
  oneScan = add λ where
    here → add λ where
      here → start read-431 first
      (later here) → start read-431 third
    (later here) → old (start read-431 second)

  reverseTooEarly : scans titleFirst 1 title → ⊥
  reverseTooEarly (old (old x)) = tooEarly (keep x)
  reverseTooEarly (old (add f)) = tooEarly (apply name f)

  reverseCover : Covers titleFirst
  reverseCover name = here
  reverseCover birth = later here

  twoScans : scans titleFirst 2 title
  twoScans = byScan reverseCover 2 two

  scanAgrees : embed (fromScan birthFirst 1 oneScan) ≡ Base.fst answer-29
  scanAgrees = refl

  reverseAgrees : embed (fromScan titleFirst 2 twoScans) ≡ Base.fst answer-29
  reverseAgrees = refl

module TitleAlternatives where
  open Base using (_≢_)
  open Sessions.Scope-11 using (read-1994; answer-35)
  open Sessions.Scope-14 using (read-553; answer-60)

  inferred35 : Derive Sessions.Scope-11.Grants Marian.title
  inferred35 = rule-title (from-1994-4 read-1994) (from-1994-2 read-1994)

  distinct35 : inferred35 ≢ Base.fst answer-35
  distinct35 ()

  inferred60 : Derive Sessions.Scope-14.Grants Marian.title
  inferred60 = rule-title (from-553-3 read-553) (from-553-15 read-553)

  distinct60 : inferred60 ≢ Base.fst answer-60
  distinct60 ()

-- Compare two grounds for a single predicate. This pool is a new
-- example, not a claim that either document contains the other's grants.
module Suffering where
  data Pool : Grant → Set where
    cyril : Pool (book d-431)
    leo : Pool (book d-Leo28)

  identity childPain crucified target divineDenial : Signed
  identity = affirm (p-sameperson t-child t-word)
  childPain = affirm (p-suffered t-child t-human)
  crucified = affirm (p-crucified t-word t-human)
  target = affirm (p-suffered t-word t-human)
  divineDenial = deny (p-suffered t-word t-divine)

  data Clause : Grant → Signed → Set where
    unionBirth : Clause (book d-431) identity
    suffering : Clause (book d-431) childPain
    impassible : Clause (book d-431) divineDenial
    letterV : Clause (book d-Leo28) crucified

  data Rule : Set where passion cross : Rule

  body : Rule → List Signed
  body passion = identity ∷ childPain ∷ []
  body cross = crucified ∷ []

  open Rounds Clause body (λ _ → target) Pool

  embed : ∀ {p} → Proof Pool p → Derive Pool p
  embed (read g unionBirth) = from-431-1 g
  embed (read g suffering) = from-431-7 g
  embed (read g impassible) = from-431-8 g
  embed (read g letterV) = from-Leo28-1 g
  embed (fire passion f) = rule-passion (embed (f here)) (embed (f (later here)))
  embed (fire cross f) = rule-cross (embed (f here))

  missing : Seed target → ⊥
  missing (start _ ())

  ready : ∀ r → All Seed (body r)
  ready passion here = start cyril unionBirth
  ready passion (later here) = start cyril suffering
  ready cross here = start leo letterV

  competing : UniqueEnabled → ⊥
  competing unique with unique passion cross missing refl
    (λ i → forget (leaf (ready passion i))) (λ i → forget (leaf (ready cross i)))
  ... | ()

  order : Rule → Rule → List Rule
  order r s = r ∷ s ∷ []

  rank : Signed → Nat
  rank (affirm (p-suffered t-word t-human)) = 1
  rank _ = 0

  decreases : Decreasing rank
  decreases passion here = up base
  decreases passion (later here) = up base
  decreases cross here = up base

  cover : Covers (order passion cross)
  cover passion = here
  cover cross = later here

  decisions : Decisions Seed
  decisions [] = tt
  decisions (r ∷ rs) = absent missing , known rs (fresh missing (ready r))
    where
    known : ∀ {V} ss → V target → Tests ss V
    known [] x = tt
    known (s ∷ ss) x = found x , known ss (saved x)

  competingRoots : Win passion (λ x → x) leaf × Win cross (λ x → x) leaf
  competingRoots = canWin passion , canWin cross
    where
    canWin : ∀ r → Win r (λ x → x) leaf
    canWin r = realize decreases decisions cover r missing (λ i → forget (leaf (ready r i)))

  orderMatters : Independent → ⊥
  orderMatters agree = competing (converse decreases decisions cover agree)

  winner : ∀ r s → firstScan (order r s) Seed target
  winner r s = saved (fresh missing (ready r))

  forced : ∀ r s (x : firstScan (order r s) Seed target) →
           Agree (retained (order r s) x) (retained (order r s) (winner r s))
  forced r s x = deterministic (order r s) (λ y → y) leaf initial x (winner r s)
    where
    initial : Consistent leaf
    initial (start cyril unionBirth) (start cyril unionBirth) = grantSame
    initial (start cyril suffering) (start cyril suffering) = grantSame
    initial (start cyril impassible) (start cyril impassible) = grantSame
    initial (start leo letterV) (start leo letterV) = grantSame

  -- Every possible last rule has the same head. Already the first
  -- visit settles it, and every original sign survives both visits.
  complete : ∀ r s → Proof Pool ⊆ firstScan (order r s) Seed
  complete r s (read g c) = persists (order r s) (start g c)
  complete r s (fire _ _) = winner r s

  sameClosure : ∀ r s → firstScan (order r s) Seed ⊆ firstScan (order s r) Seed
  sameClosure r s x = complete s r (forget (retained (order r s) x))

  result : ∀ r s → Derive Pool target
  result r s = embed (forget (retained (order r s) (winner r s)))

  passionSaved : result passion cross ≡ rule-passion (from-431-1 cyril) (from-431-7 cyril)
  passionSaved = refl

  crossSaved : result cross passion ≡ rule-cross (from-Leo28-1 leo)
  crossSaved = refl

  differentProofs : result passion cross ≡ result cross passion → ⊥
  differentProofs ()

  disagree : Agree (retained (order passion cross) (winner passion cross))
                   (retained (order cross passion) (winner cross passion)) → ⊥
  disagree ()

-- Outside the registered rules. Unlike Cycle below, the atom is
-- provable. The second rule is enabled but can never introduce it.
module SelfDependency where
  data Rule : Set where initial repeat : Rule

  body : Rule → List ⊤
  body initial = []
  body repeat = tt ∷ []

  open Rounds {D = ⊤} (λ _ _ → ⊥) body (λ _ → tt) (λ _ → ⊤)

  missing : Seed tt → ⊥
  missing (start _ ())

  bothEnabled : UniqueEnabled → ⊥
  bothEnabled unique with unique initial repeat missing refl (λ ()) (λ { here → fire initial (λ ()) })
  ... | ()

  cover : Covers (repeat ∷ initial ∷ [])
  cover repeat = here
  cover initial = later here

  reached : firstScan (repeat ∷ initial ∷ []) Seed tt
  reached = fresh (λ where
    (saved x) → missing x
    (fresh no f) → no (f here)) (λ ())

  -- The invariant holds even between visits, before a pass is complete.
  onlyBase : ∀ rs {p} (x : firstScan rs Seed p) → Root initial (retained rs x)
  onlyBase rs = go rs (λ x → x) leaf (λ { (start _ ()) })
    where
    go : ∀ ss {V} (seeds : Seed ⊆ V) (chosen : V ⊆ Selected) →
         (∀ {p} (x : V p) → Root initial (chosen x)) →
         ∀ {p} (x : firstScan ss V p) → Root initial (select ss seeds chosen x)
    go [] seeds chosen inv = inv
    go (r ∷ ss) {V} seeds chosen inv =
      go ss (λ x → saved (seeds x)) (advance r seeds chosen) (step r)
      where
      step : ∀ t {p} (x : FirstVisit t V p) → Root initial (advance t seeds chosen x)
      step t (saved x) = inv x
      step initial (fresh _ _) = refl
      step repeat (fresh no f) = Base.⊥-elim (no (f here))

  independent : Independent
  independent rs ss _ _ _ x y = compare (retained rs x) (retained ss y) (onlyBase rs x) (onlyBase ss y)
    where
    compare : ∀ {p q} (u : Selected p) (v : Selected q) → Root initial u → Root initial v → Agree u v
    compare (leaf _) _ ()
    compare (node _ _ _) (leaf _) _ ()
    compare (node initial _ _) (node initial _ _) refl refl = ruleSame (λ ())

  decisions : Decisions Seed
  decisions = decide (absent missing)
    where
    decide : ∀ {V} → Test (V tt) → Decisions V
    decide test [] = tt
    decide (found x) (r ∷ rs) = found x , decide (found (saved x)) rs
    decide (absent no) (initial ∷ rs) =
      absent no , decide (found (fresh no (λ ()))) rs
    decide (absent no) (repeat ∷ rs) =
      absent no , decide (absent λ where
        (saved x) → no x
        (fresh _ f) → no (f here)) rs

  noRank : ∀ rank → Decreasing rank → ⊥
  noRank rank dec = bothEnabled (converse dec decisions cover independent)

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

import Separation

-- Only the answers supplied along a path are available to the decoder.
module SeparatingQuestions {Origin Question Answer : Set}
    (first : Origin) (rest : List Origin) (keys : List Question)
    (observe : Question → Origin → Answer) where
  open import Base using (_≢_; trans; sym; cong; ⊥-elim)
  open Separation using (Decide; yes; no; there) renaming (_∈_ to _∈ₛ_; here to start)
  open Separation.ResilientObservations (first ∷ rest) keys observe
    using (Pair; pair; Witness; witness; Separates)
  open Pair using (left; right; distinct)

  length : List Origin → Nat
  length [] = zero
  length (_ ∷ xs) = suc (length xs)

  data Plan : Nat → Set where
    return : Origin → Plan zero
    skip : ∀ {n} → Plan n → Plan (suc n)
    ask : ∀ {n} (k : Question) → k ∈ₛ keys → (Answer → Plan n) → Plan (suc n)

  run : ∀ {n} → Plan n → (Question → Answer) → Origin
  run (return x) row = x
  run (skip t) row = run t row
  run (ask k _ next) row = run (next (row k)) row

  row : Origin → Question → Answer
  row x k = observe k x

  ExactOn : List Origin → ∀ {n} → Plan n → Set
  ExactOn xs t = ∀ {z} → z ∈ₛ xs → run t (row z) ≡ z

  Exact : ∀ {n} → Plan n → Set
  Exact = ExactOn (first ∷ rest)

  record Solves (x : Origin) (xs : List Origin) : Set where
    constructor solves
    field
      plan : Plan (length xs)
      exact : ExactOn (x ∷ xs) plan
  open Solves

  Decoder : Set
  Decoder = Solves first rest

  indistinguishable : (p : Pair) →
    (∀ k → k ∈ₛ keys → observe k (left p) ≡ observe k (right p)) →
    ∀ {n} (t : Plan n) → Exact t → ⊥
  indistinguishable p tied t correct = distinct p
    (trans (sym (correct (Pair.first p))) (trans (agree t) (correct (Pair.second p))))
    where
    agree : ∀ {n} (t : Plan n) → run t (row (left p)) ≡ run t (row (right p))
    agree (return _) = refl
    agree (skip t) = agree t
    agree (ask k i next) = trans (agree (next (row (left p) k)))
      (cong (λ a → run (next a) (row (right p))) (tied k i))

  module _ (answers : ∀ (a b : Answer) → Decide (a ≡ b)) where
    private
      trace : (p : Pair) → ∀ {n} (t : Plan n) →
              run t (row (left p)) ≢ run t (row (right p)) → Witness p
      trace p (return _) apart = ⊥-elim (apart refl)
      trace p (skip t) apart = trace p t apart
      trace p (ask k i next) apart with answers (row (left p) k) (row (right p) k)
      ... | no neq = witness k i neq
      ... | yes eq = trace p (next (row (left p) k)) λ h →
        apart (trans h (cong (λ a → run (next a) (row (right p))) eq))

    separate : ∀ {n} (t : Plan n) → Exact t → Separates
    separate t correct p = trace p t λ eq → distinct p
      (trans (sym (correct (Pair.first p))) (trans eq (correct (Pair.second p))))

    private
      -- Whichever of x and y is eliminated, the tail remains eligible.
      duel : ∀ {x y xs} (k : Question) → k ∈ₛ keys → observe k x ≢ observe k y →
             Solves x xs → Solves y xs → Solves x (y ∷ xs)
      duel {x} {y} {xs} k i apart l r = solves (ask k i next) (λ j → keep _ refl j)
        where
        next : Answer → Plan (length xs)
        next a with answers (observe k x) a
        ... | yes _ = plan l
        ... | no _ = plan r

        keep : ∀ a {z} → observe k z ≡ a → z ∈ₛ (x ∷ y ∷ xs) → run (next a) (row z) ≡ z
        keep a eq j with answers (observe k x) a | j
        ... | yes _ | start = exact l start
        ... | yes h | there start = ⊥-elim (apart (trans h (sym eq)))
        ... | yes _ | there (there m) = exact l (there m)
        ... | no h  | start = ⊥-elim (h eq)
        ... | no _  | there m = exact r m

    module _ (origins : ∀ (x y : Origin) → Decide (x ≡ y)) where
      construct : Separates → Decoder
      construct sep = solve first rest start there
        where
        -- Membership in the original list lets sep handle every later pair.
        solve : ∀ x xs → x ∈ₛ (first ∷ rest) →
                (∀ {z} → z ∈ₛ xs → z ∈ₛ (first ∷ rest)) → Solves x xs
        solve x [] _ _ = solves (return x) λ { start → refl }
        solve x (y ∷ xs) ix incl with origins x y
        ... | yes refl = solves (skip (plan d)) λ where
            start → exact d start
            (there j) → exact d j
          where d = solve x xs ix (λ j → incl (there j))
        ... | no neq with sep (pair x y ix (incl start) neq)
        ...   | witness k i apart = duel k i apart
          (solve x xs ix (λ j → incl (there j)))
          (solve y xs (incl start) (λ j → incl (there j)))

      boundedRecovery : (Separates → Decoder) × (Decoder → Separates)
      boundedRecovery = construct , λ d → separate (plan d) (exact d)

-- Restrict the fork to its two mixed assignments. The first recipient
-- determines the order until both recipients are sent to the same leaf.
module MixedRecipients where
  open import Base using (Three; b; c; fst)
  open import Patterns using (run; module SourceFork)
  open Separation using (there) renaming (here to start)

  Origin = Three × Three
  left right : Origin
  left = b , c
  right = c , b

  module Before = SeparatingQuestions left (right ∷ []) (tt ∷ []) (λ _ → fst)
  module After = SeparatingQuestions left (right ∷ []) (tt ∷ [])
    (λ _ x → run SourceFork.down tt (fst x))

  ordered : Before.Decoder
  ordered = Before.solves
    (Before.ask tt start λ x → Before.return (choose x))
    λ { start → refl ; (there start) → refl }
    where
    choose : Three → Origin
    choose c = right
    choose _ = left

  merged : ∀ {n} (t : After.Plan n) → After.Exact t → ⊥
  merged = After.indistinguishable
    (Separation.ResilientObservations.pair left right start (there start) (λ ()))
    (λ _ _ → refl)

-- Separation at a prescribed depth. Only the endpoints of required
-- pairs matter, so there is no need to enumerate the whole origin type.
module AdaptiveQuestions {Origin Question Answer : Set}
    (keys : List Question) (observe : Question → Origin → Answer)
    (required : List (Origin × Origin))
    (answers : List Answer) (complete : ∀ a → a ∈ answers)
    (equal : ∀ (a b : Answer) → Separation.Decide (a ≡ b)) where

  open import Base using (fst; snd)
  open Separation using (Decide; yes; no)

  data Tree : Nat → Set where
    stop : ∀ {n} → Tree n
    ask : ∀ {n} (k : Question) → k ∈ keys → (Answer → Tree n) → Tree (suc n)

  Pair = Origin × Origin

  Agree : Question → Answer → Pair → Set
  Agree k a (x , y) = (observe k x ≡ a) × (observe k y ≡ a)

  -- A shared path ends at the same occurrence of stop.
  data SamePath : ∀ {n} → Tree n → Pair → Set where
    end : ∀ {n p} → SamePath (stop {n}) p
    follow : ∀ {n k i p} {next : Answer → Tree n} (a : Answer) →
             Agree k a p → SamePath (next a) p → SamePath (ask k i next) p

  -- Live p means both endpoints have followed the current prefix.
  record Solves (n : Nat) (Live : Pair → Set) : Set where
    constructor solved
    field
      tree : Tree n
      separates : ∀ {p} → p ∈ required → Live p → SamePath tree p → ⊥
  open Solves

  Solution : Nat → Set
  Solution n = Solves n (λ _ → ⊤)

  private
    combine : ∀ {P Q} → Decide P → Decide Q → Decide (P × Q)
    combine (no f) _ = no λ h → f (fst h)
    combine (yes _) (no g) = no λ h → g (snd h)
    combine (yes x) (yes y) = yes (x , y)

    every : ∀ {A} (P : A → Set) → (∀ x → Decide (P x)) →
            (xs : List A) → Decide (All P xs)
    every P test [] = yes λ ()
    every P test (x ∷ xs) with test x
    ... | no f = no λ h → f (h here)
    ... | yes px with every P test xs
    ...   | no f = no λ h → f (λ i → h (later i))
    ...   | yes tail = yes λ { here → px ; (later i) → tail i }

    data Choice (P : Question → Set) (ks : List Question) : Set where
      choose : ∀ k → k ∈ ks → P k → Choice P ks

    some : ∀ (P : Question → Set) → (∀ k → Decide (P k)) →
           (ks : List Question) → Decide (Choice P ks)
    some P test [] = no λ { (choose _ () _) }
    some P test (k ∷ ks) with test k
    ... | yes h = yes (choose k here h)
    ... | no f with some P test ks
    ...   | yes (choose j i h) = yes (choose j (later i) h)
    ...   | no g = no λ where
        (choose _ here h) → f h
        (choose j (later i) h) → g (choose j i h)

    search : ∀ n (Live : Pair → Set) → (∀ p → Decide (Live p)) →
             Decide (Solves n Live)
    search n Live test with every (λ p → Live p → ⊥) inactive required
      where
      inactive : ∀ p → Decide (Live p → ⊥)
      inactive p with test p
      ... | yes h = no λ f → f h
      ... | no f = yes f
    ... | yes clear = yes (solved stop λ i h _ → clear i h)
    search zero Live test | no pending = no λ where
      (solved stop ok) → pending (λ i h → ok i h end)
    search (suc n) Live test | no pending = decideRoot (some Branches try keys)
      where
      remaining : Question → Answer → Pair → Set
      remaining k a p = Live p × Agree k a p

      Branches : Question → Set
      Branches k = ∀ a → Solves n (remaining k a)

      try : ∀ k → Decide (Branches k)
      try k with every (λ a → Solves n (remaining k a))
        (λ a → search n (remaining k a) λ p →
          combine (test p) (combine (equal (observe k (fst p)) a)
                                    (equal (observe k (snd p)) a))) answers
      ... | yes all = yes λ a → all (complete a)
      ... | no f = no λ children → f (λ {a} _ → children a)

      decideRoot : Decide (Choice Branches keys) → Decide (Solves (suc n) Live)
      decideRoot (yes (choose k i children)) =
        yes (solved (ask k i (λ a → tree (children a))) λ where
          j h (follow a eq rest) → separates (children a) j (h , eq) rest)
      decideRoot (no none) = no λ where
        (solved stop ok) → pending (λ i h → ok i h end)
        (solved (ask k i next) ok) → none (choose k i λ a →
          solved (next a) λ { j (h , eq) rest → ok j h (follow a eq rest) })

  decideDepth : ∀ budget → Decide (Solution budget)
  decideDepth budget = search budget (λ _ → ⊤) (λ _ → yes tt)

module AdaptiveFork where
  open import Agda.Builtin.Bool using (Bool; true; false)
  open import Base using (b; c)
  open MixedRecipients using (Origin)
  open Separation using (Decide; yes; no)

  data Key : Set where firstB bothB firstCsecondB : Key

  answer : Key → Origin → Bool
  answer firstB (b , _) = true
  answer bothB (b , b) = true
  answer firstCsecondB (c , b) = true
  answer _ _ = false

  bb bc cb cc : Origin
  bb = b , b
  bc = b , c
  cb = c , b
  cc = c , c

  row : Origin → Bool × Bool × Bool
  row x = answer firstB x , answer bothB x , answer firstCsecondB x

  bbAnswers : row bb ≡ (true , true , false)
  bbAnswers = refl

  bcAnswers : row bc ≡ (true , false , false)
  bcAnswers = refl

  cbAnswers : row cb ≡ (false , false , true)
  cbAnswers = refl

  ccAnswers : row cc ≡ (false , false , false)
  ccAnswers = refl

  equal : ∀ (x y : Bool) → Decide (x ≡ y)
  equal true true = yes refl
  equal false false = yes refl
  equal true false = no λ ()
  equal false true = no λ ()

  module Trial (pairs : List (Origin × Origin)) =
    AdaptiveQuestions (firstB ∷ bothB ∷ firstCsecondB ∷ []) answer pairs
      (false ∷ true ∷ []) (λ { false → here ; true → later here }) equal

  module Full = Trial ((bb , bc) ∷ (bb , cb) ∷ (bb , cc) ∷
                       (bc , cb) ∷ (bc , cc) ∷ (cb , cc) ∷ [])
  module Partial = Trial ((bb , cb) ∷ (cb , bc) ∷ [])
  module Both = Trial ((bb , bc) ∷ (bb , cb) ∷ [])

  succeeds : ∀ {P} → Decide P → Bool
  succeeds (yes _) = true
  succeeds (no _) = false

  oneFails : succeeds (Full.decideDepth 1) ≡ false
  oneFails = refl

  twoSuffice : succeeds (Full.decideDepth 2) ≡ true
  twoSuffice = refl

  partialSuffices : succeeds (Partial.decideDepth 1) ≡ true
  partialSuffices = refl

  -- Asking about z alone would leave bb and cb together.
  bothSuffices : succeeds (Both.decideDepth 1) ≡ true
  bothSuffices = refl

-- Only the listed candidates are admissible. Origins need no equality
-- test, and several candidates may have the same target.
module TargetRecovery {Origin Question Answer Target : Set}
    (candidates : List Origin) (target : Origin → Target)
    (compare : ∀ (u v : Target) → Separation.Decide (u ≡ v))
    (keys : List Question) (observe : Question → Origin → Answer)
    (answers : List Answer) (complete : ∀ a → a ∈ answers)
    (equal : ∀ (a b : Answer) → Separation.Decide (a ≡ b)) where

  open import Agda.Builtin.Maybe using (Maybe; just; nothing)
  open import Base using (_≢_; sym; trans; cong; ⊥-elim)
  open Separation using (Decide; yes; no)

  private
    Pairs = List (Origin × Origin)

    -- Prepend the obligations for x to an already constructed suffix.
    row : Origin → List Origin → Pairs → Pairs
    row x [] ps = ps
    row x (y ∷ ys) ps with compare (target x) (target y)
    ... | yes _ = row x ys ps
    ... | no _ = (x , y) ∷ row x ys ps

    pairs : List Origin → Pairs
    pairs [] = []
    pairs (x ∷ xs) = row x candidates (pairs xs)

    skipRow : ∀ x ys {ps p} → p ∈ ps → p ∈ row x ys ps
    skipRow x [] i = i
    skipRow x (y ∷ ys) i with compare (target x) (target y)
    ... | yes _ = skipRow x ys i
    ... | no _ = later (skipRow x ys i)

    inRow : ∀ x ys ps {y} → y ∈ ys → target x ≢ target y → (x , y) ∈ row x ys ps
    inRow x (y ∷ ys) ps i apart with compare (target x) (target y) | i
    ... | yes eq | here = ⊥-elim (apart eq)
    ... | no _ | here = here
    ... | yes _ | later j = inRow x ys ps j apart
    ... | no _ | later j = later (inRow x ys ps j apart)

    listed : ∀ {xs x y} → x ∈ xs → y ∈ candidates → target x ≢ target y →
             (x , y) ∈ pairs xs
    listed {z ∷ zs} here j = inRow z candidates (pairs zs) j
    listed {z ∷ zs} (later i) j apart = skipRow z candidates (listed i j apart)

    validRow : ∀ x ys ps {P : Origin × Origin → Set} →
               (∀ {y} → y ∈ ys → target x ≢ target y → P (x , y)) →
               All P ps → All P (row x ys ps)
    validRow x [] ps f g = g
    validRow x (y ∷ ys) ps f g with compare (target x) (target y)
    ... | yes _ = validRow x ys ps (λ i → f (later i)) g
    ... | no apart = λ where
      here → f here apart
      (later i) → validRow x ys ps (λ j → f (later j)) g i

    valid : ∀ xs {P : Origin × Origin → Set} →
            (∀ {x y} → x ∈ xs → y ∈ candidates → target x ≢ target y → P (x , y)) →
            All P (pairs xs)
    valid [] f ()
    valid (x ∷ xs) f = validRow x candidates (pairs xs) (f here)
      (valid xs (λ i → f (later i)))

  module Trial = AdaptiveQuestions keys observe (pairs candidates) answers complete equal
  open Trial

  path : ∀ {n} → Tree n → Origin → List Answer
  path stop x = []
  path (ask k _ next) x = observe k x ∷ path (next (observe k x)) x

  private
    parts : ∀ {a b : Answer} {as bs} → a ∷ as ≡ b ∷ bs → (a ≡ b) × (as ≡ bs)
    parts refl = refl , refl

    together : ∀ {n} (t : Tree n) x y → path t x ≡ path t y → SamePath t (x , y)
    together stop x y eq = end
    together (ask k i next) x y eq with parts eq
    ... | h , rest = follow (observe k x) (refl , sym h)
      (together (next (observe k x)) x y
        (trans rest (cong (λ a → path (next a) y) (sym h))))

    identical : ∀ {n} {t : Tree n} {x y} → SamePath t (x , y) → path t x ≡ path t y
    identical end = refl
    identical (follow a (p , q) rest) rewrite p | q = cong (a ∷_) (identical rest)

    match : ∀ (as bs : List Answer) → Decide (as ≡ bs)
    match [] [] = yes refl
    match [] (_ ∷ _) = no λ ()
    match (_ ∷ _) [] = no λ ()
    match (a ∷ as) (b ∷ bs) with equal a b
    ... | no f = no λ eq → f (Base.fst (parts eq))
    ... | yes refl with match as bs
    ...   | no f = no λ eq → f (Base.snd (parts eq))
    ...   | yes refl = yes refl

  -- The decoder receives just the answers, with no hidden origin or
  -- proof of reachability. Even the empty candidate list is allowed.
  decode : ∀ {n} → Tree n → List Origin → List Answer → Maybe Target
  decode t [] r = nothing
  decode t (x ∷ xs) r with match (path t x) r
  ... | yes _ = just (target x)
  ... | no _ = decode t xs r

  Exact : ∀ {n} → Tree n → (List Answer → Maybe Target) → Set
  Exact t readOut = ∀ {x} → x ∈ candidates → readOut (path t x) ≡ just (target x)

  record RecoveryPlan (n : Nat) : Set where
    constructor plan
    field
      tree : Tree n
      readOut : List Answer → Maybe Target
      exact : Exact tree readOut

  correct : ∀ {n} (s : Solution n) → Exact (Solves.tree s) (decode (Solves.tree s) candidates)
  correct s {x} i = scan candidates (λ j → j) i
    where
    t = Solves.tree s

    agree : ∀ {y} → y ∈ candidates → path t y ≡ path t x → target y ≡ target x
    agree {y} j eq with compare (target y) (target x)
    ... | yes h = h
    ... | no f = ⊥-elim (Solves.separates s (listed j i f) tt (together t y x eq))

    scan : ∀ xs → (∀ {y} → y ∈ xs → y ∈ candidates) → x ∈ xs →
           decode t xs (path t x) ≡ just (target x)
    scan (y ∷ ys) subset j with match (path t y) (path t x)
    ... | yes eq = cong just (agree (subset here) eq)
    ... | no f with j
    ...   | here = ⊥-elim (f refl)
    ...   | later k = scan ys (λ l → subset (later l)) k

  construct : ∀ {n} → Solution n → RecoveryPlan n
  construct s = plan (Solves.tree s) (decode (Solves.tree s) candidates) (correct s)

  necessary : ∀ {n} → RecoveryPlan n → Solution n
  necessary (plan t get exact) = solved t (valid candidates separate)
    where
    inject : ∀ {a b : Target} → just a ≡ just b → a ≡ b
    inject refl = refl

    separate : ∀ {x y} → x ∈ candidates → y ∈ candidates → target x ≢ target y →
               ⊤ → SamePath t (x , y) → ⊥
    separate i j apart _ common = apart (inject
      (trans (sym (exact i)) (trans (cong get (identical common)) (exact j))))

  targetCriterion : ∀ n → (Solution n → RecoveryPlan n) × (RecoveryPlan n → Solution n)
  targetCriterion n = construct , necessary

  decideRecovery : ∀ n → Decide (RecoveryPlan n)
  decideRecovery n with decideDepth n
  ... | yes s = yes (construct s)
  ... | no f = no λ p → f (necessary p)

-- A question specifies its own withdrawal, always relative to the
-- original grants. The observation is certified at the resulting scope.
import GrantSupports
module Withdrawal (Γ remove : GrantSupports.Scope) where
  open import KnowledgeOrder using (Inclusion; Positive)
  open import StatusLaws using (swap; status-opposite)

  remaining : GrantSupports.Scope
  remaining g = Γ g × (remove g → ⊥)

  -- The ambient scope may be larger. Only grants actually used by
  -- this derivation have to belong to Γ and avoid the withdrawal.
  record Surviving (s : Signed) : Set₁ where
    constructor survives
    field
      ambient : GrantSupports.Scope
      derivation : Derive ambient s
      retained : Inclusion (GrantSupports.leaves derivation) remaining

  capture : ∀ {s} → Derive remaining s → Surviving s
  capture d = survives remaining d (GrantSupports.inside d)

  replay : ∀ {s} → Surviving s → Derive remaining s
  replay (survives _ d i) = GrantSupports.rebuild d i

  record Coordinate (s : Signed) (v : Verdict) : Set₁ where
    constructor iff
    field
      sound : Positive v → Surviving s
      complete : Surviving s → Positive v

  signedObservation : ∀ s v → Status remaining s v → Coordinate s v
  signedObservation s supported (d , _) = iff (λ _ → capture d) (λ _ → tt)
  signedObservation s opposed (f , _) = iff (λ ()) (λ w → f (replay w))
  signedObservation s unsettled (f , _) = iff (λ ()) (λ w → f (replay w))
  signedObservation s both (d , _) = iff (λ _ → capture d) (λ _ → tt)

  oppositeObservation : ∀ s v → Status remaining s v → Coordinate (opposite s) (swap v)
  oppositeObservation s v h = signedObservation (opposite s) (swap v) (status-opposite s v h)

-- Restrict the trial to losses D (false) and O (true). Asking whether
-- D survives returns the first bit. The second is the hidden convention.
module TargetExample where
  open import Agda.Builtin.Bool using (Bool; true; false)
  open import Agda.Builtin.Maybe using (Maybe; just; nothing)
  open import Base using (fst; snd)
  open AdaptiveFork using (equal; succeeds)
  open Separation using (Decide; yes; no)

  states = (false , false) ∷ (false , true) ∷ (true , false) ∷ (true , true) ∷ []

  module Test (goal : Bool × Bool → Bool) =
    TargetRecovery states goal equal (tt ∷ []) (λ _ → fst)
      (false ∷ true ∷ []) (λ { false → here ; true → later here }) equal

  module Loss = Test fst
  module Convention = Test snd

  result : ∀ {n} → Decide (Loss.RecoveryPlan n) → List Bool → Maybe Bool
  result (yes p) = Loss.RecoveryPlan.readOut p
  result (no _) = λ _ → nothing

  omissionDecoded : result (Loss.decideRecovery 1) (true ∷ []) ≡ just true
  omissionDecoded = refl

  unreachable : result (Loss.decideRecovery 1) [] ≡ nothing
  unreachable = refl

  noObservation : succeeds (Loss.decideRecovery 0) ≡ false
  noObservation = refl

  hiddenConvention : succeeds (Convention.decideRecovery 1) ≡ false
  hiddenConvention = refl

-- A policy assigns a cost and a common removal to each intervention.
-- It may protect grants or permit only particular combinations.
module BudgetWithdrawal (q : Signed) where
  open import Base using (_≢_; fst; snd; sym; ⊥-elim)
  open import KnowledgeOrder using (Inclusion; Positive; module Semantics)
  open import StatusLaws using (swap)
  open GrantSupports using (Scope; Dec; yes; no; leaf; fork; Member;
    left; right; Minimal; proof; inside; tree; collect)
  open GrantSupports.PrivateSupply using (Extraction; Support; support)

  data Side : Set where
    first second : Side

  other : Side → Side
  other first = second
  other second = first

  data Sign : Set where
    asked contrary : Sign

  literal : Sign → Signed
  literal asked = q
  literal contrary = opposite q

  bit : Sign → Verdict → Set
  bit asked v = Positive v
  bit contrary v = Positive (swap v)

  -- The two bits are independent, including at both and unsettled.
  data Gap (v w : Verdict) : Set where
    forward : ∀ k → bit k v → (bit k w → ⊥) → Gap v w
    backward : ∀ k → bit k w → (bit k v → ⊥) → Gap v w

  gap : ∀ v w → v ≢ w → Gap v w
  gap supported supported f = ⊥-elim (f refl)
  gap supported opposed _ = forward asked tt (λ ())
  gap supported unsettled _ = forward asked tt (λ ())
  gap supported both _ = backward contrary tt (λ ())
  gap opposed supported _ = backward asked tt (λ ())
  gap opposed opposed f = ⊥-elim (f refl)
  gap opposed unsettled _ = forward contrary tt (λ ())
  gap opposed both _ = backward asked tt (λ ())
  gap unsettled supported _ = backward asked tt (λ ())
  gap unsettled opposed _ = backward contrary tt (λ ())
  gap unsettled unsettled f = ⊥-elim (f refl)
  gap unsettled both _ = backward asked tt (λ ())
  gap both supported _ = forward contrary tt (λ ())
  gap both opposed _ = forward asked tt (λ ())
  gap both unsettled _ = forward asked tt (λ ())
  gap both both f = ⊥-elim (f refl)

  module Trial {Action : Set} (allow : Action → Set) (cost : Action → Nat)
      (remove : Action → Scope) (decide : ∀ a g → Dec (remove a g))
      (original : Side → Scope) (answer : Action → Side → Verdict)
      (cert : ∀ a i → Status (Withdrawal.remaining (original i) (remove a)) q (answer a i))
      (extract : ∀ i k → Extraction (original i) (literal k)) where

    module At (a : Action) where
      record Hit (M : Scope) : Set where
        constructor hit
        field
          grant : Grant
          used : M grant
          removed : remove a grant

      -- Search one finite proof, even when its ambient scope is infinite.
      search : ∀ t → Dec (Hit (Member t))
      search (leaf g) with decide a g
      ... | yes r = yes (hit g GrantSupports.here r)
      ... | no f = no λ { (hit _ GrantSupports.here r) → f r }
      search (fork l r) with search l
      ... | yes (hit g p x) = yes (hit g (left p) x)
      ... | no f with search r
      ...   | yes (hit g p x) = yes (hit g (right p) x)
      ...   | no h = no λ { (hit g (left p) x) → f (hit g p x)
                          ; (hit g (right p) x) → h (hit g p x) }

      module Evidence (i : Side) where
        open Withdrawal (original i) (remove a)

        readBit : ∀ k → bit k (answer a i) → Surviving (literal k)
        readBit asked = Coordinate.sound (signedObservation q _ (cert a i))
        readBit contrary = Coordinate.sound (oppositeObservation q _ (cert a i))

        writeBit : ∀ k → Surviving (literal k) → bit k (answer a i)
        writeBit asked = Coordinate.complete (signedObservation q _ (cert a i))
        writeBit contrary = Coordinate.complete (oppositeObservation q _ (cert a i))

      module On (i : Side) (k : Sign) where
        open Withdrawal (original i) (remove a)
        Present : Set
        Present = bit k (answer a i)

        Spared Blocked : Set₁
        Spared = Support remaining (literal k)
        Blocked = (M : Scope) → Inclusion M (original i) → Minimal M (literal k) → Hit M

        open Evidence i

        spare : Present → Spared
        spare p = extract i k {remaining} fst (replay (readBit k p))

        recover : Spared → Present
        recover (support M j m) =
          writeBit k (survives M (proof m) (λ x → j (inside (proof m) x)))

        -- An untouched proof of any proposed minimum would contradict
        -- absence. The search returns an actual common grant.
        block : (Present → ⊥) → Blocked
        block absent M j m with search (tree (Semantics.least collect (proof m)))
        ... | yes (hit g x r) = hit g (inside (proof m) x) r
        ... | no f with absent (writeBit k (survives M (proof m)
                         (λ x → j (inside (proof m) x) , λ r → f (hit _ x r))))
        ...   | ()

        -- Conversely, extraction shrinks a putative surviving proof
        -- to a minimum, which the withdrawal must both hit and spare.
        exclude : Blocked → Present → ⊥
        exclude all p with spare p
        ... | support M j m with all M (λ x → fst (j x)) m
        ...   | hit g x r = snd (j x) r

      record Cut : Set₁ where
        constructor cut
        field
          side : Side
          sign : Sign
          spared : On.Spared side sign
          blocked : On.Blocked (other side) sign

      Different : Set
      Different = answer a first ≢ answer a second

      separate : Different → Cut
      separate d with gap _ _ d
      ... | forward k p f = cut first k (On.spare first k p) (On.block second k f)
      ... | backward k p f = cut second k (On.spare second k p) (On.block first k f)

      carry : ∀ k {v w} → v ≡ w → bit k v → bit k w
      carry _ refl x = x

      distinguish : Cut → Different
      distinguish (cut first k s b) eq =
        On.exclude second k b (carry k eq (On.recover first k s))
      distinguish (cut second k s b) eq =
        On.exclude first k b (carry k (sym eq) (On.recover second k s))

    record Within {ℓ} (n : Nat) (P : Action → Set ℓ) : Set ℓ where
      constructor use
      field
        action : Action
        permitted : allow action
        affordable : cost action ≤ n
        evidence : P action

    record Criterion (n : Nat) : Set₁ where
      field
        necessary : Within n At.Different → Within n At.Cut
        sufficient : Within n At.Cut → Within n At.Different

    withdrawalCriterion : ∀ n → Criterion n
    Criterion.necessary (withdrawalCriterion n) (use a ok bound d) =
      use a ok bound (At.separate a d)
    Criterion.sufficient (withdrawalCriterion n) (use a ok bound c) =
      use a ok bound (At.distinguish a c)
