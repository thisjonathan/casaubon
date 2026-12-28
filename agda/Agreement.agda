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

      Conservative : Set
      Conservative = ∀ {p} → Guarded p → Restricted p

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

  module Comparison {Atom Rule : Set}
                    (body : Rule → List Atom) (head : Rule → Atom)
                    (producer : Rule → List Atom → Set)
                    (G H : Atom → Set) (U V : Rule → Set) where
    module Left = Program body head G U
    module Right = Program body head H V
    module Common = Program body head (λ p → G p × H p) (λ r → U r × V r)
    module L = Left.Explicit producer
    module R = Right.Explicit producer
    module C = Common.Explicit producer

    module Project {D : Atom → Set} {A : Rule → Set}
                   (grant : ∀ {p} → G p × H p → D p)
                   (permit : ∀ {r} → U r × V r → A r) where
      module Target = Program body head D A
      open Common.Filtered using (read; fire)

      project : ∀ {p} → Common.Restricted p → Target.Restricted p
      project (read g refl) = Target.Filtered.read (grant g) refl
      project (fire (Common.enable r a) f) =
        Target.Filtered.fire (Target.enable r (permit a)) (λ i → project (f i))

    module ToLeft = Project {G} {U} fst fst
    module ToRight = Project {H} {V} snd snd

    Premises : List Atom → Set
    Premises xs = ∀ {p} → p ∈ xs → Common.Restricted p

    Both : Atom → Set
    Both p = Left.Restricted p × Right.Restricted p

    separate : L.Conservative → R.Conservative →
               ∀ r {xs} → producer r xs → Premises xs → Premises (body r) → Both (head r)
    separate l r name prod g f =
      L.inspect (L.necessary l) name prod
        (λ i → ToLeft.project (g i)) (λ i → ToLeft.project (f i)) ,
      R.inspect (R.necessary r) name prod
        (λ i → ToRight.project (g i)) (λ i → ToRight.project (f i))

    -- Only heads enabled on common grounds need a joint proof.
    Reconcile : Set
    Reconcile = ∀ r {xs} → producer r xs → Premises xs → Premises (body r) →
                Both (head r) → Common.Restricted (head r)

    transfer : L.Conservative → R.Conservative → C.Conservative ↔ Reconcile
    transfer l r = (λ back name prod g f _ → C.inspect (C.necessary back) name prod g f) ,
      λ join → C.recover λ name prod g f → join name prod g f (separate l r name prod g f)

  -- Choose one argument per text. A single static policy must cover
  -- all rule occurrences, but citations stay at their original index.
  module Trees {Text Atom Rule : Set}
               (body : Rule → List Atom) (head : Rule → Atom)
               (grants : Text → Atom → Set) where
    module Raw = Horn grants body head
    open Raw using (read; fire)

    Tree : Text → Atom → Set
    Tree t p = Raw.W p t

    data Uses {t : Text} (r : Rule) : ∀ {p} → Tree t p → Set where
      root : ∀ {f : ∀ {p} → p ∈ body r → Tree t p} → Uses r (fire r f)
      below : ∀ {s} {f : ∀ {p} → p ∈ body s → Tree t p} →
              ∀ {p} (i : p ∈ body s) → Uses r (f i) → Uses r (fire s f)

  module Readings {Text Atom Rule : Set}
                  (body : Rule → List Atom) (head : Rule → Atom)
                  (grants : Text → Atom → Set) (accept : Rule → Set) where
    module Local (t : Text) = Program body head (grants t) accept
    open Trees body head grants public
    open Raw using (read; fire)

    record Routes (p : Atom) : Set where
      constructor routes
      field
        tree : (t : Text) → Tree t p
        covers : (t : Text) → ∀ {r} → Uses r (tree t) → accept r

    module At (t : Text) where
      open Local t
      open Filtered using () renaming (read to cite; fire to step)

      forget : ∀ {p} → Restricted p → Tree t p
      forget (cite g refl) = read refl g
      forget (step (enable r _) f) = fire r (λ i → forget (f i))

      used : ∀ {p r} (d : Restricted p) → Uses r (forget d) → accept r
      used (cite _ refl) ()
      used (step (enable _ a) _) root = a
      used (step _ f) (below i u) = used (f i) u

      restore : ∀ {p} (d : Tree t p) → (∀ {r} → Uses r d → accept r) → Restricted p
      restore (read refl g) _ = cite g refl
      restore (fire r f) ok =
        step (enable r (ok root)) (λ i → restore (f i) (λ u → ok (below i u)))

    Every : Atom → Set
    Every p = (t : Text) → Local.Restricted t p

    pointwise : ∀ p → Every p ↔ Routes p
    pointwise p =
      (λ ds → routes (λ t → At.forget t (ds t)) (λ t → At.used t (ds t))) ,
      λ rs t → At.restore t (Routes.tree rs t) (Routes.covers rs t)

  -- Quantifying over policies raises the universe on the left only.
  record Exact (A : Set₁) (B : Set) : Set₁ where
    constructor exact
    field
      necessary : A → B
      sufficient : B → A

  module Policies {Text Atom Rule : Set}
                  (body : Rule → List Atom) (head : Rule → Atom)
                  (grants : Text → Atom → Set) (oppositeOf : Atom → Atom)
                  (q : Atom) (required allowed : Rule → Set) where
    open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to pack)
    import Presentations
    open Presentations.Sets Rule using (Pred; _⊆_; Join; first; other)
    open Trees body head grants using (Tree; Uses)
    module Under (S : Pred) = Readings body head grants S

    -- A signed objection is itself a local proof. Refuting such a
    -- proof at every index is a separate constructive obligation.
    Clear : Pred → Set
    Clear S = (t : Text) → Under.Local.Restricted S t (oppositeOf q) → ⊥

    shrink : ∀ {S T} → S ⊆ T → Clear T → Clear S
    shrink {S} {T} inc clear t d =
      clear t (Under.At.restore T t (Under.At.forget S t d)
                 (λ u → inc (Under.At.used S t d u)))

    Family = (t : Text) → Tree t q

    seed : Family → Pred
    seed ds = Join required (λ r → Σ Text (λ t → Uses r (ds t)))

    Solution : (Pred → Pred) → Set₁
    Solution C = Σ Pred λ S → (required ⊆ S) × (S ⊆ allowed) × (C S ⊆ S) ×
                              Under.Every S q × Clear S

    Candidate : (Pred → Pred) → Set
    Candidate C = Σ Family λ ds → (C (seed ds) ⊆ allowed) × Clear (C (seed ds))

    module Closed (C : Pred → Pred)
                  (extensive : ∀ {S} → S ⊆ C S)
                  (monotone : ∀ {S T} → S ⊆ T → C S ⊆ C T)
                  (idempotent : ∀ {S} → C (C S) ⊆ C S) where
      -- Least for these trees. Another family may use different rules.
      least : ∀ {S} → C S ⊆ S → required ⊆ S →
              (rs : Under.Routes S q) → C (seed (Under.Routes.tree rs)) ⊆ S
      least {S} closed lower rs x = closed (monotone include x)
        where
        include : seed (Under.Routes.tree rs) ⊆ S
        include (first a) = lower a
        include (other (pack t u)) = Under.Routes.covers rs t u

      extract : Solution C → Candidate C
      extract (pack S (lower , upper , closed , proofs , clear)) =
        pack (Under.Routes.tree rs) ((λ x → upper (inc x)) , shrink inc clear)
        where
        rs = fst (Under.pointwise S q) proofs
        inc = least closed lower rs

      realize : Candidate C → Solution C
      realize (pack ds (upper , clear)) =
        pack S ((λ a → extensive (first a)) , upper , idempotent ,
                snd (Under.pointwise S q) rs , clear)
        where
        S = C (seed ds)
        rs : Under.Routes S q
        rs = Under.routes ds (λ t u → extensive (other (pack t u)))

      criterion : Exact (Solution C) (Candidate C)
      criterion = exact extract realize

    identityClosure : Pred → Pred
    identityClosure S = S

    independent : Exact (Solution identityClosure) (Candidate identityClosure)
    independent = Closed.criterion identityClosure (λ x → x) (λ inc → inc) (λ x → x)

  -- The two routes to divine efficacy in the selected pair of texts.
  -- Only the inference from the possessive requires editorial permission.
  module Touch where
    open import Base using (⊤)
    data Text : Set where op7 pyrrhus : Text
    data Atom : Set where coworker division divine efficacy : Atom
    data Rule : Set where possession laterReply : Rule
    body : Rule → List Atom
    body possession = coworker ∷ division ∷ []
    body laterReply = divine ∷ []

    data Evidence : Text → Atom → Set where
      united : Evidence op7 coworker
      signs : Evidence op7 division
      reply : Evidence pyrrhus divine

    module Trial (essential : Set) where
      allow : Rule → Set
      allow possession = essential
      allow laterReply = ⊤
      open Readings body (λ _ → efficacy) Evidence allow public
      open Local op7 using (enable; module Filtered)
      open Filtered using (read; fire)
      module Reply = Local pyrrhus

      required : Every efficacy → essential
      required ds with ds op7
      ... | read () refl
      ... | fire (enable possession a) _ = a
      ... | fire (enable laterReply _) f with f here
      ...   | read () refl

      enough : essential → Every efficacy
      enough a op7 = fire (enable possession a) λ where
        here → read united refl
        (later here) → read signs refl
        (later (later ()))
      enough _ pyrrhus = Reply.Filtered.fire (Reply.enable laterReply tt) λ where
        here → Reply.Filtered.read reply refl
        (later ())

      criterion : Routes efficacy ↔ essential
      criterion = (λ rs → required (snd (pointwise efficacy) rs)) ,
                  λ a → fst (pointwise efficacy) (enough a)

    module Without = Trial ⊥
    open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to supply)
    module Pooled = Program body (λ _ → efficacy) (λ p → Σ Text (λ t → Evidence t p))
                            Without.allow

    borrowed : Pooled.Restricted efficacy
    borrowed = Pooled.Filtered.fire (Pooled.enable laterReply tt) λ where
      here → Pooled.Filtered.read (supply pyrrhus reply) refl
      (later ())

    no-local-family : Without.Routes efficacy → ⊥
    no-local-family = fst Without.criterion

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

    module Pair = Comparison (λ (_ : Step) → K ∷ []) (λ _ → P)
                             (λ _ xs → xs ≡ (K ∷ []))
                             Full.Grants Editor.Grants (λ _ → ⊥) (λ _ → ⊤)
    open Pair using (module Common; module C)

    individual : Pair.L.Conservative × Pair.R.Conservative
    individual = Full.Trial.sufficient harmless ,
                 Editor.Trial.sufficient (λ { cross _ _ → Editor.infer tt })

    -- The short record blocks a direct citation and the full reader
    -- blocks the rule. Neither reader supplies a denial.
    open Common.Filtered using (read; fire)

    common-open : (Common.Restricted P → ⊥) × (Common.Restricted (opposite P) → ⊥)
    common-open = absent , λ { (read (() , _) refl) }
      where
      absent : Common.Restricted P → ⊥
      absent (read (_ , Editor.suffered ()) refl)
      absent (fire (Common.enable cross (() , _)) _)

    common-supported : C.Guarded P × (C.Guarded (opposite P) → ⊥)
    common-supported = C.apply cross (C.issue refl k) k , λ { (C.fact (() , _)) }
      where
      k : ∀ {p} → p ∈ (K ∷ []) → C.Guarded p
      k here = C.fact (Full.crucified , Editor.crucified)
      k (later ())

    no-transfer : C.Conservative → ⊥
    no-transfer back = fst common-open (back (fst common-supported))

    no-reconciliation : Pair.Reconcile → ⊥
    no-reconciliation join =
      no-transfer (snd (Pair.transfer (fst individual) (snd individual)) join)

