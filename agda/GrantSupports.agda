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

-- A schedule may repeat grants. A deletion excludes every occurrence.
open import Agda.Builtin.List using (List; []; _∷_)
open import Base using (⊥-elim; fst; snd)

data Dec (A : Set) : Set where
  yes : A → Dec A
  no : (A → ⊥) → Dec A

data In : List Grant → Scope where
  head : ∀ {g xs} → In (g ∷ xs) g
  tail : ∀ {g h xs} → In xs g → In (h ∷ xs) g

_++_ : List Grant → List Grant → List Grant
[] ++ ys = ys
(g ∷ xs) ++ ys = g ∷ (xs ++ ys)

record Enumeration (Γ : Scope) : Set where
  constructor enum
  field
    items : List Grant
    listIn : Inclusion (In items) Γ
    listed : Inclusion Γ (In items)
open Enumeration public

enumerate : (t : Tree) → Enumeration (Member t)
enumerate (leaf g) = enum (g ∷ []) (λ { head → here }) (λ { here → head })
enumerate (fork l r) with enumerate l | enumerate r
... | enum xs f i | enum ys h j = enum (xs ++ ys) (join xs f)
    (merge (λ x → front (i x)) (λ y → back xs (j y)))
  where
  join : (zs : List Grant) → Inclusion (In zs) (Member l) →
         Inclusion (In (zs ++ ys)) (Member (fork l r))
  join [] k x = right (h x)
  join (_ ∷ zs) k head = left (k head)
  join (_ ∷ zs) k (tail x) = join zs (λ y → k (tail y)) x

  front : ∀ {zs g} → In zs g → In (zs ++ ys) g
  front head = head
  front (tail x) = tail (front x)

  back : (zs : List Grant) → Inclusion (In ys) (In (zs ++ ys))
  back [] x = x
  back (_ ∷ zs) x = tail (back zs x)

