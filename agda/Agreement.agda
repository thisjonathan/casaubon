{-# OPTIONS --safe --without-K #-}
module Agreement where

open import Base using (_≡_; refl; sym; trans; fst; snd; tt; ⊥-elim)
open import Councils
open import Conversation
open import KnowledgeOrder using (transport)
open KnowledgeOrder.VerdictMeet using (meet; shared-opposite; _↔_)
import Pooling
open Pooling.TitleObservations using (Decision; yes; no)
open Pooling.DenialObservation using (Negative)

module SharedDisagreement where
  data Profile : Set where
    neitherVoice onlyA onlyB bothVoices : Profile

  answerAt : Profile → Voice → Verdict
  answerAt onlyA A = both
  answerAt onlyB B = both
  answerAt bothVoices _ = both
  answerAt _ _ = supported

  Fits : World → Signed → Profile → Set
  Fits Γ p r = (s : Voice) → Status (Γ s) p (answerAt r s)

  record Classified (Γ : World) (p : Signed) : Set where
    constructor classified
    field
      profile : Profile
      evidence : Fits Γ p profile

  classify : ∀ {Γ p} → Shared Γ p →
             ((s : Voice) → Decision (Derive (Γ s) (opposite p))) → Classified Γ p
  classify h d with d A | d B
  ... | no a  | no b  = classified neitherVoice λ where
    A → h A , a
    B → h B , b
  ... | yes a | no b  = classified onlyA λ where
    A → h A , a
    B → h B , b
  ... | no a  | yes b = classified onlyB λ where
    A → h A , a
    B → h B , b
  ... | yes a | yes b = classified bothVoices λ where
    A → h A , a
    B → h B , b

  -- Observers see membership at every sign, without proof identities.
  Same : World → World → Set
  Same Γ Δ = (q : Signed) → Shared Γ q ↔ Shared Δ q

  Determined : ∀ {X : Set} → Signed → (Profile → X) → Set₁
  Determined p f = ∀ {Γ Δ r t} → Fits Γ p r → Fits Δ p t → Same Γ Δ → f r ≡ f t

  ConstantOnThree : ∀ {X : Set} → (Profile → X) → Set
  ConstantOnThree f = (f onlyA ≡ f neitherVoice) × (f onlyB ≡ f neitherVoice)

  private
    Observed : Profile → Set
    Observed r = Negative (meet (answerAt r A) (answerAt r B))

    readOpposite : ∀ {Γ p r} → Fits Γ p r → Observed r ↔ Shared Γ (opposite p)
    readOpposite {Γ} {p} {r} h = split , λ k → snd law (k A , k B)
      where
      law = shared-opposite p (answerAt r A) (answerAt r B) (h A) (h B)
      split : Observed r → Shared Γ (opposite p)
      split x A = fst (fst law x)
      split x B = snd (fst law x)

    data Result {X : Set} (f : Profile → X) (r : Profile) : Set where
      present : Observed r → f r ≡ f bothVoices → Result f r
      missing : (Observed r → ⊥) → f r ≡ f neitherVoice → Result f r

    reduce : ∀ {X : Set} (f : Profile → X) → ConstantOnThree f →
             (r : Profile) → Result f r
    reduce f _ neitherVoice = missing (λ ()) refl
    reduce f (a , _) onlyA = missing (λ ()) a
    reduce f (_ , b) onlyB = missing (λ ()) b
    reduce f _ bothVoices = present tt refl

    transfer : ∀ {Γ Δ p r t} → Fits Γ p r → Fits Δ p t →
               (Shared Γ (opposite p) → Shared Δ (opposite p)) → Observed r → Observed t
    transfer {Γ} {Δ} {p} {r} {t} a b move h =
      snd (readOpposite {Δ} {p} {t} b) (move (fst (readOpposite {Γ} {p} {r} a) h))

  sufficient : ∀ {X : Set} {p} {f : Profile → X} → ConstantOnThree f → Determined p f
  sufficient {p = p} {f} eq {r = r} {t} a b same
    with reduce f eq r | reduce f eq t
  ... | present _ x | present _ y = trans x (sym y)
  ... | missing _ x | missing _ y = trans x (sym y)
  ... | present h _ | missing n _ = ⊥-elim (n (transfer a b (fst (same (opposite p))) h))
  ... | missing n _ | present h _ = ⊥-elim (n (transfer b a (snd (same (opposite p))) h))

  -- Give both voices the same starting scope. A challenged copy adds
  -- one local grant. An unchanged voice bounds the entire comparison.
  module Trial {C : Scope} {p : Signed} (start : Status C p supported) where
    D : Scope
    D = Extend (λ _ → C) A (local (opposite p)) A

    changed : Status D p both
    changed = transport old (fst start) , given (new refl)

    world : Profile → World
    world onlyA A = D
    world onlyB B = D
    world bothVoices _ = D
    world _ _ = C

    realize : (r : Profile) → Fits (world r) p r
    realize neitherVoice _ = start
    realize onlyA A = changed
    realize onlyA B = start
    realize onlyB A = start
    realize onlyB B = changed
    realize bothVoices _ = changed

    sameA : Same (world onlyA) (world neitherVoice)
    sameA q = (λ h _ → h B) , λ h → λ where
      A → transport old (h A)
      B → h B

    sameB : Same (world onlyB) (world neitherVoice)
    sameB q = (λ h _ → h A) , λ h → λ where
      A → h A
      B → transport old (h B)

  necessary : ∀ {X : Set} {C p} {f : Profile → X} →
              Status C p supported → Determined p f → ConstantOnThree f
  necessary start knows =
    knows (realize onlyA) (realize neitherVoice) sameA ,
    knows (realize onlyB) (realize neitherVoice) sameB
    where open Trial start

  cyril : (r : Profile) → Fits (Trial.world (initialSupport A) r) title r
  cyril = Trial.realize (initialSupport A)

  noRecovery : Determined title (λ r → r) → ⊥
  noRecovery knows with fst (necessary {f = λ r → r} (initialSupport A) knows)
  ... | ()

module Permissions where
  open import Agda.Builtin.List using (List; []; _∷_)
  open import Closure using (_∈_; here; later; module Horn)

  module Program {Atom Rule : Set}
                 (body : Rule → List Atom) (head : Rule → Atom)
                 (grants : Atom → Set) (accept : Rule → Set) where
    record Enabled : Set where
      constructor enable
      field
        name : Rule
        accepted : accept name
    open Enabled

    module Filtered = Horn (λ (a p : Atom) → a ≡ p)
                           (λ e → body (name e)) (λ e → head (name e))
    open Filtered using (read; fire)
    Restricted = Filtered.Proof grants

    -- Permissions have a separate type. Only ordinary atoms can occur
    -- in the body of a producer or in the original body of a rule.
    module Explicit (producer : Rule → List Atom → Set) where
      mutual
        data Guarded : Atom → Set where
          fact : ∀ {p} → grants p → Guarded p
          apply : (r : Rule) → Permission r →
                  (∀ {p} → p ∈ body r → Guarded p) → Guarded (head r)

        data Permission (r : Rule) : Set where
          input : accept r → Permission r
          issue : ∀ {xs} → producer r xs →
                  (∀ {p} → p ∈ xs → Guarded p) → Permission r

      insert : ∀ {p} → Restricted p → Guarded p
      insert (read g refl) = fact g
      insert (fire (enable r a) f) = apply r (input a) (λ i → insert (f i))

      Closed : Set
      Closed = (r : Rule) → Permission r →
               (∀ {p} → p ∈ body r → Restricted p) → Restricted (head r)

      necessary : (∀ {p} → Guarded p → Restricted p) → Closed
      necessary back r a f = back (apply r a (λ i → insert (f i)))

      sufficient : Closed → ∀ {p} → Guarded p → Restricted p
      sufficient closed (fact g) = read g refl
      sufficient closed (apply r a f) = closed r a (λ i → sufficient closed (f i))

      -- Test only the original restricted closure. For each producer,
      -- combine its premises with those of the rule it licenses.
      Test : Set
      Test = ∀ r {xs} → producer r xs →
             (∀ {p} → p ∈ xs → Restricted p) →
             (∀ {p} → p ∈ body r → Restricted p) → Restricted (head r)

      inspect : Closed → Test
      inspect closed r prod g = closed r (issue prod (λ i → insert (g i)))

      recover : Test → ∀ {p} → Guarded p → Restricted p
      recover test (fact g) = read g refl
      recover test (apply r (input a) f) =
        fire (enable r a) (λ i → recover test (f i))
      recover test (apply r (issue prod g) f) =
        test r prod (λ i → recover test (g i)) (λ i → recover test (f i))

    module Static = Explicit (λ _ _ → ⊥)
    open Static using (Guarded; Permission; input; issue)

    invert : ∀ {r} → Permission r → accept r
    invert (input a) = a
    invert (issue () _)

    erase : ∀ {p} → Guarded p → Restricted p
    erase = Static.sufficient (λ r a → fire (enable r (invert a)))

    equivalent : ∀ p → (Restricted p → Guarded p) × (Guarded p → Restricted p)
    equivalent p = Static.insert , erase

  module XII where
    data Step : Set where cross : Step
    K P : Signed
    K = affirm (p-crucified t-word t-human)
    P = affirm (p-suffered t-word t-human)

    module Record (extra allow : Set) where
      data Grants : Signed → Set where
        crucified : Grants K
        suffered : extra → Grants P

      open Program (λ _ → K ∷ []) (λ _ → P) Grants (λ (_ : Step) → allow) public
      open Filtered using (read; fire)

      cases : ∀ {X : Set} → (extra → X) → (allow → X) → Restricted P → X
      cases grant infer (read (suffered g) refl) = grant g
      cases grant infer (fire (enable cross a) _) = infer a

      direct : extra → Restricted P
      direct g = read (suffered g) refl

      infer : allow → Restricted P
      infer a = fire (enable cross a) λ where
        here → read crucified refl
        (later ())

      -- Hypothetical producer K → permission(cross).
      module Trial = Explicit (λ _ xs → xs ≡ (K ∷ []))

      revived : Trial.Guarded P
      revived = Trial.apply cross (Trial.issue refl k) k
        where
        k : ∀ {p} → p ∈ (K ∷ []) → Trial.Guarded p
        k here = Trial.fact crucified
        k (later ())

    open import Base using (⊤)
    module Full = Record ⊤ ⊥
    module Short = Record ⊥ ⊥
    module Editor = Record ⊥ ⊤

    retained : Full.Static.Guarded P
    retained = Full.Static.insert (Full.direct tt)

    inferred : Editor.Static.Guarded P
    inferred = Editor.Static.insert (Editor.infer tt)

    missing : Short.Restricted P → ⊥
    missing = Short.cases (λ ()) (λ ())

    withheld : Short.Static.Guarded P → ⊥
    withheld d = missing (Short.erase d)

    failure : Short.Trial.Closed → ⊥
    failure closed = missing (Short.Trial.sufficient closed Short.revived)

    harmless : Full.Trial.Closed
    harmless cross _ _ = Full.direct tt
