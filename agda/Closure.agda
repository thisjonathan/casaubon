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
