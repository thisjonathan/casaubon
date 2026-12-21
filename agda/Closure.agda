{-# OPTIONS --safe --without-K #-}
module Closure where

open import Base using (_≡_; refl; ⊥; ⊥-elim; _×_; _,_; fst; snd)
open import Agda.Builtin.List using (List; []; _∷_)

infix 4 _∈_
data _∈_ {A : Set} (a : A) : List A → Set where
  here : ∀ {xs} → a ∈ (a ∷ xs)
  later : ∀ {x xs} → a ∈ xs → a ∈ (x ∷ xs)

-- Signs can be separate atoms. Neither the rules nor the documents
-- need an ordering. Derivations are finite, even in a cyclic program.
module Horn {Doc Atom Rule : Set}
            (grant : Doc → Atom → Set)
            (body : Rule → List Atom) (head : Rule → Atom) where

  Selection = Doc → Set

  data Proof (S : Selection) : Atom → Set where
    read : ∀ {d p} → S d → grant d p → Proof S p
    fire : (r : Rule) → (∀ {p} → p ∈ body r → Proof S p) → Proof S (head r)

  W : Atom → Doc → Set
  W p d = Proof (d ≡_) p

  -- The union of the singleton closures.
  data Solo (S : Selection) (p : Atom) : Set where
    from : ∀ {d} → S d → W p d → Solo S p

  lift : ∀ {S d p} → S d → W p d → Proof S p
  lift s (read refl fact) = read s fact
  lift s (fire r f) = fire r (λ i → lift s (f i))

  pool : ∀ {S p} → Solo S p → Proof S p
  pool (from s proof) = lift s proof

  Additive : Set₁
  Additive = ∀ {S p} → Proof S p → Solo S p

  Included : Atom → Atom → Set
  Included p q = ∀ {d} → W p d → W q d

  data Guard (q : Atom) (xs : List Atom) : Set where
    via : ∀ {p} → p ∈ xs → Included p q → Guard q xs

  Criterion = (r : Rule) → Guard (head r) (body r)

  sufficient : Criterion → Additive
  sufficient guards (read s fact) = from s (read refl fact)
  sufficient guards (fire r f) with guards r
  ... | via i inc with sufficient guards (f i)
  ...   | from s proof = from s (inc proof)

  -- Constructive finite search needs a witness for each failed inclusion.
  data Miss (p q : Atom) : Set where
    example : ∀ {d} → W p d → (W q d → ⊥) → Miss p q

  data Test (p q : Atom) : Set where
    yes : Included p q → Test p q
    no : Miss p q → Test p q

  data Search (q : Atom) (xs : List Atom) : Set where
    found : Guard q xs → Search q xs
    absent : (∀ {p} → p ∈ xs → Miss p q) → Search q xs

  search : ((p q : Atom) → Test p q) → (q : Atom) → (xs : List Atom) → Search q xs
  search test q [] = absent (λ ())
  search test q (p ∷ xs) with test p q
  ... | yes inc = found (via here inc)
  ... | no miss with search test q xs
  ...   | found (via i inc) = found (via (later i) inc)
  ...   | absent rest = absent λ { here → miss ; (later i) → rest i }

  Outside : Atom → Selection
  Outside q d = W q d → ⊥

  supply : ∀ {p q} → Miss p q → Proof (Outside q) p
  supply (example proof fails) = lift fails proof

  refute : ∀ {q} → Solo (Outside q) q → ⊥
  refute (from fails proof) = fails proof

  necessary : ((p q : Atom) → Test p q) → Additive → Criterion
  necessary test additive r with search test (head r) (body r)
  ... | found guard = guard
  ... | absent misses = ⊥-elim (refute (additive (fire r (λ i → supply (misses i)))))

-- For one query with a monotone consequence relation, two extremal
-- tests suffice for arbitrary expressions of document unions and meets.
module Agreement {Doc Grant : Set}
                 (grants : Doc → Grant → Set)
                 (proves : (Grant → Set) → Set)
                 (mono : ∀ {A B} → (∀ g → A g → B g) → proves A → proves B) where
  data _⊎_ (A B : Set) : Set where
    left : A → A ⊎ B
    right : B → A ⊎ B

  W : Doc → Set
  W d = proves (grants d)

  Common : Grant → Set
  Common g = ∀ d → W d → grants d g

  data Outside (g : Grant) : Set where
    supply : (d : Doc) → (W d → ⊥) → grants d g → Outside g

  data Expr : Set where
    none : Expr
    doc : Doc → Expr
    join meet : Expr → Expr → Expr

  eval : Expr → (Doc → Set) → Set
  eval none f = ⊥
  eval (doc d) f = f d
  eval (join x y) f = eval x f ⊎ eval y f
  eval (meet x y) f = eval x f × eval y f

  input : Expr → Grant → Set
  input e g = eval e (λ d → grants d g)

  data Bound (e : Expr) : Set where
    yes : eval e W → (∀ g → Common g → input e g) → Bound e
    no : (eval e W → ⊥) → (∀ g → input e g → Outside g) → Bound e

  bound : (∀ d → W d ⊎ (W d → ⊥)) → (e : Expr) → Bound e
  bound test none = no (λ ()) (λ g ())
  bound test (doc d) with test d
  ... | left w = yes w (λ g all → all d w)
  ... | right n = no n (λ g → supply d n)
  bound test (join x y) with bound test x | bound test y
  ... | yes w f | _ = yes (left w) (λ g a → left (f g a))
  ... | _ | yes w f = yes (right w) (λ g a → right (f g a))
  ... | no m f | no n h = no (λ { (left a) → m a ; (right b) → n b })
                                (λ g → λ { (left a) → f g a ; (right b) → h g b })
  bound test (meet x y) with bound test x | bound test y
  ... | no m f | _ = no (λ w → m (fst w)) (λ g a → f g (fst a))
  ... | _ | no n h = no (λ w → n (snd w)) (λ g a → h g (snd a))
  ... | yes u f | yes v h = yes (u , v) (λ g a → f g a , h g a)

  exact : (∀ d → W d ⊎ (W d → ⊥)) → proves Common → (proves Outside → ⊥)
        → (e : Expr) → (eval e W → proves (input e)) × (proves (input e) → eval e W)
  exact test shared fails e with bound test e
  ... | yes w f = (λ _ → mono f shared) , (λ _ → w)
  ... | no n h = (λ w → ⊥-elim (n w)) , (λ p → ⊥-elim (fails (mono h p)))
