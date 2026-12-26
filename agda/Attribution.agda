{-# OPTIONS --safe --without-K #-}
module Attribution where

open import Base using (_≡_; refl; fst; snd)
open import Councils
open import Conversation
open import Pooling using (separate; together)
open import StatusLaws using (status-unique)
open import KnowledgeOrder using (Inclusion; Transport; transport; status-monotone; ⊑-antisym)

-- Unlike inclusion, substitution can replace a local leaf by a whole proof.
-- Documentary constructors still require the corresponding book.
module _ {C D : Scope}
         (books : ∀ {d} → C (book d) → D (book d))
         (locals : ∀ {q} → C (local q) → Derive D q) where
  substitute : Transport C D
  substitute (given g) = locals g
  substitute (from-325-1 g) = from-325-1 (books g)
  substitute (from-325-2 g) = from-325-2 (books g)
  substitute (from-325-3 g) = from-325-3 (books g)
  substitute (from-325-4 g) = from-325-4 (books g)
  substitute (from-325-5 g) = from-325-5 (books g)
  substitute (from-Arius-1 g) = from-Arius-1 (books g)
  substitute (from-Arius-2 g) = from-Arius-2 (books g)
  substitute (from-Arius-3 g) = from-Arius-3 (books g)
  substitute (from-362-1 g) = from-362-1 (books g)
  substitute (from-362-2 g) = from-362-2 (books g)
  substitute (from-362-3 g) = from-362-3 (books g)
  substitute (from-Tert25-1 g) = from-Tert25-1 (books g)
  substitute (from-381-1 g) = from-381-1 (books g)
  substitute (from-381-2 g) = from-381-2 (books g)
  substitute (from-381-3 g) = from-381-3 (books g)
  substitute (from-381-4 g) = from-381-4 (books g)
  substitute (from-381-5 g) = from-381-5 (books g)
  substitute (from-381-6 g) = from-381-6 (books g)
  substitute (from-381-7 g) = from-381-7 (books g)
  substitute (from-382-1 g) = from-382-1 (books g)
  substitute (from-382-2 g) = from-382-2 (books g)
  substitute (from-382-3 g) = from-382-3 (books g)
  substitute (from-382-4 g) = from-382-4 (books g)
  substitute (from-382-5 g) = from-382-5 (books g)
  substitute (from-382-6 g) = from-382-6 (books g)
  substitute (from-431-1 g) = from-431-1 (books g)
  substitute (from-431-2 g) = from-431-2 (books g)
  substitute (from-431-3 g) = from-431-3 (books g)
  substitute (from-431-4 g) = from-431-4 (books g)
  substitute (from-431-5 g) = from-431-5 (books g)
  substitute (from-431-6 g) = from-431-6 (books g)
  substitute (from-431-7 g) = from-431-7 (books g)
  substitute (from-431-8 g) = from-431-8 (books g)
  substitute (from-431-9 g) = from-431-9 (books g)
  substitute (from-Nestorius-1 g) = from-Nestorius-1 (books g)
  substitute (from-Nestorius-2 g) = from-Nestorius-2 (books g)
  substitute (from-Nestorius-3 g) = from-Nestorius-3 (books g)
  substitute (from-Nestorius-4 g) = from-Nestorius-4 (books g)
  substitute (from-1994-1 g) = from-1994-1 (books g)
  substitute (from-1994-2 g) = from-1994-2 (books g)
  substitute (from-1994-3 g) = from-1994-3 (books g)
  substitute (from-1994-4 g) = from-1994-4 (books g)
  substitute (from-1994-5 g) = from-1994-5 (books g)
  substitute (from-1994-6 g) = from-1994-6 (books g)
  substitute (from-Cyril12-1 g) = from-Cyril12-1 (books g)
  substitute (from-Cyril12-2 g) = from-Cyril12-2 (books g)
  substitute (from-Leo28-1 g) = from-Leo28-1 (books g)
  substitute (from-451-1 g) = from-451-1 (books g)
  substitute (from-451-2 g) = from-451-2 (books g)
  substitute (from-451-3 g) = from-451-3 (books g)
  substitute (from-451-4 g) = from-451-4 (books g)
  substitute (from-451-5 g) = from-451-5 (books g)
  substitute (from-451-6 g) = from-451-6 (books g)
  substitute (from-451-7 g) = from-451-7 (books g)
  substitute (from-451-8 g) = from-451-8 (books g)
  substitute (from-451-9 g) = from-451-9 (books g)
  substitute (from-451-10 g) = from-451-10 (books g)
  substitute (from-451-11 g) = from-451-11 (books g)
  substitute (from-451-12 g) = from-451-12 (books g)
  substitute (from-451-13 g) = from-451-13 (books g)
  substitute (from-451-14 g) = from-451-14 (books g)
  substitute (from-Vincent14-1 g) = from-Vincent14-1 (books g)
  substitute (from-Vincent14-2 g) = from-Vincent14-2 (books g)
  substitute (from-Vincent14-3 g) = from-Vincent14-3 (books g)
  substitute (from-553-1 g) = from-553-1 (books g)
  substitute (from-553-2 g) = from-553-2 (books g)
  substitute (from-553-3 g) = from-553-3 (books g)
  substitute (from-553-4 g) = from-553-4 (books g)
  substitute (from-553-5 g) = from-553-5 (books g)
  substitute (from-553-6 g) = from-553-6 (books g)
  substitute (from-553-7 g) = from-553-7 (books g)
  substitute (from-553-8 g) = from-553-8 (books g)
  substitute (from-553-9 g) = from-553-9 (books g)
  substitute (from-553-10 g) = from-553-10 (books g)
  substitute (from-553-11 g) = from-553-11 (books g)
  substitute (from-553-12 g) = from-553-12 (books g)
  substitute (from-553-13 g) = from-553-13 (books g)
  substitute (from-553-14 g) = from-553-14 (books g)
  substitute (from-553-15 g) = from-553-15 (books g)
  substitute (from-681-1 g) = from-681-1 (books g)
  substitute (from-681-2 g) = from-681-2 (books g)
  substitute (from-681-3 g) = from-681-3 (books g)
  substitute (from-681-4 g) = from-681-4 (books g)
  substitute (from-681-5 g) = from-681-5 (books g)
  substitute (from-681-6 g) = from-681-6 (books g)
  substitute (from-681-7 g) = from-681-7 (books g)
  substitute (from-681-8 g) = from-681-8 (books g)
  substitute (from-681-9 g) = from-681-9 (books g)
  substitute (from-681-10 g) = from-681-10 (books g)
  substitute (from-2014-1 g) = from-2014-1 (books g)
  substitute (from-2014-2 g) = from-2014-2 (books g)
  substitute (from-2014-3 g) = from-2014-3 (books g)
  substitute (from-2014-4 g) = from-2014-4 (books g)
  substitute (from-2014-5 g) = from-2014-5 (books g)
  substitute (from-2014-6 g) = from-2014-6 (books g)
  substitute (from-2014-7 g) = from-2014-7 (books g)
  substitute (from-2014-8 g) = from-2014-8 (books g)
  substitute (from-787-1 g) = from-787-1 (books g)
  substitute (from-787-2 g) = from-787-2 (books g)
  substitute (from-787-3 g) = from-787-3 (books g)
  substitute (from-787-4 g) = from-787-4 (books g)
  substitute (from-1439-1 g) = from-1439-1 (books g)
  substitute (from-1439-2 g) = from-1439-2 (books g)
  substitute (from-Gregory101-1 g) = from-Gregory101-1 (books g)
  substitute (from-Gregory101-2 g) = from-Gregory101-2 (books g)
  substitute (from-Gregory101-3 g) = from-Gregory101-3 (books g)
  substitute (from-Gregory101-4 g) = from-Gregory101-4 (books g)
  substitute (from-Gregory101-5 g) = from-Gregory101-5 (books g)
  substitute (from-John1526-1 g) = from-John1526-1 (books g)
  substitute (from-Quicumque-1 g) = from-Quicumque-1 (books g)
  substitute (from-Quicumque-2 g) = from-Quicumque-2 (books g)
  substitute (from-Quicumque-3 g) = from-Quicumque-3 (books g)
  substitute (from-Augustine5-1 g) = from-Augustine5-1 (books g)
  substitute (from-Augustine5-2 g) = from-Augustine5-2 (books g)

  substitute (rule-healing p q) =
    rule-healing (substitute p) (substitute q)
  substitute (rule-birth p q) =
    rule-birth (substitute p) (substitute q)
  substitute (rule-passion p q) =
    rule-passion (substitute p) (substitute q)
  substitute (rule-cross p) =
    rule-cross (substitute p)
  substitute (rule-united p q r) =
    rule-united (substitute p) (substitute q) (substitute r)
  substitute (rule-title p q) =
    rule-title (substitute p) (substitute q)
  substitute (rule-jointfather p) =
    rule-jointfather (substitute p)
  substitute (rule-jointson p) =
    rule-jointson (substitute p)
  substitute (rule-jointnotsole p) =
    rule-jointnotsole (substitute p)
  substitute (rule-solefather p) =
    rule-solefather (substitute p)
  substitute (rule-solenotson p) =
    rule-solenotson (substitute p)
  substitute (rule-solejoint p) =
    rule-solejoint (substitute p)
  substitute (rule-honour p q) =
    rule-honour (substitute p) (substitute q)

  substitute (rule-essencesOneExcludesTwo p) =
    rule-essencesOneExcludesTwo (substitute p)
  substitute (rule-essencesOneExcludesThree p) =
    rule-essencesOneExcludesThree (substitute p)
  substitute (rule-essencesTwoExcludesOne p) =
    rule-essencesTwoExcludesOne (substitute p)
  substitute (rule-essencesTwoExcludesThree p) =
    rule-essencesTwoExcludesThree (substitute p)
  substitute (rule-essencesThreeExcludesOne p) =
    rule-essencesThreeExcludesOne (substitute p)
  substitute (rule-essencesThreeExcludesTwo p) =
    rule-essencesThreeExcludesTwo (substitute p)
  substitute (rule-hypostasesOneExcludesTwo p) =
    rule-hypostasesOneExcludesTwo (substitute p)
  substitute (rule-hypostasesOneExcludesThree p) =
    rule-hypostasesOneExcludesThree (substitute p)
  substitute (rule-hypostasesTwoExcludesOne p) =
    rule-hypostasesTwoExcludesOne (substitute p)
  substitute (rule-hypostasesTwoExcludesThree p) =
    rule-hypostasesTwoExcludesThree (substitute p)
  substitute (rule-hypostasesThreeExcludesOne p) =
    rule-hypostasesThreeExcludesOne (substitute p)
  substitute (rule-hypostasesThreeExcludesTwo p) =
    rule-hypostasesThreeExcludesTwo (substitute p)
  substitute (rule-subjectsOneExcludesTwo p) =
    rule-subjectsOneExcludesTwo (substitute p)
  substitute (rule-subjectsOneExcludesThree p) =
    rule-subjectsOneExcludesThree (substitute p)
  substitute (rule-subjectsTwoExcludesOne p) =
    rule-subjectsTwoExcludesOne (substitute p)
  substitute (rule-subjectsTwoExcludesThree p) =
    rule-subjectsTwoExcludesThree (substitute p)
  substitute (rule-subjectsThreeExcludesOne p) =
    rule-subjectsThreeExcludesOne (substitute p)
  substitute (rule-subjectsThreeExcludesTwo p) =
    rule-subjectsThreeExcludesTwo (substitute p)
  substitute (rule-naturesOneExcludesTwo p) =
    rule-naturesOneExcludesTwo (substitute p)
  substitute (rule-naturesOneExcludesThree p) =
    rule-naturesOneExcludesThree (substitute p)
  substitute (rule-naturesTwoExcludesOne p) =
    rule-naturesTwoExcludesOne (substitute p)
  substitute (rule-naturesTwoExcludesThree p) =
    rule-naturesTwoExcludesThree (substitute p)
  substitute (rule-naturesThreeExcludesOne p) =
    rule-naturesThreeExcludesOne (substitute p)
  substitute (rule-naturesThreeExcludesTwo p) =
    rule-naturesThreeExcludesTwo (substitute p)
  substitute (rule-naturalwillsOneExcludesTwo p) =
    rule-naturalwillsOneExcludesTwo (substitute p)
  substitute (rule-naturalwillsOneExcludesThree p) =
    rule-naturalwillsOneExcludesThree (substitute p)
  substitute (rule-naturalwillsTwoExcludesOne p) =
    rule-naturalwillsTwoExcludesOne (substitute p)
  substitute (rule-naturalwillsTwoExcludesThree p) =
    rule-naturalwillsTwoExcludesThree (substitute p)
  substitute (rule-naturalwillsThreeExcludesOne p) =
    rule-naturalwillsThreeExcludesOne (substitute p)
  substitute (rule-naturalwillsThreeExcludesTwo p) =
    rule-naturalwillsThreeExcludesTwo (substitute p)
  substitute (rule-personalwillsOneExcludesTwo p) =
    rule-personalwillsOneExcludesTwo (substitute p)
  substitute (rule-personalwillsOneExcludesThree p) =
    rule-personalwillsOneExcludesThree (substitute p)
  substitute (rule-personalwillsTwoExcludesOne p) =
    rule-personalwillsTwoExcludesOne (substitute p)
  substitute (rule-personalwillsTwoExcludesThree p) =
    rule-personalwillsTwoExcludesThree (substitute p)
  substitute (rule-personalwillsThreeExcludesOne p) =
    rule-personalwillsThreeExcludesOne (substitute p)
  substitute (rule-personalwillsThreeExcludesTwo p) =
    rule-personalwillsThreeExcludesTwo (substitute p)
  substitute (rule-operationsOneExcludesTwo p) =
    rule-operationsOneExcludesTwo (substitute p)
  substitute (rule-operationsOneExcludesThree p) =
    rule-operationsOneExcludesThree (substitute p)
  substitute (rule-operationsTwoExcludesOne p) =
    rule-operationsTwoExcludesOne (substitute p)
  substitute (rule-operationsTwoExcludesThree p) =
    rule-operationsTwoExcludesThree (substitute p)
  substitute (rule-operationsThreeExcludesOne p) =
    rule-operationsThreeExcludesOne (substitute p)
  substitute (rule-operationsThreeExcludesTwo p) =
    rule-operationsThreeExcludesTwo (substitute p)
  substitute (rule-principlesOneExcludesTwo p) =
    rule-principlesOneExcludesTwo (substitute p)
  substitute (rule-principlesOneExcludesThree p) =
    rule-principlesOneExcludesThree (substitute p)
  substitute (rule-principlesTwoExcludesOne p) =
    rule-principlesTwoExcludesOne (substitute p)
  substitute (rule-principlesTwoExcludesThree p) =
    rule-principlesTwoExcludesThree (substitute p)
  substitute (rule-principlesThreeExcludesOne p) =
    rule-principlesThreeExcludesOne (substitute p)
  substitute (rule-principlesThreeExcludesTwo p) =
    rule-principlesThreeExcludesTwo (substitute p)

-- A refutation consumes a proof, so it travels against the proof map.
transferStatus : ∀ {C D} → Transport C D → Transport D C →
                 (q : Signed) (v : Verdict) → Status C q v → Status D q v
transferStatus f b q supported (yes , no) = f yes , (λ h → no (b h))
transferStatus f b q opposed (no , yes) = (λ h → no (b h)) , f yes
transferStatus f b q unsettled (l , r) = (λ h → l (b h)) , (λ h → r (b h))
transferStatus f b q both (l , r) = f l , f r

module PriorDerivation (Γ : World) (s : Voice) (p : Signed) where
  Δ = Extend Γ s (local p)

  forward : Transport (Pool Γ) (Pool Δ)
  forward = preservePool (commit s p)

  necessary : Transport (Pool Δ) (Pool Γ) → Derive (Pool Γ) p
  necessary back = back (given (via s (new refl)))

  backward : Derive (Pool Γ) p → Transport (Pool Δ) (Pool Γ)
  backward prior = substitute books locals
    where
    books : ∀ {d} → Pool Δ (book d) → Pool Γ (book d)
    books (via t (old g)) = via t g

    locals : ∀ {q} → Pool Δ (local q) → Derive (Pool Γ) q
    locals (via t (old g)) = given (via t g)
    locals (via t (new _)) = prior

  equivalence : (Transport (Pool Δ) (Pool Γ) → Derive (Pool Γ) p) ×
                (Derive (Pool Γ) p → Transport (Pool Δ) (Pool Γ))
  equivalence = necessary , backward

  forwardStatus : Derive (Pool Γ) p → (q : Signed) (v : Verdict) →
                  Status (Pool Γ) q v → Status (Pool Δ) q v
  forwardStatus prior = transferStatus forward (backward prior)

  backwardStatus : Derive (Pool Γ) p → (q : Signed) (v : Verdict) →
                   Status (Pool Δ) q v → Status (Pool Γ) q v
  backwardStatus prior = transferStatus (backward prior) forward

  sameVerdict : Derive (Pool Γ) p → (q : Signed) (v w : Verdict) →
                Status (Pool Γ) q v → Status (Pool Δ) q w → v ≡ w
  sameVerdict prior q v w before after =
    status-unique v w before (backwardStatus prior q w after)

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

-- Two other questions about the same commitment. A grant may come from
-- either voice, whereas a private replacement proof must belong to s.
module ReturnConditions (Γ : World) (s : Voice) (p : Signed) where
  open PriorDerivation Γ s p using (Δ)

  grantEquivalence : (Inclusion (Pool Δ) (Pool Γ) → Pool Γ (local p)) ×
                     (Pool Γ (local p) → Inclusion (Pool Δ) (Pool Γ))
  grantEquivalence = (λ back → back (via s (new refl))) ,
                     RepeatedGrant.forget Γ s p

  privateEquivalence : (Transport (Δ s) (Γ s) → Derive (Γ s) p) ×
                       (Derive (Γ s) p → Transport (Δ s) (Γ s))
  privateEquivalence = (λ back → back (given (new refl))) , replace
    where
    books : ∀ {d} → Δ s (book d) → Γ s (book d)
    books (old g) = g

    replace : Derive (Γ s) p → Transport (Δ s) (Γ s)
    replace prior = substitute books locals
      where
      locals : ∀ {q} → Δ s (local q) → Derive (Γ s) q
      locals (old g) = given g
      locals (new _) = prior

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

  module Return = ReturnConditions quoted A p

  noReverseInclusion : Inclusion (Pool accepted) (Pool quoted) → ⊥
  noReverseInclusion back = noLocal (fst Return.grantEquivalence back)

  quotedAnswer : Status (quoted A) p opposed
  quotedAnswer = missing , from-325-5 (new refl)
    where
    missing : Derive (quoted A) p → ⊥
    missing (given g) = noLocal (via A g)
    missing (from-Arius-2 (old (new ())))
    missing (from-Arius-2 (old (old ())))

  acceptedAnswer : Status (accepted A) p both
  acceptedAnswer = given (new refl) , preserveSpeaker (commit A p) A (snd quotedAnswer)

  noPrivateBackward : Transport (accepted A) (quoted A) → ⊥
  noPrivateBackward back = fst quotedAnswer (fst Return.privateEquivalence back)

  quotedPool : Status (Pool quoted) p both
  quotedPool = transport (via B) letter , transport (via A) (snd quotedAnswer)

  module Letter = PriorDerivation quoted A p

  backward : Transport (Pool accepted) (Pool quoted)
  backward = Letter.backward (fst quotedPool)

  replaceCommitment : backward (given (via A (new refl))) ≡ transport (via B) letter
  replaceCommitment = refl

  acceptedPool : Status (Pool accepted) p both
  acceptedPool = Letter.forwardStatus (fst quotedPool) p both quotedPool

  letterVerdict : (w : Verdict) → Status (Pool accepted) p w → both ≡ w
  letterVerdict w = Letter.sameVerdict (fst quotedPool) p both w quotedPool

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

-- B adopts no book. A still has the Nicene denial in both worlds.
module WithoutLetter where
  open PriorAbsence using (p)
  quoted = Extend Empty A (book d-325)
  module Assent = PriorDerivation quoted A p

  before : Status (Pool quoted) p opposed
  before = missing , from-325-5 (via A (new refl))
    where
    missing : Derive (Pool quoted) p → ⊥
    missing (given (via _ (old ())))
    missing (from-Arius-2 (via _ (old ())))

  after : Status (Pool Assent.Δ) p both
  after = given (via A (new refl)) , Assent.forward (snd before)

  noBackward : Transport (Pool Assent.Δ) (Pool quoted) → ⊥
  noBackward back = fst before (Assent.necessary back)

-- Case 10 with the identity still in scope. The two commitments below
-- are separate extensions of Γ₃, each with no earlier local supplier.
module Distributed where
  wordBirth = affirm (p-born t-word t-mary t-human)
  module Title = PriorDerivation Γ₃ A title
  module Birth = PriorDerivation Γ₃ A wordBirth
  module Return = ReturnConditions Γ₃ A title

  noTitle : Pool Γ₃ (local title) → ⊥
  noTitle (via s g) = neither s (given g)

  noBirth : Pool Γ₃ (local wordBirth) → ⊥
  noBirth (via _ (old (old (old ()))))

  before : Status (Γ₃ A) title unsettled
  before = separate A

  noReverseInclusion : Inclusion (Pool Title.Δ) (Pool Γ₃) → ⊥
  noReverseInclusion back = noTitle (fst Return.grantEquivalence back)

  noPrivateBackward : Transport (Title.Δ A) (Γ₃ A) → ⊥
  noPrivateBackward back = fst before (fst Return.privateEquivalence back)

  after : Status (Title.Δ A) title supported
  after = given (new refl) , (λ { (given (old g)) → snd before (given g) })

  unchanged : Status (Pool Title.Δ) title supported
  unchanged = Title.forwardStatus pooled title supported together

  titleVerdict : (w : Verdict) → Status (Pool Title.Δ) title w → supported ≡ w
  titleVerdict w = Title.sameVerdict pooled title supported w together

  direct inferred : Derive (Pool Title.Δ) title
  direct = given (via A (new refl))
  inferred = Title.forward pooled

  distinct : direct ≡ inferred → ⊥
  distinct ()

  replaceCommitment : Title.backward pooled direct ≡ pooled
  replaceCommitment = refl

  collapse : Title.backward pooled direct ≡ Title.backward pooled inferred
  collapse = refl

  earlierBirth : Derive (Pool Γ₃) wordBirth
  earlierBirth = rule-birth (given (via B (new refl)))
                            (given (via A (old (old (new refl)))))

  -- The question can differ from the commitment.
  titleAfterBirth : (w : Verdict) → Status (Pool Birth.Δ) title w → supported ≡ w
  titleAfterBirth w = Birth.sameVerdict earlierBirth title supported w together

  usingNewBirth : Derive (Pool Birth.Δ) title
  usingNewBirth = rule-title (given (via A (new refl)))
                             (Birth.forward (given (via B (old (new refl)))))

  nested : Birth.backward earlierBirth usingNewBirth ≡ pooled
  nested = refl

-- Restrict Γ₃ before adding the title. The earlier inversion argument
-- applies only before that new grant becomes available.
module WithoutIdentity where
  open Pooling.TitleObservations using (without; module NoIdentity)
  module Assent = PriorDerivation (without identity) A title

  noBackward : Transport (Pool Assent.Δ) (Pool (without identity)) → ⊥
  noBackward back = fst NoIdentity.lost (Assent.necessary back)

-- Adding the identification alone. An earlier proof can have any origin,
-- including a book or an inference from crucifixion.
module Respect where
  data Event : Set where nativity passion : Event

  event : Event → Ty-Person → Ty-Nature → Claim
  event nativity p n = p-born p t-mary n
  event passion p n = p-suffered p n

  data Question : Signed → Set where
    born    : ∀ {n} → Question (affirm (p-born t-word t-mary n))
    pain    : ∀ {n} → Question (affirm (p-suffered t-word n))
    noBirth : ∀ {n} → Question (deny (p-born t-word t-mary n))
    noPain  : ∀ {n} → Question (deny (p-suffered t-word n))

  data Ground (C : Scope) : Signed → Set where
    prior : ∀ {q} → Derive C q → Ground C q
    child : (e : Event) → Derive C (affirm (event e t-child t-human)) →
            Ground C (affirm (event e t-word t-human))

  module _ {Γ : World} {s : Voice} where
    private
      C = Γ s
      D = Extend Γ s (local identity) s

    recover : ∀ {q} → Question q → Derive D q → Ground C q
    recover _ (given (old g)) = prior (given g)
    recover () (given (new _))
    recover born (from-1994-4 (old g)) = prior (from-1994-4 g)
    recover born (from-553-3 (old g)) = prior (from-553-3 g)
    recover born (rule-birth _ (given (old g))) = child nativity (given g)
    recover born (rule-birth _ (from-431-3 (old g))) = child nativity (from-431-3 g)
    recover born (rule-birth _ (from-451-5 (old g))) = child nativity (from-451-5 g)
    recover pain (from-Cyril12-1 (old g)) = prior (from-Cyril12-1 g)
    recover pain (from-Gregory101-3 (old g)) = prior (from-Gregory101-3 g)
    recover pain (rule-passion _ (given (old g))) = child passion (given g)
    recover pain (rule-passion _ (from-431-7 (old g))) = child passion (from-431-7 g)
    recover pain (rule-cross (given (old g))) = prior (rule-cross (given g))
    recover pain (rule-cross (from-Cyril12-2 (old g))) = prior (rule-cross (from-Cyril12-2 g))
    recover pain (rule-cross (from-Leo28-1 (old g))) = prior (rule-cross (from-Leo28-1 g))
    recover pain (rule-cross (from-553-14 (old g))) = prior (rule-cross (from-553-14 g))
    recover noBirth (from-431-4 (old g)) = prior (from-431-4 g)
    recover noBirth (from-Nestorius-3 (old g)) = prior (from-Nestorius-3 g)
    recover noPain (from-431-8 (old g)) = prior (from-431-8 g)
    recover noPain (from-Nestorius-2 (old g)) = prior (from-Nestorius-2 g)
    recover noPain (from-451-1 (old g)) = prior (from-451-1 g)
    recover noPain (from-Gregory101-4 (old g)) = prior (from-Gregory101-4 g)

    realize : ∀ {q} → Ground C q → Derive D q
    realize (prior d) = transport old d
    realize (child nativity d) = rule-birth (given (new refl)) (transport old d)
    realize (child passion d) = rule-passion (given (new refl)) (transport old d)

  criterion : ∀ (Γ : World) (s : Voice) {q} → Question q →
              let D = Extend Γ s (local identity) s in
              (Derive D q → Ground (Γ s) q) × (Ground (Γ s) q → Derive D q)
  criterion Γ s ask = recover ask , realize

  -- Even without fixing how the context was obtained, only a direct
  -- local affirmation could supply either event in the divine respect.
  divineLocal : ∀ {C : Scope} (e : Event) →
                let q = affirm (event e t-word t-divine) in
                (Derive C q → C (local q)) × (C (local q) → Derive C q)
  divineLocal nativity = (λ { (given g) → g }) , given
  divineLocal passion = (λ { (given g) → g }) , given

  data Cyril : Scope where
    second : Cyril (book d-431)

  letter : Status Cyril (affirm (p-suffered t-word t-human)) supported ×
           Status Cyril (affirm (p-suffered t-word t-divine)) opposed
  letter = (rule-passion (from-431-1 second) (from-431-7 second) ,
            (λ { (given ()) })) ,
           ((λ d → absent (fst (divineLocal passion) d)) , from-431-8 second)
    where
    absent : Cyril (local (affirm (p-suffered t-word t-divine))) → ⊥
    absent ()
