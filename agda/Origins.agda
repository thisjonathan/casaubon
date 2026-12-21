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

module ThreeViews where
  private
    variable
      P Q R : Set

  split₃ : Source (P × Q × R) → Source P × Source Q × Source R
  split₃ s = lift fst s , lift (λ p → fst (snd p)) s , lift (λ p → snd (snd p)) s

  record Preimage₃ {P Q R : Set} (x : Source P) (y : Source Q) (z : Source R) : Set where
    constructor witness
    field
      term : Source (P × Q × R)
      projects : split₃ term ≡ (x , y , z)

  SameShape : Source P → Source Q → Source R → Set
  SameShape x y z = (shape x ≡ shape y) × (shape y ≡ shape z)

  necessary : {x : Source P} {y : Source Q} {z : Source R} →
              Preimage₃ x y z → SameShape x y z
  necessary (witness (single p) refl) = refl , refl
  necessary (witness (joint p q) refl) = refl , refl

  rebuild₃ : (x : Source P) (y : Source Q) (z : Source R) →
             SameShape x y z → Preimage₃ x y z
  rebuild₃ (single x) (single y) (single z) _ = witness (single (x , y , z)) refl
  rebuild₃ (joint x u) (joint y v) (joint z w) _ =
    witness (joint (x , y , z) (u , v , w)) refl
  rebuild₃ (single _) (joint _ _) _ (() , _)
  rebuild₃ (joint _ _) (single _) _ (() , _)
  rebuild₃ (single _) (single _) (joint _ _) (_ , ())
  rebuild₃ (joint _ _) (joint _ _) (single _) (_ , ())

  split₃Injective : (s t : Source (P × Q × R)) → split₃ s ≡ split₃ t → s ≡ t
  split₃Injective (single (x , y , z)) (single (u , v , w)) refl = refl
  split₃Injective (single _) (joint _ _) ()
  split₃Injective (joint _ _) (single _) ()
  split₃Injective (joint (x , y , z) (x′ , y′ , z′))
                  (joint (u , v , w) (u′ , v′ , w′)) refl = refl

  preimage₃TermUnique : {x : Source P} {y : Source Q} {z : Source R}
                        (u v : Preimage₃ x y z) → Preimage₃.term u ≡ Preimage₃.term v
  preimage₃TermUnique u v =
    split₃Injective (Preimage₃.term u) (Preimage₃.term v)
      (trans (Preimage₃.projects u) (sym (Preimage₃.projects v)))

  -- Repeat sole to keep the first pair compatible.
  firstPair : Preimage (single a) (single a)
  firstPair = preimage (single (a , a)) refl

  comparison : Model Σ₀
  comparison = view sole ⊗ view sole ⊗ view jointPrinciple

  processionWitness : ToSpirit comparison (single a , single a , joint a b)
  processionWitness = proceeds , proceeds , together

  thirdObstruction : Preimage₃ (single a) (single a) (joint a b) → ⊥
  thirdObstruction u with snd (necessary u)
  ... | ()

  noUniform₃ : (s : Source (D comparison person)) → ToSpirit comparison (split₃ s) → ⊥
  noUniform₃ s h = thirdObstruction (witness s (forced _ h))
    where
      forced : (t : D comparison principle) → ToSpirit comparison t →
               t ≡ (single a , single a , joint a b)
      forced _ (proceeds , proceeds , together) = refl

-- Only the comparison forgets order. Source and the tables stay ordered.
module UnorderedJoints where
  import Comparisons
  open Comparisons.Disjunction using (Either; inL; inR)

  reverse : {P : Set} → Source P → Source P
  reverse (single x) = single x
  reverse (joint x u) = joint u x

  Matches : {P : Set} → Source P → Source P → Set
  Matches s t = Either (s ≡ t) (reverse s ≡ t)

  module Fibre {P Q : Set} (x u : P) (y v : Q) where
    aligned crossed : Source (P × Q)
    aligned = joint (x , y) (u , v)
    crossed = joint (x , v) (u , y)

    Fits : Source (P × Q) → Set
    Fits t = Matches (joint x u) (fst (split t)) × Matches (joint y v) (snd (split t))

    alignedFits : Fits aligned
    alignedFits = inL refl , inL refl

    crossedFits : Fits crossed
    crossedFits = inL refl , inR refl

    Unique : Set
    Unique = (t : Source (P × Q)) → Fits t → Matches aligned t

    Repetition : Set
    Repetition = Either (x ≡ u) (y ≡ v)

    private
      first : {A : Set} → Source A → A
      first (single p) = p
      first (joint p _) = p

    necessary : Unique → Repetition
    necessary uniqueFit with uniqueFit crossed crossedFits
    ... | inL eq = inR (cong (λ s → snd (first s)) eq)
    ... | inR eq = inL (sym (cong (λ s → fst (first s)) eq))

    -- A repeated coordinate can take the orientation of the other one.
    sufficient : Repetition → Unique
    sufficient _ t (inL p , inL q) = inL (splitInjective aligned t (pair≡ p q))
    sufficient _ t (inR p , inR q) = inR (splitInjective (reverse aligned) t (pair≡ p q))
    sufficient (inL e) t (inR p , inL q) rewrite e = inL (splitInjective _ t (pair≡ p q))
    sufficient (inR e) t (inR p , inL q) rewrite e = inR (splitInjective _ t (pair≡ p q))
    sufficient (inL e) t (inL p , inR q) rewrite e = inR (splitInjective _ t (pair≡ p q))
    sufficient (inR e) t (inL p , inR q) rewrite e = inL (splitInjective _ t (pair≡ p q))

  module Minimal where
    open Fibre left right left right

    obstruction : Fits aligned × Fits crossed × (Matches aligned crossed → ⊥)
    obstruction = alignedFits , crossedFits , λ { (inL ()) ; (inR ()) }
