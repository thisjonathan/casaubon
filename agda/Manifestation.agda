{-# OPTIONS --safe --without-K #-}
module Manifestation where

open import Base hiding (a; b; c)
open import Agda.Builtin.List using (List)

-- §§4, 8 and 13. The ground indexes the types. Interpretation changes a
-- state. Updating an origin is a separate operation outside this record.
record Lambda : Set₁ where
  field
    Ground : Set
    Origin Context State Vessel : Ground → Set
    μ : ∀ {g} → Origin g → Context g → State g
    σ : ∀ {g} → State g → List (Vessel g)
    ι : ∀ {g} → State g → List (Vessel g) → State g

module At (M : Lambda) (g : Lambda.Ground M) where
  open Lambda M
  O = Origin g
  C = Context g
  R = State g

  -- For a fixed context, evaluation gives the second leg of the chain.
  -- A law is observed pointwise. The image is represented by actual
  -- origins equipped with observational equivalence.
  law : O → C → R
  law o c = μ o c

  Same : O → O → Set
  Same x y = (c : C) → law x c ≡ law y c

  -- Competing exact presentations need not be minimal or even reachable.
  record Presentation : Set₁ where
    field
      L : Set
      encode : O → L
      eval : L → C → R
      exact : (o : O) (c : C) → eval (encode o) c ≡ law o c

    -- No presentation can identify two sources with distinguishable laws.
    sound : {x y : O} → encode x ≡ encode y → Same x y
    sound {x} {y} eq c = trans (sym (exact x c))
                                (trans (cong (λ l → eval l c) eq) (exact y c))

    -- Any decoder giving the correct laws agrees with eval on the image.
    uniqueOnImage : (d : L → C → R) →
                    ((o : O) (c : C) → d (encode o) c ≡ law o c) →
                    (o : O) (c : C) → d (encode o) c ≡ eval (encode o) c
    uniqueOnImage d h o c = trans (h o c) (sym (exact o c))

  canonical : Presentation
  canonical = record { L = C → R ; encode = law ; eval = λ l → l
                     ; exact = λ _ _ → refl }

  -- An extensional decoder cannot recover two observationally identical
  -- but distinct origins. Even access to every context would not suffice.
  noRecovery : {x y : O} → x ≢ y → Same x y →
               (decode : (C → R) → O) →
               (∀ u v → Same u v → decode (law u) ≡ decode (law v)) →
               ((o : O) → decode (law o) ≡ o) → ⊥
  noRecovery {x} {y} neq same decode respects inverse =
    neq (trans (sym (inverse x)) (trans (respects x y same) (inverse y)))

-- A witness to non-identifiability, with two genuinely different laws.
-- The first coordinate chooses the response at each context. The second
-- may be inspected in the source but is never observed by the episode.
data Bit : Set where lo hi : Bit

demo : Lambda
demo = record
  { Ground = ⊤ ; Origin = λ _ → Bit × Bit ; Context = λ _ → Bit
  ; State = λ _ → Bit ; Vessel = λ _ → Bit
  ; μ = λ { (lo , _) _ → lo ; (hi , _) x → x }
  ; σ = λ x → List._∷_ x List.[]
  ; ι = λ { x List.[] → x ; _ (List._∷_ y _) → y } }

module Example where
  open At demo tt
  hidden : Same (hi , lo) (hi , hi)
  hidden x = refl

  visible : Same (lo , lo) (hi , lo) → ⊥
  visible h with h hi
  ... | ()
