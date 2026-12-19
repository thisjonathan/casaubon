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

-- Exact image of split, including sources with repeated participants.
data Shape : Set where unary binary : Shape

shape : {P : Set} → Source P → Shape
shape (single _) = unary
shape (joint _ _) = binary

splitShape : {P Q : Set} (s : Source (P × Q)) →
             shape (fst (split s)) ≡ shape (snd (split s))
splitShape (single p) = refl
splitShape (joint p q) = refl

record Preimage {P Q : Set} (x : Source P) (y : Source Q) : Set where
  constructor preimage
  field
    term : Source (P × Q)
    projects : split term ≡ (x , y)

rebuild : {P Q : Set} (x : Source P) (y : Source Q) →
          shape x ≡ shape y → Preimage x y
rebuild (single x) (single y) _ = preimage (single (x , y)) refl
rebuild (joint x x′) (joint y y′) _ = preimage (joint (x , y) (x′ , y′)) refl
rebuild (single _) (joint _ _) ()
rebuild (joint _ _) (single _) ()

-- Expose both coordinates of each slot before eliminating the equality.
splitInjective : {P Q : Set} (s t : Source (P × Q)) →
                 split s ≡ split t → s ≡ t
splitInjective (single (x , y)) (single (u , v)) refl = refl
splitInjective (single _) (joint _ _) ()
splitInjective (joint _ _) (single _) ()
splitInjective (joint (x , y) (x′ , y′)) (joint (u , v) (u′ , v′)) refl = refl

preimageTermUnique : {P Q : Set} {x : Source P} {y : Source Q}
                     (u v : Preimage x y) → Preimage.term u ≡ Preimage.term v
preimageTermUnique u v =
  splitInjective (Preimage.term u) (Preimage.term v)
    (trans (Preimage.projects u) (sym (Preimage.projects v)))

-- Each projection recovers its own constructor and ordered participants.
mixedLeft : run (π₁ {A = view sole} {B = view jointPrinciple}) principle mixed ≡ single a
mixedLeft = refl

mixedRight : run (π₂ {A = view sole} {B = view jointPrinciple}) principle mixed ≡ joint a b
mixedRight = refl

-- Either constructor graph would give a single term over paired people.
noSingleRow : (t : (i : Two) → D both (at isSingle i)) →
              Fact both isSingle t → t right ≢ mixed
noSingleRow t (p , q) eq =
  noMixedTerm a a b (single (t left)) (trans (pair≡ p q) eq)

noJointRow : (t : (i : Three) → D both (at isJoint i)) →
             Fact both isJoint t → t c ≢ mixed
noJointRow t (p , q) eq =
  noMixedTerm a a b (joint (t a) (t b)) (trans (pair≡ p q) eq)
