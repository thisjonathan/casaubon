{-# OPTIONS --safe --without-K #-}
module Manifestation where

open import Base hiding (a; b; c)
open import Agda.Builtin.List using (List)
open import Agda.Builtin.Maybe using (Maybe; nothing; just)
open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to ⟨_,_⟩)
open import Separation using (Decide; yes; no; _∈_; here; there)

-- §§4, 8 and 13. The ground indexes the types. Interpretation changes a
-- state. Updating an origin is a separate operation outside this record.
record Lambda : Set₁ where
  field
    Ground : Set
    Origin Context State Vessel : Ground → Set
    μ : ∀ {g} → Origin g → Context g → State g
    σ : ∀ {g} → State g → List (Vessel g)
    ι : ∀ {g} → State g → List (Vessel g) → State g

module At (M : Lambda) (g : Lambda.Ground M) where
  open Lambda M
  O = Origin g
  C = Context g
  R = State g

  -- For a fixed context, evaluation gives the second leg of the chain.
  -- A law is observed pointwise. The image is represented by actual
  -- origins equipped with observational equivalence.
  law : O → C → R
  law o c = μ o c

  Same : O → O → Set
  Same x y = (c : C) → law x c ≡ law y c

  -- Competing exact presentations need not be minimal or even reachable.
  record Presentation : Set₁ where
    field
      L : Set
      encode : O → L
      eval : L → C → R
      exact : (o : O) (c : C) → eval (encode o) c ≡ law o c

    -- No presentation can identify two sources with distinguishable laws.
    sound : {x y : O} → encode x ≡ encode y → Same x y
    sound {x} {y} eq c = trans (sym (exact x c))
                                (trans (cong (λ l → eval l c) eq) (exact y c))

    -- Any decoder giving the correct laws agrees with eval on the image.
    uniqueOnImage : (d : L → C → R) →
                    ((o : O) (c : C) → d (encode o) c ≡ law o c) →
                    (o : O) (c : C) → d (encode o) c ≡ eval (encode o) c
    uniqueOnImage d h o c = trans (h o c) (sym (exact o c))

  canonical : Presentation
  canonical = record { L = C → R ; encode = law ; eval = λ l → l
                     ; exact = λ _ _ → refl }

  -- An extensional decoder cannot recover two observationally identical
  -- but distinct origins. Even access to every context would not suffice.
  noRecovery : {x y : O} → x ≢ y → Same x y →
               (decode : (C → R) → O) →
               (∀ u v → Same u v → decode (law u) ≡ decode (law v)) →
               ((o : O) → decode (law o) ≡ o) → ⊥
  noRecovery {x} {y} neq same decode respects inverse =
    neq (trans (sym (inverse x)) (trans (respects x y same) (inverse y)))

-- A finite check can stop with evidence of any specified type.
-- Coverage, rather than uniqueness of list entries, justifies success.
record Enumeration (A : Set) : Set where
  constructor enumeration
  field
    items : List A
    covers : (x : A) → x ∈ items

data Result (P E : Set) : Set where
  ok : P → Result P E
  stop : E → Result P E

check : ∀ {A E : Set} {P : A → Set} → Enumeration A →
        ((x : A) → Result (P x) E) → Result ((x : A) → P x) E
check {A} {E} {P} (enumeration xs covers) test with scan xs
  where
  scan : (ys : List A) → Result (∀ {x} → x ∈ ys → P x) E
  scan List.[] = ok (λ ())
  scan (x List.∷ ys) with test x
  ... | stop e = stop e
  ... | ok h with scan ys
  ...   | stop e = stop e
  ...   | ok rest = ok λ { here → h ; (there i) → rest i }
... | stop e = stop e
... | ok all = ok (λ x → all (covers x))

