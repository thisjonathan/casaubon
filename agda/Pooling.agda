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

-- Which individual answers recover the pooled argument for the title?
module TitleObservations where
  open import Base using (_≢_; ⊥-elim; fst; snd)

  data Allowed : Scope where
    childBorn : Allowed (local birth)
    sameChild : Allowed (local identity)
    divine    : Allowed (local deity)

  Only : World → Set
  Only Γ = ∀ {s g} → Γ s g → Allowed g

  data Seen (Γ : World) (p : Signed) : Set where
    at : (s : Voice) → Derive (Γ s) p → Seen Γ p

  Observations : World → Set
  Observations Γ = Seen Γ birth × Seen Γ identity × Seen Γ deity

  lift : ∀ {Γ p} → Seen Γ p → Derive (Pool Γ) p
  lift (at s h) = transport (via s) h

  -- The suppliers need not coincide. This direction needs no restriction.
  combine : ∀ {Γ} → Observations Γ → Derive (Pool Γ) title
  combine (b , i , d) = rule-title (rule-birth (lift i) (lift b)) (lift d)

  -- The three original leaves need only the exclusion of books.
  module Bookless {C : Scope} (bookImpossible : ∀ {d} {X : Set} → C (book d) → X) where
    leaf : ∀ {p} → Allowed (local p) → Derive C p → C (local p)
    leaf _ (given g) = g
    leaf childBorn (from-431-3 g) = bookImpossible g
    leaf childBorn (from-451-5 g) = bookImpossible g
    leaf sameChild (from-431-1 g) = bookImpossible g
    leaf sameChild (from-451-4 g) = bookImpossible g
    leaf sameChild (from-553-4 g) = bookImpossible g
    leaf divine (from-325-4 g) = bookImpossible g
    leaf divine (from-381-5 g) = bookImpossible g
    leaf divine (from-431-2 g) = bookImpossible g
    leaf divine (from-Nestorius-1 g) = bookImpossible g
    leaf divine (from-1994-2 g) = bookImpossible g
    leaf divine (from-451-2 g) = bookImpossible g
    leaf divine (from-553-15 g) = bookImpossible g
    leaf divine (from-681-5 g) = bookImpossible g

  -- These inversions apply both to a single voice and to the pool.
  module Invert {C : Scope} (only : ∀ {g} → C g → Allowed g) where
    excluded : ∀ {g} {X : Set} → (Allowed g → ⊥) → C g → X
    excluded reject h = ⊥-elim (reject (only h))

    bookImpossible : ∀ {d} {X : Set} → C (book d) → X
    bookImpossible = excluded (λ ())

    open Bookless {C} bookImpossible public

    bornWord : Derive C (affirm (p-born t-word t-mary t-human)) →
               Derive C birth × Derive C identity
    bornWord (given g) = excluded (λ ()) g
    bornWord (from-553-3 g) = bookImpossible g
    bornWord (from-1994-4 g) = bookImpossible g
    bornWord (rule-birth i b) = b , i

    premises : Derive C title → Derive C birth × Derive C identity × Derive C deity
    premises (given g) = excluded (λ ()) g
    premises (from-1994-5 g) = bookImpossible g
    premises (from-553-9 g) = bookImpossible g
    premises (from-681-6 g) = bookImpossible g
    premises (from-Gregory101-5 g) = bookImpossible g
    premises (rule-title w d) with bornWord w
    ... | b , i = b , i , d

    noDenialHere : Derive C (opposite title) → ⊥
    noDenialHere (given g) = excluded (λ ()) g

  poolOnly : ∀ {Γ} → Only Γ → ∀ {g} → Pool Γ g → Allowed g
  poolOnly only (via s g) = only g

  recover : ∀ {Γ} → Only Γ → Derive (Pool Γ) title → Observations Γ
  recover {Γ} only proof with Invert.premises (poolOnly only) proof
  ... | b , i , d = observe childBorn b , observe sameChild i , observe divine d
    where
    observe : ∀ {p} → Allowed (local p) → Derive (Pool Γ) p → Seen Γ p
    observe q h with Invert.leaf (poolOnly only) q h
    ... | via s g = at s (given g)

  reconstruct : ∀ {Γ} → Only Γ →
                (Observations Γ → Status (Pool Γ) title supported) ×
                (Status (Pool Γ) title supported → Observations Γ)
  reconstruct only =
    (λ obs → combine obs , Invert.noDenialHere (poolOnly only)) ,
    (λ status → recover only (fst status))

  -- The observer supplies decisions. World itself has no decidability field.
  data Decision (P : Set) : Set where
    yes : P → Decision P
    no  : (P → ⊥) → Decision P

  fromStatus : ∀ {C p} (v : Verdict) → Status C p v → Decision (Derive C p)
  fromStatus supported (h , _) = yes h
  fromStatus both (h , _) = yes h
  fromStatus opposed (h , _) = no h
  fromStatus unsettled (h , _) = no h

  eitherVoice : ∀ {Γ p} → ((s : Voice) → Decision (Derive (Γ s) p)) →
                Decision (Seen Γ p)
  eitherVoice ask with ask A | ask B
  ... | yes h | _ = yes (at A h)
  ... | no _ | yes h = yes (at B h)
  ... | no a | no b = no λ { (at A h) → a h ; (at B h) → b h }

  data Result (Γ : World) : Set where
    found : Status (Pool Γ) title supported → Result Γ
    absent : Status (Pool Γ) title unsettled → Result Γ

  incomplete : ∀ {Γ} → Only Γ → (Observations Γ → ⊥) →
               Status (Pool Γ) title unsettled
  incomplete only gap = (λ h → gap (recover only h)) ,
                        Invert.noDenialHere (poolOnly only)

  predict : ∀ {Γ} → Only Γ →
            (∀ {p} → Allowed (local p) → (s : Voice) → Decision (Derive (Γ s) p)) →
            Result Γ
  predict {Γ} only ask with eitherVoice {Γ} (ask childBorn)
                         | eitherVoice {Γ} (ask sameChild)
                         | eitherVoice {Γ} (ask divine)
  ... | yes b | yes i | yes d = found (fst (reconstruct only) (b , i , d))
  ... | no b | _ | _ = absent (incomplete only λ obs → b (fst obs))
  ... | yes _ | no i | _ = absent (incomplete only λ obs → i (fst (snd obs)))
  ... | yes _ | yes _ | no d = absent (incomplete only λ obs → d (snd (snd obs)))

  distributed : Only Γ₃
  distributed (new _) = sameChild
  distributed (old (new _)) = divine
  distributed (old (old (new _))) = childBorn
  distributed (old (old (old ())))

  example : Observations Γ₃
  example = recover distributed pooled

  -- Delete one row from Γ₃. The other two rows and personal title
  -- verdicts cannot distinguish the resulting world from Γ₃.
  without : Signed → World
  without p s g = Γ₃ s g × (g ≢ local p)

  module Omit (p : Signed) (a : Allowed (local p))
              (required : ∀ {Γ} → Observations Γ → Seen Γ p) where
    restricted : Only (without p)
    restricted (g , _) = distributed g

    stillOpen : (s : Voice) → Status (without p s) title unsettled
    stillOpen s = (λ h → neither s (transport {without p s} {Γ₃ s} fst h)) ,
                  Invert.noDenialHere {without p s} restricted

    unchanged : ∀ {q} → Allowed (local q) → local q ≢ local p → (s : Voice) →
                (Derive (Γ₃ s) q → Derive (without p s) q) ×
                (Derive (without p s) q → Derive (Γ₃ s) q)
    unchanged k diff s =
      (λ h → given (Invert.leaf {Γ₃ s} distributed k h , diff)) ,
      transport {without p s} {Γ₃ s} fst

    missing : Seen (without p) p → ⊥
    missing (at s h) = snd (Invert.leaf {without p s} restricted a h) refl

    lost : Status (Pool (without p)) title unsettled
    lost = incomplete restricted λ obs → missing (required obs)

  module NoBirth = Omit birth childBorn fst
  module NoIdentity = Omit identity sameChild (λ x → fst (snd x))
  module NoDeity = Omit deity divine (λ x → snd (snd x))

