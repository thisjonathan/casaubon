{-# OPTIONS --safe --without-K #-}
module Conversation where

-- A small hand-written dialogue calculus over the generated judgment.
-- The two voices can each introduce local grants. An indexed script
-- states exactly what the audience can use before and after the exchange.
open import Councils
open import Base using (_≡_; refl; ⊥-elim)
open import KnowledgeOrder using (Inclusion; Transport; transport)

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

-- Only the endpoints matter. A discharged subscript exports no grants.
scriptInclusion : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Inclusion (Γ s) (Δ s)
scriptInclusion (commit _ _) s = old
scriptInclusion (adopt _ _) s = old
scriptInclusion (report _ _) s g = g
scriptInclusion (answer _ _ _ _) s g = g
scriptInclusion (joint _ _) s g = g
scriptInclusion (within _) s g = g
scriptInclusion (x then y) s g = scriptInclusion y s (scriptInclusion x s g)

preserveSpeaker : ∀ {Γ Δ} → Script Γ Δ → (s : Voice) → Transport (Γ s) (Δ s)
preserveSpeaker x s = transport (scriptInclusion x s)

-- Compare conclusions after deriving separately. Proofs may differ by voice.
Shared : World → Signed → Set
Shared Γ p = (s : Voice) → Derive (Γ s) p

preserveShared : ∀ {Γ Δ p} → Script Γ Δ → Shared Γ p → Shared Δ p
preserveShared x proofs s = preserveSpeaker x s (proofs s)

-- In a pooled proof, each leaf retains its own supplying voice.
preservePool : ∀ {Γ Δ} → Script Γ Δ → Transport (Pool Γ) (Pool Δ)
preservePool x = transport λ { (via s g) → via s (scriptInclusion x s g) }

sharedToPool : ∀ {Γ p} → Shared Γ p → Derive (Pool Γ) p
sharedToPool proofs = transport (via A) (proofs A)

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

noSharedTitle : Shared Γ₃ title → ⊥
noSharedTitle proofs = neither A (proofs A)

-- Both speakers can deny the title without losing the pooled proof.
Γ₅ : World
Γ₅ = Extend (Extend Γ₃ A (local (opposite title))) B (local (opposite title))

objections : Script Γ₃ Γ₅
objections = commit A (opposite title) then commit B (opposite title)

sharedDenial : Shared Γ₅ (opposite title)
sharedDenial A = given (old (new refl))
sharedDenial B = given (new refl)

jointConflict : Status (Pool Γ₅) title both
jointConflict = preservePool objections pooled , sharedToPool sharedDenial

-- A fresh hypothetical exchange. Only A adopts the book.
Δ₁ Δ₂ Δ₃ : World
Δ₁ = Extend Empty A (book d-431)
Δ₂ = Extend Δ₁ B (local title)
Δ₃ = Extend Δ₂ B (local (opposite title))

agreement : Script Empty Δ₂
agreement = adopt A d-431 then commit B title

sharedTitle : Shared Δ₂ title
sharedTitle A = rule-title (rule-birth (from-431-1 bookA) (from-431-3 bookA))
                           (from-431-2 bookA)
  where
  bookA : Δ₂ A (book d-431)
  bookA = old (new refl)
sharedTitle B = given (new refl)

noDenial : (s : Voice) → Derive (Δ₂ s) (opposite title) → ⊥
noDenial _ (given (old (old ())))

initialSupport : (s : Voice) → Status (Δ₂ s) title supported
initialSupport s = sharedTitle s , noDenial s

initialPool : Status (Pool Δ₂) title supported
initialPool = sharedToPool sharedTitle , λ { (given (via s g)) → noDenial s (given g) }

objection : Script Δ₂ Δ₃
objection = commit B (opposite title)

retainedTitle : Shared Δ₃ title
retainedTitle = preserveShared objection sharedTitle

stillSupported : Status (Δ₃ A) title supported
stillSupported = retainedTitle A , λ { (given g) →
  noDenial A (given (privateToSpeaker (λ ()) g)) }

localConflict : Status (Δ₃ B) title both
localConflict = retainedTitle B , given (new refl)

pooledConflict : Status (Pool Δ₃) title both
pooledConflict = sharedToPool retainedTitle , given (via B (new refl))

module ExtensionExchange where
  private
    exchange : ∀ {Γ s g t h u} →
      Inclusion (Extend (Extend Γ s g) t h u) (Extend (Extend Γ t h) s g u)
    exchange (old (old p)) = old (old p)
    exchange (old (new e)) = new e
    exchange (new e)       = old (new e)

  -- An impossibility proof consumes a derivation from the target.
  carry : ∀ {C D} → Inclusion C D → Inclusion D C →
          (p : Signed) (v : Verdict) → Status C p v → Status D p v
  carry f b p supported (yes , no) = transport f yes , λ q → no (transport b q)
  carry f b p opposed (no , yes) = (λ q → no (transport b q)) , transport f yes
  carry f b p unsettled (no , none) =
    (λ q → no (transport b q)) , (λ q → none (transport b q))
  carry f b p both (yes , also) = transport f yes , transport f also

  module For (Γ : World) (s : Voice) (g : Grant) (t : Voice) (h : Grant) where
    first second : World
    first  = Extend (Extend Γ s g) t h
    second = Extend (Extend Γ t h) s g

    forward : (u : Voice) → Inclusion (first u) (second u)
    forward u = exchange

    backward : (u : Voice) → Inclusion (second u) (first u)
    backward u = exchange

    statusForward : (u : Voice) (p : Signed) (v : Verdict) →
                    Status (first u) p v → Status (second u) p v
    statusForward u = carry (forward u) (backward u)

    statusBackward : (u : Voice) (p : Signed) (v : Verdict) →
                     Status (second u) p v → Status (first u) p v
    statusBackward u = carry (backward u) (forward u)

    poolForward : Inclusion (Pool first) (Pool second)
    poolForward (via u k) = via u (forward u k)

    poolBackward : Inclusion (Pool second) (Pool first)
    poolBackward (via u k) = via u (backward u k)

    pooledForward : (p : Signed) (v : Verdict) →
                    Status (Pool first) p v → Status (Pool second) p v
    pooledForward = carry poolForward poolBackward

    pooledBackward : (p : Signed) (v : Verdict) →
                     Status (Pool second) p v → Status (Pool first) p v
    pooledBackward = carry poolBackward poolForward

  -- The two orders of agreement have different answers halfway through.
  module Agreement = For Empty A (book d-431) B (local title)

  afterBook : Status (Δ₁ B) title unsettled
  afterBook = (λ p → neither B (transport intoΓ₃ p)) , λ { (given (old ())) }
    where
    intoΓ₃ : Inclusion (Δ₁ B) (Γ₃ B)
    intoΓ₃ (old ())
    intoΓ₃ (new ())

  afterCommit : Status (Extend Empty B (local title) B) title supported
  afterCommit = given (new refl) , λ { (given (old ())) }

  reversedSupport : (u : Voice) → Status (Agreement.second u) title supported
  reversedSupport u = Agreement.statusForward u title supported (initialSupport u)

module PrivatePath where
  open import Base using (⊤; tt; _≢_; fst)

  -- A discharged block has no permanent speakers, whatever its body.
  Avoids : ∀ {Γ Δ} → Voice → Script Γ Δ → Set
  Avoids t (commit s _) = s ≢ t
  Avoids t (adopt s _) = s ≢ t
  Avoids t (report _ _) = ⊤
  Avoids t (answer _ _ _ _) = ⊤
  Avoids t (joint _ _) = ⊤
  Avoids t (within _) = ⊤
  Avoids t (x then y) = Avoids t x × Avoids t y

  retract : ∀ {Γ Δ t} (x : Script Γ Δ) → Avoids t x → Inclusion (Δ t) (Γ t)
  retract (commit _ _) diff = privateToSpeaker diff
  retract (adopt _ _) diff = privateToSpeaker diff
  retract (report _ _) _ g = g
  retract (answer _ _ _ _) _ g = g
  retract (joint _ _) _ g = g
  retract (within _) _ g = g
  retract (x then y) (left , right) g = retract x left (retract y right g)

  forward : ∀ {Γ Δ t} (x : Script Γ Δ) → Avoids t x →
            (p : Signed) (v : Verdict) → Status (Γ t) p v → Status (Δ t) p v
  forward {t = t} x ok = ExtensionExchange.carry (scriptInclusion x t) (retract x ok)

  backward : ∀ {Γ Δ t} (x : Script Γ Δ) → Avoids t x →
             (p : Signed) (v : Verdict) → Status (Δ t) p v → Status (Γ t) p v
  backward {t = t} x ok = ExtensionExchange.carry (retract x ok) (scriptInclusion x t)

  before : Status (Empty B) title unsettled
  before = backward {t = B} (adopt A d-431) (λ ()) title unsettled ExtensionExchange.afterBook

  trial : Script Empty Δ₁
  trial = answer B title unsettled before then adopt A d-431 then
          within (commit B title then answer B title supported (initialSupport B) then
                  within (objection then answer B title both localConflict) then
                  answer B title supported (initialSupport B))

  privateTrial : Avoids B trial
  privateTrial = tt , (λ ()) , tt

  restored : Status (Δ₁ B) title unsettled
  restored = forward {t = B} trial privateTrial title unsettled before

  -- Appending commit B title reaches Δ₂. Its new proof cannot go back.
  noReturn : Transport (Δ₂ B) (Δ₁ B) → ⊥
  noReturn back = fst restored (back (sharedTitle B))

  boundary : Script Empty Δ₂
  boundary = trial then answer B title unsettled restored then joint title fromA then
             commit B title then answer B title supported (initialSupport B)
    where
    fromA : Derive (Pool Δ₁) title
    fromA = transport (via A) (transport (privateToSpeaker (λ ())) (sharedTitle A))