-- World contains just the admissible explanations. A world may produce
-- several records or none. The graph is fixed before choosing labels.
module Reception {World Assignment Target Received : Set}
                 (editor : World → Assignment) (target : World → Target)
                 (possible : World → Received → Set) where

  data Overlap : Assignment → Assignment → Target → Target → Set where
    shared : ∀ {x y r} → possible x r → possible y r →
             Overlap (editor x) (editor y) (target x) (target y)

  data Conflict (a b : Assignment) : Set where
    different : ∀ {u v} → Overlap a b u v → u ≢ v → Conflict a b

  module Disclosure {Label : Set} (label : Assignment → Label) where
    -- A realization supplies the hidden witness. Only r and the label
    -- may affect the answer, even when the witnesses are unrelated.
    record Decoder : Set where
      field
        decode : ∀ {x r} → possible x r → Target
        respects : ∀ {x y r s} (p : possible x r) (q : possible y s) →
                   r ≡ s → label (editor x) ≡ label (editor y) →
                   decode p ≡ decode q
        exact : ∀ {x r} (p : possible x r) → decode p ≡ target x

    Separates : Set
    Separates = ∀ {x y r} → possible x r → possible y r →
                label (editor x) ≡ label (editor y) → target x ≡ target y

    necessary : Decoder → Separates
    necessary d p q eq =
      trans (sym (exact p)) (trans (respects p q refl eq) (exact q))
      where open Decoder d

    construct : Separates → Decoder
    construct separate = record
      { decode = λ {x} _ → target x
      ; respects = λ p q → λ { refl → separate p q }
      ; exact = λ _ → refl }

    criterion : (Decoder → Separates) × (Separates → Decoder)
    criterion = necessary , construct

    -- Retaining the endpoint targets makes this graph test constructive.
    Compatible : Set
    Compatible = ∀ {a b u v} → Overlap a b u v → label a ≡ label b → u ≡ v

    graphCriterion : (Decoder → Compatible) × (Compatible → Decoder)
    graphCriterion = (λ d → λ { (shared p q) → necessary d p q }) ,
                     (λ ok → construct (λ p q → ok (shared p q)))

    Proper : Set
    Proper = ∀ {a b} → Conflict a b → label a ≢ label b

    proper : Decoder → Proper
    proper d (different edge neq) eq = neq (fst graphCriterion d edge eq)

    loop : ∀ {a} → Conflict a a → Decoder → ⊥
    loop edge d = proper d edge refl

    -- Forgetting endpoint targets leaves only a double negation.
    coloringCriterion : (∀ {u v : Target} → (u ≢ v → ⊥) → u ≡ v) →
                        (Decoder → Proper) × (Proper → Decoder)
    coloringCriterion stable = proper ,
      (λ color → snd graphCriterion
        (λ edge eq → stable (λ neq → color (different edge neq) eq)))

    tag : World → Label
    tag x = label (editor x)

    Fits : Received → Label → World → Set
    Fits r l x = possible x r × tag x ≡ l

    data Clash (r : Received) (l : Label) : Set where
      clash : (x y : World) → Fits r l x → Fits r l y →
              target x ≢ target y → Clash r l

    data Collision : Set where
      collision : ∀ r l → Clash r l → Collision

    -- An answer certifies its domain as well as its value.
    data Answer (r : Received) (l : Label) : Set where
      missing : (∀ x → Fits r l x → ⊥) → Answer r l
      value : (t : Target) → Σ World (Fits r l) →
              (∀ x → Fits r l x → t ≡ target x) → Answer r l

    Lookup : Set
    Lookup = (r : Received) (l : Label) → Answer r l

    read : ∀ {r l} → Answer r l → Maybe Target
    read (missing _) = nothing
    read (value t _ _) = just t

    correct : (get : Lookup) → ∀ {r l x} → Fits r l x →
              read (get r l) ≡ just (target x)
    correct get {r} {l} {x} p with get r l
    ... | missing absent = ⊥-elim (absent x p)
    ... | value t _ exact = cong just (exact x p)

    agree : ∀ {r l x y} → Answer r l → Fits r l x → Fits r l y →
            target x ≡ target y
    agree {x = x} (missing absent) p q = ⊥-elim (absent x p)
    agree {x = x} {y} (value _ _ exact) p q =
      trans (sym (exact x p)) (exact y q)

    sound : Lookup → Separates
    sound get {x} {y} {r} p q eq = agree (get r (tag y)) (p , eq) (q , refl)

    exclusive : Lookup → Collision → ⊥
    exclusive get (collision r l (clash x y p q apart)) =
      apart (agree (get r l) p q)

    module Finite (worlds : Enumeration World)
                  (records : Enumeration Received)
                  (admits : ∀ x r → Decide (possible x r))
                  (labels : ∀ (i j : Label) → Decide (i ≡ j))
                  (targets : ∀ (u v : Target) → Decide (u ≡ v)) where

      fits : ∀ r l x → Decide (Fits r l x)
      fits r l x with admits x r
      ... | no reject = no (λ p → reject (fst p))
      ... | yes p with labels (tag x) l
      ...   | no apart = no (λ q → apart (snd q))
      ...   | yes eq = yes (p , eq)

      -- The first match supplies a candidate. A second scan either
      -- certifies it for the whole key or exhibits a disagreeing match.
      classify : ∀ r l → Result (Answer r l) (Clash r l)
      classify r l with check worlds first
        where
        first : ∀ x → Result (Fits r l x → ⊥) (Σ World (Fits r l))
        first x with fits r l x
        ... | no absent = ok absent
        ... | yes p = stop ⟨ x , p ⟩
      ... | ok absent = ok (missing absent)
      ... | stop ⟨ x , p ⟩ with check worlds compare
        where
        compare : ∀ y → Result (Fits r l y → target x ≡ target y) (Clash r l)
        compare y with fits r l y
        ... | no absent = ok (λ q → ⊥-elim (absent q))
        ... | yes q with targets (target x) (target y)
        ...   | yes eq = ok (λ _ → eq)
        ...   | no apart = stop (clash x y p q apart)
      ...   | ok exact = ok (value (target x) ⟨ x , p ⟩ exact)
      ...   | stop bad = stop bad

      lookup : Separates → Lookup
      lookup sep r l with classify r l
      ... | ok answer = answer
      ... | stop (clash x y (p , i) (q , j) apart) =
        ⊥-elim (apart (sep p q (trans i (sym j))))

      lookupCriterion : (Lookup → Separates) × (Separates → Lookup)
      lookupCriterion = sound , lookup

      -- Only labels in the image need checking. Arbitrary other
      -- labels remain valid queries and receive a proof of absence.
      inspect : ∀ r x → Result (Answer r (tag x)) Collision
      inspect r x with classify r (tag x)
      ... | ok answer = ok answer
      ... | stop bad = stop (collision r (tag x) bad)

      search : Result Lookup Collision
      search with check records (λ r → check worlds (inspect r))
      ... | stop bad = stop bad
      ... | ok answers = ok (lookup λ {x} {y} {r} p q eq →
        agree (answers r y) (p , eq) (q , refl))