-- The Word's human birth may now be a grant as well as a conclusion.
module WordBirthObservations where
  open import Base using (fst; snd; ⊥-elim)
  open TitleObservations using (Allowed; childBorn; sameChild; divine; Seen; at; module Bookless)

  wordBirth : Signed
  wordBirth = affirm (p-born t-word t-mary t-human)

  data Permitted : Scope where
    original : ∀ {g} → Allowed g → Permitted g
    wordBorn : Permitted (local wordBirth)

  Only : World → Set
  Only Γ = ∀ {s g} → Γ s g → Permitted g

  data Route (Γ : World) : Set where
    direct : Pool Γ (local wordBirth) → Route Γ
    identified : Seen Γ birth → Seen Γ identity → Route Γ

  Observations : World → Set
  Observations Γ = Seen Γ deity × Route Γ

  combine : ∀ {Γ} → Observations Γ → Derive (Pool Γ) title
  combine (at s d , direct g) = rule-title (given g) (transport (via s) d)
  combine (d , identified b i) = TitleObservations.combine (b , i , d)

  module Invert {Γ : World} (only : Only Γ) where
    excluded : ∀ {g} {X : Set} → (Permitted g → ⊥) → Pool Γ g → X
    excluded reject (via s g) = ⊥-elim (reject (only g))

    bookImpossible : ∀ {d} {X : Set} → Pool Γ (book d) → X
    bookImpossible = excluded λ { (original ()) }

    observe : ∀ {p} → Allowed (local p) → Derive (Pool Γ) p → Seen Γ p
    observe q h with Bookless.leaf {Pool Γ} bookImpossible q h
    ... | via s g = at s (given g)

    route : Derive (Pool Γ) wordBirth → Route Γ
    route (given g) = direct g
    route (from-553-3 g) = bookImpossible g
    route (from-1994-4 g) = bookImpossible g
    route (rule-birth i b) = identified (observe childBorn b) (observe sameChild i)

    -- An individual yes need not disclose whether the birth was granted.
    fromAnswer : Seen Γ wordBirth → Route Γ
    fromAnswer (at s h) = route (transport (via s) h)

    recover : Derive (Pool Γ) title → Observations Γ
    recover (given g) = excluded (λ { (original ()) }) g
    recover (from-1994-5 g) = bookImpossible g
    recover (from-553-9 g) = bookImpossible g
    recover (from-681-6 g) = bookImpossible g
    recover (from-Gregory101-5 g) = bookImpossible g
    recover (rule-title w d) = observe divine d , route w

    noPooledDenial : Derive (Pool Γ) (opposite title) → ⊥
    noPooledDenial (given g) = excluded (λ { (original ()) }) g

  reconstruct : ∀ {Γ} → Only Γ →
                (Observations Γ → Status (Pool Γ) title supported) ×
                (Status (Pool Γ) title supported → Observations Γ)
  reconstruct only =
    (λ obs → combine obs , Invert.noPooledDenial only) ,
    (λ status → Invert.recover only (fst status))

  open TitleObservations using (Decision; yes; no; eitherVoice; Result; found; absent)

  -- Any direct grant would give its supplier a positive individual answer.
  decideRoute : ∀ {Γ} → Only Γ → Decision (Seen Γ wordBirth) →
                Decision (Seen Γ birth) → Decision (Seen Γ identity) →
                Decision (Route Γ)
  decideRoute only (yes w) _ _ = yes (Invert.fromAnswer only w)
  decideRoute _ (no _) (yes b) (yes i) = yes (identified b i)
  decideRoute _ (no w) (no b) _ = no λ
    { (direct (via s g)) → w (at s (given g))
    ; (identified h _) → b h }
  decideRoute _ (no w) (yes _) (no i) = no λ
    { (direct (via s g)) → w (at s (given g))
    ; (identified _ h) → i h }

  predict : ∀ {Γ} → Only Γ →
            (∀ {p} → Permitted (local p) → (s : Voice) → Decision (Derive (Γ s) p)) →
            Result Γ
  predict {Γ} only ask with eitherVoice {Γ} (ask (original divine))
                         | decideRoute only (eitherVoice {Γ} (ask wordBorn))
                             (eitherVoice {Γ} (ask (original childBorn)))
                             (eitherVoice {Γ} (ask (original sameChild)))
  ... | yes d | yes r = found (fst (reconstruct only) (d , r))
  ... | no d | _ = absent ((λ h → d (fst (Invert.recover only h))) ,
                           Invert.noPooledDenial only)
  ... | yes _ | no r = absent ((λ h → r (snd (Invert.recover only h))) ,
                               Invert.noPooledDenial only)

  -- Each voice reports child birth, identity, deity and the title, in order.
  Table = Voice → Verdict × Verdict × Verdict × Verdict

  Matches : World → Table → Set
  Matches Γ table = (s : Voice) → row (Γ s) (table s)
    where
    row : Scope → Verdict × Verdict × Verdict × Verdict → Set
    row C (b , i , d , t) =
      Status C birth b × Status C identity i × Status C deity d × Status C title t

  module Trial where
    open import Base using (⊤; tt)

    -- P controls only A's grant. B's grant is present in both worlds.
    data Grants (P : Set) : World where
      byB : Grants P B (local deity)
      byA : P → Grants P A (local wordBirth)

    deityOnly withBirth : World
    deityOnly = Grants ⊥
    withBirth = Grants ⊤

    permitted : ∀ {P} → Only (Grants P)
    permitted byB = original divine
    permitted (byA _) = wordBorn

    module Individual {P : Set} (s : Voice) where
      open Bookless {Grants P s} (λ ()) public

      noChild : Derive (Grants P s) birth → ⊥
      noChild h with leaf childBorn h
      ... | ()

      noIdentity : Derive (Grants P s) identity → ⊥
      noIdentity h with leaf sameChild h
      ... | ()

    noRoute : Route deityOnly → ⊥
    noRoute (direct (via _ (byA ())))
    noRoute (identified (at s h) _) = Individual.noChild s h

    baseline : Status (Pool deityOnly) title unsettled
    baseline = (λ h → noRoute (snd (Invert.recover permitted h))) ,
               Invert.noPooledDenial permitted

    extended : Status (Pool withBirth) title supported
    extended = fst (reconstruct permitted) (at B (given byB) , direct (via A (byA tt)))

    noDeityA : ∀ {P} → Derive (Grants P A) deity → ⊥
    noDeityA {P} h with Individual.leaf {P} A divine h
    ... | ()

    -- A lacks deity. B's grants all survive in the baseline pool.
    noTitleA : ∀ {P} → Derive (Grants P A) title → ⊥
    noTitleA (rule-title _ d) = noDeityA d

    noTitleB : ∀ {P} → Derive (Grants P B) title → ⊥
    noTitleB {P} h = fst baseline (transport {Grants P B} {Pool deityOnly}
                                     (λ { byB → via B byB }) h)

    answers : Table
    answers A = unsettled , unsettled , unsettled , unsettled
    answers B = unsettled , unsettled , supported  , unsettled

    sameAnswers : ∀ {P} → Matches (Grants P) answers
    sameAnswers A = (Individual.noChild A , (λ { (given ()) })) ,
                    (Individual.noIdentity A , (λ { (given ()) })) ,
                    (noDeityA , (λ { (given ()) })) ,
                    (noTitleA , (λ { (given ()) }))
    sameAnswers B = (Individual.noChild B , (λ { (given ()) })) ,
                    (Individual.noIdentity B , (λ { (given ()) })) ,
                    (given byB , (λ { (given ()) })) ,
                    (noTitleB , (λ { (given ()) }))

    birthOpenB : ∀ {P} → Status (Grants P B) wordBirth unsettled
    birthOpenB = (λ { (rule-birth _ b) → Individual.noChild B b }) ,
                 (λ { (given ()) })

  noOriginalPredictor : (f : Table → Verdict) →
    (∀ {Γ} → Only Γ → (t : Table) → Matches Γ t → Status (Pool Γ) title (f t)) → ⊥
  noOriginalPredictor f correct = distinct (trans first (sym second))
    where
    open Trial
    first = status-unique unsettled (f answers) baseline
              (correct {deityOnly} permitted answers sameAnswers)
    second = status-unique supported (f answers) extended
               (correct {withBirth} permitted answers sameAnswers)
    distinct : unsettled ≡ supported → ⊥
    distinct ()

  -- The table already includes both personal titles. Keep one more verdict.
  PredictsNine : Voice → (Table → Verdict → Verdict) → Set₁
  PredictsNine kept f = ∀ {Γ} → Only Γ → (t : Table) (v : Verdict) →
    Matches Γ t → Status (Γ kept) wordBirth v → Status (Pool Γ) title (f t v)

  private
    open Trial
    open StatusLaws.GrantEquivalence using (allQuestions)

    -- Assign each speaker a role in Trial. Renaming the suppliers preserves
    -- both signs in the pool, even though it can exchange the table rows.
    module Rename (role : Voice → Voice) (undo : ∀ s → role (role s) ≡ s)
                  (kept : Voice) (fixed : role kept ≡ B) where
      world : Set → World
      world P s = Grants P (role s)

      table : Table
      table s = answers (role s)

      ninth : ∀ {P} → Status (world P kept) wordBirth unsettled
      ninth rewrite fixed = birthOpenB

      rename : ∀ {P g} → Pool (Grants P) g → Pool (world P) g
      rename {P} {g} (via s h) = via (role s) (move s h)
        where
        move : ∀ t → Grants P t g → Grants P (role (role t)) g
        move t x rewrite undo t = x

      refute : ∀ f → PredictsNine kept f → ⊥
      refute f correct = distinct (trans (agrees baseline) (sym (agrees extended)))
        where
        agrees : ∀ {P v} → Status (Pool (Grants P)) title v → v ≡ f table unsettled
        agrees {P} {v} status =
          allQuestions {Pool (Grants P)} {Pool (world P)}
            (transport rename) (transport λ { (via s h) → via (role s) h })
            title v (f table unsettled) status
            (correct {world P} permitted table unsettled (λ s → sameAnswers (role s)) ninth)

        distinct : unsettled ≡ supported → ⊥
        distinct ()

    exchange : Voice → Voice
    exchange A = B
    exchange B = A

  noPredictorWithoutA : ∀ f → PredictsNine B f → ⊥
  noPredictorWithoutA = Rename.refute (λ s → s) (λ _ → refl) B refl

  noPredictorWithoutB : ∀ f → PredictsNine A f → ⊥
  noPredictorWithoutB = Rename.refute exchange (λ { A → refl ; B → refl }) A refl

