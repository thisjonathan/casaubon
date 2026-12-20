{-# OPTIONS --safe --without-K #-}
module Separation where

open import Base hiding (a; b; c; ab; ac)
open import Agda.Builtin.List using (List; []; _∷_)

infix 4 _∈_
data _∈_ {A : Set} (x : A) : List A → Set where
  here  : ∀ {xs} → x ∈ (x ∷ xs)
  there : ∀ {y xs} → x ∈ xs → x ∈ (y ∷ xs)

data Decide (P : Set) : Set where
  yes : P → Decide P
  no  : (P → ⊥) → Decide P

module ResilientObservations {Reading Observer Answer : Set}
    (readings : List Reading) (selected : List Observer)
    (observe : Observer → Reading → Answer) where

  record Pair : Set where
    constructor pair
    field
      left right : Reading
      first : left ∈ readings
      second : right ∈ readings
      distinct : left ≢ right
  open Pair

  record Witness (p : Pair) : Set where
    constructor witness
    field
      key : Observer
      chosen : key ∈ selected
      distinguishes : observe key (left p) ≢ observe key (right p)
  open Witness

  Separates : Set
  Separates = (p : Pair) → Witness p

  -- Exclude the key itself, including every repeated occurrence.
  data Survivor (lost : Observer) (p : Pair) : Set where
    remains : (w : Witness p) → key w ≢ lost → Survivor lost p

  Survives : Set
  Survives = (lost : Observer) → lost ∈ selected → (p : Pair) → Survivor lost p

  data Two (p : Pair) : Set where
    two : (a b : Witness p) → key b ≢ key a → Two p

  Twice : Set
  Twice = (p : Pair) → Two p

  data Triple (p : Pair) : Set where
    triple : (a b c : Witness p) →
             key a ≢ key b → key a ≢ key c → key b ≢ key c → Triple p

  -- Two discrepancies must be at the same key, even if it occurs twice.
  Compatible : (Observer → Answer) → Reading → Set
  Compatible copy r = ∀ {i j} → i ∈ selected → j ∈ selected →
    observe i r ≢ copy i → observe j r ≢ copy j → i ≡ j

  -- A match on the right at any witness forces a mismatch on the left.
  -- Hence the right cannot match at two distinct witnesses. With three,
  -- even one match would leave two errors on the right.
  incompatible : (p : Pair) {copy : Observer → Answer} →
                 Compatible copy (left p) → Compatible copy (right p) → Triple p → ⊥
  incompatible p {copy} fitsLeft fitsRight (triple a b c ab ac bc) =
    ab (fitsRight (chosen a) (chosen b)
          (wrong a b c ab ac bc) (wrong b a c (λ e → ab (sym e)) bc ac))
    where
    Match : Witness p → Set
    Match w = observe (key w) (right p) ≡ copy (key w)

    mismatch : (w : Witness p) → Match w → observe (key w) (left p) ≢ copy (key w)
    mismatch w eq h = distinguishes w (trans h (sym eq))

    otherWrong : (x y : Witness p) → key x ≢ key y → Match x → Match y → ⊥
    otherWrong x y apart mx my =
      apart (fitsLeft (chosen x) (chosen y) (mismatch x mx) (mismatch y my))

    wrong : (x y z : Witness p) → key x ≢ key y → key x ≢ key z →
            key y ≢ key z → Match x → ⊥
    wrong x y z xy xz yz mx = yz (fitsRight (chosen y) (chosen z)
      (otherWrong x y xy mx) (otherWrong x z xz mx))

  uniqueReading : ((x y : Reading) → Decide (x ≡ y)) → ((p : Pair) → Triple p) →
                  {copy : Observer → Answer} {x y : Reading} →
                  x ∈ readings → y ∈ readings → Compatible copy x → Compatible copy y → x ≡ y
  uniqueReading equal triples {copy} {x} {y} rx ry fx fy with equal x y
  ... | yes same = same
  ... | no apart = ⊥-elim (incompatible p {copy} fx fy (triples p))
    where p = pair x y rx ry apart

  recover : Separates → Survives → Twice
  recover initial after p with initial p
  ... | a with after (key a) (chosen a) p
  ...   | remains b apart = two a b apart

  initial : Twice → Separates
  initial twice p with twice p
  ... | two a b apart = a

  module Deletion (equal : (x y : Observer) → Decide (x ≡ y)) where
    delete : Twice → Survives
    delete twice lost _ p with twice p
    ... | two a b apart with equal (key a) lost
    ...   | no different = remains a different
    ...   | yes same = remains b (λ eq → apart (trans eq (sym same)))

    classification : ((Separates × Survives) → Twice) ×
                     (Twice → Separates × Survives)
    classification = (λ h → recover (fst h) (snd h)) ,
                     (λ t → initial t , delete t)

    inhabited : (x : Observer) → x ∈ selected → (Survives → Twice) × (Twice → Survives)
    inhabited x member = (λ after → recover (before after) after) , delete
      where
      before : Survives → Separates
      before after p with after x member p
      ... | remains w _ = w

-- A fixed table of separate verdicts for "one will".
module OneWill where
  open import Councils using (Verdict; opposed; unsettled; supported)
  import Councils as C
  open import Conversation using (will; byNature; byPerson)

  data Sense : Set where natural personal : Sense
  data Document : Set where council cairo : Document

  verdict : Document → Sense → Verdict
  verdict _ natural = opposed
  verdict council personal = unsettled
  verdict cairo personal = supported

  data Alone : Document → C.Grant → Set where
    exposition : Alone council (C.book C.d-681)
    statement  : Alone cairo (C.book C.d-2014)

  question : Sense → C.Signed
  question natural = will byNature C.t-one
  question personal = will byPerson C.t-one

  noPersonalDenial : ∀ {d} → C.Derive (Alone d) (C.opposite (question personal)) → C.⊥
  noPersonalDenial (C.given ())
  noPersonalDenial (C.rule-personalwillsTwoExcludesOne (C.given ()))
  noPersonalDenial (C.rule-personalwillsThreeExcludesOne (C.given ()))

  certified : (d : Document) (s : Sense) → C.Status (Alone d) (question s) (verdict d s)
  certified council natural = (λ { (C.given ()) }) ,
    C.rule-naturalwillsTwoExcludesOne (C.from-681-7 exposition)
  certified cairo natural = (λ { (C.given ()) }) ,
    C.rule-naturalwillsTwoExcludesOne (C.from-2014-6 statement)
  certified council personal =
    (λ { (C.given ()) ; (C.from-2014-8 ()) }) , noPersonalDenial
  certified cairo personal = C.from-2014-8 statement , noPersonalDenial

  equal : (x y : Document) → Decide (x ≡ y)
  equal council council = yes refl
  equal council cairo = no (λ ())
  equal cairo council = no (λ ())
  equal cairo cairo = yes refl

  senses = natural ∷ personal ∷ []
  module Both = ResilientObservations senses (council ∷ cairo ∷ []) verdict
  open Both

  witnesses : Twice
  witnesses (pair natural natural _ _ different) = ⊥-elim (different refl)
  witnesses (pair personal personal _ _ different) = ⊥-elim (different refl)
  witnesses (pair natural personal _ _ _) =
    two (witness council here (λ ())) (witness cairo (there here) (λ ())) (λ ())
  witnesses (pair personal natural _ _ _) =
    two (witness council here (λ ())) (witness cairo (there here) (λ ())) (λ ())

  resilient : Survives
  resilient = Deletion.delete equal witnesses

  copied : Document → Verdict
  copied council = opposed
  copied cairo = supported

  Explanation : Sense → Document → Set
  Explanation s error = (s ∈ senses) ×
    ((d : Document) → C.Status (Alone d) (question s) (verdict d s)) ×
    Compatible copied s × (verdict error s ≢ copied error)

  collision : Explanation natural cairo × Explanation personal council
  collision = (here , (λ d → certified d natural) , naturalFits , (λ ())) ,
              (there here , (λ d → certified d personal) , personalFits , (λ ()))
    where
    naturalFits : Compatible copied natural
    naturalFits {council} _ _ wrong _ = ⊥-elim (wrong refl)
    naturalFits {cairo} {council} _ _ _ wrong = ⊥-elim (wrong refl)
    naturalFits {cairo} {cairo} _ _ _ _ = refl

    personalFits : Compatible copied personal
    personalFits {cairo} _ _ wrong _ = ⊥-elim (wrong refl)
    personalFits {council} {cairo} _ _ _ wrong = ⊥-elim (wrong refl)
    personalFits {council} {council} _ _ _ _ = refl

  module Empty = ResilientObservations senses [] verdict

  vacuous : Empty.Survives
  vacuous _ ()

  missing : Empty.Twice → ⊥
  missing twice with twice (Empty.pair natural personal here (there here) (λ ()))
  ... | Empty.two (Empty.witness _ () _) _ _