module ContextRestriction (M : Lambda) (g : Lambda.Ground M)
                          {I : Set} (pick : I → Lambda.Context M g) where
  open At M g

  Tied : O → O → Set
  Tied x y = (i : I) → law x (pick i) ≡ law y (pick i)

  coarsen : ∀ {x y} → Same x y → Tied x y
  coarsen same i = same (pick i)

  Lossless : Set
  Lossless = ∀ {x y} → Tied x y → Same x y

  -- A question whose answer depends only on the full row must still
  -- have a well-defined answer on each restricted row.
  Preserves : Set
  Preserves = (ask : O → R) →
              (∀ {x y} → Same x y → ask x ≡ ask y) →
              ∀ {x y} → Tied x y → ask x ≡ ask y

  criterion : (Lossless → Preserves) × (Preserves → Lossless)
  criterion = (λ recover ask respects tied → respects (recover tied)) ,
              (λ keep tied c → keep (λ o → law o c) (λ same → same c) tied)

  -- A deterministic row is specified pointwise, avoiding equality of
  -- functions. Each origin realizes its own row, with a constant label.
  Row : O → (I → R) → Set
  Row x r = ∀ i → law x (pick i) ≡ r i

  module Fixed (ask : O → R) =
    Reception.Disclosure (λ (_ : O) → tt) ask Row (λ _ → tt)

  Decodable : Set
  Decodable = (ask : O → R) →
              (∀ {x y} → Same x y → ask x ≡ ask y) → Fixed.Decoder ask

  decoderCriterion : (Lossless → Decodable) × (Decodable → Lossless)
  decoderCriterion = forward , backward
    where
    forward : Lossless → Decodable
    forward recover ask invariant = Fixed.construct ask
      (λ p q _ → fst criterion recover ask invariant
        (λ i → trans (p i) (sym (q i))))

    backward : Decodable → Lossless
    backward dec = snd criterion
      (λ ask invariant {x} {y} tied →
        Fixed.necessary ask (dec ask invariant) {x} {y} {λ i → law y (pick i)}
          tied (λ _ → refl) refl)

  record Split : Set where
    field
      section : C → I
      right : ∀ c → pick (section c) ≡ c

  splitSuffices : Split → Lossless
  splitSuffices s {x} {y} tied c =
    trans (sym (cong (law x) (Split.right s c)))
          (trans (tied (Split.section s c)) (cong (law y) (Split.right s c)))

-- Take pick = λ c → c to retain every context.
module Postprocessing (M : Lambda) (g : Lambda.Ground M)
                      {I S : Set} (pick : I → Lambda.Context M g)
                      (f : Lambda.State M g → S) where
  open At M g
  module Raw = ContextRestriction M g pick

  Tied : O → O → Set
  Tied x y = ∀ i → f (law x (pick i)) ≡ f (law y (pick i))

  Lossless : Set
  Lossless = ∀ {x y} → Tied x y → Same x y

  Injective : Set
  Injective = ∀ {u v} → f u ≡ f v → u ≡ v

  preserve : ∀ {x y} → Raw.Tied x y → Tied x y
  preserve tied i = cong f (tied i)

  reflect : Injective → ∀ {x y} → Tied x y → Raw.Tied x y
  reflect cancel tied i = cancel (tied i)

  -- Recoding cannot repair a bad selection. Only the converse needs
  -- a hypothesis on the state map.
  necessary : Lossless → Raw.Lossless
  necessary recover tied = recover (preserve tied)

  sufficient : Raw.Lossless → Injective → Lossless
  sufficient recover cancel tied = recover (reflect cancel tied)

-- A witness to non-identifiability, with two genuinely different laws.
-- The first coordinate chooses the response at each context. The second
-- may be inspected in the source but is never observed by the episode.
data Bit : Set where lo hi : Bit

demo : Lambda
demo = record
  { Ground = ⊤ ; Origin = λ _ → Bit × Bit ; Context = λ _ → Bit
  ; State = λ _ → Bit ; Vessel = λ _ → Bit
  ; μ = λ { (lo , _) _ → lo ; (hi , _) x → x }
  ; σ = λ x → List._∷_ x List.[]
  ; ι = λ { x List.[] → x ; _ (List._∷_ y _) → y } }

module Example where
  open At demo tt
  hidden : Same (hi , lo) (hi , hi)
  hidden x = refl

  visible : Same (lo , lo) (hi , lo) → ⊥
  visible h with h hi
  ... | ()

module FiniteAdequacy where
  open At demo tt
  open List using ([]; _∷_)

  Agree : List Bit → O → O → Set
  Agree [] x y = ⊤
  Agree (c ∷ cs) x y = law x c ≡ law y c × Agree cs x y

  restrict : (cs : List Bit) {x y : O} → Same x y → Agree cs x y
  restrict [] h = tt
  restrict (c ∷ cs) h = h c , restrict cs h

  Adequate : List Bit → Set
  Adequate cs = {x y : O} → Agree cs x y → Same x y

  atLo : (x : O) → law x lo ≡ lo
  atLo (lo , _) = refl
  atLo (hi , _) = refl

  fromHi : {x y : O} → law x hi ≡ law y hi → Same x y
  fromHi {x} {y} eq lo = trans (atLo x) (sym (atLo y))
  fromHi eq hi = eq

  singleton : Adequate (hi ∷ [])
  singleton h = fromHi (fst h)

  loFails : Adequate (lo ∷ []) → ⊥
  loFails test = Example.visible (test {lo , lo} {hi , lo} (refl , tt))

  emptyFails : Adequate [] → ⊥
  emptyFails test = Example.visible (test {lo , lo} {hi , lo} tt)

  data HasHi : List Bit → Set where
    here : ∀ {cs} → HasHi (hi ∷ cs)
    later : ∀ {c cs} → HasHi cs → HasHi (c ∷ cs)

  sufficient : ∀ {cs} → HasHi cs → Adequate cs
  sufficient here h = fromHi (fst h)
  sufficient (later p) h = sufficient p (snd h)

  -- A leading lo adds no constraint, so an adequate tail is forced.
  necessary : (cs : List Bit) → Adequate cs → HasHi cs
  necessary [] test = ⊥-elim (emptyFails test)
  necessary (hi ∷ cs) test = here
  necessary (lo ∷ cs) test =
    later (necessary cs (λ {x} {y} h →
      test (trans (atLo x) (sym (atLo y)) , h)))

  classification : (cs : List Bit) →
                   (Adequate cs → HasHi cs) × (HasHi cs → Adequate cs)
  classification cs = necessary cs , sufficient