module DenialObservation where
  open import Base using (tt; fst; snd; ⊥-elim)
  open import StatusLaws using (swap; status-opposite)
  open import KnowledgeOrder using (Positive; _⊑_; include)
  open KnowledgeOrder.VerdictJoin using (join; left; right; least)
  open KnowledgeOrder.VerdictMeet using (_↔_)
  open TitleObservations using (Seen; at; lift; eitherVoice; fromStatus; yes; no)

  Negative : Verdict → Set
  Negative v = Positive (swap v)

  privateSign : ∀ {C p} (v : Verdict) → Status C p v →
                Negative v ↔ Derive C (opposite p)
  privateSign supported (_ , absent) = ⊥-elim , absent
  privateSign opposed   (_ , proof)  = (λ _ → proof) , (λ _ → tt)
  privateSign unsettled (_ , absent) = ⊥-elim , absent
  privateSign both      (_ , proof)  = (λ _ → proof) , (λ _ → tt)

  -- The negative coordinate of the join records either private proof.
  reported : ∀ {Γ p} (a b : Verdict) → Status (Γ A) p a → Status (Γ B) p b →
             Negative (join a b) ↔ Seen Γ (opposite p)
  reported {Γ} {p} a b x y = recover , recordSign
    where
    recordSign : Seen Γ (opposite p) → Negative (join a b)
    recordSign (at A h) = _⊑_.negative (left a b) (snd (privateSign a x) h)
    recordSign (at B h) = _⊑_.negative (right a b) (snd (privateSign b y) h)

    -- If neither reports a denial, supported is an upper bound.
    recover : Negative (join a b) → Seen Γ (opposite p)
    recover bit with eitherVoice {Γ} {opposite p} (λ where
      A → fromStatus (swap a) (status-opposite p a x)
      B → fromStatus (swap b) (status-opposite p b y))
    ... | yes h = h
    ... | no missing = ⊥-elim (_⊑_.negative bound bit)
      where
      bound : join a b ⊑ supported
      bound = least {a} {b}
        (include (λ _ → tt) (λ h → missing (at A (fst (privateSign a x) h))))
        (include (λ _ → tt) (λ h → missing (at B (fst (privateSign b y) h))))

  -- Only this inversion depends on the particular signed conclusion.
  supplier : ∀ {Γ} → Derive (Pool Γ) (opposite title) → Seen Γ (opposite title)
  supplier (given (via s g)) = at s (given g)

  titleDenial : ∀ {Γ} (a b : Verdict) → Status (Γ A) title a → Status (Γ B) title b →
                Negative (join a b) ↔ Derive (Pool Γ) (opposite title)
  titleDenial {Γ} a b x y = (λ bit → lift (fst reports bit)) ,
                            (λ h → snd reports (supplier h))
    where
    reports = reported {Γ} a b x y

  example : Derive (Pool Δ₃) (opposite title)
  example = fst (titleDenial {Δ₃} supported both stillSupported localConflict) tt

  -- Even a predicate on the two verdicts must agree on identical inputs.
  PredictsSign : Signed → Signed → (Verdict → Verdict → Set) → Set₁
  PredictsSign p q f = ∀ (Γ : World) (a b : Verdict) →
    Status (Γ A) p a → Status (Γ B) p b → (f a b ↔ Derive (Pool Γ) q)

  -- Compare any split proof with the empty world on the same question.
  splitRefutes : ∀ {Γ p q} → ((s : Voice) → Status (Γ s) p unsettled) →
                 (Derive (Γ A) q → ⊥) → Derive (Pool Γ) q →
                 ∀ f → PredictsSign p q f → ⊥
  splitRefutes {Γ} {p} alone missing jointProof f predicts =
    missing (transport {Pool Empty} {Γ A} (λ { (via _ ()) })
      (fst (predicts Empty unsettled unsettled (before A) (before B))
        (snd (predicts Γ unsettled unsettled (alone A) (alone B)) jointProof)))
    where
    before : (s : Voice) → Status (Empty s) p unsettled
    before s = (λ h → fst (alone s) (transport {Empty s} {Γ s} (λ ()) h)) ,
               (λ h → snd (alone s) (transport {Empty s} {Γ s} (λ ()) h))

  noPositivePredictor : ∀ f → PredictsSign title title f → ⊥
  noPositivePredictor = splitRefutes {Γ₃} {title} separate (neither A) pooled

  open import Healing using (module Reports)
  open Reports using (mind; maxim; healing)

  data Split : World where
    premise : Split A (local maxim)
    challenge : Split B (local (opposite mind))

  alone : (s : Voice) → Status (Split s) healing unsettled
  alone A = (λ { (given ()) }) ,
            (λ { (given ()) ; (rule-healing _ (given ())) })
  alone B = (λ { (given ()) }) ,
            (λ { (given ()) ; (rule-healing (given ()) _) ;
                  (rule-healing (from-Gregory101-2 ()) _) })

  jointDenial : Derive (Pool Split) (opposite healing)
  jointDenial = rule-healing (given (via A premise)) (given (via B challenge))

  noHealingPredictor : ∀ f → PredictsSign healing (opposite healing) f → ⊥
  noHealingPredictor = splitRefutes {Split} {healing} alone (snd (alone A)) jointDenial

