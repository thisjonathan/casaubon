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

-- Hypothetical readers of the two case 01 documents.
module Documentary where
  open PriorAbsence using (p)

  quoted accepted : World
  quoted = Extend (Extend Empty B (book d-Arius)) A (book d-325)
  accepted = Extend quoted A (local p)

  start : Script Empty quoted
  start = adopt B d-Arius then adopt A d-325

  -- The letter supplies a derivation, but cannot supply RepeatedGrant's input.
  letter : Derive (quoted B) p
  letter = from-Arius-2 (old (new refl))

  noLocal : Pool quoted (local p) → ⊥
  noLocal (via _ (old (old ())))

  noReverseInclusion : Inclusion (Pool accepted) (Pool quoted) → ⊥
  noReverseInclusion back = noLocal (back (via A (new refl)))

  quotedAnswer : Status (quoted A) p opposed
  quotedAnswer = missing , from-325-5 (new refl)
    where
    missing : Derive (quoted A) p → ⊥
    missing (given g) = noLocal (via A g)
    missing (from-Arius-2 (old (new ())))
    missing (from-Arius-2 (old (old ())))

  acceptedAnswer : Status (accepted A) p both
  acceptedAnswer = given (new refl) , preserveSpeaker (commit A p) A (snd quotedAnswer)

  quotedPool : Status (Pool quoted) p both
  quotedPool = transport (via B) letter , transport (via A) (snd quotedAnswer)

  acceptedPool : Status (Pool accepted) p both
  acceptedPool = preservePool (commit A p) (fst quotedPool) ,
                 preservePool (commit A p) (snd quotedPool)

  quotation : Script Empty quoted
  quotation = start then report A p then joint p (fst quotedPool) then
              joint (opposite p) (snd quotedPool) then answer A p opposed quotedAnswer

  endorsement : Script Empty accepted
  endorsement = start then commit A p then joint p (fst acceptedPool) then
                joint (opposite p) (snd acceptedPool) then answer A p both acceptedAnswer

  documentarySeparation :
    Status (Pool quoted) p both × Status (Pool accepted) p both ×
    Status (quoted A) p opposed × Status (accepted A) p both ×
    (Shared quoted p → ⊥) × Shared accepted p
  documentarySeparation = quotedPool , acceptedPool , quotedAnswer , acceptedAnswer ,
                          (λ shared → fst quotedAnswer (shared A)) , sharedAfter
    where
    sharedAfter : Shared accepted p
    sharedAfter A = fst acceptedAnswer
    sharedAfter B = preserveSpeaker (commit A p) B letter
