{-# OPTIONS --safe --without-K #-}
module Origins where

open import Base
open import Patterns
open import Trinity

-- The most basic obstruction appears before any theology enters.
-- Mapping the people in a source preserves its constructor.
split : {P Q : Set} → Source (P × Q) → Source P × Source Q
split s = lift fst s , lift snd s

noMixedTerm : {P Q : Set} (x : P) (y z : Q) (s : Source (P × Q)) →
              split s ≢ (single x , joint y z)
noMixedTerm x y z (single p) ()
noMixedTerm x y z (joint p q) ()

-- A two-sort relational view. In each input every source has a shape.
-- We retain the constructor graphs. We do not demand exhaustiveness of
-- these graphs in the COMPARISON model.
data Sorts : Set where person principle : Sorts
data Symbols : Set where isSingle isJoint begets proceedsTo : Symbols
data Two : Set where left right : Two

ports : Symbols → Set
ports isJoint = Three
ports _ = Two

at : (r : Symbols) → ports r → Sorts
at isSingle left = person
at isSingle right = principle
at isJoint a = person
at isJoint b = person
at isJoint c = principle
at begets left = principle
at begets right = person
at proceedsTo left = principle
at proceedsTo right = person

Σ₀ : Signature
Σ₀ = record { Sort = Sorts ; Name = Three ; kind = λ _ → person
            ; Rel = Symbols ; Port = ports ; sortAt = at }

view : Reading → Model Σ₀
D (view d) person = Three
D (view d) principle = Source Three
val (view d) n = n
Fact (view d) isSingle t = single (t left) ≡ t right
Fact (view d) isJoint t = joint (t a) (t b) ≡ t c
Fact (view d) begets t = Table d generation (t left) (t right)
Fact (view d) proceedsTo t = Table d procession (t left) (t right)

both : Model Σ₀
both = view sole ⊗ view jointPrinciple

input : (M : Model Σ₀) → D M principle → (i : Two) → D M (at proceedsTo i)
input M s left = s
input M s right = val M c

ToSpirit : (M : Model Σ₀) → D M principle → Set
ToSpirit M s = Fact M proceedsTo (input M s)

mixed : D both principle
mixed = single a , joint a b

common : ToSpirit both mixed
common = proceeds , together

-- The only common witness cannot be uniformly constructed from persons.
onlyMixed : (s : D both principle) → ToSpirit both s → s ≡ mixed
onlyMixed _ (proceeds , together) = refl

noUniform : (s : Source (D both person)) → ToSpirit both (split s) → ⊥
noUniform s h = noMixedTerm a a b s (onlyMixed (split s) h)

-- The obstruction persists for any candidate common system, even
-- one with many more people. It needs a procession witness, and each
-- projection is required to act on sources by mapping the people in them.
noCommonSource : {P : Set} (f g : P → Three) (s : Source P) →
                 Table sole procession (lift f s) c →
                 Table jointPrinciple procession (lift g s) c → ⊥
noCommonSource f g (single x) _ ()
noCommonSource f g (joint x y) () _
