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
  carryProofs : ∀ {C D} → Transport C D → Transport D C →
                (p : Signed) (v : Verdict) → Status C p v → Status D p v
  carryProofs f b p supported (yes , no) = f yes , λ q → no (b q)
  carryProofs f b p opposed (no , yes) = (λ q → no (b q)) , f yes
  carryProofs f b p unsettled (no , none) = (λ q → no (b q)) , (λ q → none (b q))
  carryProofs f b p both (yes , also) = f yes , f also

  carry : ∀ {C D} → Inclusion C D → Inclusion D C →
          (p : Signed) (v : Verdict) → Status C p v → Status D p v
  carry f b = carryProofs (transport f) (transport b)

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

module AnswerHistory where
  open import Base using (trans; sym)
  open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to pair)
  open KnowledgeOrder using (status-monotone; ⊑-antisym)

  -- Mark a private answer between whole scripts. The actual endpoint
  -- may present the grants of Δ in a different order.
  record Checkpoint (Γ Δ : World) (s : Voice) (p : Signed) (v : Verdict) : Set₁ where
    constructor mark
    field
      {middle finish} : World
      prefix : Script Γ middle
      evidence : Status (middle s) p v
      suffix : Script middle finish
      toFinal : (u : Voice) → Inclusion (finish u) (Δ u)
      fromFinal : (u : Voice) → Inclusion (Δ u) (finish u)

    script : Script Γ finish
    script = prefix then answer s p v evidence then suffix

    observe : (u : Voice) (q : Signed) (w : Verdict) →
              Status (finish u) q w → Status (Δ u) q w
    observe u = ExtensionExchange.carry (toFinal u) (fromFinal u)

    restore : (u : Voice) (q : Signed) (w : Verdict) →
              Status (Δ u) q w → Status (finish u) q w
    restore u = ExtensionExchange.carry (fromFinal u) (toFinal u)

  Determined : World → World → Voice → Signed → Set₁
  Determined Γ Δ s p = ∀ {v w} → Checkpoint Γ Δ s p v → Checkpoint Γ Δ s p w → v ≡ w

  -- A report supplies a nonempty turn on either side of the question.
  criterion : ∀ {Γ Δ s p v w} → Script Γ Δ → Status (Γ s) p v → Status (Δ s) p w →
              Σ (Determined Γ Δ s p → v ≡ w) (λ _ → v ≡ w → Determined Γ Δ s p)
  criterion {Γ} {Δ} {s} {p} {v} {w} x start end = pair necessary sufficient
    where
    necessary : Determined Γ Δ s p → v ≡ w
    necessary same = same (mark (report s p) start x (λ _ g → g) (λ _ g → g))
                          (mark x end (report s p) (λ _ g → g) (λ _ g → g))

    fixed : ∀ {u} → v ≡ w → Checkpoint Γ Δ s p u → v ≡ u
    fixed {u} refl c = ⊑-antisym
      (status-monotone p v u (preserveSpeaker prefix s) start evidence)
      (status-monotone p u v (preserveSpeaker suffix s) evidence (restore s p v end))
      where open Checkpoint c

    sufficient : v ≡ w → Determined Γ Δ s p
    sufficient eq a b = trans (sym (fixed eq a)) (fixed eq b)

  open ExtensionExchange using (module Agreement; afterBook; afterCommit)

  bookFirst : Checkpoint Empty Δ₂ B title unsettled
  bookFirst = mark (adopt A d-431) afterBook (commit B title) (λ _ g → g) (λ _ g → g)

  assentFirst : Checkpoint Empty Δ₂ B title supported
  assentFirst = mark (commit B title) afterCommit (adopt A d-431)
                     Agreement.backward Agreement.forward

  separation : Determined Empty Δ₂ B title → ⊥
  separation same = different (same bookFirst assentFirst)
    where
    different : unsettled ≡ supported → ⊥
    different ()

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