module PooledTitle where
  open import Base using (fst; snd)
  open KnowledgeOrder.VerdictMeet using (_↔_)
  open TitleObservations using (Seen; at; lift; Decision; yes; no; eitherVoice; fromStatus)
  open WordBirthObservations using (wordBirth; Permitted; original; wordBorn)
  open StatusLaws using (swap; status-opposite)
  module V = StatusLaws.VerdictDecisions

  data Either (P Q : Set) : Set where
    left  : P → Either P Q
    right : Q → Either P Q

  Birth Grounds : World → Set
  Birth Γ = Either (Seen Γ wordBirth) (Seen Γ birth × Seen Γ identity)
  Grounds Γ = Either (Seen Γ title) (Seen Γ deity × Birth Γ)

  private
    open KnowledgeOrder.Semantics using
      (Enabled; enable-birth; enable-title; Model; grant; fire; read-fact; least)

    -- Expand pooled inferences, stopping at proofs a single voice can give.
    -- read-fact treats a local grant and every clause of a book uniformly.
    data Argument (Γ : World) : Signed → Set where
      personal : ∀ {p} → Seen Γ p → Argument Γ p
      inferred : ∀ {p} → Enabled (Argument Γ) p → Argument Γ p

    expand : ∀ {Γ} → Model (Pool Γ) (Argument Γ)
    expand (grant (via s g) fact) = personal (at s (read-fact g fact))
    expand (fire step) = inferred step

    route : ∀ {Γ} → Argument Γ wordBirth → Birth Γ
    route (personal w) = left w
    route (inferred (enable-birth (personal i) (personal b))) = right (b , i)

    recover : ∀ {Γ} → Argument Γ title → Grounds Γ
    recover (personal t) = left t
    recover (inferred (enable-title w (personal d))) = right (d , route w)

    combine : ∀ {Γ} → Grounds Γ → Derive (Pool Γ) title
    combine (left t) = lift t
    combine (right (d , left w)) = rule-title (lift w) (lift d)
    combine (right (d , right (b , i))) = TitleObservations.combine (b , i , d)

  affirmation : ∀ {Γ} → Grounds Γ ↔ Derive (Pool Γ) title
  affirmation = combine , λ h → recover (least expand h)

  denial : ∀ {Γ} → Seen Γ (opposite title) ↔ Derive (Pool Γ) (opposite title)
  denial = lift , DenialObservation.supplier

  private
    pair : ∀ {P Q} → Decision P → Decision Q → Decision (P × Q)
    pair (yes p) (yes q) = yes (p , q)
    pair (no np) _ = no λ x → np (fst x)
    pair _ (no nq) = no λ x → nq (snd x)

    choice : ∀ {P Q} → Decision P → Decision Q → Decision (Either P Q)
    choice (yes p) _ = yes (left p)
    choice _ (yes q) = yes (right q)
    choice (no np) (no nq) = no λ { (left p) → np p ; (right q) → nq q }

    decide : ∀ {P Q} → P ↔ Q → Decision P → V.Decision Q
    decide (to , _) (yes p) = V.yes (to p)
    decide (_ , back) (no np) = V.no λ q → np (back q)

  -- Permitted indexes the four questions only. No grants are excluded.
  predict : ∀ {Γ} →
            (∀ {p} → Permitted (local p) → (s : Voice) → Decision (Derive (Γ s) p)) →
            ((s : Voice) → V.Certificate (Γ s) title) → V.Certificate (Pool Γ) title
  predict {Γ} ask titles = V.toCertificate
    (decide affirmation (choice positives (pair (seen (original divine)) births)) ,
     decide denial negatives)
    where
    open TitleObservations using (childBorn; sameChild; divine)
    seen : ∀ {p} → Permitted (local p) → Decision (Seen Γ p)
    seen q = eitherVoice {Γ} (ask q)
    births = choice (seen wordBorn) (pair (seen (original childBorn)) (seen (original sameChild)))
    positives = eitherVoice {Γ} {title} λ s →
      fromStatus (V.verdict (titles s)) (V.evidence (titles s))
    negatives = eitherVoice {Γ} {opposite title} λ s →
      fromStatus (swap (V.verdict (titles s)))
        (status-opposite title (V.verdict (titles s)) (V.evidence (titles s)))

  pool : Scope → Scope → World
  pool P C A = P
  pool P C B = C

  module ThreePartners where
    data Probe : Set where CI CD ID : Probe

    data Partner : Probe → Scope where
      ciBirth : Partner CI (local birth)
      ciSame  : Partner CI (local identity)
      cdBirth : Partner CD (local birth)
      cdGod   : Partner CD (local deity)
      idSame  : Partner ID (local identity)
      idGod   : Partner ID (local deity)

    trial : Scope → Probe → World
    trial C k = pool (Partner k) C

    trials : World → Probe → World
    trials Γ k s = Pool (trial (Γ s) k)

    Hits : World → Probe → Set
    Hits Γ k = Seen (trials Γ k) title

    Coverage : World → Set
    Coverage Γ = Hits Γ CI × Hits Γ CD × Hits Γ ID

    private
      open KnowledgeOrder.Semantics using (fact-given)

      -- Keep the two hypothetical leaves separate from the speaker's
      -- evidence. In particular no book can enter through the partner.
      data Trace (C : Scope) (k : Probe) : Signed → Set where
        own   : ∀ {p} → Derive C p → Trace C k p
        extra : ∀ {p} → Partner k (local p) → Trace C k p
        step  : ∀ {p} → Enabled (Trace C k) p → Trace C k p

      trace : ∀ {C k} → Model (Pool (trial C k)) (Trace C k)
      trace (grant (via B g) f) = own (read-fact g f)
      trace (grant (via A g) fact-given) = extra g
      trace (fire e) = step e

      -- CI leaves divinity outstanding. CD and ID each leave one
      -- premise of birth outstanding, unless Word birth already holds.
      first : ∀ {Γ} → Hits Γ CI → Either (Seen Γ title) (Seen Γ deity)
      first {Γ} (at s h) with least (trace {Γ s} {CI}) h
      ... | own t = left (at s t)
      ... | step (enable-title _ (own d)) = right (at s d)

      Rest : World → Signed → Set
      Rest Γ p = Either (Seen Γ title) (Either (Seen Γ wordBirth) (Seen Γ p))

      second : ∀ {Γ} → Hits Γ CD → Rest Γ identity
      second {Γ} (at s h) with least (trace {Γ s} {CD}) h
      ... | own t = left (at s t)
      ... | step (enable-title (own w) _) = right (left (at s w))
      ... | step (enable-title (step (enable-birth (own i) _)) _) = right (right (at s i))

      third : ∀ {Γ} → Hits Γ ID → Rest Γ birth
      third {Γ} (at s h) with least (trace {Γ s} {ID}) h
      ... | own t = left (at s t)
      ... | step (enable-title (own w) _) = right (left (at s w))
      ... | step (enable-title (step (enable-birth _ (own b))) _) = right (right (at s b))

      assemble : ∀ {Γ} → Coverage Γ → Grounds Γ
      assemble {Γ} (ci , cd , id) with first {Γ} ci | second {Γ} cd | third {Γ} id
      ... | left t | _ | _ = left t
      ... | _ | left t | _ = left t
      ... | _ | _ | left t = left t
      ... | right d | right (left w) | _ = right (d , left w)
      ... | right d | _ | right (left w) = right (d , left w)
      ... | right d | right (right i) | right (right b) = right (d , right (b , i))

      carry : ∀ {Γ p k} → Seen Γ p →
              (∀ {C} → Derive (Pool (trial C k)) p → Derive (Pool (trial C k)) title) →
              Hits Γ k
      carry {Γ} {k = k} (at s h) finish =
        at s (finish {Γ s} (transport (via B) h))

      cover : ∀ {Γ} → Grounds Γ → Coverage Γ
      cover (left t) = carry t (λ h → h) , carry t (λ h → h) , carry t (λ h → h)
      cover (right (d , route′)) =
        carry d (rule-title (rule-birth (given (via A ciSame)) (given (via A ciBirth)))) ,
        complete route′
        where
        complete : ∀ {Γ} → Birth Γ → Hits Γ CD × Hits Γ ID
        complete (left w) =
          carry w (λ h → rule-title h (given (via A cdGod))) ,
          carry w (λ h → rule-title h (given (via A idGod)))
        complete (right (b , i)) =
          carry i (λ h → rule-title (rule-birth h (given (via A cdBirth))) (given (via A cdGod))) ,
          carry b (λ h → rule-title (rule-birth (given (via A idSame)) h) (given (via A idGod)))

    covered : ∀ {Γ} → Coverage Γ ↔ Derive (Pool Γ) title
    covered {Γ} = (λ x → combine (assemble {Γ} x)) ,
                  (λ h → cover (snd affirmation h))

    negative : ∀ {Γ} (k : Probe) →
               Seen (trials Γ k) (opposite title) ↔ Derive (Pool Γ) (opposite title)
    negative {Γ} k = remove , add
      where
      remove : Seen (trials Γ k) (opposite title) → Derive (Pool Γ) (opposite title)
      remove (at s (given (via A ())))
      remove (at s (given (via B g))) = given (via s g)
      add : Derive (Pool Γ) (opposite title) → Seen (trials Γ k) (opposite title)
      add (given (via s g)) = at s (given (via B g))

    decode : ∀ {Γ} → ((k : Probe) (s : Voice) → V.Certificate (trials Γ k s) title) →
             V.Certificate (Pool Γ) title
    decode {Γ} ask = V.toCertificate
      (decide (covered {Γ}) (pair (hit CI) (pair (hit CD) (hit ID))) ,
       decide (negative {Γ} CI) (eitherVoice {trials Γ CI} {opposite title} λ s →
         fromStatus (swap (V.verdict (ask CI s)))
           (status-opposite title (V.verdict (ask CI s)) (V.evidence (ask CI s)))))
      where
      hit : (k : Probe) → Decision (Hits Γ k)
      hit k = eitherVoice {trials Γ k} {title} λ s →
        fromStatus (V.verdict (ask k s)) (V.evidence (ask k s))

  module FinitePartners where
    open ThreePartners
    open import Base using (⊥-elim; _≢_)
    open import Counting using (Fin; first; next)
    open import Agda.Builtin.Nat using (zero; suc)
    open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to witness)

    data Sign : Set where plus minus : Sign

    conclusion : Sign → Signed
    conclusion plus = title
    conclusion minus = opposite title

    -- Three requirements for affirmation, one independent denial.
    -- Single i contributes exactly bit i when tested against the probes.
    data Slot : Sign → Set where
      positive : Probe → Slot plus
      refusal : Slot minus

    data Single : ∀ {r} → Slot r → Scope where
      giveD : Single (positive CI) (local deity)
      giveI : Single (positive CD) (local identity)
      giveC : Single (positive ID) (local birth)
      denyT : Single refusal (local (opposite title))

    blank : Scope
    blank = Empty A

    Answer : Scope → Scope → Sign → Set
    Answer P C r = Derive (Pool (pool P C)) (conclusion r)

    Bit : ∀ {r} → Scope → Slot r → Set
    Bit C (positive k) = Derive (Pool (trial C k)) title
    Bit C refusal = Derive C (opposite title)

    -- Each sign requires all its slots. Each slot can come from either side.
    Slots : Scope → Scope → Sign → Set
    Slots P C r = (j : Slot r) → Either (Bit P j) (Bit C j)

    split : ∀ {P C} r → Answer P C r ↔ Slots P C r
    split {P} {C} plus = unpack , pack
      where
      readHit : ∀ {k} → Hits (pool P C) k →
                Either (Bit P (positive k)) (Bit C (positive k))
      readHit (at A h) = left h
      readHit (at B h) = right h
      unpack : Answer P C plus → Slots P C plus
      unpack h (positive k) with snd (covered {pool P C}) h | k
      ... | ci , cd , id | CI = readHit ci
      ... | ci , cd , id | CD = readHit cd
      ... | ci , cd , id | ID = readHit id
      pack : Slots P C plus → Answer P C plus
      pack f = fst (covered {pool P C}) (hit CI , hit CD , hit ID)
        where
        hit : ∀ k → Hits (pool P C) k
        hit k with f (positive k)
        ... | left h = at A h
        ... | right h = at B h
    split {P} {C} minus = unpack , pack
      where
      unpack : Answer P C minus → Slots P C minus
      unpack h refusal with snd (denial {pool P C}) h
      ... | at A d = left d
      ... | at B d = right d
      pack : Slots P C minus → Answer P C minus
      pack f with f refusal
      ... | left d = lift {pool P C} (at A d)
      ... | right d = lift {pool P C} (at B d)

    private
      open KnowledgeOrder.Semantics using (fact-given)

      -- In the calibration trials every leaf is local.
      data LocalTrace (C : Scope) (k : Probe) : Signed → Set where
        probe : ∀ {p} → Partner k (local p) → LocalTrace C k p
        input : ∀ {p} → C (local p) → LocalTrace C k p
        step : ∀ {p} → Enabled (LocalTrace C k) p → LocalTrace C k p

      inspect : ∀ {C k} → (∀ {d} → C (book d) → ⊥) →
                Model (Pool (trial C k)) (LocalTrace C k)
      inspect _ (grant (via A g) fact-given) = probe g
      inspect _ (grant (via B g) fact-given) = input g
      inspect bad (grant {book _} (via B g) _) = ⊥-elim (bad g)
      inspect _ (fire e) = step e

      absent : ∀ {r} (j : Slot r) → Bit blank j → ⊥
      absent refusal (given ())
      absent (positive k) h with least (inspect {blank} {k} (λ ())) h
      ... | step (enable-title (step (enable-birth (probe ciSame) _)) (probe ()))
      ... | step (enable-title (step (enable-birth (probe idSame) (probe ()))) _)

      data Matches {r} (i : Slot r) : ∀ {t} → Slot t → Set where
        same : Matches i i

      only : ∀ {r t} (i : Slot r) (j : Slot t) → Bit (Single i) j → Matches i j
      only .refusal refusal (given denyT) = same
      only i (positive k) h with least (inspect {Single i} {k} (λ ())) h
      ... | step (enable-title (step (enable-birth (probe ciSame) _)) (input giveD)) = same
      ... | step (enable-title (step (enable-birth (input giveI) (probe cdBirth))) _) = same
      ... | step (enable-title (step (enable-birth (probe idSame) (input giveC))) _) = same
      ... | step (enable-title (step (enable-birth (input giveI) (probe ciBirth))) (probe ()))

      equal : ∀ {r} {i j : Slot r} → Matches i j → i ≡ j
      equal {plus} same = refl
      equal {minus} same = refl

      present : ∀ {r} (i : Slot r) → Bit (Single i) i
      present refusal = given denyT
      present (positive CI) = rule-title (rule-birth (given (via A ciSame))
        (given (via A ciBirth))) (given (via B giveD))
      present (positive CD) = rule-title (rule-birth (given (via B giveI))
        (given (via A cdBirth))) (given (via A cdGod))
      present (positive ID) = rule-title (rule-birth (given (via A idSame))
        (given (via B giveC))) (given (via A idGod))

    Contrast : ∀ {r} → Scope → Slot r → Set
    Contrast {r} P i = Answer P (Single i) r × (Answer P blank r → ⊥)

    -- A successful singleton supplies at most its own slot. If the partner
    -- could supply that too, the trial would already succeed with silence.
    isolate : ∀ {r P C} (i : Slot r) → Contrast P i → Answer P C r ↔ Bit C i
    isolate {r} {P} {C} i (win , lose) = read , λ b → fill C (right b)
      where
      fill : ∀ X → Either (Bit P i) (Bit X i) → Answer P X r
      fill X b = snd (split {P} {X} r) supply
        where
        supply : Slots P X r
        supply j with fst (split {P} {Single i} r) win j
        ... | left p = left p
        ... | right q with equal (only i j q)
        ...   | refl = b
      read : Answer P C r → Bit C i
      read h with fst (split {P} {C} r) h i
      ... | right q = q
      ... | left p = ⊥-elim (lose (fill blank (left p)))

    Same : Scope → Scope → Scope → Set
    Same P C D = ∀ r → Answer P C r ↔ Answer P D r

    private
      -- A singleton cannot change the other sign.
      unchanged : ∀ {r t P} (i : Slot r) → r ≢ t →
                  Answer P (Single i) t → Answer P blank t
      unchanged {r} {t} {P} i diff h = snd (split {P} {blank} t) supply
        where
        supply : Slots P blank t
        supply j with fst (split {P} {Single i} t) h j
        ... | left p = left p
        ... | right q with only i j q
        ...   | same = ⊥-elim (diff refl)

      indistinct : ∀ {r P} (i : Slot r) → (Answer P (Single i) r → Answer P blank r) →
                   Same P (Single i) blank
      indistinct {r} {P} i back t = remove r t i back , transport λ { (via A g) → via A g ; (via B ()) }
        where
        remove : ∀ a b (j : Slot a) → (Answer P (Single j) a → Answer P blank a) →
                 Answer P (Single j) b → Answer P blank b
        remove plus minus j _ = unchanged {t = minus} j (λ ())
        remove minus plus j _ = unchanged {t = plus} j (λ ())
        remove plus plus j f = f
        remove minus minus j f = f

      distinct : ∀ {r} (i : Slot r) → (∀ P → Same P (Single i) blank) → ⊥
      distinct (positive k) eq =
        absent (positive k) (fst (eq (Partner k) plus) (present (positive k)))
      distinct refusal eq with fst (eq blank minus) (given (via B denyT))
      ... | given (via A ())
      ... | given (via B ())

      decideSign : ∀ {C} r → V.Certificate C title → Decision (Derive C (conclusion r))
      decideSign plus (V.certify v h) = fromStatus v h
      decideSign minus (V.certify v h) = fromStatus (swap v) (status-opposite title v h)

    search : ∀ {n} {F : Fin n → Set} {G : Fin n → Set} →
             (∀ z → Either (F z) (G z)) → Either (Σ (Fin n) F) (∀ z → G z)
    search {zero} f = right (λ ())
    search {suc n} {F} {G} f with f first
    ... | left h = left (witness first h)
    ... | right g with search {n} {λ z → F (next z)} {λ z → G (next z)} (λ z → f (next z))
    ...   | left (witness z h) = left (witness (next z) h)
    ...   | right rest = right λ { first → g ; (next z) → rest z }

    module Family {n} (P : Fin n → Scope) where
      -- Pointwise agreement of both signs must persist against every partner.
      Sufficient : Set₁
      Sufficient = ∀ C D → (∀ z → Same (P z) C D) → ∀ X → Same X C D

      Separates : Set
      Separates = ∀ {r} (i : Slot r) → Σ (Fin n) (λ z → Contrast (P z) i)

      Row : Scope → Set
      Row C = ∀ z → V.Certificate (Pool (pool (P z) C)) title

      Calibration : Set
      Calibration = Row blank × (∀ {r} (i : Slot r) → Row (Single i))

      necessary : Calibration → Sufficient → Separates
      necessary (empty , single) enough {r} i = choose (search {n} {λ z → Contrast (P z) i}
        {λ z → Same (P z) (Single i) blank} compare)
        where
        compare : ∀ z → Either (Contrast (P z) i) (Same (P z) (Single i) blank)
        compare z with decideSign r (empty z) | decideSign r (single i z)
        ... | yes h | _ = right (indistinct i (λ _ → h))
        ... | no m | yes h = left (h , m)
        ... | no _ | no m = right (indistinct i (λ h → ⊥-elim (m h)))
        choose : Either (Σ (Fin n) (λ z → Contrast (P z) i)) (∀ z → Same (P z) (Single i) blank) →
                 Σ (Fin n) (λ z → Contrast (P z) i)
        choose (left found) = found
        choose (right eq) = ⊥-elim (distinct i (enough (Single i) blank eq))

      sufficient : Separates → Sufficient
      sufficient sep C D eq X r = move C D (λ z t → fst (eq z t)) ,
                                  move D C (λ z t → snd (eq z t))
        where
        move : ∀ U W → (∀ z t → Answer (P z) U t → Answer (P z) W t) →
               Answer X U r → Answer X W r
        move U W f h = snd (split {X} {W} r) supply
          where
          supply : Slots X W r
          supply j with fst (split {X} {U} r) h j | sep j
          ... | left x | _ = left x
          ... | right u | witness z c =
            right (fst (isolate {P = P z} {C = W} j c) (f z r (snd (isolate {P = P z} {C = U} j c) u)))

      -- Rebuild the two decisions independently, even when different
      -- partners provide them. A certificate can contain both proofs.
      recoverPool : Separates → ∀ {Γ} → ((s : Voice) → Row (Γ s)) → V.Certificate (Pool Γ) title
      recoverPool sep {Γ} rows = decode {Γ} λ k s → V.toCertificate
        (read s (positive k) ((λ x → x) , (λ x → x)) , read s refusal (add k s))
        where
        read : ∀ s {r} (i : Slot r) {Q} → Bit (Γ s) i ↔ Q → V.Decision Q
        read s {r} i (put , get) with sep i
        ... | witness z c with isolate {P = P z} {C = Γ s} i c
        ...   | to , back = decide ((λ h → put (to h)) , (λ h → back (get h)))
                              (decideSign r (rows s z))

        add : ∀ k s → Bit (Γ s) refusal ↔ Derive (trials Γ k s) (opposite title)
        add k s = transport (via B) , λ where
          (given (via A ()))
          (given (via B g)) → given g

