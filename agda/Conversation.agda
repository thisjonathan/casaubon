{-# OPTIONS --safe --without-K #-}
module Conversation where

-- A small hand-written dialogue calculus over the generated judgment.
-- The two voices can each introduce local grants. An indexed script
-- states exactly what the audience can use before and after the exchange.
open import Councils
open import Base using (_≡_; refl; ⊥-elim)

data Voice : Set where A B : Voice

Scope = Grant → Set
World = Voice → Scope

data Extend (Γ : World) (s : Voice) (g : Grant) (t : Voice) : Scope where
  old : ∀ {h} → Γ t h → Extend Γ s g t h
  new : s ≡ t → Extend Γ s g t g

-- Adding a premise at one voice cannot enlarge another voice's grants.
privateToSpeaker : ∀ {Γ s g t h} → (s ≡ t → ⊥) → Extend Γ s g t h → Γ t h
privateToSpeaker diff (old p) = p
privateToSpeaker diff (new e) = ⊥-elim (diff e)

data Pool (Γ : World) (g : Grant) : Set where
  via : (s : Voice) → Γ s g → Pool Γ g

infixr 3 _then_
data Script : World → World → Set₁ where
  commit : ∀ {Γ} (s : Voice) (p : Signed) → Script Γ (Extend Γ s (local p))
  adopt  : ∀ {Γ} (s : Voice) (d : Doc) → Script Γ (Extend Γ s (book d))
  report : ∀ {Γ} (s : Voice) (p : Signed) → Script Γ Γ
  answer : ∀ {Γ} (s : Voice) (p : Signed) (v : Verdict) →
           Status (Γ s) p v → Script Γ Γ
  joint  : ∀ {Γ} (p : Signed) → Derive (Pool Γ) p → Script Γ Γ
  within : ∀ {Γ Δ} → Script Γ Δ → Script Γ Γ
  _then_ : ∀ {Γ Δ Θ} → Script Γ Δ → Script Δ Θ → Script Γ Θ

-- The same sound can elaborate to two claims. The explicit sense is
-- part of the typing judgment and has no dependence on success of a proof.
data Register : Set where byPerson byNature : Register

will : Register → Ty-Number → Signed
will byPerson n = affirm (p-count t-personalwills n)
will byNature n = affirm (p-count t-naturalwills n)

-- Cairo §8 supplies a concrete interpretation of both formulations.
data Cairo : Scope where
  statement : Cairo (book d-2014)

cairo : Derive Cairo (will byPerson t-one) × Derive Cairo (will byNature t-two)
cairo = from-2014-8 statement , from-2014-6 statement

-- A counterexample to distributivity of deductive closure over union.
-- The speakers accept different premises. Neither can derive the Marian
-- title alone. They can derive it if they pool their commitments.
birth identity deity title : Signed
birth = affirm (p-born t-child t-mary t-human)
identity = affirm (p-sameperson t-child t-word)
deity = affirm (p-god t-word)
title = affirm (p-theotokos t-mary)

data Empty : World where

Γ₁ Γ₂ Γ₃ : World
Γ₁ = Extend Empty A (local birth)
Γ₂ = Extend Γ₁ B (local deity)
Γ₃ = Extend Γ₂ B (local identity)

pooled : Derive (Pool Γ₃) title
pooled = rule-title
  (rule-birth (given (via B (new refl))) (given (via A (old (old (new refl))))))
  (given (via B (old (new refl))))

-- Local denials of the title can be quoted without admitting them.
-- 'within' makes the final identity assumption temporary.
dispute : Script Empty Γ₂
dispute = commit A birth then commit B deity then report A (opposite title) then
          within (commit B identity then joint title pooled)

-- A local grant in these three contexts cannot be a document.
noBook : ∀ {s d} → Γ₃ s (book d) → ⊥
noBook (old (old (old ())))

leftMissing : Derive (Γ₃ A) deity → ⊥
leftMissing (given (old (old (old ()))))
leftMissing (given (old (new ())))
leftMissing (from-325-4 d) = noBook d
leftMissing (from-381-5 d) = noBook d
leftMissing (from-431-2 d) = noBook d
leftMissing (from-451-2 d) = noBook d
leftMissing (from-553-15 d) = noBook d
leftMissing (from-681-5 d) = noBook d
leftMissing (from-Nestorius-1 d) = noBook d
leftMissing (from-1994-2 d) = noBook d

rightMissing : Derive (Γ₃ B) birth → ⊥
rightMissing (given (old (old (old ()))))
rightMissing (given (old (old (new ()))))
rightMissing (from-431-3 d) = noBook d
rightMissing (from-451-5 d) = noBook d

rightMissing′ : Derive (Γ₃ B) (affirm (p-born t-word t-mary t-human)) → ⊥
rightMissing′ (given (old (old (old ()))))
rightMissing′ (from-553-3 d) = noBook d
rightMissing′ (from-1994-4 d) = noBook d
rightMissing′ (rule-birth _ p) = rightMissing p

neither : (s : Voice) → Derive (Γ₃ s) title → ⊥
neither _ (given (old (old (old ()))))
neither _ (from-553-9 d) = noBook d
neither _ (from-681-6 d) = noBook d
neither _ (from-1994-5 d) = noBook d
neither _ (from-Gregory101-5 d) = noBook d
neither A (rule-title _ q) = leftMissing q
neither B (rule-title p _) = rightMissing′ p