module Deletion (equal : (g h : Grant) → Dec (g ≡ h))
                (s : Signed) (decide : (xs : List Grant) → Dec (Derive (In xs) s)) where

  lookup : (xs : List Grant) (g : Grant) → Dec (In xs g)
  lookup [] g = no λ ()
  lookup (h ∷ xs) g with equal h g
  ... | yes refl = yes head
  ... | no apart with lookup xs g
  ...   | yes x = yes (tail x)
  ...   | no absent = no λ { head → apart refl ; (tail x) → absent x }

  record Cut (g : Grant) (xs : List Grant) : Set where
    constructor cut
    field
      rest : List Grant
      subset : Inclusion (In rest) (In xs)
      gone : In rest g → ⊥
      spare : ∀ {h} → In xs h → h ≢ g → In rest h

  erase : (g : Grant) (xs : List Grant) → Cut g xs
  erase g [] = cut [] (λ ()) (λ ()) (λ ())
  erase g (h ∷ xs) with erase g xs | equal h g
  ... | cut ys i out keep | yes refl =
    cut ys (λ x → tail (i x)) out
      (λ { head ne → ⊥-elim (ne refl) ; (tail x) ne → keep x ne })
  ... | cut ys i out keep | no ne =
    cut (h ∷ ys) (λ { head → head ; (tail x) → tail (i x) })
      (λ { head → ne refl ; (tail x) → out x })
      (λ { head _ → head ; (tail x) p → tail (keep x p) })

  Failed : Scope → Grant → Set
  Failed Γ g = Derive (λ h → Γ h × (h ≢ g)) s → ⊥

  staysFailed : ∀ {Γ Δ g} → Inclusion Δ Γ → Failed Γ g → Failed Δ g
  staysFailed i reject d = reject (transport (λ x → i (fst x) , snd x) d)

  -- Decide membership in the competitor's finite trace, never in Δ.
  indispensable : ∀ {Γ Δ g} → Failed Γ g → Inclusion Δ Γ → Derive Δ s → Δ g
  indispensable {Γ} {Δ} {g} reject i d with enumerate (tree (least collect d))
  ... | enum xs f j with lookup xs g
  ...   | yes x = inside d (f x)
  ...   | no absent = ⊥-elim (reject (rebuild d lift))
    where
    lift : Inclusion (leaves d) (λ h → Γ h × (h ≢ g))
    lift x = i (inside d x) , (λ { refl → absent (j x) })

  record Pass (xs order : List Grant) : Set where
    constructor done
    field
      final : List Grant
      shrinks : Inclusion (In final) (In xs)
      derivation : Derive (In final) s
      tested : ∀ {g} → In order g → In final g → Failed (In final) g
  open Pass public

  sweep : (order xs : List Grant) → Derive (In xs) s → Pass xs order
  sweep [] xs d = done xs (λ x → x) d (λ ())
  sweep (g ∷ order) xs d with erase g xs
  ... | cut ys i out keep with decide ys
  ...   | yes e = success (sweep order ys e)
    where
    success : Pass ys order → Pass xs (g ∷ order)
    success (done zs j p t) = done zs (λ x → i (j x)) p
      (λ { head x → ⊥-elim (out (j x)) ; (tail u) → t u })
  ...   | no reject = failure (sweep order xs d)
    where
    failed : Failed (In xs) g
    failed p = reject (transport (λ x → keep (fst x) (snd x)) p)

    failure : Pass xs order → Pass xs (g ∷ order)
    failure (done zs j p t) = done zs j p
      (λ { head _ → staysFailed j failed ; (tail u) → t u })

  extract : ∀ {xs order} (p : Pass xs order) → Inclusion (In xs) (In order) →
            Minimal (In (final p)) s
  extract p cover = minimum (derivation p) λ i d x →
    indispensable (tested p (cover (shrinks p x)) x) i d

  fromProof : ∀ {Γ} (d : Derive Γ s) →
              let a = enumerate (tree (least collect d))
                  p = sweep (items a) (items a) (rebuild d (listed a))
              in Minimal (In (final p)) s
  fromProof d = extract (sweep (items a) (items a) (rebuild d (listed a))) (λ x → x)
    where a = enumerate (tree (least collect d))

  -- Split is a stable partition of the original occurrences. Concatenating
  -- the two outputs changes only the order in which grants are tested.
  data Split (M : Scope) : List Grant → List Grant → List Grant → Set where
    empty : Split M [] [] []
    outside : ∀ {g xs os is} → (M g → ⊥) → Split M xs os is →
              Split M (g ∷ xs) (g ∷ os) is
    target : ∀ {g xs os is} → M g → Split M xs os is →
             Split M (g ∷ xs) os (g ∷ is)

  record Partition (M : Scope) (xs : List Grant) : Set where
    constructor parts
    field
      before after : List Grant
      split : Split M xs before after
  open Partition public

  -- A minimum is decidable via its own proof, even if presented abstractly.
  membership : ∀ {M} → Minimal M s → (g : Grant) → Dec (M g)
  membership m g with enumerate (tree (least collect (proof m)))
  ... | enum xs f j with lookup xs g
  ...   | yes x = yes (inside (proof m) (f x))
  ...   | no absent = no λ x → absent (j (covers (toLeaves m) x))

  partition : ∀ {M} → Minimal M s → (xs : List Grant) → Partition M xs
  partition m [] = parts [] [] empty
  partition m (g ∷ xs) with partition m xs | membership m g
  ... | parts os is p | no absent = parts (g ∷ os) is (outside absent p)
  ... | parts os is p | yes x = parts os (g ∷ is) (target x p)

  disjoint : ∀ {M xs os is g} → Split M xs os is → In os g → M g → ⊥
  disjoint (outside absent p) head = absent
  disjoint (outside absent p) (tail x) = disjoint p x
  disjoint (target x p) y = disjoint p y

  remaining : ∀ {M xs os is g} → Split M xs os is → In xs g → (In os g → ⊥) → M g
  remaining (outside absent p) head out = ⊥-elim (out head)
  remaining (outside absent p) (tail x) out = remaining p x (λ y → out (tail y))
  remaining (target x p) head out = x
  remaining (target x p) (tail y) out = remaining p y out

  -- Any sufficient target survives the outside prefix. Once the current
  -- pool lies inside it, *any* suffix still finishes inside it.
  prefix : ∀ {M xs} (os is : List Grant) (d : Derive (In xs) s) →
           Derive M s → Inclusion M (In xs) →
           (∀ {g} → In os g → M g → ⊥) →
           (∀ {g} → In xs g → (In os g → ⊥) → M g) →
           Inclusion (In (final (sweep (os ++ is) xs d))) M
  prefix {xs = xs} [] is d e i apart rest x = rest (shrinks (sweep is xs d) x) (λ ())
  prefix {M} {xs} (g ∷ os) is d e i apart rest with erase g xs
  ... | cut ys j out keep with decide ys
  ...   | no reject = ⊥-elim (reject (transport save e))
    where
    save : Inclusion M (In ys)
    save x = keep (i x) (λ { refl → apart head x })
  ...   | yes p = prefix os is p e save (λ x → apart (tail x)) fewer
    where
    save : Inclusion M (In ys)
    save x = keep (i x) (λ { refl → apart head x })

    fewer : ∀ {h} → In ys h → (In os h → ⊥) → M h
    fewer x absent = rest (j x) (λ { head → out x ; (tail y) → absent y })

  record Realizes {xs : List Grant} (d : Derive (In xs) s) (M : Scope) : Set where
    constructor realizes
    field
      plan : Partition M xs
    result = sweep (before plan ++ after plan) xs d
    field
      below : Inclusion (In (final result)) M
      above : Inclusion M (In (final result))

  orderComplete : ∀ {xs M} (d : Derive (In xs) s) → Minimal M s →
                  Inclusion M (In xs) → Realizes d M
  orderComplete {xs} d m i with partition m xs
  ... | parts os is p = realizes (parts os is p) sub
      (needed m sub (derivation (sweep (os ++ is) xs d)))
    where
    sub = prefix os is d (proof m) i (disjoint p) (remaining p)

  onProof : ∀ {Γ M} (d : Derive Γ s) → Minimal M s → Inclusion M (leaves d) →
            Realizes (rebuild d (listed (enumerate (tree (least collect d))))) M
  onProof d m i = orderComplete (rebuild d (listed a)) m (λ x → listed a (i x))
    where a = enumerate (tree (least collect d))

