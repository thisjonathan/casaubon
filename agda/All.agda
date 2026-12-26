{-# OPTIONS --safe --without-K #-}
module All where

import Trinity
import Observations
import Closure
import Presentations
import Contextual
import Counting
import Patterns
import Origins
import Comparisons
import Fourfold
import Manifestation

import Independence
import Councils
import StatusLaws
import SignSymmetry
import Interpretations
import KnowledgeOrder
import Conversation
import Attribution
import Pooling
import Agreement
import Sessions
import Healing
import Separation
import Recovery
import GrantSupports
import Sensitivity
import EvidenceLattice

module SignTransitions where
  open import Base using (tt; _,_)
  open Councils
  open StatusLaws using (swap; status-opposite)
  open KnowledgeOrder using (Positive; _⊑_; include; status-monotone-inclusion)
  open SignSymmetry.GrantTransitions public

  bits : ∀ v → SignSymmetry.Answer (Positive v) (Positive (swap v)) v
  bits supported = tt , λ ()
  bits opposed = (λ ()) , tt
  bits unsettled = (λ ()) , (λ ())
  bits both = tt , tt

  open Laws _⊑_ swap Positive bits (λ { (include f g) → f , g })
            status-monotone-inclusion status-opposite public

  realizeOpposite : ∀ {v w} → v ⊑ w → Change (opposite question) v w
  realizeOpposite {v} {w} le with oppositeChange (realize (KnowledgeOrder.⊑-opposite le))
  ... | step rewrite KnowledgeOrder.swap-involutive v | KnowledgeOrder.swap-involutive w = step

  noReversal : ∀ {s} → Change s supported opposed → ⊥
  noReversal = impossible (λ { (include f _) → f tt })

module ChalcedonReadings where
  open Interpretations.MeaningResolution
  open import Base using (snd; _,_)
  open Sessions.Scope-12 using (Grants)

  bothOpen : Common Grants Councils.unsettled
  bothOpen = snd (documentBoundary {Grants} (λ ())) ((λ ()) , (λ ()))