-- A hypothetical experiment on direct grants. Permission is a parameter
-- of the whole trial, never a premise or a change to Councils.Derive.
module PermissionTrials where
  open import Agda.Builtin.Bool using (Bool) renaming (true to on; false to off)
  open import Base using (_≢_; cong; ⊥-elim)
  open PooledTitle.FinitePartners using (Sign; plus; minus)

  infixr 6 _∧_
  infixr 5 _∨_
  _∨_ _∧_ : Bool → Bool → Bool
  off ∨ b = b
  on  ∨ b = on
  off ∧ b = off
  on  ∧ b = b

  record Grants : Set where
    constructor grants
    field
      child same divine word direct denied : Bool
  open Grants

  union : Grants → Grants → Grants
  union (grants c i d w t n) (grants C I D W T N) =
    grants (c ∨ C) (i ∨ I) (d ∨ D) (w ∨ W) (t ∨ T) (n ∨ N)

  data Setting : Set where full titleOnly birthOnly neitherRule : Setting

  -- With title withheld, permission for birth has no effect on either sign.
  result : Setting → Grants → Sign → Bool
  result _ x minus = denied x
  result full x plus = direct x ∨ divine x ∧ (word x ∨ child x ∧ same x)
  result titleOnly x plus = direct x ∨ divine x ∧ word x
  result birthOnly x plus = direct x
  result neitherRule x plus = direct x

  Trial : Set
  Trial = Setting × Grants

  observe : Trial → Grants → Sign → Bool
  observe (s , p) x = result s (union p x)

  data Index : Set where CI CD ID D-only silent : Index

  empty C I D W T : Grants
  empty = grants off off off off off off
  C = grants on  off off off off off
  I = grants off on  off off off off
  D = grants off off on  off off off
  W = grants off off off on  off off
  T = grants off off off off on  off

  fixed : Index → Trial
  fixed CI     = full , union C I
  fixed CD     = full , union C D
  fixed ID     = full , union I D
  fixed D-only = titleOnly , D
  fixed silent = neitherRule , empty

  -- Each positive observation is a disjunction of direct grants.
  -- Consequently it commutes with union, even across different settings.
  bit : Grants → Index → Bool
  bit x CI     = direct x ∨ divine x
  bit x CD     = direct x ∨ word x ∨ same x
  bit x ID     = direct x ∨ word x ∨ child x
  bit x D-only = direct x ∨ word x
  bit x silent = direct x

  private
    measured : ∀ x k → observe (fixed k) x plus ≡ bit x k
    measured (grants _ _ off _ _ _) CI = refl
    measured (grants _ _ on off _ _) CI = refl
    measured (grants _ _ on on _ _) CI = refl
    measured x CD = refl
    measured (grants off _ _ _ _ _) ID = refl
    measured (grants on _ _ _ _ _) ID = refl
    measured x D-only = refl
    measured x silent = refl

    shuffle : ∀ a b c d → (a ∨ b) ∨ (c ∨ d) ≡ (a ∨ c) ∨ (b ∨ d)
    shuffle on _ _ _ = refl
    shuffle off off _ _ = refl
    shuffle off on off _ = refl
    shuffle off on on _ = refl

    joined : ∀ p x k → bit (union p x) k ≡ (bit p k ∨ bit x k)
    joined p x CI = shuffle (direct p) (direct x) (divine p) (divine x)
    joined p x CD rewrite shuffle (word p) (word x) (same p) (same x) =
      shuffle (direct p) (direct x) (word p ∨ same p) (word x ∨ same x)
    joined p x ID rewrite shuffle (word p) (word x) (child p) (child x) =
      shuffle (direct p) (direct x) (word p ∨ child p) (word x ∨ child x)
    joined p x D-only = shuffle (direct p) (direct x) (word p) (word x)
    joined p x silent = refl

    decode : Setting → (Index → Bool) → Bool
    decode full f = f CI ∧ f CD ∧ f ID
    decode titleOnly f = f CI ∧ f D-only
    decode birthOnly f = f silent
    decode neitherRule f = f silent

    correct : ∀ s x → result s x plus ≡ decode s (bit x)
    correct full (grants _ _ _ _ on _) = refl
    correct full (grants _ _ off _ off _) = refl
    correct full (grants _ _ on on off _) = refl
    correct full (grants off off on off off _) = refl
    correct full (grants off on on off off _) = refl
    correct full (grants on off on off off _) = refl
    correct full (grants on on on off off _) = refl
    correct titleOnly (grants _ _ _ _ on _) = refl
    correct titleOnly (grants _ _ _ _ off _) = refl
    correct birthOnly x = refl
    correct neitherRule x = refl

    agree : ∀ s f g → (∀ k → f k ≡ g k) → decode s f ≡ decode s g
    agree full f g eq rewrite eq CI | eq CD | eq ID = refl
    agree titleOnly f g eq rewrite eq CI | eq D-only = refl
    agree birthOnly f g eq = eq silent
    agree neitherRule f g eq = eq silent

  sufficient : ∀ r x y → (∀ k → observe (fixed k) x r ≡ observe (fixed k) y r) →
               ∀ q → observe q x r ≡ observe q y r
  sufficient minus x y eq (s , p) = cong (denied p ∨_) (eq silent)
  sufficient plus x y eq (s , p) =
    trans (correct s (union p x))
      (trans (agree s _ _ sameBits) (sym (correct s (union p y))))
    where
    sameBits : ∀ k → bit (union p x) k ≡ bit (union p y) k
    sameBits k = trans (joined p x k)
      (trans (cong (bit p k ∨_) (trans (sym (measured x k))
        (trans (eq k) (measured y k)))) (sym (joined p y k)))

  -- One speaker pair for each indispensable observation.
  before after : Index → Grants
  before CI = empty
  before CD = empty
  before ID = empty
  before D-only = union C I
  before silent = union W D
  after CI = D
  after CD = I
  after ID = C
  after D-only = W
  after silent = T

  Separates : Trial → Index → Set
  Separates q k = observe q (before k) plus ≢ observe q (after k) plus

  detected : ∀ k → Separates (fixed k) k
  detected CI ()
  detected CD ()
  detected ID ()
  detected D-only ()
  detected silent ()

  private
    -- None of the ten speakers denies the title, even when the partner does.
    unchanged : ∀ q k → observe q (before k) minus ≡ observe q (after k) minus
    unchanged q CI = refl
    unchanged q CD = refl
    unchanged q ID = refl
    unchanged q D-only = refl
    unchanged q silent = refl

    different : Bool → Bool → Bool
    different off b = b
    different on off = on
    different on on = off

    changed : ∀ a b → a ≢ b → different a b ≡ on
    changed off off f = ⊥-elim (f refl)
    changed off on _ = refl
    changed on off _ = refl
    changed on on f = ⊥-elim (f refl)

    flag : Trial → Index → Bool
    flag q k = different (observe q (before k) plus) (observe q (after k) plus)

    -- Index the possible changes in a column by the five pairs in order.
    data Sparse : Bool → Bool → Bool → Bool → Bool → Set where
      firstOnly  : ∀ {b} → Sparse b off off off off
      secondOnly : Sparse off on off off off
      thirdOnly  : Sparse off off on off off
      fourthOnly : Sparse off off off on off
      fifthOnly  : Sparse off off off off on

    sparse : ∀ q → Sparse (flag q CI) (flag q CD) (flag q ID)
                           (flag q D-only) (flag q silent)
    sparse (birthOnly , grants _ _ _ _ off _) = fifthOnly
    sparse (birthOnly , grants _ _ _ _ on _) = firstOnly
    sparse (neitherRule , grants _ _ _ _ off _) = fifthOnly
    sparse (neitherRule , grants _ _ _ _ on _) = firstOnly
    sparse (titleOnly , grants _ _ _ _ on _) = firstOnly
    sparse (titleOnly , grants _ _ off off off _) = firstOnly
    sparse (titleOnly , grants _ _ off on off _) = firstOnly
    sparse (titleOnly , grants _ _ on off off _) = fourthOnly
    sparse (titleOnly , grants _ _ on on off _) = firstOnly
    sparse (full , grants _ _ _ _ on _) = firstOnly
    sparse (full , grants _ _ off off off _) = firstOnly
    sparse (full , grants _ _ off on off _) = firstOnly
    sparse (full , grants _ _ on on off _) = firstOnly
    sparse (full , grants off off on off off _) = firstOnly
    sparse (full , grants on off on off off _) = secondOnly
    sparse (full , grants off on on off off _) = thirdOnly
    sparse (full , grants on on on off off _) = firstOnly

    data Mark : Index → Bool → Bool → Bool → Bool → Bool → Set where
      m₁ : ∀ {b c d e} → Mark CI on b c d e
      m₂ : ∀ {a c d e} → Mark CD a on c d e
      m₃ : ∀ {a b d e} → Mark ID a b on d e
      m₄ : ∀ {a b c e} → Mark D-only a b c on e
      m₅ : ∀ {a b c d} → Mark silent a b c d on

    mark : ∀ q k → flag q k ≡ on → Mark k (flag q CI) (flag q CD) (flag q ID)
                                           (flag q D-only) (flag q silent)
    mark q CI e rewrite e = m₁
    mark q CD e rewrite e = m₂
    mark q ID e rewrite e = m₃
    mark q D-only e rewrite e = m₄
    mark q silent e rewrite e = m₅

    unique : ∀ {a b c d e i j} → Sparse a b c d e →
             Mark i a b c d e → Mark j a b c d e → i ≡ j
    unique firstOnly m₁ m₁ = refl
    unique secondOnly m₂ m₂ = refl
    unique thirdOnly m₃ m₃ = refl
    unique fourthOnly m₄ m₄ = refl
    unique fifthOnly m₅ m₅ = refl

  exclusive : ∀ q i j → Separates q i → Separates q j → i ≡ j
  exclusive q i j x y = unique (sparse q)
    (mark q i (changed _ _ x)) (mark q j (changed _ _ y))

  open import Counting using (Fin)
  open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to witness; fst to index; snd to proof)
  open PooledTitle using (Either; left; right)
  open PooledTitle.FinitePartners using (search)

  Same : Trial → Grants → Grants → Set
  Same q x y = ∀ r → observe q x r ≡ observe q y r

  Adequate : ∀ {n} → (Fin n → Trial) → Set
  Adequate family = ∀ x y → (∀ z → Same (family z) x y) → ∀ q → Same q x y

  -- Even a decoder allowed to consult both signs must distinguish the
  -- five pairs. Search its finite family for five distinct positions.
  lowerBound : ∀ {n} (family : Fin n → Trial) → Adequate family →
               Σ (Index → Fin n) (λ f → ∀ i j → f i ≡ f j → i ≡ j)
  lowerBound {n} family enough = witness position injective
    where
    decide : (a b : Bool) → Either (a ≢ b) (a ≡ b)
    decide on off = left (λ ())
    decide off on = left (λ ())
    decide on on = right refl
    decide off off = right refl

    compare : ∀ k z → Either (Separates (family z) k) (Same (family z) (before k) (after k))
    compare k z with decide (observe (family z) (before k) plus) (observe (family z) (after k) plus)
    ... | left diff = left diff
    ... | right eq = right λ { plus → eq ; minus → unchanged (family z) k }

    find : ∀ k → Σ (Fin n) (λ z → Separates (family z) k)
    find k with search {n} {λ z → Separates (family z) k}
      {λ z → Same (family z) (before k) (after k)} (compare k)
    ... | left hit = hit
    ... | right eq = ⊥-elim (detected k (enough (before k) (after k) eq (fixed k) plus))

    position : Index → Fin n
    position k = index (find k)

    injective : ∀ i j → position i ≡ position j → i ≡ j
    injective i j e = exclusive (family (position j)) i j (move e (proof (find i))) (proof (find j))
      where
      move : ∀ {a b} → a ≡ b → Separates (family a) i → Separates (family b) i
      move refl h = h