module MarianTitle where
  open import Conversation using (birth; identity; deity; title)
  import Pooling
  open Pooling.TitleObservations using (module Bookless; childBorn; sameChild; divine)
  open Pooling.WordBirthObservations using (wordBirth)
  open import KnowledgeOrder using (module Example)

  data Route : Set where
    explicit named identified : Route

  data Basis : Route → Scope where
    assent : Basis explicit (local title)
    word   : Basis named (local wordBirth)
    godW   : Basis named (local deity)
    child  : Basis identified (local birth)
    same   : Basis identified (local identity)
    godC   : Basis identified (local deity)

  data Fits (Γ : Scope) : Set where
    fits : (r : Route) → Inclusion (Basis r) Γ → Fits Γ

  witnessFor : (r : Route) → Derive (Basis r) title
  witnessFor explicit = given assent
  witnessFor named = rule-title (given word) (given godW)
  witnessFor identified = rule-title (rule-birth (given same) (given child)) (given godC)

  sufficient : ∀ {Γ} → Fits Γ → Derive Γ title
  sufficient (fits r i) = transport i (witnessFor r)

  BookFree : Scope → Set
  BookFree Γ = ∀ {d} → Γ (book d) → ⊥

  module _ {Γ : Scope} (free : BookFree Γ) where
    open Bookless {Γ} (λ g → ⊥-elim (free g)) renaming (leaf to readLocal)

    byBirth : Derive Γ wordBirth → Γ (local deity) → Fits Γ
    byBirth (given w) d = fits named λ { word → w ; godW → d }
    byBirth (from-553-3 g) _ = ⊥-elim (free g)
    byBirth (from-1994-4 g) _ = ⊥-elim (free g)
    byBirth (rule-birth i b) d = fits identified λ
      { child → readLocal childBorn b ; same → readLocal sameChild i ; godC → d }

    necessary : Derive Γ title → Fits Γ
    necessary (given t) = fits explicit λ { assent → t }
    necessary (from-1994-5 g) = ⊥-elim (free g)
    necessary (from-553-9 g) = ⊥-elim (free g)
    necessary (from-681-6 g) = ⊥-elim (free g)
    necessary (from-Gregory101-5 g) = ⊥-elim (free g)
    necessary (rule-title w d) = byBirth w (readLocal divine d)

    criterion : (Derive Γ title → Fits Γ) × (Fits Γ → Derive Γ title)
    criterion = necessary , sufficient

  -- A competing route inside a basis must be that very route.
  antichain : ∀ {r s} → Inclusion (Basis r) (Basis s) → r ≡ s
  antichain {explicit} i with i assent
  ... | assent = refl
  antichain {named} i with i word
  ... | word = refl
  antichain {identified} i with i child
  ... | child = refl

  localOnly : ∀ {r} → BookFree (Basis r)
  localOnly ()

  minimal : (r : Route) → Minimal (Basis r) title
  minimal r = minimum (witnessFor r) need
    where
    need : ∀ {Δ} → Inclusion Δ (Basis r) → Derive Δ title → Inclusion (Basis r) Δ
    need {Δ} i d with necessary {Δ} (λ g → localOnly (i g)) d
    ... | fits s j with antichain {s} {r} (λ x → i (j x))
    ...   | refl = j

  data Exact (Γ : Scope) : Set where
    exact : (r : Route) → Inclusion (Basis r) Γ → Inclusion Γ (Basis r) → Exact Γ

  classify : ∀ {Γ} → BookFree Γ → Minimal Γ title → Exact Γ
  classify free m with necessary free (proof m)
  ... | fits r i = exact r i (needed m i (witnessFor r))

  Letter = Member (leaf (book d-431))

  letterMinimum : Minimal Letter title
  letterMinimum = singleton (Example.title here)

  noLocal : ∀ {p} → Letter (local p) → ⊥
  noLocal ()

  noLocalRoute : Fits Letter → ⊥
  noLocalRoute (fits explicit i) = noLocal (i assent)
  noLocalRoute (fits named i) = noLocal (i word)
  noLocalRoute (fits identified i) = noLocal (i child)