-- Only cycles and evidence of fillings are needed. No quotient or
-- decision procedure for the boundary predicate is assumed.
module Persistence where
  record Stage : Set₁ where
    field
      Cycle : Set
      Boundary : Cycle → Set
  open Stage

  record Map (X Y : Stage) : Set where
    constructor map
    field
      send : Cycle X → Cycle Y
      preserve : ∀ {z} → Boundary X z → Boundary Y (send z)
  open Map

  Survives : (X : Stage) → Cycle X → Set
  Survives X z = Boundary X z → ⊥

  pullback : ∀ {X Y} (f : Map X Y) {z} →
             Survives Y (send f z) → Survives X z
  pullback f survives filling = survives (preserve f filling)

  -- Commutation at this cycle suffices, even without equality of maps.
  through : ∀ {X Y Z} (h : Map X Z) (f : Map X Y) (g : Map Y Z) (z : Cycle X) →
            send g (send f z) ≡ send h z →
            Survives Z (send h z) → Survives X z × Survives Y (send f z)
  through {Z = Z} h f g z eq survives = pullback h survives , pullback g (at-image eq)
    where
    at-image : ∀ {w} → w ≡ send h z → Survives Z w
    at-image refl = survives

  Everywhere : ∀ {X Z} → Map X Z → Cycle X → Set₁
  Everywhere {X} {Z} h z =
    (Y : Stage) (f : Map X Y) (g : Map Y Z) →
    ((x : Cycle X) → send g (send f x) ≡ send h x) → Survives Y (send f z)

  criterion : ∀ {X Z} (h : Map X Z) (z : Cycle X) →
              Permissions.Exact (Everywhere h z) (Survives Z (send h z))
  criterion {Z = Z} h z = Permissions.exact
    (λ all → all Z h (map (λ x → x) (λ b → b)) (λ _ → refl))
    (λ far Y f g commute → snd (through h f g z (commute z) far))