module DemoRestriction where
  open At demo tt
  open ContextRestriction demo tt

  -- An arbitrary index type need not admit a search for a high entry.
  AllLo : ∀ {I : Set} → (I → Bit) → Set
  AllLo pick = ∀ i → pick i ≡ lo

  classification : ∀ {I : Set} (pick : I → Bit) →
                   (Lossless pick → AllLo pick → ⊥) ×
                   ((AllLo pick → ⊥) → Lossless pick)
  classification pick = necessary , sufficient
    where
    necessary : Lossless pick → AllLo pick → ⊥
    necessary recover low =
      Example.visible (recover {lo , lo} {hi , lo} (λ i → sym (low i)))

    sufficient : (AllLo pick → ⊥) → Lossless pick
    sufficient refute {x} {y} tied = FiniteAdequacy.fromHi {x} {y} equal
      where
      forceLo : law x hi ≢ law y hi → (c : Bit) → law x c ≡ law y c → c ≡ lo
      forceLo neq lo eq = refl
      forceLo neq hi eq = ⊥-elim (neq eq)

      stable : ∀ {u v : Bit} → (u ≢ v → ⊥) → u ≡ v
      stable {lo} {lo} _ = refl
      stable {hi} {hi} _ = refl
      stable {lo} {hi} h = ⊥-elim (h (λ ()))
      stable {hi} {lo} h = ⊥-elim (h (λ ()))

      equal : law x hi ≡ law y hi
      equal = stable (λ neq → refute (λ i → forceLo neq (pick i) (tied i)))

  only : Bit → ⊤ → Bit
  only b _ = b

  hiLossless : Lossless (only hi)
  hiLossless {x} {y} tied = FiniteAdequacy.fromHi {x} {y} (tied tt)

  hiNotSplit : Split (only hi) → ⊥
  hiNotSplit s with Split.right s lo
  ... | ()

  loLoses : Lossless (only lo) → ⊥
  loLoses recover = fst (classification (only lo)) recover (λ _ → refl)

module Minimal where
  open At demo tt

  -- Each bit names a row of the response table. Choose one origin per row.
  representative : Bit → O
  representative b = b , lo

  atHi : (b : Bit) → law (representative b) hi ≡ b
  atHi lo = refl
  atHi hi = refl

  twoStates : Presentation
  twoStates = record
    { L = Bit
    ; encode = λ o → law o hi
    ; eval = λ b → law (representative b)
    ; exact = λ o → FiniteAdequacy.fromHi {representative (law o hi)} {o}
                                           (atHi (law o hi)) }

  module From (P : Presentation) where
    open Presentation P

    project : L → Bit
    project s = eval s hi

    recover : (o : O) → project (encode o) ≡ Presentation.encode twoStates o
    recover o = exact o hi

    section : Bit → L
    section b = encode (representative b)

    onto : (b : Bit) → project (section b) ≡ b
    onto b = trans (recover (representative b)) (atHi b)

    unique : (f : L → Bit) →
             ((o : O) → f (encode o) ≡ Presentation.encode twoStates o) →
             (o : O) → f (encode o) ≡ project (encode o)
    unique f h o = trans (h o) (sym (recover o))

    noSingleton : ((s t : L) → s ≡ t) → ⊥
    noSingleton collapse =
      Example.visible (sound (collapse (encode (lo , lo)) (encode (hi , lo))))

    ReachableInverse : Set
    ReachableInverse = (o : O) → section (project (encode o)) ≡ encode o

    RespectsSame : Set
    RespectsSame = (x y : O) → Same x y → encode x ≡ encode y

    inverseCriterion : (ReachableInverse → RespectsSame) ×
                       (RespectsSame → ReachableInverse)
    inverseCriterion = forward , backward
      where
      forward : ReachableInverse → RespectsSame
      forward fixes x y same =
        trans (sym (fixes x))
          (trans (cong section (trans (recover x) (trans (same hi) (sym (recover y)))))
                 (fixes y))

      backward : RespectsSame → ReachableInverse
      backward respects o =
        trans (cong section (recover o))
              (respects (representative (law o hi)) o (Presentation.exact twoStates o))

  -- Identity encoding reaches every state, including both hidden variants.
  bothBits : Presentation
  bothBits = record
    { L = O ; encode = λ o → o ; eval = law ; exact = λ _ _ → refl }

  hiddenFails : From.ReachableInverse bothBits → ⊥
  hiddenFails fixes with fixes (hi , hi)
  ... | ()

module DemoPostprocessing where
  open At demo tt
  open Minimal using (representative; atHi)
  open ContextRestriction demo tt using (Lossless)
  open Postprocessing demo tt renaming (Lossless to Recovers)

  -- Every bit occurs at hi, and all representatives coincide at lo.
  classification : ∀ {I S : Set} (pick : I → Bit) (f : Bit → S) →
    (Recovers pick f → Lossless pick × Injective pick f) ×
    (Lossless pick × Injective pick f → Recovers pick f)
  classification pick f =
    (λ recover → necessary pick f recover , cancel recover) ,
    (λ { (raw , inj) → sufficient pick f raw inj })
    where
    cancel : Recovers pick f → Injective pick f
    cancel recover {u} {v} eq =
      trans (sym (atHi u))
        (trans (recover {representative u} {representative v}
                        (λ i → agree (pick i)) hi) (atHi v))
      where
      agree : ∀ c → f (law (representative u) c) ≡ f (law (representative v) c)
      agree lo = cong f (trans (FiniteAdequacy.atLo (representative u))
                               (sym (FiniteAdequacy.atLo (representative v))))
      agree hi = trans (cong f (atHi u)) (trans eq (cong f (sym (atHi v))))

  erase : Bit → Bit
  erase _ = lo

  eraseLoses : Recovers (λ c → c) erase → ⊥
  eraseLoses recover = Example.visible (recover {lo , lo} {hi , lo} (λ _ → refl))

  -- Both erased rows reduce to the very same function.
  noDecoder : (decode : (Bit → Bit) → Bit) →
              (∀ o → decode (λ c → erase (law o c)) ≡ law o hi) → ⊥
  noDecoder decode exact = Example.visible
    (FiniteAdequacy.fromHi {lo , lo} {hi , lo}
      (trans (sym (exact (lo , lo))) (exact (hi , lo))))