module VoiceExchange where
  open import Base using (fst; snd)
  open import KnowledgeOrder using (Inclusion)
  open KnowledgeOrder.VerdictMeet using (_↔_)
  open ExtensionExchange using (carryProofs)

  swap : Voice → Voice
  swap A = B
  swap B = A

  involutive : (s : Voice) → swap (swap s) ≡ s
  involutive A = refl
  involutive B = refl

  exchange : World → World
  exchange Γ s = Γ (swap s)

  -- At the new name the whole old scope is available, including books.
  named : ∀ {Γ p v} (s : Voice) →
          Status (Γ s) p v ↔ Status (exchange Γ (swap s)) p v
  named s rewrite involutive s = (λ x → x) , (λ x → x)

  forward : ∀ {Γ} → Inclusion (Pool Γ) (Pool (exchange Γ))
  forward (via A g) = via B g
  forward (via B g) = via A g

  backward : ∀ {Γ} → Inclusion (Pool (exchange Γ)) (Pool Γ)
  backward (via s g) = via (swap s) g

  pooledSign : ∀ {Γ} (p : Signed) →
               Derive (Pool Γ) p ↔ Derive (Pool (exchange Γ)) p
  pooledSign p = transport forward , transport backward

  pooledStatus : ∀ {Γ} (p : Signed) (v : Verdict) →
                 Status (Pool Γ) p v ↔ Status (Pool (exchange Γ)) p v
  pooledStatus {Γ} p v = carryProofs to from p v , carryProofs from to p v
    where
    to   = λ {q} → fst (pooledSign {Γ} q)
    from = λ {q} → snd (pooledSign {Γ} q)

  shared : ∀ {Γ} (p : Signed) → Shared Γ p ↔ Shared (exchange Γ) p
  shared {Γ} p = (λ proofs s → proofs (swap s)) , restore
    where
    restore : Shared (exchange Γ) p → Shared Γ p
    restore proofs A = proofs B
    restore proofs B = proofs A

  -- The two observations agree at a fixed name exactly when the voices agree.
  fixed : ∀ {Γ p v w} (s : Voice) → Status (Γ s) p v → Status (Γ (swap s)) p w →
          (Status (exchange Γ s) p v ↔ (v ≡ w))
  fixed {v = v} {w} s _ other = (λ h → status-unique v w h other) , λ { refl → other }

  fixedA : Status (exchange Δ₃ A) title supported → ⊥
  fixedA h with fst (fixed {Δ₃} {title} {supported} {both} A stillSupported localConflict) h
  ... | ()

  movedConflict : Status (exchange Δ₃ A) title both
  movedConflict = fst (named {Δ₃} {title} {both} B) localConflict