module PriorPath where
  open import Base using (⊤; tt; _≢_)

  -- Each commitment is tested in its own input world.
  Ready : ∀ {Γ Δ} → Voice → Script Γ Δ → Set
  Ready t (commit {Γ} s p) = s ≡ t → Derive (Γ t) p
  Ready t (adopt s _) = s ≢ t
  Ready t (x then y) = Ready t x × Ready t y
  Ready t _ = ⊤

  OtherBooks : ∀ {Γ Δ} → Voice → Script Γ Δ → Set
  OtherBooks t (adopt s _) = s ≢ t
  OtherBooks t (x then y) = OtherBooks t x × OtherBooks t y
  OtherBooks t _ = ⊤

  -- To reverse one part, go forward through the other part.
  necessary : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) →
              OtherBooks t x → Transport (Δ t) (Γ t) → Ready t x
  necessary t (commit s p) _ b e = b (given (new e))
  necessary t (adopt s d) diff b = diff
  necessary t (x then y) (l , r) b =
    necessary t x l (λ h → b (preserveSpeaker y t h)) ,
    necessary t y r (λ h → preserveSpeaker x t (b h))
  necessary t (report _ _) _ b = tt
  necessary t (answer _ _ _ _) _ b = tt
  necessary t (joint _ _) _ b = tt
  necessary t (within _) _ b = tt

  -- Attribution imports Conversation. Its substitute supplies this argument.
  module _ (subst : ∀ {C D : Scope} →
              (∀ {d} → C (book d) → D (book d)) →
              (∀ {p} → C (local p) → Derive D p) → Transport C D) where
    back : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) →
           Ready t x → Transport (Δ t) (Γ t)
    back t (commit {Γ} s p) prior = subst books locals
      where
      books : ∀ {d} → Extend Γ s (local p) t (book d) → Γ t (book d)
      books (old g) = g

      locals : ∀ {q} → Extend Γ s (local p) t (local q) → Derive (Γ t) q
      locals (old g) = given g
      locals (new e) = prior e
    back t (adopt _ _) diff = transport (privateToSpeaker diff)
    back t (x then y) (l , r) h = back t x l (back t y r h)
    back t (report _ _) _ h = h
    back t (answer _ _ _ _) _ h = h
    back t (joint _ _) _ h = h
    back t (within _) _ h = h

    forwardStatus : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → Ready t x →
      (p : Signed) (v : Verdict) → Status (Γ t) p v → Status (Δ t) p v
    forwardStatus t x ok = ExtensionExchange.carryProofs (preserveSpeaker x t) (back t x ok)

    backwardStatus : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → Ready t x →
      (p : Signed) (v : Verdict) → Status (Δ t) p v → Status (Γ t) p v
    backwardStatus t x ok = ExtensionExchange.carryProofs (back t x ok) (preserveSpeaker x t)

  letter once twice : World
  letter = Extend Empty B (book d-431)
  once = Extend letter B (local title)
  twice = Extend once B (local title)

  inferred : Derive (letter B) title
  inferred = rule-title (rule-birth (from-431-1 (new refl)) (from-431-3 (new refl)))
                        (from-431-2 (new refl))

  noLocal : letter B (local title) → ⊥
  noLocal (old ())

  repeated : once B (local title)
  repeated = new refl

  example : Script letter twice
  example = commit B title then
            within (commit B (opposite title) then within (adopt B d-681)) then
            commit B title

  readyExample : Ready B example
  readyExample = (λ _ → inferred) , tt , (λ _ → given repeated)

module GrantContraction where
  open import Base using (_≢_)
  open ExtensionExchange using (carry)

  -- The earlier occurrence may lie behind intervening extensions.
  module For (Γ : World) (s : Voice) (g : Grant) (prior : Γ s g) where
    Δ = Extend Γ s g

    retract : (t : Voice) → Inclusion (Δ t) (Γ t)
    retract t (old h) = h
    retract .s (new refl) = prior

    speakerForward : (t : Voice) (p : Signed) (v : Verdict) →
                     Status (Γ t) p v → Status (Δ t) p v
    speakerForward t = carry old (retract t)

    speakerBackward : (t : Voice) (p : Signed) (v : Verdict) →
                      Status (Δ t) p v → Status (Γ t) p v
    speakerBackward t = carry (retract t) old

    keep : Inclusion (Pool Γ) (Pool Δ)
    keep (via t h) = via t (old h)

    shrink : Inclusion (Pool Δ) (Pool Γ)
    shrink (via t h) = via t (retract t h)

    poolForward : (p : Signed) (v : Verdict) →
                  Status (Pool Γ) p v → Status (Pool Δ) p v
    poolForward = carry keep shrink

    poolBackward : (p : Signed) (v : Verdict) →
                   Status (Pool Δ) p v → Status (Pool Γ) p v
    poolBackward = carry shrink keep

  module Commit (Γ : World) (s : Voice) (p : Signed) where
    once = Extend Γ s (local p)
    open For once s (local p) (new refl) public

    earlier latest : Derive (Δ s) p
    earlier = given (old (new refl))
    latest = given (new refl)

    distinct : earlier ≢ latest
    distinct ()

    merged : transport (retract s) earlier ≡ transport (retract s) latest
    merged = refl

  -- A already supplied the birth. B can now finish the argument alone.
  withB = Extend Γ₃ B (local birth)

  privateTitle : Derive (withB B) title
  privateTitle = rule-title (rule-birth (given (old (new refl))) (given (new refl)))
                            (given (old (old (new refl))))

  noReturn : Transport (withB B) (Γ₃ B) → ⊥
  noReturn back = neither B (back privateTitle)