-- Order reports by inclusion of their equalities on states. A greatest
-- adequate report must dominate maps into every small label type.
module TargetRecoding (M : Lambda) (g : Lambda.Ground M)
                {I : Set} (pick : I → Lambda.Context M g)
                (Agree : Lambda.Origin M g → Lambda.Origin M g → Set) where
  open At M g
  Adequate : ∀ {S : Set} → (R → S) → Set
  Adequate f = ∀ {x y} → Postprocessing.Tied M g pick f x y → Agree x y

  record Coarsest {S : Set} (f : R → S) : Set₁ where
    field
      adequate : Adequate f
      greatest : ∀ {T : Set} (h : R → T) → Adequate h →
                 ∀ u v → h u ≡ h v → f u ≡ f v

  -- Only equality with the state being replaced needs deciding.
  module _ (_≟_ : (x y : R) → Decide (x ≡ y)) where
    merge : R → R → R → R
    merge u v x with x ≟ u
    ... | yes _ = v
    ... | no _ = x

    joined : ∀ u v → merge u v u ≡ merge u v v
    joined u v with u ≟ u | v ≟ u
    ... | no neq | _ = ⊥-elim (neq refl)
    ... | yes _ | yes _ = refl
    ... | yes _ | no _ = refl

    -- A report already identifying u and v absorbs this replacement.
    absorb : ∀ {T : Set} (h : R → T) u v → h u ≡ h v →
             ∀ x → h x ≡ h (merge u v x)
    absorb h u v eq x with x ≟ u
    ... | yes p = trans (cong h p) eq
    ... | no _ = refl

    isolate : ∀ {T : Set} (h : R → T) → Adequate h →
              ∀ u v → h u ≡ h v → Adequate (merge u v)
    isolate h recover u v eq {x} {y} tied = recover {x} {y} λ i →
      trans (absorb h u v eq (law x (pick i)))
        (trans (cong h (tied i)) (sym (absorb h u v eq (law y (pick i)))))

    Covers : ∀ {S : Set} → (R → S) → Set
    Covers f = ∀ u v → Adequate (merge u v) → f u ≡ f v

    necessary : ∀ {S : Set} {f : R → S} → Coarsest f → Covers f
    necessary best u v safe =
      Coarsest.greatest best (merge u v) safe u v (joined u v)

    sufficient : ∀ {S : Set} {f : R → S} → Adequate f → Covers f → Coarsest f
    sufficient safe covers = record
      { adequate = safe
      ; greatest = λ h recover u v eq → covers u v (isolate h recover u v eq) }

-- The original API recovers pointwise agreement on the entire law.
module Recoding (M : Lambda) (g : Lambda.Ground M)
                {I : Set} (pick : I → Lambda.Context M g) where
  open At M g
  private
    module Full = TargetRecoding M g pick Same

  Lossless : ∀ {S : Set} → (R → S) → Set
  Lossless f = Postprocessing.Lossless M g pick f

  record Coarsest {S : Set} (f : R → S) : Set₁ where
    field
      lossless : Lossless f
      greatest : ∀ {T : Set} (h : R → T) → Lossless h →
                 ∀ u v → h u ≡ h v → f u ≡ f v

  toTarget : ∀ {S : Set} {f : R → S} → Coarsest f → Full.Coarsest f
  toTarget p = record { adequate = Coarsest.lossless p ; greatest = Coarsest.greatest p }

  fromTarget : ∀ {S : Set} {f : R → S} → Full.Coarsest f → Coarsest f
  fromTarget p = record { lossless = Full.Coarsest.adequate p
                        ; greatest = Full.Coarsest.greatest p }

  -- Only equality with the state being replaced needs deciding.
  module _ (_≟_ : (x y : R) → Decide (x ≡ y)) where
    merge : R → R → R → R
    merge = Full.merge _≟_

    joined : ∀ u v → merge u v u ≡ merge u v v
    joined = Full.joined _≟_

    absorb : ∀ {T : Set} (h : R → T) u v → h u ≡ h v →
             ∀ x → h x ≡ h (merge u v x)
    absorb = Full.absorb _≟_

    isolate : ∀ {T : Set} (h : R → T) → Lossless h →
              ∀ u v → h u ≡ h v → Lossless (merge u v)
    isolate = Full.isolate _≟_

    Covers : ∀ {S : Set} → (R → S) → Set
    Covers f = ∀ u v → Lossless (merge u v) → f u ≡ f v

    necessary : ∀ {S : Set} {f : R → S} → Coarsest f → Covers f
    necessary best = Full.necessary _≟_ (toTarget best)

    sufficient : ∀ {S : Set} {f : R → S} → Lossless f → Covers f → Coarsest f
    sufficient safe covers = fromTarget (Full.sufficient _≟_ safe covers)

