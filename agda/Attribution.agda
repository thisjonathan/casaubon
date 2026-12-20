{-# OPTIONS --safe --without-K #-}
module Attribution where

open import Base using (_≡_; refl; fst; snd)
open import Councils
open import Conversation
open import KnowledgeOrder using (Inclusion; Transport; transport; status-monotone; ⊑-antisym)

-- The pool already has the very grant that the speaker adds.
module RepeatedGrant (Γ : World) (s : Voice) (p : Signed)
                     (supplier : Pool Γ (local p)) where
  Δ = Extend Γ s (local p)

  forget : Inclusion (Pool Δ) (Pool Γ)
  forget (via t (old h)) = via t h
  forget (via t (new _)) = supplier

  forward : Transport (Pool Γ) (Pool Δ)
  forward = preservePool (commit s p)

  backward : Transport (Pool Δ) (Pool Γ)
  backward = transport forget

  sameVerdict : (q : Signed) (v w : Verdict) →
                Status (Pool Γ) q v → Status (Pool Δ) q w → v ≡ w
  sameVerdict q v w before after = ⊑-antisym
    (status-monotone q v w forward before after)
    (status-monotone q w v backward after before)

module PriorAbsence where
  p = affirm (p-priorabsence t-word)

  -- Hypothetical local grants only. A retains the denial in both trials.
  quoted accepted : World
  quoted = Extend (Extend Empty B (local p)) A (local (opposite p))
  accepted = Extend quoted A (local p)

  start : Script Empty quoted
  start = commit B p then commit A (opposite p)

  module PoolProof = RepeatedGrant quoted A p (via B (old (new refl)))

  denies : Derive (quoted A) (opposite p)
  denies = given (new refl)

  quotedAnswer : Status (quoted A) p opposed
  quotedAnswer = missing , denies
    where
    missing : Derive (quoted A) p → ⊥
    missing (given (old (new ())))
    missing (given (old (old ())))
    missing (from-Arius-2 (old (old ())))

  acceptedAnswer : Status (accepted A) p both
  acceptedAnswer = given (new refl) , preserveSpeaker (commit A p) A denies

  quotation : Script Empty quoted
  quotation = start then report A p then answer A p opposed quotedAnswer

  endorsement : Script Empty accepted
  endorsement = start then commit A p then answer A p both acceptedAnswer

  -- All pooled derivations go back. A's new affirmation cannot.
  separation :
    Status (Pool quoted) p both × Status (Pool accepted) p both ×
    Status (quoted A) p opposed × Status (accepted A) p both ×
    (Transport (accepted A) (quoted A) → ⊥)
  separation = (PoolProof.backward yes , PoolProof.backward no) ,
               (yes , no) , quotedAnswer , acceptedAnswer ,
               (λ back → fst quotedAnswer (back (fst acceptedAnswer)))
    where
    yes = transport (via A) (fst acceptedAnswer)
    no = transport (via A) (snd acceptedAnswer)
