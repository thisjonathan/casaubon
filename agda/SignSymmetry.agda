{-# OPTIONS --safe --without-K #-}
module SignSymmetry where

open import Base using (⊥; _×_; _,_; fst; snd; _≡_; refl)
open import Agda.Builtin.List using (List; []; _∷_)
open import Councils using (Verdict; supported; opposed; unsettled; both)

data Sign : Set where
  plus minus : Sign

flip : Sign → Sign
flip plus = minus
flip minus = plus

-- The obligations in Councils.Status, abstracted over their evidence.
Answer : Set → Set → Verdict → Set
Answer P Q supported = P × (Q → ⊥)
Answer P Q opposed = (P → ⊥) × Q
Answer P Q unsettled = (P → ⊥) × (Q → ⊥)
Answer P Q both = P × Q

-- Check the correspondence of the four clauses against the generated interface.
agrees : ∀ Γ p v → Councils.Status Γ p v ≡
         Answer (Councils.Derive Γ p) (Councils.Derive Γ (Councils.opposite p)) v
agrees Γ p supported = refl
agrees Γ p opposed = refl
agrees Γ p unsettled = refl
agrees Γ p both = refl

carry : ∀ {P Q R S} → (P → R) → (R → P) → (Q → S) → (S → Q) →
        (v : Verdict) → Answer P Q v → Answer R S v
carry f g h k supported (p , nq) = f p , λ s → nq (k s)
carry f g h k opposed (np , q) = (λ r → np (g r)) , h q
carry f g h k unsettled (np , nq) = (λ r → np (g r)) , λ s → nq (k s)
carry f g h k both (p , q) = f p , h q

module Ground (Sort Pred : Set) (arity : Pred → List Sort) where
  Terms : Set₁
  Terms = Sort → Set

  data Args (T : Terms) : List Sort → Set where
    nil : Args T []
    cons : ∀ {s ss} → T s → Args T ss → Args T (s ∷ ss)

  data Literal (T : Terms) : Set where
    lit : Sign → (p : Pred) → Args T (arity p) → Literal T

  opposite : ∀ {T} → Literal T → Literal T
  opposite (lit b p xs) = lit (flip b) p xs

  Names : Terms → Terms → Set
  Names T U = ∀ s → T s → U s

  args : ∀ {T U ss} → Names T U → Args T ss → Args U ss
  args f nil = nil
  args f (cons x xs) = cons (f _ x) (args f xs)

  rename : ∀ {T U} → Names T U → Literal T → Literal U
  rename f (lit b p xs) = lit b p (args f xs)

  premises : ∀ {T U} → Names T U → List (Literal T) → List (Literal U)
  premises f [] = []
  premises f (p ∷ ps) = rename f p ∷ premises f ps

  record Presentation : Set₁ where
    constructor present
    field
      Term : Terms
      Grant : Literal Term → Set
      Rule : List (Literal Term) → Literal Term → Set
  open Presentation public

  record Map (A B : Presentation) : Set where
    constructor mapping
    field
      name : Names (Term A) (Term B)
      grant : ∀ {p} → Grant A p → Grant B (rename name p)
      rule : ∀ {ps p} → Rule A ps p →
             Rule B (premises name ps) (rename name p)
  open Map public

  mutual
    data Proof (A : Presentation) : Literal (Term A) → Set where
      given : ∀ {p} → Grant A p → Proof A p
      infer : ∀ {ps p} → Rule A ps p → Proofs A ps → Proof A p

    data Proofs (A : Presentation) : List (Literal (Term A)) → Set where
      done : Proofs A []
      more : ∀ {p ps} → Proof A p → Proofs A ps → Proofs A (p ∷ ps)

  module _ {A B : Presentation} (f : Map A B) where
    mutual
      transport : ∀ {p} → Proof A p → Proof B (rename (name f) p)
      transport (given g) = given (grant f g)
      transport (infer r ds) = infer (rule f r) (transportAll ds)

      transportAll : ∀ {ps} → Proofs A ps → Proofs B (premises (name f) ps)
      transportAll done = done
      transportAll (more d ds) = more (transport d) (transportAll ds)

  Status : (A : Presentation) → Literal (Term A) → Verdict → Set
  Status A p = Answer (Proof A p) (Proof A (opposite p))

  -- Reflection at image questions only needs a left inverse.
  module Retract {A B : Presentation} (f : Map A B) (g : Map B A)
                 (left : ∀ s x → name g s (name f s x) ≡ x) where
    backArgs : ∀ {ss} (xs : Args (Term A) ss) →
               args (name g) (args (name f) xs) ≡ xs
    backArgs nil = refl
    backArgs (cons {s} x xs) rewrite left s x | backArgs xs = refl

    reflect : (p : Literal (Term A)) → Proof B (rename (name f) p) → Proof A p
    reflect (lit b p xs) d with transport g d
    ... | e rewrite backArgs xs = e

    preserveStatus : (p : Literal (Term A)) (v : Verdict) →
                     Status A p v → Status B (rename (name f) p) v
    preserveStatus p@(lit _ _ _) =
      carry (transport f) (reflect p) (transport f) (reflect (opposite p))

    reflectStatus : (p : Literal (Term A)) (v : Verdict) →
                    Status B (rename (name f) p) v → Status A p v
    reflectStatus p@(lit _ _ _) =
      carry (reflect p) (transport f) (reflect (opposite p)) (transport f)

  record Iso (A B : Presentation) : Set where
    constructor iso
    field
      to : Map A B
      from : Map B A
      left : ∀ s x → name from s (name to s x) ≡ x
      right : ∀ s y → name to s (name from s y) ≡ y
    module Forward = Retract to from left
    module Reverse = Retract from to right

-- A hypothetical projection of case 07 with one exclusion rule.
module Counts where
  data Sort : Set where axis number : Sort
  data Axis : Set where natural personal : Axis
  data Number : Set where one two : Number
  data Pred : Set where count : Pred
  open Ground Sort Pred (λ _ → axis ∷ number ∷ [])

  T : Terms
  T axis = Axis
  T number = Number

  at : Sign → Axis → Number → Literal T
  at b x n = lit b count (cons x (cons n nil))

  data Grants (x y : Axis) : Literal T → Set where
    first : Grants x y (at plus x two)
    second : Grants x y (at plus y one)

  data Rules (x : Axis) : List (Literal T) → Literal T → Set where
    exclude : Rules x (at plus x two ∷ []) (at minus x one)

  trial : Axis → Axis → Presentation
  trial x y = present T (Grants x y) (Rules x)

  lift : (h : Axis → Axis) → Names T T
  lift h axis = h
  lift h number = λ n → n

  change : (h : Axis → Axis) (x y : Axis) → Map (trial x y) (trial (h x) (h y))
  change h x y = mapping (lift h) (λ { first → first ; second → second })
                                  (λ { exclude → exclude })

  swap : Axis → Axis
  swap natural = personal
  swap personal = natural

  twice : ∀ s x → lift swap s (lift swap s x) ≡ x
  twice axis natural = refl
  twice axis personal = refl
  twice number _ = refl

  exchange : Iso (trial natural personal) (trial personal natural)
  exchange = iso (change swap natural personal) (change swap personal natural) twice twice

  noOne : Proof (trial natural personal) (at plus natural one) → ⊥
  noOne (given ())
  noOne (infer () _)

  before : Status (trial natural personal) (at plus natural one) opposed
  before = noOne , infer exclude (more (given first) done)

  after : Status (trial personal natural) (at plus personal one) opposed
  after = Iso.Forward.preserveStatus exchange (at plus natural one) opposed before

  collapse : Map (trial natural personal) (trial natural natural)
  collapse = change (λ _ → natural) natural personal

  distinct : at plus natural one ≡ at plus personal one → ⊥
  distinct ()

  coalesce : rename (name collapse) (at plus natural one) ≡
             rename (name collapse) (at plus personal one)
  coalesce = refl

  merged : Status (trial natural natural) (at plus natural one) both
  merged = transport collapse (given second) , transport collapse (snd before)

  failsReflection : (Proof (trial natural natural) (at plus natural one) →
                     Proof (trial natural personal) (at plus natural one)) → ⊥
  failsReflection back = noOne (back (fst merged))

module GrantTransitions where
  open Councils

  record Change (s : Signed) (v w : Verdict) : Set₁ where
    constructor change
    field
      source target : Grant → Set
      retain : ∀ {g} → source g → target g
      before : Status source s v
      after : Status target s w

  question = affirm (p-count t-personalwills t-one)
  objection = affirm (p-count t-personalwills t-two)

  -- Only the second optional grant is hypothetical. Its consequence,
  -- the denial of one, is never itself a grant here.
  data Scope (P Q : Set) : Grant → Set where
    council : Scope P Q (book d-681)
    cairo : P → Scope P Q (book d-2014)
    two : Q → Scope P Q (local objection)

  module _ {P Q : Set} where
    private
      recoverOne : Derive (Scope P Q) question → P
      recoverOne (given ())
      recoverOne (from-2014-8 (cairo p)) = p

      recoverTwo : Derive (Scope P Q) (opposite question) → Q
      recoverTwo (given ())
      recoverTwo (rule-personalwillsTwoExcludesOne (given (two q))) = q
      recoverTwo (rule-personalwillsThreeExcludesOne (given ()))

    certify : ∀ v → Answer P Q v → Status (Scope P Q) question v
    certify v rewrite agrees (Scope P Q) question v =
      carry (λ p → from-2014-8 (cairo p)) recoverOne
            (λ q → rule-personalwillsTwoExcludesOne (given (two q))) recoverTwo v

  -- StatusLaws imports this file. All supplies its sign law and the
  -- KnowledgeOrder interface here, keeping the dependency acyclic.
  module Laws
    (_⊑_ : Verdict → Verdict → Set)
    (swap : Verdict → Verdict)
    (Positive : Verdict → Set)
    (bits : ∀ v → Answer (Positive v) (Positive (swap v)) v)
    (coordinates : ∀ {v w} → v ⊑ w →
      (Positive v → Positive w) × (Positive (swap v) → Positive (swap w)))
    (monotone : ∀ {Γ Δ} s v w → (∀ {g} → Γ g → Δ g) →
      Status Γ s v → Status Δ s w → v ⊑ w)
    (reverse : ∀ {Γ} s v → Status Γ s v → Status Γ (opposite s) (swap v))
    where

    necessary : ∀ {s v w} → Change s v w → v ⊑ w
    necessary {s} {v} {w} (change Γ Δ keep a b) =
      monotone {Γ} {Δ} s v w keep a b

    impossible : ∀ {s v w} → (v ⊑ w → ⊥) → Change s v w → ⊥
    impossible reject step = reject (necessary step)

    grants : Verdict → Grant → Set
    grants v = Scope (Positive v) (Positive (swap v))

    realize : ∀ {v w} → v ⊑ w → Change question v w
    realize {v} {w} le =
      change (grants v) (grants w) keep (certify v (bits v)) (certify w (bits w))
      where
      keep : ∀ {g} → grants v g → grants w g
      keep council = council
      keep (cairo p) = cairo (fst (coordinates le) p)
      keep (two q) = two (snd (coordinates le) q)

    oppositeChange : ∀ {s v w} → Change s v w → Change (opposite s) (swap v) (swap w)
    oppositeChange {s} {v} {w} (change Γ Δ keep a b) =
      change Γ Δ keep (reverse s v a) (reverse s w b)