-- Equality on all states matters, even for a state missing from the
-- selected columns. No finiteness assumption is needed here.
module Unused (M : Lambda) (g : Lambda.Ground M)
              {I : Set} (pick : I → Lambda.Context M g)
              (_≟_ : (x y : Lambda.State M g) → Decide (x ≡ y))
              (z : Lambda.State M g)
              (missing : ∀ x i → Lambda.μ M x (pick i) ≢ z) where
  open At M g
  open Recoding M g pick

  fixed : ∀ v x i → merge _≟_ z v (law x (pick i)) ≡ law x (pick i)
  fixed v x i with law x (pick i) ≟ z
  ... | yes eq = ⊥-elim (missing x i eq)
  ... | no _ = refl

  -- A putative optimum already witnesses adequacy of the selection.
  agreement : ∀ {S : Set} {f : R → S} → Coarsest f → ∀ x y → Same x y
  agreement {f = f} best x y = recover {x} {y} λ i →
    trans (sym (collapse (law x (pick i)))) (collapse (law y (pick i)))
    where
    recover = Coarsest.lossless best

    safe : ∀ v → Lossless (merge _≟_ z v)
    safe v {a} {b} tied = Postprocessing.necessary M g pick f recover {a} {b} λ i →
      trans (sym (fixed v a i)) (trans (tied i) (fixed v b i))

    collapse : ∀ v → f z ≡ f v
    collapse v = necessary _≟_ best z v (safe v)

  constant : (∀ x y → Same x y) → Coarsest (λ _ → tt)
  constant agree = record
    { lossless = λ {x} {y} _ → agree x y
    ; greatest = λ _ _ _ _ _ → refl }

private
  every : ∀ {A : Set} {P : A → Set} → Enumeration A →
          (∀ x → Decide (P x)) → Decide (∀ x → P x)
  every {P = P} xs test with check xs step
    where
    step : ∀ x → Result (P x) ((∀ y → P y) → ⊥)
    step x with test x
    ... | yes p = ok p
    ... | no bad = stop (λ all → bad (all x))
  ... | ok all = yes all
  ... | stop bad = no bad

module FiniteTargetRecoding (M : Lambda) (g : Lambda.Ground M)
                      {I : Set} (pick : I → Lambda.Context M g)
                      (origins : Enumeration (Lambda.Origin M g))
                      (indices : Enumeration I)
                      (states : Enumeration (Lambda.State M g))
                      (_≟_ : (x y : Lambda.State M g) → Decide (x ≡ y))
                      (Agree : Lambda.Origin M g → Lambda.Origin M g → Set)
                      (compare : ∀ x y → Decide (Agree x y)) where
  open At M g
  open TargetRecoding M g pick Agree
  open Enumeration
  open List using ([]; _∷_)

  private
    preserves : (f : R → R) (x y : O) →
                Decide (Postprocessing.Tied M g pick f x y → Agree x y)
    preserves f x y with every indices (λ i → f (law x (pick i)) ≟ f (law y (pick i)))
    ... | no apart = yes (λ tied → ⊥-elim (apart tied))
    ... | yes tied with compare x y
    ...   | yes same = yes (λ _ → same)
    ...   | no apart = no (λ recover → apart (recover tied))

  decideAdequate : (f : R → R) → Decide (Adequate f)
  decideAdequate f with every origins (λ x → every origins (preserves f x))
  ... | yes all = yes (λ {x} {y} → all x y)
  ... | no bad = no (λ recover → bad (λ x y → recover {x} {y}))

  -- A list of edges generates a partition. Its representatives must
  -- stay in their original classes under *any* map covering the edges.
  private
    Edge = R × R
    row : R → List R → List Edge → List Edge
    row u [] rest = rest
    row u (v ∷ vs) rest = (u , v) ∷ row u vs rest

    pairs : List R → List Edge
    pairs [] = []
    pairs (u ∷ us) = row u (items states) (pairs us)

    inRow : ∀ {u v vs rest} → v ∈ vs → (u , v) ∈ row u vs rest
    inRow here = here
    inRow (there i) = there (inRow i)

    later : ∀ u vs {e rest} → e ∈ rest → e ∈ row u vs rest
    later u [] i = i
    later u (_ ∷ vs) i = there (later u vs i)

    complete : ∀ {u us} v → u ∈ us → (u , v) ∈ pairs us
    complete v here = inRow (covers states v)
    complete v (there i) = later _ (items states) (complete v i)

    record Partition (es : List Edge) : Set₁ where
      constructor partition
      field
        rep : R → R
        joins : ∀ {u v} → (u , v) ∈ es → Adequate (merge _≟_ u v) → rep u ≡ rep v
        respects : ∀ {S : Set} (h : R → S) → Covers _≟_ h → ∀ x → h x ≡ h (rep x)

    build : ∀ es → Partition es
    build [] = partition (λ x → x) (λ ()) (λ _ _ _ → refl)
    build ((u , v) ∷ es) with build es | decideAdequate (merge _≟_ u v)
    ... | partition r joins respects | no bad =
      partition r (λ { here p → ⊥-elim (bad p) ; (there i) p → joins i p }) respects
    ... | partition r joins respects | yes safe =
      partition (λ x → combine (r x))
        (λ { here _ → joined _≟_ (r u) (r v)
           ; (there i) p → cong combine (joins i p) })
        (λ h cover x → let keep = respects h cover
                           eq = trans (sym (keep u)) (trans (cover u v safe) (keep v))
                       in trans (keep x) (absorb _≟_ h (r u) (r v) eq (r x)))
      where
      combine = merge _≟_ (r u) (r v)

    open Partition (build (pairs (items states)))

  candidate : R → R
  candidate = rep

  coversPairs : Covers _≟_ candidate
  coversPairs u v = joins (complete v (covers states u))

  least : ∀ {S : Set} (h : R → S) → Covers _≟_ h →
          ∀ u v → candidate u ≡ candidate v → h u ≡ h v
  least h cover u v eq =
    trans (respects h cover u) (trans (cong h eq) (sym (respects h cover v)))

  data Decision : Set₁ where
    found : (f : R → R) → Coarsest f → Decision
    noGreatest : Adequate (λ x → x) →
                 (∀ {S : Set} (h : R → S) → Coarsest h → ⊥) → Decision
    none : (∀ {S : Set} (h : R → S) → Adequate h → ⊥) → Decision

  private
    byPairs : Adequate (λ x → x) → Decision
    byPairs raw with decideAdequate candidate
    ... | yes safe = found candidate (sufficient _≟_ safe coversPairs)
    ... | no bad = noGreatest raw λ h best → bad λ {x} {y} tied →
      Coarsest.adequate best {x} {y} λ i →
        least h (necessary _≟_ best) (law x (pick i)) (law y (pick i)) (tied i)

    -- A tie before recoding persists under every report.
    byIdentity : Decision
    byIdentity with decideAdequate (λ x → x)
    ... | yes raw = byPairs raw
    ... | no bad = none λ h recover → bad λ {x} {y} tied →
      recover {x} {y} (λ i → cong h (tied i))

  -- With no states there is no label to choose for the constant shortcut.
  decide : Decision
  decide with items states
  ... | [] = byIdentity
  ... | z ∷ _ with decideAdequate (λ _ → z)
  ...   | yes safe = found (λ _ → z) record
      { adequate = safe ; greatest = λ _ _ _ _ _ → refl }
  ...   | no _ = byIdentity

