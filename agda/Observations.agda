{-# OPTIONS --safe --without-K #-}
module Observations where

open import Base using (_×_; _,_; fst; snd; _≡_; refl; sym; trans; ⊥)
open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to ⟨_,_⟩; fst to witness; snd to evidence)

infix 4 _⊆_
_⊆_ : ∀ {A : Set} → (A → Set) → (A → Set) → Set
X ⊆ Y = ∀ {x} → X x → Y x

-- D indexes documents and P the eligible comparisons. The lattice is
-- ordered by distinctions. No enumeration or decidability is assumed.
module Family {D P : Set} (separates : D → P → Set) where
  Selection = D → Set
  Profile = P → Set

  data Covered (S : Selection) (p : P) : Set where
    by : ∀ {d} → S d → separates d p → Covered S p

  -- A document fits a profile if it introduces no outside distinction.
  Fits : Profile → Selection
  Fits X d = separates d ⊆ X

  restrict : ∀ {S X} → Covered S ⊆ X → S ⊆ Fits X
  restrict f s b = f (by s b)

  extend : ∀ {S X} → S ⊆ Fits X → Covered S ⊆ X
  extend f (by s b) = f s b

  -- Largest realizable profile bounded by two given profiles.
  Meet : Profile → Profile → Profile
  Meet X Y = Covered (Fits (λ p → X p × Y p))

  lower : ∀ {X Y p} → Meet X Y p → X p × Y p
  lower (by fits b) = fits b

  greatest : ∀ {S X Y} → Covered S ⊆ X → Covered S ⊆ Y → Covered S ⊆ Meet X Y
  greatest f g (by s b) = by (λ t → f (by s t) , g (by s t)) b

  data Either (S T : Selection) (d : D) : Set where
    left  : S d → Either S T d
    right : T d → Either S T d

  upper₁ : ∀ {S T} → Covered S ⊆ Covered (Either S T)
  upper₁ (by s b) = by (left s) b

  upper₂ : ∀ {S T} → Covered T ⊆ Covered (Either S T)
  upper₂ (by t b) = by (right t) b

  least : ∀ {S T X} → Covered S ⊆ X → Covered T ⊆ X → Covered (Either S T) ⊆ X
  least f g (by (left s) b) = f (by s b)
  least f g (by (right t) b) = g (by t b)

module Evaluations {D R V : Set} (evaluate : D → R → V) (S : D → Set) where
  Tied : R → R → Set
  Tied r s = ∀ d → S d → evaluate d r ≡ evaluate d s

  reflexive : ∀ r → Tied r r
  reflexive r d selected = refl

  symmetric : ∀ {r s} → Tied r s → Tied s r
  symmetric eq d selected = sym (eq d selected)

  transitive : ∀ {r s t} → Tied r s → Tied s t → Tied r t
  transitive x y d selected = trans (x d selected) (y d selected)

-- Fix a pair of readings. When the admissible assignments form a product,
-- one can realize every document's local tie simultaneously.
module Independent {D : Set} (M : D → Set) (tie : (d : D) → M d → Set) where
  Local = (d : D) → Σ (M d) (tie d)
  Joint = Σ ((d : D) → M d) (λ m → (d : D) → tie d (m d))

  combine : Local → Joint
  combine f = ⟨ (λ d → witness (f d)) , (λ d → evidence (f d)) ⟩

  project : Joint → Local
  project ⟨ m , ok ⟩ d = ⟨ m d , ok d ⟩

-- Two documents must now share one editorial choice. Each can tie in
-- isolation, yet every admissible assignment distinguishes the pair.
module Correlated where
  data Side : Set where first second : Side

  local : (d : Side) → Σ Side (λ m → d ≡ m)
  local d = ⟨ d , refl ⟩

  impossible : Σ Side (λ m → (d : Side) → d ≡ m) → ⊥
  impossible ⟨ first , ok ⟩ with ok second
  ... | ()
  impossible ⟨ second , ok ⟩ with ok first
  ... | ()

-- Deterministic reception with no disclosure of the editorial choice.
module OnImage {X R E : Set} (observe : X → R) (target : X → E) where
  open import Base using (tt)
  import Manifestation
  module Reception = Manifestation.Reception (λ (_ : X) → tt) target
                                            (λ x r → observe x ≡ r)
  module D = Reception.Disclosure (λ _ → tt)
  open D public using (Decoder)
  open D.Decoder

  Constant : Set
  Constant = ∀ x y → observe x ≡ observe y → target x ≡ target y

  criterion : (Decoder → Constant) × (Constant → Decoder)
  criterion = (λ d x y eq → fst D.criterion d {x} {y} eq refl refl) ,
              (λ same → snd D.criterion
                (λ {x} {y} p q _ → same x y (trans p (sym q))))

  -- Each input carries a realization. The decoder respects equality
  -- of observed values even across different realizations.
  Image : Set
  Image = Σ R (λ r → Σ X (λ x → observe x ≡ r))

  factor : Decoder → Image → E
  factor d ⟨ r , ⟨ x , p ⟩ ⟩ = decode d {x} {r} p

  independent : (d : Decoder) (i j : Image) → witness i ≡ witness j →
                factor d i ≡ factor d j
  independent d ⟨ r , ⟨ x , p ⟩ ⟩ ⟨ s , ⟨ y , q ⟩ ⟩ eq =
    respects d {x} {y} p q eq refl

  through : (d : Decoder) (x : X) → factor d ⟨ observe x , ⟨ x , refl ⟩ ⟩ ≡ target x
  through d x = exact d {x} refl

  unique : (d f : Decoder) (i : Image) → factor d i ≡ factor f i
  unique d f ⟨ r , ⟨ x , p ⟩ ⟩ = trans (exact d {x} p) (sym (exact f {x} p))

module TwoAudiences where
  open import Agda.Builtin.Bool using (Bool; true; false)

  -- In order, the reply to the visitors and the reply to the students.
  -- The input says whether later generation may explain the proposal.
  rebuttal explanation : Bool → Bool × Bool
  rebuttal allow = true , false
  explanation allow = false , allow

  -- Reversing both rebuttal records would still prove obstruction.
  -- Check which audience received each answer in both readings.
  first-pair : (rebuttal false , explanation false) ≡ ((true , false) , (false , false))
  first-pair = refl

  descendants : (rebuttal true , explanation true) ≡ ((true , false) , (false , true))
  descendants = refl

  module Replies = OnImage rebuttal explanation

  obstruction : Replies.Decoder → ⊥
  obstruction d with fst Replies.criterion d false true refl
  ... | ()
