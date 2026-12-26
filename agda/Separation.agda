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

  -- The empty cover needs no key, even when Observer itself is empty.
  -- For a nonempty cover we need only recognize its first key.
  data Cover (x y : Reading) : Set where
    none : (∀ {i} → i ∈ selected → observe i x ≢ observe i y → ⊥) → Cover x y
    named : (a b : Observer) → ((i : Observer) → Decide (i ≡ a)) →
            (∀ {i} → i ∈ selected → observe i x ≢ observe i y → i ≢ a → i ≡ b) →
            Cover x y

  record Shared (x y : Reading) : Set where
    constructor shared
    field
      copy : Observer → Answer
      firstFits : Compatible copy x
      secondFits : Compatible copy y

  sharedCopy : ∀ {x y} → Cover x y → Shared x y
  sharedCopy {x} (none absent) = shared (λ i → observe i x)
    (λ _ _ wrong _ → ⊥-elim (wrong refl))
    (λ m _ wrong _ → ⊥-elim (absent m (λ e → wrong (sym e))))
  sharedCopy {x} {y} (named a b test covered) = shared mix
    (λ m n u v → trans (atB m u) (sym (atB n v)))
    (λ m n u v → trans (atA m u) (sym (atA n v)))
    where
    mix : Observer → Answer
    mix i with test i
    ... | yes _ = observe i x
    ... | no _ = observe i y

    atB : ∀ {i} → i ∈ selected → observe i x ≢ mix i → i ≡ b
    atB {i} m wrong with test i
    ... | yes _ = ⊥-elim (wrong refl)
    ... | no away = covered m wrong away

    atA : ∀ {i} → i ∈ selected → observe i y ≢ mix i → i ≡ a
    atA {i} _ wrong with test i
    ... | yes same = same
    ... | no _ = ⊥-elim (wrong refl)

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

  -- A copy that takes one document from each reading fits both,
  -- whether a document supplies one verdict or a pair.
  module Mix {A : Set} (observe : Document → Sense → A) (x y : Sense) where
    module Records = ResilientObservations senses (council ∷ cairo ∷ []) observe

    mixture : Records.Shared x y
    mixture = Records.sharedCopy (Records.named council cairo (λ d → equal d council)
      λ { {council} _ _ away → ⊥-elim (away refl)
        ; {cairo} _ _ _ → refl })

    open Records.Shared mixture public

  module Mixed = Mix verdict natural personal

  copied : Document → Verdict
  copied = Mixed.copy

  Explanation : Sense → Document → Set
  Explanation s error = (s ∈ senses) ×
    ((d : Document) → C.Status (Alone d) (question s) (verdict d s)) ×
    Compatible copied s × (verdict error s ≢ copied error)

  collision : Explanation natural cairo × Explanation personal council
  collision = (here , (λ d → certified d natural) , Mixed.firstFits , (λ ())) ,
              (there here , (λ d → certified d personal) , Mixed.secondFits , (λ ()))

  module Empty = ResilientObservations senses [] verdict

  vacuous : Empty.Survives
  vacuous _ ()

  missing : Empty.Twice → ⊥
  missing twice with twice (Empty.pair natural personal here (there here) (λ ()))
  ... | Empty.two (Empty.witness _ () _) _ _


