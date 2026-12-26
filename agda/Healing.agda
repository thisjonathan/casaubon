{-# OPTIONS --safe --without-K #-}
module Healing where

-- Three readings of Gregory of Nazianzus, Letter 101. Compare
-- sources/12-gregory. The calculus of signed reports and the constructive
-- reading below deliberately have different notions of negation.
open import Councils

module Reports where
  mind healing maxim : Signed
  mind = affirm (p-mind t-word)
  healing = affirm (p-healed t-intellect)
  maxim = affirm (p-requires t-intellect)

  -- Assume exactly the maxim and the healing of the intellect.
  data Reader : Grant → Set where
    premise : Reader (local maxim)
    hope : Reader (local healing)

  -- The calculus has no inference by contraposition.
  noAffirmation : Derive Reader mind → ⊥
  noAffirmation (given ())
  noAffirmation (from-382-6 ())
  noAffirmation (from-451-6 ())
  noAffirmation (from-553-5 ())
  noAffirmation (from-681-3 ())
  noAffirmation (from-Gregory101-1 ())

  undecided : Status Reader mind unsettled
  undecided = noAffirmation , λ { (given ()) }

  -- Add an explicit denial of the assumed mind. The two signs of
  -- healing can now both be derived. Neither is erased.
  data Trial : Grant → Set where
    keep : ∀ {g} → Reader g → Trial g
    denyMind : Trial (local (opposite mind))

  conflict : Status Trial healing both
  conflict = given (keep hope) , rule-healing (given (keep premise)) (given denyMind)

  -- Gregory's fuller argument has the premise directly.
  data Letter : Grant → Set where
    read : Letter (book d-Gregory101)

  author : Derive Letter mind
  author = from-Gregory101-1 read

module Constructive (A H : Set) where
  -- A = the Word assumed the human intellect, H = it is healed.
  Neg : Set → Set
  Neg P = P → ⊥

  Maxim = Neg A → Neg H

  cannotOmit : Maxim → H → Neg (Neg A)
  cannotOmit rule h missing = rule missing h

  data Decision (P : Set) : Set where
    yes : P → Decision P
    no  : Neg P → Decision P

  recover : Decision A → Maxim → H → A
  recover (yes a) _ _ = a
  recover (no n) rule h with cannotOmit rule h n
  ... | ()

-- The unrestricted converse would imply double-negation elimination.
-- Instantiate H by the unit type. This identifies the extra principle
-- required if the argument is meant to be uniform in A and H.
open import Agda.Builtin.Unit using (⊤; tt)

Converse : Set₁
Converse = (A H : Set) → Constructive.Maxim A H → H → A

DNE : Set₁
DNE = (A : Set) → ((A → ⊥) → ⊥) → A

converseImpliesDNE : Converse → DNE
converseImpliesDNE f A nn = f A ⊤ (λ n _ → nn n) tt

dneImpliesConverse : DNE → Converse
dneImpliesConverse f A H r h = f A (Constructive.cannotOmit A H r h)

module Inversion where
  open Reports
  open import Base using (snd)

  -- Can every denial of healing be traced back to a denial of assumption?
  Reverse : (Grant → Set) → Set
  Reverse Γ = Derive Γ (opposite healing) → Derive Γ (opposite mind)

  -- Only the local leaf needs an extra explanation.
  LocalCase : (Grant → Set) → Set
  LocalCase Γ = Γ (local (opposite healing)) → Derive Γ (opposite mind)

  invert : ∀ {Γ} → LocalCase Γ → Reverse Γ
  invert explain (given g) = explain g
  invert _ (rule-healing _ objection) = objection

  necessary : ∀ {Γ} → Reverse Γ → LocalCase Γ
  necessary reverse g = reverse (given g)

  trialDenial : Derive Trial (opposite mind)
  trialDenial = invert (λ { (keep ()) }) (snd conflict)

  -- Keep the same reader but deny healing directly instead.
  data Direct : Grant → Set where
    retain : ∀ {g} → Reader g → Direct g
    denyHealing : Direct (local (opposite healing))

  directConflict : Status Direct healing both
  directConflict = given (retain hope) , given denyHealing

  noDenial : Derive Direct (opposite mind) → ⊥
  noDenial (given (retain ()))

  noReverse : Reverse Direct → ⊥
  noReverse reverse = noDenial (necessary reverse denyHealing)

  -- Interpreting A and H as affirmative derivability already fails
  -- in Reader, before either objection. Reader grants the signed maxim.
  noConstructiveMaxim :
    Constructive.Maxim (Derive Reader mind) (Derive Reader healing) → ⊥
  noConstructiveMaxim m = m noAffirmation (given hope)

module StableAssumption where
  open import Base using (⊥-elim)
  open Reports

  Stable : Set → Set
  Stable A = ((A → ⊥) → ⊥) → A

  FixedRecovery : Set → Set → Set
  FixedRecovery A H = Constructive.Maxim A H → H → A

  conditionalStableImpliesFixedRecovery : ∀ {A H} → (H → Stable A) → FixedRecovery A H
  conditionalStableImpliesFixedRecovery {A} {H} stable rule h =
    stable h (Constructive.cannotOmit A H rule h)

  fixedRecoveryImpliesConditionalStable : ∀ {A H} → FixedRecovery A H → H → Stable A
  fixedRecoveryImpliesConditionalStable recover h nn = recover (λ n _ → nn n) h

  Recovery : Set → Set₁
  Recovery A = (H : Set) → Constructive.Maxim A H → H → A

  stableImpliesRecovery : ∀ {A} → Stable A → Recovery A
  stableImpliesRecovery {A} stable H rule h =
    stable (Constructive.cannotOmit A H rule h)

  recoveryImpliesStable : ∀ {A} → Recovery A → Stable A
  recoveryImpliesStable recover nn = recover ⊤ (λ n _ → nn n) tt

  -- Triple negation reduces to single negation without deciding P.
  stableNegation : ∀ {P : Set} → Stable (P → ⊥)
  stableNegation nnn p = nnn (λ n → n p)

  recoverNegation : ∀ {P : Set} → Recovery (P → ⊥)
  recoverNegation = stableImpliesRecovery stableNegation

  -- Even a stable target cannot turn a signed premise into a function.
  readerStable : Stable (Derive Reader mind)
  readerStable nn = ⊥-elim (nn noAffirmation)

  SignedRecovery : Set₁
  SignedRecovery = (Γ : Grant → Set) → Stable (Derive Γ mind) →
                   Derive Γ maxim → Derive Γ healing → Derive Γ mind

  noSignedRecovery : SignedRecovery → ⊥
  noSignedRecovery recover =
    noAffirmation (recover Reader readerStable (given premise) (given hope))

module JointClash where
  open Reports
  open import Base using (_≢_; refl; ⊥-elim)
  open import Conversation using (World; Voice; A; B; Pool; via)
  open import KnowledgeOrder using (transport)

  Separate : World → Set
  Separate Γ = (s : Voice) → Derive (Γ s) (opposite healing) → ⊥

  data Split (Γ : World) : Set where
    across : (s t : Voice) → s ≢ t → Derive (Γ s) maxim →
             Γ t (local (opposite mind)) → Split Γ

  combine : ∀ {Γ} → Split Γ → Derive (Pool Γ) (opposite healing)
  combine (across s t _ m g) = rule-healing (transport (via s) m) (given (via t g))

  -- A direct denial would already belong to its supplier. The maxim
  -- can come from a book, but the objection has only a local constructor.
  recover : ∀ {Γ} → Separate Γ → Derive (Pool Γ) (opposite healing) → Split Γ
  recover alone (given (via s g)) = ⊥-elim (alone s (given g))
  recover {Γ} alone (rule-healing m (given (via t g))) = locate m
    where
    supply : (s : Voice) → Derive (Γ s) maxim → Split Γ
    supply s p = across s t (λ { refl → alone s (rule-healing p (given g)) }) p g

    locate : Derive (Pool Γ) maxim → Split Γ
    locate (given (via s h)) = supply s (given h)
    locate (from-Gregory101-2 (via s h)) = supply s (from-Gregory101-2 h)

  -- Keep the reader intact and move the trial objection to B.
  data TrialWorld : World where
    reader : ∀ {g} → Reader g → TrialWorld A g
    objection : TrialWorld B (local (opposite mind))

  separate : Separate TrialWorld
  separate A h with Inversion.invert (λ { (reader ()) }) h
  ... | given (reader ())
  separate B (rule-healing (given ()) _)

  joint : Status (Pool TrialWorld) healing both
  joint = given (via A (reader hope)) ,
          combine (across A B (λ ()) (given (reader premise)) objection)

module PositiveHealing where
  open Reports
  open import Base using (_≡_; refl; _≢_; snd)

  -- The inverse of given preserves the actual witness, even in a clash.
  localGrant : ∀ {Γ} → Derive Γ healing → Γ (local healing)
  localGrant (given g) = g

  rebuild : ∀ {Γ} (p : Derive Γ healing) → given (localGrant p) ≡ p
  rebuild (given _) = refl

  -- Withhold every witness of this one grant, retaining all other grants.
  Withhold : (Grant → Set) → Grant → Set
  Withhold Γ g = Γ g × (g ≢ local healing)

  retainDenial : ∀ {Γ} → Derive Γ (opposite healing) →
                 Derive (Withhold Γ) (opposite healing)
  retainDenial (given g) = given (g , λ ())
  retainDenial (rule-healing m (given objection)) =
    rule-healing (retainMaxim m) (given (objection , λ ()))
    where
    retainMaxim : ∀ {Δ} → Derive Δ maxim → Derive (Withhold Δ) maxim
    retainMaxim (given g) = given (g , λ ())
    retainMaxim (from-Gregory101-2 g) = from-Gregory101-2 (g , λ ())

  withoutHope : ∀ {Γ} → Status Γ healing both → Status (Withhold Γ) healing opposed
  withoutHope (_ , denial) = (λ p → snd (localGrant p) refl) , retainDenial denial

  trial : Status (Withhold Trial) healing opposed
  trial = withoutHope conflict