module PrivateSupply where
  open import Conversation using (Voice; A; B; World; Pool; via; Empty)
  import Pooling
  open Pooling.TitleObservations using (Seen; at)

  -- Ω fixes which units can be selected. Either voice may take any subcontext.
  Supplies : Scope → Signed → Set₁
  Supplies Ω s = ∀ {Γ} → Inclusion (Pool Γ) Ω → Derive (Pool Γ) s → Seen Γ s

  data Single (M : Scope) : Set where
    single : (g : Grant) → M g → Inclusion M (Member (leaf g)) → Single M

  SingleMinima : Scope → Signed → Set₁
  SingleMinima Ω s = ∀ {M} → Inclusion M Ω → Minimal M s → Single M

  halves : Tree → Tree → World
  halves l r A = Member l
  halves l r B = Member r

  data SufficientLeaf (Γ : Scope) (s : Signed) : Set where
    found : (g : Grant) → Γ g → Derive (Member (leaf g)) s → SufficientLeaf Γ s

  -- The proof of s may change at each fork. The original tree shrinks.
  findLeaf : ∀ {Ω Γ s} → Supplies Ω s → Inclusion Γ Ω → Derive Γ s → SufficientLeaf Γ s
  findLeaf {Ω} {Γ} {s} supply i p = descend (tree t) (origin t) (replay t)
    where
    t = least collect p

    descend : (u : Tree) → Inclusion (Member u) Γ → Derive (Member u) s → SufficientLeaf Γ s
    descend (leaf g) j d = found g (j here) d
    descend (fork l r) j d with supply {halves l r}
      (λ { (via A x) → i (j (left x)) ; (via B y) → i (j (right y)) })
      (transport (merge (via A) (via B)) d)
    ... | at A p = descend l (λ x → j (left x)) p
    ... | at B p = descend r (λ y → j (right y)) p

  toSingle : ∀ {Ω s} → Supplies Ω s → SingleMinima Ω s
  toSingle supply i m with findLeaf supply i (proof m)
  ... | found g x d = single g x (needed m (λ { here → x }) d)

  record Support (Γ : Scope) (s : Signed) : Set₁ where
    constructor support
    field
      basis : Scope
      included : Inclusion basis Γ
      minimal : Minimal basis s

  Extraction : Scope → Signed → Set₁
  Extraction Ω s = ∀ {Γ} → Inclusion Γ Ω → Derive Γ s → Support Γ s

  fromSingle : ∀ {Ω s} → Extraction Ω s → SingleMinima Ω s → Supplies Ω s
  fromSingle extractOne singles {Γ} i d with extractOne i d
  ... | support M j m with singles {M} (λ x → i (j x)) m
  ...   | single g x cover with j x
  ...     | via v y = at v (transport (λ { here → y }) (transport cover (proof m)))

  byDeletion : ∀ {Ω s} → (equal : (g h : Grant) → Dec (g ≡ h)) →
               ((xs : List Grant) → Dec (Derive (In xs) s)) → Extraction Ω s
  byDeletion {s = s} equal decide _ d =
    support (In (final p)) (λ x → inside d (listIn a (shrinks p x))) (fromProof d)
    where
    open Deletion equal s decide
    a = enumerate (tree (least collect d))
    p = sweep (items a) (items a) (rebuild d (listed a))

  record Criterion (Ω : Scope) (s : Signed) : Set₁ where
    constructor iff
    field
      forward : Supplies Ω s → SingleMinima Ω s
      backward : SingleMinima Ω s → Supplies Ω s

  criterion : ∀ {Ω s} → Extraction Ω s → Criterion Ω s
  criterion extractOne = iff toSingle (fromSingle extractOne)

  -- Definitionally the same type as EvidenceLattice.ExactBelow.
  -- EvidenceLattice imports this module for Minimal.
  Intersects : Scope → Signed → Set₁
  Intersects Ω s = ∀ {Γ Δ} → Inclusion Γ Ω → Inclusion Δ Ω →
    Derive Γ s × Derive Δ s → Derive (λ g → Γ g × Δ g) s

  record Principal (Ω : Scope) (s : Signed) : Set₁ where
    constructor principal
    field
      key : Grant
      available : Ω key
      enough : Derive (Member (leaf key)) s
      necessary : ∀ {Γ} → Inclusion Γ Ω → Derive Γ s → Γ key

  -- Intersect any successful context with the sufficient singleton.
  -- Minimality of a singleton follows from nonempty proofs alone.
  toPrincipal : ∀ {Ω s} → Derive Ω s → Supplies Ω s → Intersects Ω s → Principal Ω s
  toPrincipal p supply meet with findLeaf supply (λ x → x) p
  ... | found g x d = principal g x d λ i e →
    snd (needed (singleton d) fst (meet (λ { here → x }) i (d , e)) here)

  principalSupplies : ∀ {Ω s} → Principal Ω s → Supplies Ω s
  principalSupplies (principal g _ d need) i p with need i p
  ... | via v x = at v (transport (λ { here → x }) d)

  principalIntersects : ∀ {Ω s} → Principal Ω s → Intersects Ω s
  principalIntersects (principal g _ d need) i j (p , q) =
    transport (λ { here → need i p , need j q }) d

  module Unreachable {Ω s} (absent : Derive Ω s → ⊥) where
    vacuous : Supplies Ω s
    vacuous i d = ⊥-elim (absent (transport i d))

    noMinimum : ∀ {M} → Inclusion M Ω → Minimal M s → ⊥
    noMinimum i m = absent (transport i (proof m))

    vacuousIntersection : Intersects Ω s
    vacuousIntersection i _ (p , _) = ⊥-elim (absent (transport i p))

    noPrincipal : Principal Ω s → ⊥
    noPrincipal (principal g x d _) = absent (transport (λ { here → x }) d)

  open import Conversation using (birth; identity; deity; title)
  open Pooling.WordBirthObservations using (wordBirth)
  open Passion using (event; suffering)

  data Exceptional : Signed → Set where
    healingHead : Exceptional (deny (p-healed t-intellect))
    birthHead   : Exceptional wordBirth
    passionHead : Exceptional event
    unitedHead  : Exceptional (affirm p-united)
    titleHead   : Exceptional title
    honourHead  : Exceptional (affirm (p-honourreaches t-icon t-word))

  liftOne : ∀ {Γ p s} → (∀ {Δ} → Derive Δ p → Derive Δ s) → Seen Γ p → Seen Γ s
  liftOne f (at v d) = at v (f d)

  -- Every unary premise lies outside the six heads. Agda checks this
  -- separately for each rule, including every numerical exclusion.
  Private : World → Signed → Set
  Private Γ s = (Exceptional s → ⊥) → Seen Γ s

  distribute : ∀ {Γ} → Model (Pool Γ) (Private Γ)
  distribute (grant (via v g) fact) _ = at v (read-fact g fact)
  distribute (fire (enable-healing p q)) outside = ⊥-elim (outside healingHead)
  distribute (fire (enable-birth p q)) outside = ⊥-elim (outside birthHead)
  distribute (fire (enable-passion p q)) outside = ⊥-elim (outside passionHead)
  distribute (fire (enable-cross p)) _ = liftOne rule-cross (p (λ ()))
  distribute (fire (enable-united p q r)) outside = ⊥-elim (outside unitedHead)
  distribute (fire (enable-title p q)) outside = ⊥-elim (outside titleHead)
  distribute (fire (enable-jointfather p)) _ = liftOne rule-jointfather (p (λ ()))
  distribute (fire (enable-jointson p)) _ = liftOne rule-jointson (p (λ ()))
  distribute (fire (enable-jointnotsole p)) _ = liftOne rule-jointnotsole (p (λ ()))
  distribute (fire (enable-solefather p)) _ = liftOne rule-solefather (p (λ ()))
  distribute (fire (enable-solenotson p)) _ = liftOne rule-solenotson (p (λ ()))
  distribute (fire (enable-solejoint p)) _ = liftOne rule-solejoint (p (λ ()))
  distribute (fire (enable-honour p q)) outside = ⊥-elim (outside honourHead)
  distribute (fire (enable-essencesOneExcludesTwo p)) _ = liftOne rule-essencesOneExcludesTwo (p (λ ()))
  distribute (fire (enable-essencesOneExcludesThree p)) _ = liftOne rule-essencesOneExcludesThree (p (λ ()))
  distribute (fire (enable-essencesTwoExcludesOne p)) _ = liftOne rule-essencesTwoExcludesOne (p (λ ()))
  distribute (fire (enable-essencesTwoExcludesThree p)) _ = liftOne rule-essencesTwoExcludesThree (p (λ ()))
  distribute (fire (enable-essencesThreeExcludesOne p)) _ = liftOne rule-essencesThreeExcludesOne (p (λ ()))
  distribute (fire (enable-essencesThreeExcludesTwo p)) _ = liftOne rule-essencesThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-hypostasesOneExcludesTwo p)) _ = liftOne rule-hypostasesOneExcludesTwo (p (λ ()))
  distribute (fire (enable-hypostasesOneExcludesThree p)) _ = liftOne rule-hypostasesOneExcludesThree (p (λ ()))
  distribute (fire (enable-hypostasesTwoExcludesOne p)) _ = liftOne rule-hypostasesTwoExcludesOne (p (λ ()))
  distribute (fire (enable-hypostasesTwoExcludesThree p)) _ = liftOne rule-hypostasesTwoExcludesThree (p (λ ()))
  distribute (fire (enable-hypostasesThreeExcludesOne p)) _ = liftOne rule-hypostasesThreeExcludesOne (p (λ ()))
  distribute (fire (enable-hypostasesThreeExcludesTwo p)) _ = liftOne rule-hypostasesThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-subjectsOneExcludesTwo p)) _ = liftOne rule-subjectsOneExcludesTwo (p (λ ()))
  distribute (fire (enable-subjectsOneExcludesThree p)) _ = liftOne rule-subjectsOneExcludesThree (p (λ ()))
  distribute (fire (enable-subjectsTwoExcludesOne p)) _ = liftOne rule-subjectsTwoExcludesOne (p (λ ()))
  distribute (fire (enable-subjectsTwoExcludesThree p)) _ = liftOne rule-subjectsTwoExcludesThree (p (λ ()))
  distribute (fire (enable-subjectsThreeExcludesOne p)) _ = liftOne rule-subjectsThreeExcludesOne (p (λ ()))
  distribute (fire (enable-subjectsThreeExcludesTwo p)) _ = liftOne rule-subjectsThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-naturesOneExcludesTwo p)) _ = liftOne rule-naturesOneExcludesTwo (p (λ ()))
  distribute (fire (enable-naturesOneExcludesThree p)) _ = liftOne rule-naturesOneExcludesThree (p (λ ()))
  distribute (fire (enable-naturesTwoExcludesOne p)) _ = liftOne rule-naturesTwoExcludesOne (p (λ ()))
  distribute (fire (enable-naturesTwoExcludesThree p)) _ = liftOne rule-naturesTwoExcludesThree (p (λ ()))
  distribute (fire (enable-naturesThreeExcludesOne p)) _ = liftOne rule-naturesThreeExcludesOne (p (λ ()))
  distribute (fire (enable-naturesThreeExcludesTwo p)) _ = liftOne rule-naturesThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-naturalwillsOneExcludesTwo p)) _ = liftOne rule-naturalwillsOneExcludesTwo (p (λ ()))
  distribute (fire (enable-naturalwillsOneExcludesThree p)) _ = liftOne rule-naturalwillsOneExcludesThree (p (λ ()))
  distribute (fire (enable-naturalwillsTwoExcludesOne p)) _ = liftOne rule-naturalwillsTwoExcludesOne (p (λ ()))
  distribute (fire (enable-naturalwillsTwoExcludesThree p)) _ = liftOne rule-naturalwillsTwoExcludesThree (p (λ ()))
  distribute (fire (enable-naturalwillsThreeExcludesOne p)) _ = liftOne rule-naturalwillsThreeExcludesOne (p (λ ()))
  distribute (fire (enable-naturalwillsThreeExcludesTwo p)) _ = liftOne rule-naturalwillsThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-personalwillsOneExcludesTwo p)) _ = liftOne rule-personalwillsOneExcludesTwo (p (λ ()))
  distribute (fire (enable-personalwillsOneExcludesThree p)) _ = liftOne rule-personalwillsOneExcludesThree (p (λ ()))
  distribute (fire (enable-personalwillsTwoExcludesOne p)) _ = liftOne rule-personalwillsTwoExcludesOne (p (λ ()))
  distribute (fire (enable-personalwillsTwoExcludesThree p)) _ = liftOne rule-personalwillsTwoExcludesThree (p (λ ()))
  distribute (fire (enable-personalwillsThreeExcludesOne p)) _ = liftOne rule-personalwillsThreeExcludesOne (p (λ ()))
  distribute (fire (enable-personalwillsThreeExcludesTwo p)) _ = liftOne rule-personalwillsThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-operationsOneExcludesTwo p)) _ = liftOne rule-operationsOneExcludesTwo (p (λ ()))
  distribute (fire (enable-operationsOneExcludesThree p)) _ = liftOne rule-operationsOneExcludesThree (p (λ ()))
  distribute (fire (enable-operationsTwoExcludesOne p)) _ = liftOne rule-operationsTwoExcludesOne (p (λ ()))
  distribute (fire (enable-operationsTwoExcludesThree p)) _ = liftOne rule-operationsTwoExcludesThree (p (λ ()))
  distribute (fire (enable-operationsThreeExcludesOne p)) _ = liftOne rule-operationsThreeExcludesOne (p (λ ()))
  distribute (fire (enable-operationsThreeExcludesTwo p)) _ = liftOne rule-operationsThreeExcludesTwo (p (λ ()))
  distribute (fire (enable-principlesOneExcludesTwo p)) _ = liftOne rule-principlesOneExcludesTwo (p (λ ()))
  distribute (fire (enable-principlesOneExcludesThree p)) _ = liftOne rule-principlesOneExcludesThree (p (λ ()))
  distribute (fire (enable-principlesTwoExcludesOne p)) _ = liftOne rule-principlesTwoExcludesOne (p (λ ()))
  distribute (fire (enable-principlesTwoExcludesThree p)) _ = liftOne rule-principlesTwoExcludesThree (p (λ ()))
  distribute (fire (enable-principlesThreeExcludesOne p)) _ = liftOne rule-principlesThreeExcludesOne (p (λ ()))
  distribute (fire (enable-principlesThreeExcludesTwo p)) _ = liftOne rule-principlesThreeExcludesTwo (p (λ ()))

  recover : ∀ {Ω s} → (Exceptional s → ⊥) → Supplies Ω s
  recover outside _ d = least distribute d outside

  -- A single local world witnesses all six failures simultaneously.
  data Local : Scope where
    allow : ∀ {p} → Local (local p)

  data Split : World where
    maxim : Split A (local (affirm (p-requires t-intellect)))
    same : Split A (local identity)
    divine : Split A (local deity)
    union : Split A (local (affirm p-union))
    image : Split A (local (affirm (p-represents t-icon t-word)))
    challenge : Split B (local (deny (p-mind t-word)))
    born : Split B (local birth)
    suffered : Split B (local suffering)
    unmixed : Split B (local (deny p-fusion))
    undivided : Split B (local (deny p-divided))
    venerate : Split B (local (affirm (p-permitted t-veneration t-icon)))

  localSplit : Inclusion (Pool Split) Local
  localSplit {local p} _ = allow
  localSplit {book d} (via _ ())

  joint : ∀ {s} → Exceptional s → Derive (Pool Split) s
  joint healingHead = rule-healing (given (via A maxim)) (given (via B challenge))
  joint birthHead = rule-birth (given (via A same)) (given (via B born))
  joint passionHead = rule-passion (given (via A same)) (given (via B suffered))
  joint unitedHead = rule-united (given (via A union)) (given (via B unmixed))
                                  (given (via B undivided))
  joint titleHead = rule-title (joint birthHead) (given (via A divine))
  joint honourHead = rule-honour (given (via A image)) (given (via B venerate))

  noPrivate : ∀ {s} → Exceptional s → (v : Voice) → Derive (Split v) s → ⊥
  noPrivate healingHead A (rule-healing _ (given ()))
  noPrivate healingHead B (rule-healing (given ()) _)
  noPrivate birthHead A (rule-birth _ (given ()))
  noPrivate birthHead B (rule-birth (given ()) _)
  noPrivate passionHead A (rule-passion _ (given ()))
  noPrivate passionHead B (rule-passion (given ()) _)
  noPrivate passionHead _ (rule-cross (given ()))
  noPrivate unitedHead A (rule-united _ (given ()) _)
  noPrivate unitedHead B (rule-united (given ()) _ _)
  noPrivate titleHead v (rule-title w _) = noPrivate birthHead v w
  noPrivate honourHead A (rule-honour _ (given ()))
  noPrivate honourHead B (rule-honour (given ()) _)

  noOpposite : ∀ {s} → Exceptional s → Derive (Pool Split) (opposite s) → ⊥
  noOpposite healingHead (given (via _ ()))
  noOpposite birthHead (given (via _ ()))
  noOpposite passionHead (given (via _ ()))
  noOpposite unitedHead (given (via _ ()))
  noOpposite titleHead (given (via _ ()))
  noOpposite honourHead (given (via _ ()))

  separate : ∀ {s} → Exceptional s → (v : Voice) → Status (Split v) s unsettled
  separate e v = noPrivate e v , (λ d → noOpposite e (transport (via v) d))

  together : ∀ {s} → Exceptional s → Status (Pool Split) s supported
  together e = joint e , noOpposite e

  failure : ∀ {s} → Exceptional s → Supplies Local s → ⊥
  failure e supply with supply localSplit (joint e)
  ... | at v d = noPrivate e v d

  noGrants : ∀ {Γ s} → (∀ {g} → Γ g → ⊥) → Derive Γ s → ⊥
  noGrants none d = none (inside d (occurs (tree (least collect d))))

  emptyVoice : ∀ s v → Status (Empty v) s unsettled
  emptyVoice s v = noGrants (λ ()) , noGrants (λ ())

  emptyPool : ∀ s → Status (Pool Empty) s unsettled
  emptyPool s = noGrants (λ { (via _ ()) }) , noGrants (λ { (via _ ()) })