-- Keep one sense of "will" fixed across both counts and both books.
module JointWill where
  open OneWill using (Sense; natural; personal; senses; Document; council; cairo;
                      Alone; exposition; statement)
  import Councils as C
  open import Conversation using (will; byNature; byPerson)

  data Count : Set where one two : Count
  Key = Document × Count

  question : Count → Sense → C.Signed
  question one = OneWill.question
  question two natural = will byNature C.t-two
  question two personal = will byPerson C.t-two

  answer : Key → Sense → C.Verdict
  answer (d , one) = OneWill.verdict d
  answer (_ , two) natural = C.supported
  answer (council , two) personal = C.unsettled
  answer (cairo , two) personal = C.opposed

  noNaturalDenial : ∀ {d} →
    C.Derive (Alone d) (C.opposite (question two natural)) → C.⊥
  noNaturalDenial (C.given ())
  noNaturalDenial (C.rule-naturalwillsOneExcludesTwo (C.given ()))
  noNaturalDenial (C.rule-naturalwillsThreeExcludesTwo (C.given ()))

  certifiedAnswer : (k : Key) (s : Sense) →
    C.Status (Alone (fst k)) (question (snd k) s) (answer k s)
  certifiedAnswer (d , one) = OneWill.certified d
  certifiedAnswer (council , two) natural = C.from-681-7 exposition , noNaturalDenial
  certifiedAnswer (cairo , two) natural = C.from-2014-6 statement , noNaturalDenial
  certifiedAnswer (council , two) personal = (λ { (C.given ()) }) , noDenial
    where
    noDenial : C.Derive (Alone council) (C.opposite (question two personal)) → C.⊥
    noDenial (C.given ())
    noDenial (C.rule-personalwillsOneExcludesTwo (C.given ()))
    noDenial (C.rule-personalwillsOneExcludesTwo (C.from-2014-8 ()))
    noDenial (C.rule-personalwillsThreeExcludesTwo (C.given ()))
  certifiedAnswer (cairo , two) personal = (λ { (C.given ()) }) ,
    C.rule-personalwillsOneExcludesTwo (C.from-2014-8 statement)

  keys = (council , one) ∷ (council , two) ∷ (cairo , one) ∷ (cairo , two) ∷ []
  module Answers = ResilientObservations senses keys answer

  different : (k : Key) → answer k natural ≢ answer k personal
  different (council , one) ()
  different (council , two) ()
  different (cairo , one) ()
  different (cairo , two) ()

  distinguishes : (p : Answers.Pair) (k : Key) →
    answer k (Answers.Pair.left p) ≢ answer k (Answers.Pair.right p)
  distinguishes (Answers.pair natural natural _ _ apart) _ = ⊥-elim (apart refl)
  distinguishes (Answers.pair personal personal _ _ apart) _ = ⊥-elim (apart refl)
  distinguishes (Answers.pair natural personal _ _ _) k = different k
  distinguishes (Answers.pair personal natural _ _ _) k e = different k (sym e)

  witnessAt : (p : Answers.Pair) (k : Key) → k ∈ keys → Answers.Witness p
  witnessAt p k i = Answers.witness k i (distinguishes p k)

  triples : (p : Answers.Pair) → Answers.Triple p
  triples p = Answers.triple (witnessAt p _ here) (witnessAt p _ (there here))
    (witnessAt p _ (there (there here))) (λ ()) (λ ()) (λ ())

  equalSense : (x y : Sense) → Decide (x ≡ y)
  equalSense natural natural = yes refl
  equalSense natural personal = no (λ ())
  equalSense personal natural = no (λ ())
  equalSense personal personal = yes refl

  uniqueAnswerReading : ∀ {copy x y} → x ∈ senses → y ∈ senses →
    Answers.Compatible copy x → Answers.Compatible copy y → x ≡ y
  uniqueAnswerReading = Answers.uniqueReading equalSense triples

  block : Document → Sense → C.Verdict × C.Verdict
  block d s = answer (d , one) s , answer (d , two) s

  module Mixed = OneWill.Mix block natural personal
  module Blocks = Mixed.Records

  Explanation : Sense → Document → Set
  Explanation s error = (s ∈ senses) ×
    ((k : Key) → C.Status (Alone (fst k)) (question (snd k) s) (answer k s)) ×
    Blocks.Compatible Mixed.copy s × (block error s ≢ Mixed.copy error)

  blockCollision : Explanation natural cairo × Explanation personal council
  blockCollision =
    (here , (λ k → certifiedAnswer k natural) , Mixed.firstFits , (λ ())) ,
    (there here , (λ k → certifiedAnswer k personal) , Mixed.secondFits , (λ ()))
