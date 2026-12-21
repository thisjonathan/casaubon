{-# OPTIONS --safe --without-K #-}
module GrantSupports where

open import Base using (_≡_; refl; _≢_)
open import Councils
open import KnowledgeOrder using (Inclusion; transport; module Semantics)
open Semantics

Scope = Grant → Set

-- Retain occurrences in the tree. Inclusion compares only grant membership.
data Tree : Set where
  leaf : Grant → Tree
  fork : Tree → Tree → Tree

data Member : Tree → Scope where
  here : ∀ {g} → Member (leaf g) g
  left : ∀ {l r g} → Member l g → Member (fork l r) g
  right : ∀ {l r g} → Member r g → Member (fork l r) g

merge : ∀ {l r Γ} → Inclusion (Member l) Γ → Inclusion (Member r) Γ →
        Inclusion (Member (fork l r)) Γ
merge f h (left x) = f x
merge f h (right y) = h y

record Trace (Γ : Scope) (s : Signed) : Set where
  constructor trace
  field
    tree : Tree
    origin : Inclusion (Member tree) Γ
    replay : Derive (Member tree) s
open Trace public

module _ {Γ : Scope} {p s : Signed} where
  unary : (∀ {Δ} → Derive Δ p → Derive Δ s) → Trace Γ p → Trace Γ s
  unary f (trace l i x) = trace l i (f x)

  binary : ∀ {q} → (∀ {Δ} → Derive Δ p → Derive Δ q → Derive Δ s) →
           Trace Γ p → Trace Γ q → Trace Γ s
  binary f (trace l i x) (trace m j y) =
    trace (fork l m) (merge i j) (f (transport left x) (transport right y))

  ternary : ∀ {q r} → (∀ {Δ} → Derive Δ p → Derive Δ q → Derive Δ r → Derive Δ s) →
            Trace Γ p → Trace Γ q → Trace Γ r → Trace Γ s
  ternary f (trace l i x) (trace m j y) (trace n k z) =
    trace (fork l (fork m n)) (merge i (merge j k))
      (f (transport left x) (transport (λ a → right (left a)) y)
                            (transport (λ a → right (right a)) z))

-- least visits each premise, including repeated uses of the same book.
collect : ∀ {Γ} → Model Γ (Trace Γ)
collect (grant {g} access fact) =
  trace (leaf g) (λ { here → access }) (read-fact here fact)
collect (fire (enable-healing p q)) = binary rule-healing p q
collect (fire (enable-birth p q)) = binary rule-birth p q
collect (fire (enable-passion p q)) = binary rule-passion p q
collect (fire (enable-cross p)) = unary rule-cross p
collect (fire (enable-united p q r)) = ternary rule-united p q r
collect (fire (enable-title p q)) = binary rule-title p q
collect (fire (enable-jointfather p)) = unary rule-jointfather p
collect (fire (enable-jointson p)) = unary rule-jointson p
collect (fire (enable-jointnotsole p)) = unary rule-jointnotsole p
collect (fire (enable-solefather p)) = unary rule-solefather p
collect (fire (enable-solenotson p)) = unary rule-solenotson p
collect (fire (enable-solejoint p)) = unary rule-solejoint p
collect (fire (enable-honour p q)) = binary rule-honour p q
collect (fire (enable-essencesOneExcludesTwo p)) = unary rule-essencesOneExcludesTwo p
collect (fire (enable-essencesOneExcludesThree p)) = unary rule-essencesOneExcludesThree p
collect (fire (enable-essencesTwoExcludesOne p)) = unary rule-essencesTwoExcludesOne p
collect (fire (enable-essencesTwoExcludesThree p)) = unary rule-essencesTwoExcludesThree p
collect (fire (enable-essencesThreeExcludesOne p)) = unary rule-essencesThreeExcludesOne p
collect (fire (enable-essencesThreeExcludesTwo p)) = unary rule-essencesThreeExcludesTwo p
collect (fire (enable-hypostasesOneExcludesTwo p)) = unary rule-hypostasesOneExcludesTwo p
collect (fire (enable-hypostasesOneExcludesThree p)) = unary rule-hypostasesOneExcludesThree p
collect (fire (enable-hypostasesTwoExcludesOne p)) = unary rule-hypostasesTwoExcludesOne p
collect (fire (enable-hypostasesTwoExcludesThree p)) = unary rule-hypostasesTwoExcludesThree p
collect (fire (enable-hypostasesThreeExcludesOne p)) = unary rule-hypostasesThreeExcludesOne p
collect (fire (enable-hypostasesThreeExcludesTwo p)) = unary rule-hypostasesThreeExcludesTwo p
collect (fire (enable-subjectsOneExcludesTwo p)) = unary rule-subjectsOneExcludesTwo p
collect (fire (enable-subjectsOneExcludesThree p)) = unary rule-subjectsOneExcludesThree p
collect (fire (enable-subjectsTwoExcludesOne p)) = unary rule-subjectsTwoExcludesOne p
collect (fire (enable-subjectsTwoExcludesThree p)) = unary rule-subjectsTwoExcludesThree p
collect (fire (enable-subjectsThreeExcludesOne p)) = unary rule-subjectsThreeExcludesOne p
collect (fire (enable-subjectsThreeExcludesTwo p)) = unary rule-subjectsThreeExcludesTwo p
collect (fire (enable-naturesOneExcludesTwo p)) = unary rule-naturesOneExcludesTwo p
collect (fire (enable-naturesOneExcludesThree p)) = unary rule-naturesOneExcludesThree p
collect (fire (enable-naturesTwoExcludesOne p)) = unary rule-naturesTwoExcludesOne p
collect (fire (enable-naturesTwoExcludesThree p)) = unary rule-naturesTwoExcludesThree p
collect (fire (enable-naturesThreeExcludesOne p)) = unary rule-naturesThreeExcludesOne p
collect (fire (enable-naturesThreeExcludesTwo p)) = unary rule-naturesThreeExcludesTwo p
collect (fire (enable-naturalwillsOneExcludesTwo p)) = unary rule-naturalwillsOneExcludesTwo p
collect (fire (enable-naturalwillsOneExcludesThree p)) = unary rule-naturalwillsOneExcludesThree p
collect (fire (enable-naturalwillsTwoExcludesOne p)) = unary rule-naturalwillsTwoExcludesOne p
collect (fire (enable-naturalwillsTwoExcludesThree p)) = unary rule-naturalwillsTwoExcludesThree p
collect (fire (enable-naturalwillsThreeExcludesOne p)) = unary rule-naturalwillsThreeExcludesOne p
collect (fire (enable-naturalwillsThreeExcludesTwo p)) = unary rule-naturalwillsThreeExcludesTwo p
collect (fire (enable-personalwillsOneExcludesTwo p)) = unary rule-personalwillsOneExcludesTwo p
collect (fire (enable-personalwillsOneExcludesThree p)) = unary rule-personalwillsOneExcludesThree p
collect (fire (enable-personalwillsTwoExcludesOne p)) = unary rule-personalwillsTwoExcludesOne p
collect (fire (enable-personalwillsTwoExcludesThree p)) = unary rule-personalwillsTwoExcludesThree p
collect (fire (enable-personalwillsThreeExcludesOne p)) = unary rule-personalwillsThreeExcludesOne p
collect (fire (enable-personalwillsThreeExcludesTwo p)) = unary rule-personalwillsThreeExcludesTwo p
collect (fire (enable-operationsOneExcludesTwo p)) = unary rule-operationsOneExcludesTwo p
collect (fire (enable-operationsOneExcludesThree p)) = unary rule-operationsOneExcludesThree p
collect (fire (enable-operationsTwoExcludesOne p)) = unary rule-operationsTwoExcludesOne p
collect (fire (enable-operationsTwoExcludesThree p)) = unary rule-operationsTwoExcludesThree p
collect (fire (enable-operationsThreeExcludesOne p)) = unary rule-operationsThreeExcludesOne p
collect (fire (enable-operationsThreeExcludesTwo p)) = unary rule-operationsThreeExcludesTwo p
collect (fire (enable-principlesOneExcludesTwo p)) = unary rule-principlesOneExcludesTwo p
collect (fire (enable-principlesOneExcludesThree p)) = unary rule-principlesOneExcludesThree p
collect (fire (enable-principlesTwoExcludesOne p)) = unary rule-principlesTwoExcludesOne p
collect (fire (enable-principlesTwoExcludesThree p)) = unary rule-principlesTwoExcludesThree p
collect (fire (enable-principlesThreeExcludesOne p)) = unary rule-principlesThreeExcludesOne p
collect (fire (enable-principlesThreeExcludesTwo p)) = unary rule-principlesThreeExcludesTwo p

leaves : ∀ {Γ s} → Derive Γ s → Scope
leaves d = Member (tree (least collect d))

inside : ∀ {Γ s} (d : Derive Γ s) → Inclusion (leaves d) Γ
inside d = origin (least collect d)

-- The upward closure of realized leaf sets is exactly derivability.
rebuild : ∀ {Γ Δ s} (d : Derive Γ s) → Inclusion (leaves d) Δ → Derive Δ s
rebuild d i = transport i (replay (least collect d))

-- All comparisons are by inclusion in both directions, even for scopes
-- with several witnesses of access to a grant.
record Minimal (Γ : Scope) (s : Signed) : Set₁ where
  constructor minimum
  field
    proof : Derive Γ s
    needed : ∀ {Δ} → Inclusion Δ Γ → Derive Δ s → Inclusion Γ Δ
open Minimal public

-- The realizing proof may have been found in an arbitrarily larger scope.
record MinimalLeaves (Γ : Scope) (s : Signed) : Set₁ where
  constructor realized
  field
    ambient : Scope
    witness : Derive ambient s
    within : Inclusion (leaves witness) Γ
    covers : Inclusion Γ (leaves witness)
    minimalAmong : ∀ {Δ} (d : Derive Δ s) → Inclusion (leaves d) Γ →
                   Inclusion Γ (leaves d)
open MinimalLeaves public

-- Every competing derivation whose leaves fit must use the entire minimum.
exhausts : ∀ {Γ Δ s} → Minimal Γ s → (d : Derive Δ s) →
           Inclusion (leaves d) Γ → Inclusion Γ (leaves d)
exhausts m d i = needed m i (replay (least collect d))

toLeaves : ∀ {Γ s} → Minimal Γ s → MinimalLeaves Γ s
toLeaves {Γ} m = realized Γ d (inside d) (exhausts m d (inside d)) (exhausts m)
  where d = proof m

toPremises : ∀ {Γ s} → MinimalLeaves Γ s → Minimal Γ s
toPremises m = minimum (rebuild (witness m) (within m))
  (λ i d g → inside d (minimalAmong m d (λ h → i (inside d h)) g))

-- Any realization within a minimum gives another presentation of it.
onLeaves : ∀ {Γ Δ s} → Minimal Γ s → (d : Derive Δ s) →
           Inclusion (leaves d) Γ → Minimal (leaves d) s
onLeaves m d i = minimum (replay (least collect d))
  (λ j e x → needed m (λ y → i (j y)) e (i x))

-- All registered rules have premises. Every tree therefore has a first
-- occurrence, which suffices to prove minimality of successful singletons.
first : Tree → Grant
first (leaf g) = g
first (fork l r) = first l

occurs : (t : Tree) → Member t (first t)
occurs (leaf g) = here
occurs (fork l r) = left (occurs l)

singleton : ∀ {g s} → Derive (Member (leaf g)) s → Minimal (Member (leaf g)) s
singleton {g} {s} d = minimum d need
  where
  recover : ∀ {Δ : Scope} {h} → Member (leaf g) h → Δ h → Δ g
  recover here x = x

  need : ∀ {Δ} → Inclusion Δ (Member (leaf g)) → Derive Δ s →
         Inclusion (Member (leaf g)) Δ
  need i e here = recover (i x) x
    where x = inside e (occurs (tree (least collect e)))

module Passion where
  event = affirm (p-suffered t-word t-human)
  Cyril = Member (leaf (book d-Cyril12))

  direct viaCross : Derive Cyril event
  direct = from-Cyril12-1 here
  viaCross = rule-cross (from-Cyril12-2 here)

  distinct : direct ≢ viaCross
  distinct ()

  shared : Inclusion (leaves direct) (leaves viaCross) ×
           Inclusion (leaves viaCross) (leaves direct)
  shared = (λ x → x) , (λ x → x)

  cyrilMinimum : MinimalLeaves Cyril event
  cyrilMinimum = toLeaves (singleton direct)

  Ephesus = leaf (book d-431)
  alone : Derive (Member Ephesus) event
  alone = rule-passion (from-431-1 here) (from-431-7 here)

  contracted : tree (least collect alone) ≡ fork Ephesus Ephesus
  contracted = refl

  oneBook : Minimal (leaves alone) event
  oneBook = onLeaves (singleton alone) alone (inside alone)

  Pair = Member (fork (leaf (book d-451)) Ephesus)
  mixed : Derive Pair event
  mixed = rule-passion (from-451-4 (left here)) (from-431-7 (right here))

  redundant : MinimalLeaves (leaves mixed) event → ⊥
  redundant m = impossible (needed (toPremises m) right alone (left here))
    where
    impossible : Member Ephesus (book d-451) → ⊥
    impossible ()

  -- Unbundle the two premises of passion. Each can now be withdrawn
  -- independently. Invert after transport to retain the original access.
  identity = affirm (p-sameperson t-child t-word)
  suffering = affirm (p-suffered t-child t-human)

  data Parts (Δ : Scope) : Scope where
    same : Δ (local identity) → Parts Δ (local identity)
    child : Δ (local suffering) → Parts Δ (local suffering)

  invert : ∀ {Δ} → Derive (Parts Δ) event → Δ (local identity) × Δ (local suffering)
  invert (rule-cross (given ()))
  invert (rule-cross (from-Cyril12-2 ()))
  invert (rule-cross (from-Leo28-1 ()))
  invert (rule-cross (from-553-14 ()))
  invert (rule-passion (given (same x)) (given (child y))) = x , y

  Separate = Member (fork (leaf (local identity)) (leaf (local suffering)))

  retain : ∀ {Δ} → Inclusion Δ Separate → Inclusion Δ (Parts Δ)
  retain i x with i x
  ... | left here = same x
  ... | right here = child x

  bothNeeded : ∀ {Δ} → Inclusion Δ Separate → Derive Δ event → Inclusion Separate Δ
  bothNeeded i d with invert (transport (retain i) d)
  ... | x , y = λ { (left here) → x ; (right here) → y }

  twoGrants : MinimalLeaves Separate event
  twoGrants = toLeaves (minimum (rule-passion (given (left here)) (given (right here)))
                               bothNeeded)