module FiniteRecoding (M : Lambda) (g : Lambda.Ground M)
                      {I : Set} (pick : I → Lambda.Context M g)
                      (origins : Enumeration (Lambda.Origin M g))
                      (contexts : Enumeration (Lambda.Context M g))
                      (indices : Enumeration I)
                      (states : Enumeration (Lambda.State M g))
                      (_≟_ : (x y : Lambda.State M g) → Decide (x ≡ y)) where
  open At M g
  open Recoding M g pick
  private
    module Full = FiniteTargetRecoding M g pick origins indices states _≟_ Same
      (λ x y → every contexts (λ c → law x c ≟ law y c))

  decideLossless : (f : R → R) → Decide (Lossless f)
  decideLossless = Full.decideAdequate

  candidate : R → R
  candidate = Full.candidate

  coversPairs : Covers _≟_ candidate
  coversPairs = Full.coversPairs

  least : ∀ {S : Set} (h : R → S) → Covers _≟_ h →
          ∀ u v → candidate u ≡ candidate v → h u ≡ h v
  least = Full.least

  data Decision : Set₁ where
    found : (f : R → R) → Coarsest f → Decision
    impossible : (∀ {S : Set} (h : R → S) → Coarsest h → ⊥) → Decision

  decide : Decision
  decide with Full.decide
  ... | Full.found f best = found f (fromTarget best)
  ... | Full.noGreatest _ bad = impossible λ h best → bad h (toTarget best)
  ... | Full.none bad = impossible λ h best → bad h (Coarsest.lossless best)

-- Two independent fragments, restricted to the three occurring answers.
module Suffering where
  data Fragment : Set where cyril arius : Fragment
  data Respect : Set where human divine : Respect
  data Answer : Set where supported opposed unsettled : Answer

  answer : Fragment → Respect → Answer
  answer cyril human = supported
  answer cyril divine = opposed
  answer arius _ = unsettled

  table : Lambda
  table = record
    { Ground = ⊤ ; Origin = λ _ → Fragment ; Context = λ _ → Respect
    ; State = λ _ → Answer ; Vessel = λ _ → ⊥
    ; μ = answer ; σ = λ _ → List.[] ; ι = λ x _ → x }

  open Recoding table tt (λ c → c) using (Lossless; Coarsest)

  -- Replace OPEN alone, leaving both signed answers fixed.
  report : Answer → Answer → Answer
  report v unsettled = v
  report _ supported = supported
  report _ opposed = opposed

  mergeSupport : Lossless (report supported)
  mergeSupport {cyril} {cyril} _ _ = refl
  mergeSupport {arius} {arius} _ _ = refl
  mergeSupport {cyril} {arius} tied with tied divine
  ... | ()
  mergeSupport {arius} {cyril} tied with tied divine
  ... | ()

  mergeDenial : Lossless (report opposed)
  mergeDenial {cyril} {cyril} _ _ = refl
  mergeDenial {arius} {arius} _ _ = refl
  mergeDenial {cyril} {arius} tied with tied human
  ... | ()
  mergeDenial {arius} {cyril} tied with tied human
  ... | ()

  incompatible : ∀ {S : Set} (f : Answer → S) → Lossless f →
                 f supported ≡ f unsettled → f opposed ≡ f unsettled → ⊥
  incompatible f safe p q with safe {cyril} {arius}
    (λ { human → p ; divine → q }) human
  ... | ()

  noCoarsest : ∀ {S : Set} (f : Answer → S) → Coarsest f → ⊥
  noCoarsest f best = incompatible f (Coarsest.lossless best)
    (Coarsest.greatest best (report supported) mergeSupport supported unsettled refl)
    (Coarsest.greatest best (report opposed) mergeDenial opposed unsettled refl)

