{-# OPTIONS --safe --without-K #-}
module Pooling where

open import Base using (_≡_; refl; sym; trans)
open import Councils
open import Conversation
open import KnowledgeOrder using (transport)
open import StatusLaws using (status-unique)

-- Could an observer predict the pooled answer to the title question
-- from the two individual verdicts on that same question alone?
Predicts : (Verdict → Verdict → Verdict) → Set₁
Predicts f = (Γ : World) (a b : Verdict) →
             Status (Γ A) title a → Status (Γ B) title b →
             Status (Pool Γ) title (f a b)

-- With no grants, a proof would survive transfer to A in Γ₃.
emptyPool : Status (Pool Empty) title unsettled
emptyPool = (λ p → neither A (transport {Pool Empty} {Γ₃ A} (λ { (via _ ()) }) p))
          , (λ { (given (via _ ())) })

emptyVoice : (s : Voice) → Status (Empty s) title unsettled
emptyVoice s =
  (λ p → neither s (transport {Empty s} {Γ₃ s} (λ ()) p)) , (λ { (given ()) })

-- The three grants are distributed as in case 10. None is a denial.
separate : (s : Voice) → Status (Γ₃ s) title unsettled
separate s = neither s , (λ { (given (old (old (old ())))) })

together : Status (Pool Γ₃) title supported
together = pooled , (λ { (given (via _ (old (old (old ()))))) })

noVerdictCombiner : (f : Verdict → Verdict → Verdict) → Predicts f → ⊥
noVerdictCombiner f predicts = distinct (trans first (sym second))
  where
  v = f unsettled unsettled
  first : unsettled ≡ v
  first = status-unique unsettled v emptyPool
            (predicts Empty unsettled unsettled (emptyVoice A) (emptyVoice B))
  second : supported ≡ v
  second = status-unique supported v together
             (predicts Γ₃ unsettled unsettled (separate A) (separate B))
  distinct : unsettled ≡ supported → ⊥
  distinct ()