module FactPath where
  open import Base using (⊤; tt)
  open KnowledgeOrder.Semantics
  open KnowledgeOrder.VerdictMeet.Passion using (letter28; anathema12)
  open KnowledgeOrder.Letters using (replace-book)

  -- One local sign or all the clauses of a book, in the input world.
  Prior : World → Voice → Voice → Grant → Set
  Prior Γ t s g = s ≡ t → ∀ {p} → Fact g p → Derive (Γ t) p

  Ready : ∀ {Γ Δ} → Voice → Script Γ Δ → Set
  Ready t (commit {Γ} s p) = Prior Γ t s (local p)
  Ready t (adopt {Γ} s d) = Prior Γ t s (book d)
  Ready t (x then y) = Ready t x × Ready t y
  Ready t _ = ⊤

  necessary : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) →
              Transport (Δ t) (Γ t) → Ready t x
  necessary t (commit s p) b e f = b (read-fact (new e) f)
  necessary t (adopt s d) b e f = b (read-fact (new e) f)
  necessary t (x then y) b =
    necessary t x (λ h → b (preserveSpeaker y t h)) ,
    necessary t y (λ h → preserveSpeaker x t (b h))
  necessary t (report _ _) _ = tt
  necessary t (answer _ _ _ _) _ = tt
  necessary t (joint _ _) _ = tt
  necessary t (within _) _ = tt

  -- Every old model already validates each new leaf.
  extendModel : ∀ {Γ t s g} → Prior Γ t s g → Restriction (Extend Γ s g t) (Γ t)
  extendModel prior m (grant (old h) f) = m (grant h f)
  extendModel prior m (grant (new e) f) = least m (prior e f)
  extendModel prior m (fire r) = m (fire r)

  back : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → Ready t x → Transport (Δ t) (Γ t)
  back t (commit _ _) prior = preserve (extendModel prior)
  back t (adopt _ _) prior = preserve (extendModel prior)
  back t (x then y) (l , r) h = back t x l (back t y r h)
  back t (report _ _) _ h = h
  back t (answer _ _ _ _) _ h = h
  back t (joint _ _) _ h = h
  back t (within _) _ h = h

  -- Two interfaces to the leaves of the same compositional condition.
  commitment : ∀ {Γ} (t s : Voice) (p : Signed) →
    (Ready t (commit {Γ} s p) → (s ≡ t → Derive (Γ t) p)) ×
    ((s ≡ t → Derive (Γ t) p) → Ready t (commit {Γ} s p))
  commitment t s p = (λ ok e → ok e fact-given) , (λ prior e → λ { fact-given → prior e })

  adoption : ∀ {Γ} (t s : Voice) (d : Doc) →
    (Ready t (adopt {Γ} s d) → Transport (Extend Γ s (book d) t) (Γ t)) ×
    (Transport (Extend Γ s (book d) t) (Γ t) → Ready t (adopt {Γ} s d))
  adoption t s d = back t (adopt s d) , necessary t (adopt s d)

  forwardStatus : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → Ready t x →
    (p : Signed) (v : Verdict) → Status (Γ t) p v → Status (Δ t) p v
  forwardStatus t x ok = ExtensionExchange.carryProofs (preserveSpeaker x t) (back t x ok)

  backwardStatus : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → Ready t x →
    (p : Signed) (v : Verdict) → Status (Δ t) p v → Status (Γ t) p v
  backwardStatus t x ok = ExtensionExchange.carryProofs (back t x ok) (preserveSpeaker x t)

  fromPrior : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) → PriorPath.Ready t x → Ready t x
  fromPrior t (commit _ _) prior e fact-given = prior e
  fromPrior t (adopt _ _) diff e = ⊥-elim (diff e)
  fromPrior t (x then y) (l , r) = fromPrior t x l , fromPrior t y r
  fromPrior t (report _ _) _ = tt
  fromPrior t (answer _ _ _ _) _ = tt
  fromPrior t (joint _ _) _ = tt
  fromPrior t (within _) _ = tt

  toPrior : ∀ {Γ Δ} (t : Voice) (x : Script Γ Δ) →
            PriorPath.OtherBooks t x → Ready t x → PriorPath.Ready t x
  toPrior t x other ok = PriorPath.necessary t x other (back t x ok)

  leo letters : World
  leo = Extend Empty B (book d-Leo28)
  letters = Extend leo B (book d-Cyril12)

  noCyril : leo B (book d-Cyril12) → ⊥
  noCyril (old ())

  addition : Script leo letters
  addition = adopt B d-Cyril12

  afterLeo : Ready B addition
  afterLeo _ f = transport (λ { letter28 → new refl })
                          (replace-book (read-fact anathema12 f))

  letterStatus : (p : Signed) (v : Verdict) →
    (Status (leo B) p v → Status (letters B) p v) ×
    (Status (letters B) p v → Status (leo B) p v)
  letterStatus p v = forwardStatus B addition afterLeo p v ,
                     backwardStatus B addition afterLeo p v

  -- Suffering alone covers the first clause but cannot supply the second.
  event : World
  event = Extend Empty B (local (affirm (p-suffered t-word t-human)))

  missing : Derive (event B) (affirm (p-crucified t-word t-human)) → ⊥
  missing (given (old ()))
  missing (from-Cyril12-2 (old ()))
  missing (from-Leo28-1 (old ()))
  missing (from-553-14 (old ()))

  noReturn : Transport (Extend event B (book d-Cyril12) B) (event B) → ⊥
  noReturn b = missing (necessary B (adopt B d-Cyril12) b refl fact-from-Cyril12-2)