-- Decision controls for the suffering table and three copies of Cyril's row.
module RecodingChecks where
  open Suffering using (Respect; human; divine; Answer; supported; opposed; unsettled)
  open List using ([]; _∷_)

  data Witness : Set where cyril arius leo : Witness

  witnesses : Enumeration Witness
  witnesses = enumeration (cyril ∷ arius ∷ leo ∷ [])
    λ { cyril → here ; arius → there here ; leo → there (there here) }

  questions : Enumeration Respect
  questions = enumeration (human ∷ divine ∷ []) λ { human → here ; divine → there here }

  answers : Enumeration Answer
  answers = enumeration (supported ∷ opposed ∷ unsettled ∷ [])
    λ { supported → here ; opposed → there here ; unsettled → there (there here) }

  equal : (x y : Answer) → Decide (x ≡ y)
  equal supported supported = yes refl
  equal supported opposed = no λ ()
  equal supported unsettled = no λ ()
  equal opposed supported = no λ ()
  equal opposed opposed = yes refl
  equal opposed unsettled = no λ ()
  equal unsettled supported = no λ ()
  equal unsettled opposed = no λ ()
  equal unsettled unsettled = yes refl

  -- just embeds the occurring answers. The extra constructor nothing represents BOTH.
  verdicts : Enumeration (Maybe Answer)
  verdicts = enumeration (just supported ∷ just opposed ∷ just unsettled ∷ nothing ∷ [])
    λ { (just supported) → here ; (just opposed) → there here
      ; (just unsettled) → there (there here) ; nothing → there (there (there here)) }

  equal₄ : (x y : Maybe Answer) → Decide (x ≡ y)
  equal₄ nothing nothing = yes refl
  equal₄ nothing (just _) = no λ ()
  equal₄ (just _) nothing = no λ ()
  equal₄ (just x) (just y) with equal x y
  ... | yes refl = yes refl
  ... | no apart = no λ { refl → apart refl }

  rows : Witness → Respect → Answer
  rows cyril = Suffering.answer Suffering.cyril
  rows arius = Suffering.answer Suffering.arius
  rows leo = λ { human → supported ; divine → unsettled }

  module Test {O R I : Set} (origins : Enumeration O) (values : Enumeration R)
              (eq : (x y : R) → Decide (x ≡ y)) (indices : Enumeration I)
              (pick : I → Respect) (response : O → Respect → R) where
    table : Lambda
    table = record
      { Ground = ⊤ ; Origin = λ _ → O ; Context = λ _ → Respect
      ; State = λ _ → R ; Vessel = λ _ → ⊥
      ; μ = response ; σ = λ _ → [] ; ι = λ x _ → x }

    open FiniteRecoding table tt pick origins questions indices values eq public

    outcome : Decision → Bit
    outcome (found _ _) = hi
    outcome (impossible _) = lo

  module Copies = Test witnesses verdicts equal₄ questions (λ c → c)
                       (λ _ c → just (rows cyril c))

  report : Copies.Decision → Maybe (Maybe Answer → Maybe Answer)
  report (Copies.found f _) = just f
  report (Copies.impossible _) = nothing

  identicalRows : report Copies.decide ≡ just (λ _ → just supported)
  identicalRows = refl

  module Occurring = Test witnesses answers equal questions (λ c → c) rows
  module Full = Test witnesses verdicts equal₄ questions (λ c → c) (λ x c → just (rows x c))
  module HumanOnly = Test witnesses answers equal (enumeration (tt ∷ []) (λ _ → here))
                          (λ _ → human) rows

  occurringStates : Occurring.outcome Occurring.decide ≡ hi
  occurringStates = refl

  unusedState : Full.outcome Full.decide ≡ lo
  unusedState = refl

  inadequate : HumanOnly.outcome HumanOnly.decide ≡ lo
  inadequate = refl

  empty : Enumeration ⊥
  empty = enumeration [] λ ()

  module Empty = Test empty empty (λ ()) questions (λ c → c) (λ ())

  emptyStates : Empty.outcome Empty.decide ≡ hi
  emptyStates = refl

-- Keep both questions available throughout. Directness is a separate
-- editorial input, not a third verdict or a property of a proof trace.
module TargetChecks where
  open Suffering using (Respect; human; divine; Answer; supported; unsettled)
  open RecodingChecks using (questions; answers; equal; rows; cyril; arius; leo)
  open List using ([]; _∷_)

  data Document : Set where letter431 ariusLetter leo28 cyril12 : Document

  documents : Enumeration Document
  documents = enumeration (letter431 ∷ ariusLetter ∷ leo28 ∷ cyril12 ∷ [])
    λ { letter431 → here ; ariusLetter → there here ; leo28 → there (there here)
      ; cyril12 → there (there (there here)) }

  response : Document → Respect → Answer
  response letter431 = rows cyril
  response ariusLetter = rows arius
  response leo28 = rows leo
  response cyril12 = λ { human → supported ; divine → unsettled }

  direct : Document → Bit
  direct cyril12 = hi
  direct _ = lo

  module Four = RecodingChecks.Test documents answers equal questions (λ c → c) response

  data Outcome : Set where greatest incomparable unrecoverable : Outcome

  module Test (Agree : Document → Document → Set)
              (compare : ∀ x y → Decide (Agree x y)) where
    open FiniteTargetRecoding Four.table tt (λ c → c) documents questions answers
                              equal Agree compare public

    outcome : Decision → Outcome
    outcome (found _ _) = greatest
    outcome (noGreatest _ _) = incomparable
    outcome (none _) = unrecoverable

  module Both = Test (At.Same Four.table tt)
    (λ x y → every questions (λ c → equal (response x c) (response y c)))

  module Human = Test (λ x y → response x human ≡ response y human)
    (λ x y → equal (response x human) (response y human))

  bitEqual : (x y : Bit) → Decide (x ≡ y)
  bitEqual lo lo = yes refl
  bitEqual lo hi = no λ ()
  bitEqual hi lo = no λ ()
  bitEqual hi hi = yes refl

  module Direct = Test (λ x y → direct x ≡ direct y)
    (λ x y → bitEqual (direct x) (direct y))

  bothAnswers : Both.outcome Both.decide ≡ greatest
  bothAnswers = refl

  humanAnswer : Human.outcome Human.decide ≡ incomparable
  humanAnswer = refl

  directGrant : Direct.outcome Direct.decide ≡ unrecoverable
  directGrant = refl

  collision : ∀ {S : Set} (f : Answer → S) →
    TargetRecoding.Adequate Four.table tt (λ c → c) (λ x y → direct x ≡ direct y) f → ⊥
  collision f recover with recover {leo28} {cyril12} (λ { human → refl ; divine → refl })
  ... | ()
