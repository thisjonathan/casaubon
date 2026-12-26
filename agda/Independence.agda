{-# OPTIONS --safe --without-K #-}
module Independence where

open import Base
open import Trinity

-- Keep only one subject and two distinct natures from Chalcedon.
-- Count the different images of the two natural slots of each kind.
-- A quotient here models an identification. No claim is made that these
-- counts exhaust a council's teaching or a historical opponent's position.

data Faculty : Set where volition activity : Faculty
data Count : Set where one two : Count

module At (T : Tri) where
  C : Chr T
  C = twoSlots T

  distinctNatures : divine ≢ human
  distinctNatures ()

  oneSubject : (n : Nature C) → subject C n ≡ who T b
  oneSubject = union C

  -- In this particular C, both families have unit fibres. The tag k
  -- keeps an occurrence of a will distinct in type from an operation.
  Fibre : Faculty → Nature C → Set
  Fibre volition = Will C
  Fibre activity = Operation C

  record Occ (k : Faculty) : Set where
    constructor occ
    field
      tag : Nature C
      value : Fibre k tag
  open Occ

  at : (k : Faculty) → Nature C → Occ k
  at volition n = occ n tt
  at activity n = occ n tt

  -- A section rules out unused elements of the carrier.
  record Quotient (k : Faculty) : Set₁ where
    field
      Carrier : Set
      send : Occ k → Carrier
      pick : Carrier → Occ k
      onto : (x : Carrier) → send (pick x) ≡ x
  open Quotient

  quotient : (k : Faculty) → Count → Quotient k
  quotient k one = record
    { Carrier = ⊤ ; send = λ _ → tt ; pick = λ _ → at k divine
    ; onto = λ _ → refl }
  quotient k two = record
    { Carrier = Occ k ; send = λ x → x ; pick = λ x → x
    ; onto = λ _ → refl }

  Has : ∀ {k} → Count → Quotient k → Set
  Has {k} one Q = send Q (at k divine) ≡ send Q (at k human)
  Has {k} two Q = send Q (at k divine) ≢ send Q (at k human)

  counts : (k : Faculty) (n : Count) → Has n (quotient k n)
  counts k one = refl
  counts volition two eq = distinctNatures (cong tag eq)
  counts activity two eq = distinctNatures (cong tag eq)

  -- An explicit bridge premise. The identity of a natural faculty
  -- determines its nature of origin. One subject alone gives no such map.
  recoverNature : ∀ {k} (Q : Quotient k) (read : Carrier Q → Nature C) →
                  ((n : Nature C) → read (send Q (at k n)) ≡ n) →
                  Has two Q
  recoverNature Q read law eq =
    distinctNatures (trans (sym (law divine)) (trans (cong read eq) (law human)))

  -- Conversely, under the section hypothesis, the two-image condition
  -- lets us read off the nature by choosing any preimage and taking its tag.
  readBack : ∀ {k} (Q : Quotient k) → Has two Q →
             (n : Nature C) → tag (pick Q (send Q (at k n))) ≡ n
  readBack {k} Q different n =
    fromImage k Q different (pick Q (send Q (at k n))) n (onto Q (send Q (at k n)))
    where
      fromImage : (j : Faculty) (A : Quotient j) → Has two A →
                  (s : Occ j) (m : Nature C) → send A s ≡ send A (at j m) →
                  tag s ≡ m
      fromImage j A d (occ divine _) divine _ = refl
      fromImage j A d (occ human _) human _ = refl
      fromImage volition A d (occ divine tt) human p = ⊥-elim (d p)
      fromImage activity A d (occ divine tt) human p = ⊥-elim (d p)
      fromImage volition A d (occ human tt) divine p = ⊥-elim (d (sym p))
      fromImage activity A d (occ human tt) divine p = ⊥-elim (d (sym p))

  -- Both choices vary independently over exactly the same C.
  allFour : (w e : Count) →
            Has w (quotient volition w) × Has e (quotient activity e)
  allFour w e = counts volition w , counts activity e

  -- Only the numerical clause of Constantinople III. Alignment and
  -- non-opposition of the wills would require additional predicates.
  BothDistinct : Count → Count → Set
  BothDistinct w e = Has two (quotient volition w) × Has two (quotient activity e)

  accepted : BothDistinct two two
  accepted = allFour two two

  reject11 : BothDistinct one one → ⊥
  reject11 (w , _) = w (counts volition one)

  reject12 : BothDistinct one two → ⊥
  reject12 (w , _) = w (counts volition one)

  reject21 : BothDistinct two one → ⊥
  reject21 (_ , e) = e (counts activity one)

  module FacultyMap where
    private
      variable
        i j : Faculty
        A : Quotient i
        B : Quotient j

    image : (Q : Quotient i) → Nature C → Carrier Q
    image {i} Q n = send Q (at i n)

    -- Each carrier element is represented by a nature, even when both
    -- natures have the same image. The section chooses one of them.
    origin : (Q : Quotient i) → Carrier Q → Nature C
    origin Q x = tag (pick Q x)

    represents : (Q : Quotient i) (x : Carrier Q) → image Q (origin Q x) ≡ x
    represents {volition} Q x with pick Q x | onto Q x
    ... | occ n tt | p = p
    represents {activity} Q x with pick Q x | onto Q x
    ... | occ n tt | p = p

    -- Prescribing the output on each slot determines it on the whole carrier.
    determinedByImages : {Y : Set} (Q : Quotient i)
      (f : Carrier Q → Y) (values : Nature C → Y) →
      ((n : Nature C) → f (image Q n) ≡ values n) →
      (x : Carrier Q) → f x ≡ values (origin Q x)
    determinedByImages Q f values law x =
      trans (cong f (sym (represents Q x))) (law (origin Q x))

    record Map (A : Quotient i) (B : Quotient j) : Set where
      constructor mapping
      field
        apply : Carrier A → Carrier B
        respects : (n : Nature C) → apply (image A n) ≡ image B n
    open Map

    -- Any such map is already onto, with a specified right inverse.
    split : (f : Map A B) (y : Carrier B) →
            apply f (image A (origin B y)) ≡ y
    split {B = B} f y = trans (respects f (origin B y)) (represents B y)

    preserves : Map A B → Has one A → Has one B
    preserves f p = trans (sym (respects f divine))
                          (trans (cong (apply f) p) (respects f human))

    reflectsTwo : Map A B → Has two B → Has two A
    reflectsTwo f distinct p = distinct (preserves f p)

    -- The only possible ambiguity in choosing an input representative
    -- is the identification of divine and human. This premise resolves it.
    factor : (Has one A → Has one B) → Map A B
    factor {A = A} {B = B} keep =
      mapping (λ x → image B (origin A x))
              (λ n → transport (origin A (image A n)) n (represents A (image A n)))
      where
        transport : (m n : Nature C) → image A m ≡ image A n → image B m ≡ image B n
        transport divine divine _ = refl
        transport human human _ = refl
        transport divine human p = keep p
        transport human divine p = sym (keep (sym p))

    private
      determined : (f : Map A B) (x : Carrier A) →
                   apply f x ≡ image B (origin A x)
      determined {A = A} {B = B} f =
        determinedByImages A (apply f) (image B) (respects f)

    unique : (f g : Map A B) (x : Carrier A) → apply f x ≡ apply g x
    unique f g x = trans (determined f x) (sym (determined g x))

    roundTrip : (f : Map A B) (g : Map B A) (x : Carrier A) →
                apply g (apply f x) ≡ x
    roundTrip f g x = trans (cong (apply g) (determined f x)) (split g x)

    private
      sameCount : (n : Count) → Has n A → Has n B → Map A B
      sameCount one _ q = factor (λ _ → q)
      sameCount two d _ = factor (λ p → ⊥-elim (d p))

      exclusive : (m n : Count) → Has m A → Has n A → m ≡ n
      exclusive one one _ _ = refl
      exclusive one two p d = ⊥-elim (d p)
      exclusive two one d p = ⊥-elim (d p)
      exclusive two two _ _ = refl

    record Canonical {i : Faculty} (Q : Quotient i) : Set where
      constructor canonical
      field
        count : Count
        has : Has count Q

      only : (n : Count) → Has n Q → n ≡ count
      only n p = exclusive {A = Q} n count p has

      forward : Map Q (quotient i count)
      forward = sameCount count has (counts i count)

      backward : Map (quotient i count) Q
      backward = sameCount count (counts i count) has

      backForward : (x : Carrier Q) → apply backward (apply forward x) ≡ x
      backForward = roundTrip forward backward

      forwardBack : (y : Carrier (quotient i count)) →
                    apply forward (apply backward y) ≡ y
      forwardBack = roundTrip backward forward

    -- The section embeds the carrier in the two tags. Compare there.
    classify : (Q : Quotient i) → Canonical Q
    classify Q = compareTags (origin Q d) (origin Q h) refl refl
      where
        d = image Q divine
        h = image Q human

        same : origin Q d ≡ origin Q h → Canonical Q
        same p = canonical one (trans (sym (represents Q d))
                               (trans (cong (image Q) p) (represents Q h)))

        different : origin Q d ≢ origin Q h → Canonical Q
        different neq = canonical two (λ p → neq (cong (origin Q) p))

        compareTags : (m n : Nature C) → origin Q d ≡ m → origin Q h ≡ n → Canonical Q
        compareTags divine divine p q = same (trans p (sym q))
        compareTags human human p q = same (trans p (sym q))
        compareTags divine human p q =
          different (λ e → distinctNatures (trans (sym p) (trans e q)))
        compareTags human divine p q =
          different (λ e → distinctNatures (trans (sym q) (trans (sym e) p)))

    -- Counts are in source, target order. Exchange i and j for the converse.
    CountMap : Faculty → Faculty → Count → Count → Set
    CountMap i j m n = Map (quotient i m) (quotient j n)

    classification : (i j : Faculty) →
      CountMap i j one one × (CountMap i j one two → ⊥) ×
      CountMap i j two one × CountMap i j two two
    classification i j =
      factor (λ _ → counts j one) ,
      (λ f → reflectsTwo f (counts j two) (counts i one)) ,
      factor (λ _ → counts j one) ,
      factor (λ p → ⊥-elim (counts i two p))

  module NatureReader where
    open FacultyMap using (image; origin; determinedByImages)

    Reads : {X : Set} → (Nature C → X) → (X → Nature C) → Set
    Reads q r = (n : Nature C) → r (q n) ≡ n

    canonical : ∀ {k} (Q : Quotient k) → Has two Q → Reads (image Q) (origin Q)
    canonical = readBack

    unique : ∀ {k} (Q : Quotient k) (r s : Carrier Q → Nature C) →
      Reads (image Q) r → Reads (image Q) s → (x : Carrier Q) → r x ≡ s x
    unique Q r s left right x =
      trans (determinedByImages Q r (λ n → n) left x)
            (sym (determinedByImages Q s (λ n → n) right x))

    -- An assignment outside Quotient. Read-back leaves spare unconstrained.
    module Unused where
      data Value : Set where first second spare : Value

      assign : Nature C → Value
      assign divine = first
      assign human = second

      missed : (n : Nature C) → assign n ≢ spare
      missed divine ()
      missed human ()

      extend : Nature C → Value → Nature C
      extend _ first = divine
      extend _ second = human
      extend fallback spare = fallback

      reads : (fallback : Nature C) → Reads assign (extend fallback)
      reads _ divine = refl
      reads _ human = refl

      disagree : extend divine spare ≢ extend human spare
      disagree = distinctNatures

  module VolitionalAgreement (W : Quotient volition) {Y : Set}
                             (output : Carrier W → Y) where
    open FacultyMap using (image; origin; determinedByImages)

    choice : Nature C → Y
    choice n = output (image W n)

    Agrees : Set
    Agrees = choice divine ≡ choice human

    record Factors : Set where
      constructor via
      field
        response : Person T → Y
        law : (n : Nature C) → choice n ≡ response (subject C n)
    open Factors

    -- The section extends the two equations to every will in the carrier.
    common : (f : Factors) (x : Carrier W) → output x ≡ response f (who T b)
    common f x =
      trans (determinedByImages W output (λ n → response f (subject C n)) (law f) x)
            (cong (response f) (oneSubject (origin W x)))

    throughSubject : Factors → Agrees
    throughSubject f = trans (common f (image W divine)) (sym (common f (image W human)))

    -- Only the acting subject is observed. A constant extension suffices.
    fromAgreement : Agrees → Factors
    fromAgreement eq = via (λ _ → choice divine) λ where
      divine → refl
      human → sym eq

module FixedCounts where
  open At (standard sole)

  data Choice : Set where left right : Choice

  W : Quotient volition
  W = quotient volition two

  -- Vary only the human output on the same pair of distinct faculties.
  output : Choice → Occ volition → Choice
  output _ (occ divine tt) = left
  output y (occ human tt) = y

  module Same = VolitionalAgreement W (output left)
  module Different = VolitionalAgreement W (output right)

  disagree : Different.Agrees → ⊥
  disagree ()

  witnesses : BothDistinct two two × Same.Agrees × Same.Factors ×
              (Different.Agrees → ⊥) × (Different.Factors → ⊥)
  witnesses = accepted , refl , Same.fromAgreement refl , disagree ,
              (λ f → disagree (Different.throughSubject f))