module TitlePath where
  open PriorPath using (letter; once; twice; inferred; noLocal)

  firstBack : Transport (once B) (letter B)
  firstBack = FactPath.back B (commit B title)
              (Base.snd (FactPath.commitment {letter} B B title) (λ _ → inferred))

  noInclusion : Inclusion (once B) (letter B) → ⊥
  noInclusion shrink = noLocal (shrink (new refl))

  module Repeat = GrantContraction.Commit letter B title

  repeatInclusion : Inclusion (twice B) (once B)
  repeatInclusion = Repeat.retract B

  freshBook : Transport (letter B) (Empty B) → ⊥
  freshBook back = Base.fst PrivatePath.before (back inferred)

-- A prefix before one fixed private question. Read from the first turn.
-- The index lists the grants visible to that speaker, including shared books.
module Renumber where
  open import Agda.Builtin.List using (List; []; _∷_)
  open import Agda.Builtin.Nat using (Nat; suc)
  open import Base using (cong; sym)
  open import StatusLaws using (status-unique)

  data Trace : List Grant → Set where
    end : Trace []
    see : ∀ {xs} (g : Grant) → Trace xs → Trace (g ∷ xs)
    other : ∀ {xs} (g : Grant) → Trace xs → Trace xs

  -- A leaf names an actual global occurrence. No leaf can cite a hidden turn.
  data At : ∀ {xs} → Trace xs → Scope where
    here : ∀ {xs g} {t : Trace xs} → At (see g t) g
    later : ∀ {xs g h} {t : Trace xs} → At t g → At (see h t) g
    skip : ∀ {xs g h} {t : Trace xs} → At t g → At (other h t) g

  turn : ∀ {xs g} {t : Trace xs} → At t g → Nat
  turn here = 1
  turn (later i) = suc (turn i)
  turn (skip i) = suc (turn i)

  -- Even repeated grants keep distinct positions in the speaker's list.
  data Slot : List Grant → Scope where
    first : ∀ {xs g} → Slot (g ∷ xs) g
    next : ∀ {xs g h} → Slot xs g → Slot (h ∷ xs) g

  rank : ∀ {xs} {t : Trace xs} → Inclusion (At t) (Slot xs)
  rank here = first
  rank (later i) = next (rank i)
  rank (skip i) = rank i

  locate : ∀ {xs} (t : Trace xs) → Inclusion (Slot xs) (At t)
  locate (see _ _) first = here
  locate (see _ t) (next i) = later (locate t i)
  locate (other _ t) i = skip (locate t i)

  rank-locate : ∀ {xs g} (t : Trace xs) (i : Slot xs g) → rank (locate t i) ≡ i
  rank-locate (see _ _) first = refl
  rank-locate (see _ t) (next i) = cong next (rank-locate t i)
  rank-locate (other _ t) i = rank-locate t i

  locate-rank : ∀ {xs g} {t : Trace xs} (i : At t g) → locate t (rank i) ≡ i
  locate-rank here = refl
  locate-rank (later i) = cong later (locate-rank i)
  locate-rank (skip i) = cong skip (locate-rank i)

  move : ∀ {xs} {s : Trace xs} (t : Trace xs) → Inclusion (At s) (At t)
  move t i = locate t (rank i)

  project : ∀ {xs} {s : Trace xs} → Transport (At s) (Slot xs)
  project = transport rank

  renumber : ∀ {xs} {s : Trace xs} (t : Trace xs) → Transport (At s) (At t)
  renumber t = transport (move t)

  Related : ∀ {xs p} {s t : Trace xs} → Derive (At s) p → Derive (At t) p → Set
  Related d e = project d ≡ project e

  -- A commuting triangle of grant maps lifts to equality of complete trees.
  -- Documentary constructors retain their clause, rules their ordered children.
  module Triangle {C D E : Scope} (f : Inclusion C D) (k : Inclusion D E)
                  (h : Inclusion C E) (commute : ∀ {g} (i : C g) → k (f i) ≡ h i) where
    lift : ∀ {p} (d : Derive C p) → transport k (transport f d) ≡ transport h d
    lift (given i) = cong given (commute i)
    lift (from-325-1 i) = cong from-325-1 (commute i)
    lift (from-325-2 i) = cong from-325-2 (commute i)
    lift (from-325-3 i) = cong from-325-3 (commute i)
    lift (from-325-4 i) = cong from-325-4 (commute i)
    lift (from-325-5 i) = cong from-325-5 (commute i)
    lift (from-Arius-1 i) = cong from-Arius-1 (commute i)
    lift (from-Arius-2 i) = cong from-Arius-2 (commute i)
    lift (from-Arius-3 i) = cong from-Arius-3 (commute i)
    lift (from-362-1 i) = cong from-362-1 (commute i)
    lift (from-362-2 i) = cong from-362-2 (commute i)
    lift (from-362-3 i) = cong from-362-3 (commute i)
    lift (from-Tert25-1 i) = cong from-Tert25-1 (commute i)
    lift (from-381-1 i) = cong from-381-1 (commute i)
    lift (from-381-2 i) = cong from-381-2 (commute i)
    lift (from-381-3 i) = cong from-381-3 (commute i)
    lift (from-381-4 i) = cong from-381-4 (commute i)
    lift (from-381-5 i) = cong from-381-5 (commute i)
    lift (from-381-6 i) = cong from-381-6 (commute i)
    lift (from-381-7 i) = cong from-381-7 (commute i)
    lift (from-382-1 i) = cong from-382-1 (commute i)
    lift (from-382-2 i) = cong from-382-2 (commute i)
    lift (from-382-3 i) = cong from-382-3 (commute i)
    lift (from-382-4 i) = cong from-382-4 (commute i)
    lift (from-382-5 i) = cong from-382-5 (commute i)
    lift (from-382-6 i) = cong from-382-6 (commute i)
    lift (from-431-1 i) = cong from-431-1 (commute i)
    lift (from-431-2 i) = cong from-431-2 (commute i)
    lift (from-431-3 i) = cong from-431-3 (commute i)
    lift (from-431-4 i) = cong from-431-4 (commute i)
    lift (from-431-5 i) = cong from-431-5 (commute i)
    lift (from-431-6 i) = cong from-431-6 (commute i)
    lift (from-431-7 i) = cong from-431-7 (commute i)
    lift (from-431-8 i) = cong from-431-8 (commute i)
    lift (from-431-9 i) = cong from-431-9 (commute i)
    lift (from-Nestorius-1 i) = cong from-Nestorius-1 (commute i)
    lift (from-Nestorius-2 i) = cong from-Nestorius-2 (commute i)
    lift (from-Nestorius-3 i) = cong from-Nestorius-3 (commute i)
    lift (from-Nestorius-4 i) = cong from-Nestorius-4 (commute i)
    lift (from-1994-1 i) = cong from-1994-1 (commute i)
    lift (from-1994-2 i) = cong from-1994-2 (commute i)
    lift (from-1994-3 i) = cong from-1994-3 (commute i)
    lift (from-1994-4 i) = cong from-1994-4 (commute i)
    lift (from-1994-5 i) = cong from-1994-5 (commute i)
    lift (from-1994-6 i) = cong from-1994-6 (commute i)
    lift (from-Cyril12-1 i) = cong from-Cyril12-1 (commute i)
    lift (from-Cyril12-2 i) = cong from-Cyril12-2 (commute i)
    lift (from-Leo28-1 i) = cong from-Leo28-1 (commute i)
    lift (from-451-1 i) = cong from-451-1 (commute i)
    lift (from-451-2 i) = cong from-451-2 (commute i)
    lift (from-451-3 i) = cong from-451-3 (commute i)
    lift (from-451-4 i) = cong from-451-4 (commute i)
    lift (from-451-5 i) = cong from-451-5 (commute i)
    lift (from-451-6 i) = cong from-451-6 (commute i)
    lift (from-451-7 i) = cong from-451-7 (commute i)
    lift (from-451-8 i) = cong from-451-8 (commute i)
    lift (from-451-9 i) = cong from-451-9 (commute i)
    lift (from-451-10 i) = cong from-451-10 (commute i)
    lift (from-451-11 i) = cong from-451-11 (commute i)
    lift (from-451-12 i) = cong from-451-12 (commute i)
    lift (from-451-13 i) = cong from-451-13 (commute i)
    lift (from-451-14 i) = cong from-451-14 (commute i)
    lift (from-Vincent14-1 i) = cong from-Vincent14-1 (commute i)
    lift (from-Vincent14-2 i) = cong from-Vincent14-2 (commute i)
    lift (from-Vincent14-3 i) = cong from-Vincent14-3 (commute i)
    lift (from-553-1 i) = cong from-553-1 (commute i)
    lift (from-553-2 i) = cong from-553-2 (commute i)
    lift (from-553-3 i) = cong from-553-3 (commute i)
    lift (from-553-4 i) = cong from-553-4 (commute i)
    lift (from-553-5 i) = cong from-553-5 (commute i)
    lift (from-553-6 i) = cong from-553-6 (commute i)
    lift (from-553-7 i) = cong from-553-7 (commute i)
    lift (from-553-8 i) = cong from-553-8 (commute i)
    lift (from-553-9 i) = cong from-553-9 (commute i)
    lift (from-553-10 i) = cong from-553-10 (commute i)
    lift (from-553-11 i) = cong from-553-11 (commute i)
    lift (from-553-12 i) = cong from-553-12 (commute i)
    lift (from-553-13 i) = cong from-553-13 (commute i)
    lift (from-553-14 i) = cong from-553-14 (commute i)
    lift (from-553-15 i) = cong from-553-15 (commute i)
    lift (from-681-1 i) = cong from-681-1 (commute i)
    lift (from-681-2 i) = cong from-681-2 (commute i)
    lift (from-681-3 i) = cong from-681-3 (commute i)
    lift (from-681-4 i) = cong from-681-4 (commute i)
    lift (from-681-5 i) = cong from-681-5 (commute i)
    lift (from-681-6 i) = cong from-681-6 (commute i)
    lift (from-681-7 i) = cong from-681-7 (commute i)
    lift (from-681-8 i) = cong from-681-8 (commute i)
    lift (from-681-9 i) = cong from-681-9 (commute i)
    lift (from-681-10 i) = cong from-681-10 (commute i)
    lift (from-2014-1 i) = cong from-2014-1 (commute i)
    lift (from-2014-2 i) = cong from-2014-2 (commute i)
    lift (from-2014-3 i) = cong from-2014-3 (commute i)
    lift (from-2014-4 i) = cong from-2014-4 (commute i)
    lift (from-2014-5 i) = cong from-2014-5 (commute i)
    lift (from-2014-6 i) = cong from-2014-6 (commute i)
    lift (from-2014-7 i) = cong from-2014-7 (commute i)
    lift (from-2014-8 i) = cong from-2014-8 (commute i)
    lift (from-787-1 i) = cong from-787-1 (commute i)
    lift (from-787-2 i) = cong from-787-2 (commute i)
    lift (from-787-3 i) = cong from-787-3 (commute i)
    lift (from-787-4 i) = cong from-787-4 (commute i)
    lift (from-1439-1 i) = cong from-1439-1 (commute i)
    lift (from-1439-2 i) = cong from-1439-2 (commute i)
    lift (from-Gregory101-1 i) = cong from-Gregory101-1 (commute i)
    lift (from-Gregory101-2 i) = cong from-Gregory101-2 (commute i)
    lift (from-Gregory101-3 i) = cong from-Gregory101-3 (commute i)
    lift (from-Gregory101-4 i) = cong from-Gregory101-4 (commute i)
    lift (from-Gregory101-5 i) = cong from-Gregory101-5 (commute i)
    lift (from-John1526-1 i) = cong from-John1526-1 (commute i)
    lift (from-Quicumque-1 i) = cong from-Quicumque-1 (commute i)
    lift (from-Quicumque-2 i) = cong from-Quicumque-2 (commute i)
    lift (from-Quicumque-3 i) = cong from-Quicumque-3 (commute i)
    lift (from-Augustine5-1 i) = cong from-Augustine5-1 (commute i)
    lift (from-Augustine5-2 i) = cong from-Augustine5-2 (commute i)
    lift (rule-healing p q) rewrite lift p | lift q = refl
    lift (rule-birth p q) rewrite lift p | lift q = refl
    lift (rule-passion p q) rewrite lift p | lift q = refl
    lift (rule-cross p) rewrite lift p = refl
    lift (rule-united p q r) rewrite lift p | lift q | lift r = refl
    lift (rule-title p q) rewrite lift p | lift q = refl
    lift (rule-jointfather p) rewrite lift p = refl
    lift (rule-jointson p) rewrite lift p = refl
    lift (rule-jointnotsole p) rewrite lift p = refl
    lift (rule-solefather p) rewrite lift p = refl
    lift (rule-solenotson p) rewrite lift p = refl
    lift (rule-solejoint p) rewrite lift p = refl
    lift (rule-honour p q) rewrite lift p | lift q = refl
    lift (rule-essencesOneExcludesTwo p) rewrite lift p = refl
    lift (rule-essencesOneExcludesThree p) rewrite lift p = refl
    lift (rule-essencesTwoExcludesOne p) rewrite lift p = refl
    lift (rule-essencesTwoExcludesThree p) rewrite lift p = refl
    lift (rule-essencesThreeExcludesOne p) rewrite lift p = refl
    lift (rule-essencesThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-hypostasesOneExcludesTwo p) rewrite lift p = refl
    lift (rule-hypostasesOneExcludesThree p) rewrite lift p = refl
    lift (rule-hypostasesTwoExcludesOne p) rewrite lift p = refl
    lift (rule-hypostasesTwoExcludesThree p) rewrite lift p = refl
    lift (rule-hypostasesThreeExcludesOne p) rewrite lift p = refl
    lift (rule-hypostasesThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-subjectsOneExcludesTwo p) rewrite lift p = refl
    lift (rule-subjectsOneExcludesThree p) rewrite lift p = refl
    lift (rule-subjectsTwoExcludesOne p) rewrite lift p = refl
    lift (rule-subjectsTwoExcludesThree p) rewrite lift p = refl
    lift (rule-subjectsThreeExcludesOne p) rewrite lift p = refl
    lift (rule-subjectsThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-naturesOneExcludesTwo p) rewrite lift p = refl
    lift (rule-naturesOneExcludesThree p) rewrite lift p = refl
    lift (rule-naturesTwoExcludesOne p) rewrite lift p = refl
    lift (rule-naturesTwoExcludesThree p) rewrite lift p = refl
    lift (rule-naturesThreeExcludesOne p) rewrite lift p = refl
    lift (rule-naturesThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-naturalwillsOneExcludesTwo p) rewrite lift p = refl
    lift (rule-naturalwillsOneExcludesThree p) rewrite lift p = refl
    lift (rule-naturalwillsTwoExcludesOne p) rewrite lift p = refl
    lift (rule-naturalwillsTwoExcludesThree p) rewrite lift p = refl
    lift (rule-naturalwillsThreeExcludesOne p) rewrite lift p = refl
    lift (rule-naturalwillsThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-personalwillsOneExcludesTwo p) rewrite lift p = refl
    lift (rule-personalwillsOneExcludesThree p) rewrite lift p = refl
    lift (rule-personalwillsTwoExcludesOne p) rewrite lift p = refl
    lift (rule-personalwillsTwoExcludesThree p) rewrite lift p = refl
    lift (rule-personalwillsThreeExcludesOne p) rewrite lift p = refl
    lift (rule-personalwillsThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-operationsOneExcludesTwo p) rewrite lift p = refl
    lift (rule-operationsOneExcludesThree p) rewrite lift p = refl
    lift (rule-operationsTwoExcludesOne p) rewrite lift p = refl
    lift (rule-operationsTwoExcludesThree p) rewrite lift p = refl
    lift (rule-operationsThreeExcludesOne p) rewrite lift p = refl
    lift (rule-operationsThreeExcludesTwo p) rewrite lift p = refl
    lift (rule-principlesOneExcludesTwo p) rewrite lift p = refl
    lift (rule-principlesOneExcludesThree p) rewrite lift p = refl
    lift (rule-principlesTwoExcludesOne p) rewrite lift p = refl
    lift (rule-principlesTwoExcludesThree p) rewrite lift p = refl
    lift (rule-principlesThreeExcludesOne p) rewrite lift p = refl
    lift (rule-principlesThreeExcludesTwo p) rewrite lift p = refl

  invariant : ∀ {xs p} {s : Trace xs} (t : Trace xs) (d : Derive (At s) p) →
              Related d (renumber t d)
  invariant t d = sym (Triangle.lift (move t) rank rank (λ i → rank-locate t (rank i)) d)

  sameVerdict : ∀ {xs p v w} {s t : Trace xs} →
                Status (At s) p v → Status (At t) p w → v ≡ w
  sameVerdict {p = p} {v} {w} {s} {t} a b =
    status-unique v w (ExtensionExchange.carry (move t) (move s) p v a) b

  plain shifted : Trace (local birth ∷ local identity ∷ local deity ∷ [])
  plain = see (local birth) (see (local identity) (see (local deity) end))
  shifted = other (book d-431) (see (local birth) (other (local title)
              (see (local identity) (see (local deity) end))))

  argument : Derive (At plain) title
  argument = rule-title (rule-birth (given (later here)) (given here))
                        (given (later (later here)))

  shiftedArgument : Derive (At shifted) title
  shiftedArgument = rule-title
    (rule-birth (given (skip (later (skip here)))) (given (skip here)))
    (given (skip (later (skip (later here)))))

  example : Related argument shiftedArgument
  example = invariant shifted argument

  birthTurn : At plain (local birth)
  birthTurn = here

  identityTurn : At plain (local identity)
  identityTurn = later here

  numbers : (turn (move shifted birthTurn) ≡ 2) × (turn (move shifted identityTurn) ≡ 4)
  numbers = refl , refl

  -- A shared book must be visible. Treating it as another private
  -- insertion would require the following impossible reverse transport.
  privateBook : Trace []
  privateBook = other (book d-431) end

  sharedBook : Trace (book d-431 ∷ [])
  sharedBook = see (book d-431) end

  fromShared : Derive (At sharedBook) title
  fromShared = rule-title (rule-birth (from-431-1 here) (from-431-3 here))
                          (from-431-2 here)

  noPrivate : Derive (At privateBook) title → ⊥
  noPrivate d = Base.fst PrivatePath.before (transport empty d)
    where
    empty : Inclusion (At privateBook) (Empty B)
    empty (skip ())

  sharing : Transport (At sharedBook) (At privateBook) → ⊥
  sharing back = noPrivate (back fromShared)
