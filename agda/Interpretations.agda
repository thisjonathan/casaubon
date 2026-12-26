{-# OPTIONS --safe --without-K #-}
module Interpretations where

open import Agda.Builtin.List using (List; []; _∷_)
open import Base using (⊤; tt; ⊥; _≡_; refl; _×_; _,_; fst; snd)
open import Closure using (_∈_; here; later)
open import Councils using (Verdict; opposed; both)
open import SignSymmetry

module Extension {Sort Pred : Set} {arity : Pred → List Sort} where
  open Ground Sort Pred arity

  module _ {A B : Presentation} (f : Map A B) where
    image = rename (name f)

    -- For an old head, one old rule must suffice. Each of its premises
    -- can be found in the actual body, in any order and with reuse.
    data Cover (p : Literal (Term A)) (qs : List (Literal (Term B))) : Set where
      via : ∀ {ps} → Rule A ps p →
            (∀ {x} → x ∈ ps → image x ∈ qs) → Cover p qs

    record Local : Set where
      field
        oldGrant : ∀ p → Grant B (image p) → Grant A p
        oldRule : ∀ p {qs} → Rule B qs (image p) → Cover p qs

    module Inversion (local : Local) where
      open Local local

      assemble : ∀ {ps} → (∀ {p} → p ∈ ps → Proof A p) → Proofs A ps
      assemble {[]} _ = done
      assemble {_ ∷ _} get = more (get here) (assemble (λ i → get (later i)))

      mutual
        reflect : ∀ p → Proof B (image p) → Proof A p
        reflect p (given g) = given (oldGrant p g)
        reflect p (infer r ds) with oldRule p r
        ... | via old find = infer old (assemble (λ i → select ds _ (find i)))

        select : ∀ {qs} → Proofs B qs → ∀ p → image p ∈ qs → Proof A p
        select (more d ds) p here = reflect p d
        select (more d ds) p (later i) = select ds p i

      conservative : ∀ p → (Proof A p → Proof B (image p)) ×
                           (Proof B (image p) → Proof A p)
      conservative p = transport f , reflect p

      preserveStatus : ∀ p (v : Verdict) → Status A p v → Status B (image p) v
      preserveStatus p@(lit _ _ _) =
        carry (transport f) (reflect p) (transport f) (reflect (opposite p))

      reflectStatus : ∀ p (v : Verdict) → Status B (image p) v → Status A p v
      reflectStatus p@(lit _ _ _) =
        carry (reflect p) (transport f) (reflect (opposite p)) (transport f)

-- A projection of case 07. Only the natural axis exists at the source.
module Wills where
  open Counts using (Sort; axis; number; Pred; count; Number; one; two;
                     T; natural; personal; at; Grants; first; second)
  signature : Pred → List Sort
  signature _ = axis ∷ number ∷ []
  open Ground Sort Pred signature
  open Extension {Sort} {Pred} {signature}

  Old : Terms
  Old axis = ⊤
  Old number = Number

  n : Sign → Number → Literal Old
  n b k = lit b count (cons tt (cons k nil))

  data Initial : Literal Old → Set where
    twoNatural : Initial (n plus two)

  data Original : List (Literal Old) → Literal Old → Set where
    exclude : Original (n plus two ∷ []) (n minus one)

  source = present Old Initial Original

  -- The last constructor is unavailable for ⊥ and enabled for ⊤.
  data Rules (Bridge : Set) : List (Literal T) → Literal T → Set where
    retained : Rules Bridge (at plus natural two ∷ []) (at minus natural one)
    fresh : Rules Bridge (at plus personal one ∷ []) (at minus personal two)
    guarded : Rules Bridge (at plus personal one ∷ at plus natural two ∷ [])
                           (at minus natural one)
    bridge : Bridge → Rules Bridge (at plus personal one ∷ []) (at plus natural one)

  target : Set → Presentation
  target b = present T (Grants natural personal) (Rules b)

  include : Names Old T
  include axis _ = natural
  include number k = k

  injective : ∀ s {x y} → include s x ≡ include s y → x ≡ y
  injective axis _ = refl
  injective number e = e

  embed : ∀ b → Map source (target b)
  embed b = mapping include (λ { twoNatural → first }) (λ { exclude → retained })

  grants : ∀ b p → Grant (target b) (image (embed b) p) → Initial p
  grants b (lit _ count (cons tt (cons _ nil))) first = twoNatural

  rules : ∀ p {qs} → Rules ⊥ qs (image (embed ⊥) p) → Cover (embed ⊥) p qs
  rules (lit _ count (cons tt (cons _ nil))) retained = via exclude λ { here → here }
  rules (lit _ count (cons tt (cons _ nil))) guarded = via exclude λ { here → later here }
  rules (lit _ count (cons tt (cons _ nil))) (bridge ())

  safe : Local (embed ⊥)
  safe = record { oldGrant = grants ⊥ ; oldRule = rules }

  module Safe = Inversion (embed ⊥) safe

  -- A return map fixing the old numbers would have to grant one.
  noRetraction : (g : Map (target ⊥) source) →
                 (∀ s x → name g s (include s x) ≡ x) → ⊥
  noRetraction g left with grant g second
  ... | d rewrite left number one = impossible d
    where
      impossible : Initial (n plus one) → ⊥
      impossible ()

  before : Status source (n plus one) opposed
  before = (λ { (given ()) ; (infer () _) }) , infer exclude (more (given twoNatural) done)

  after : Status (target ⊥) (at plus natural one) opposed
  after = Safe.preserveStatus (n plus one) opposed before

  clash : Status (target ⊤) (at plus natural one) both
  clash = infer (bridge tt) (more (given second) done) , transport (embed ⊤) (snd before)

  failsReflection : (Proof (target ⊤) (at plus natural one) → Proof source (n plus one)) → ⊥
  failsReflection back = fst before (back (fst clash))

-- Rows may carry hidden choices. Reconstruction concerns their observed
-- coordinates, without identifying rows or requiring function equality.
module Descent where
  open import Agda.Builtin.Sigma using (Σ) renaming (_,_ to ⟨_,_⟩)
  open import Base using (sym)

  data Bit : Set where off on : Bit

  majority : Bit → Bit → Bit → Bit
  majority off off _ = off
  majority on on _ = on
  majority off on z = z
  majority on off z = z

  firstTwo : ∀ x z → majority x x z ≡ x
  firstTwo off _ = refl
  firstTwo on _ = refl

  outer : ∀ x y → majority x y x ≡ x
  outer off off = refl
  outer off on = refl
  outer on off = refl
  outer on on = refl

  lastTwo : ∀ x y → majority x y y ≡ y
  lastTwo off off = refl
  lastTwo off on = refl
  lastTwo on off = refl
  lastTwo on on = refl

  private
    data Two (x y z b : Bit) : Set where
      xy : x ≡ b → y ≡ b → Two x y z b
      xz : x ≡ b → z ≡ b → Two x y z b
      yz : y ≡ b → z ≡ b → Two x y z b

    supporters : ∀ x y z → Two x y z (majority x y z)
    supporters off off _ = xy refl refl
    supporters on  on  _ = xy refl refl
    supporters off on off = xz refl refl
    supporters off on on  = yz refl refl
    supporters on off off = yz refl refl
    supporters on off on  = xz refl refl

  module Policy {I Row : Set} (bit : Row → I → Bit) where
    Matches : (I → Bit) → Row → I → Set
    Matches t r i = bit r i ≡ t i

    Joint : (I → Bit) → Set
    Joint t = Σ Row λ r → ∀ i → Matches t r i

    Pair : (I → Bit) → I → I → Set
    Pair t i j = Σ Row λ r → Matches t r i × Matches t r j

    Exact : Set
    Exact = ∀ t → (∀ i j → Pair t i j) → Joint t

    vote : Row → Row → Row → I → Bit
    vote x y z i = majority (bit x i) (bit y i) (bit z i)

    Closed : Set
    Closed = ∀ x y z → Joint (vote x y z)

    -- Two sets of two supporters among three rows always intersect.
    pairVotes : ∀ x y z i j → Pair (vote x y z) i j
    pairVotes x y z i j with supporters (bit x i) (bit y i) (bit z i)
                           | supporters (bit x j) (bit y j) (bit z j)
    ... | xy a _ | xy b _ = ⟨ x , (a , b) ⟩
    ... | xy a _ | xz b _ = ⟨ x , (a , b) ⟩
    ... | xy _ a | yz b _ = ⟨ y , (a , b) ⟩
    ... | xz a _ | xy b _ = ⟨ x , (a , b) ⟩
    ... | xz a _ | xz b _ = ⟨ x , (a , b) ⟩
    ... | xz _ a | yz _ b = ⟨ z , (a , b) ⟩
    ... | yz a _ | xy _ b = ⟨ y , (a , b) ⟩
    ... | yz _ a | xz _ b = ⟨ z , (a , b) ⟩
    ... | yz a _ | yz b _ = ⟨ y , (a , b) ⟩

    necessary : Exact → Closed
    necessary exact x y z = exact _ (pairVotes x y z)

    module Build (closed : Closed) (t : I → Bit) (pairs : ∀ i j → Pair t i j) where
      -- Maintain agreement on the list and one arbitrary extra index.
      extend : (is : List I) (i : I) →
               Σ Row λ r → Matches t r i × (∀ {k} → k ∈ is → Matches t r k)
      extend [] i with pairs i i
      ... | ⟨ r , (ok , _) ⟩ = ⟨ r , (ok , (λ ())) ⟩
      extend (j ∷ js) i with extend js i | extend js j | pairs i j
      ... | ⟨ x , (xi , xs) ⟩ | ⟨ y , (yj , ys) ⟩ | ⟨ z , (zi , zj) ⟩ with closed x y z
      ... | ⟨ r , eq ⟩ = ⟨ r , (atI , rest) ⟩
        where
          atI : Matches t r i
          atI rewrite eq i | xi | zi = outer (t i) (bit y i)
          rest : ∀ {k} → k ∈ (j ∷ js) → Matches t r k
          rest here rewrite eq j | yj | zj = lastTwo (bit x j) (t j)
          rest {k} (later p) rewrite eq k | xs p | ys p = firstTwo (t k) (bit z k)

    sufficient : I → (is : List I) → (∀ k → k ∈ is) → Closed → Exact
    sufficient i is covers closed t pairs with Build.extend closed t pairs is i
    ... | ⟨ r , (_ , ok) ⟩ = ⟨ r , (λ k → ok (covers k)) ⟩

    -- A separately specified pair policy needs two different comparisons.
    module Restrictions (allow : I → I → Bit → Bit → Set) where
      Stable : Set
      Stable = ∀ r i j → allow i j (bit r i) (bit r j)
      Local : (I → Bit) → Set
      Local t = ∀ i j → allow i j (t i) (t j)

      -- Only pairs belonging to a target that passes every test matter.
      Lifts : Set
      Lifts = ∀ t → Local t → ∀ i j → Pair t i j

      Complete : Set
      Complete = ∀ t → Local t → Joint t

      restrict : Stable → ∀ t → Joint t → Local t
      restrict stable t ⟨ r , eq ⟩ i j rewrite sym (eq i) | sym (eq j) = stable r i j

      conditions : Stable → Complete → Closed × Lifts
      conditions stable complete = necessary exact , lifts
        where
          exact : Exact
          exact t pairs = complete t local
            where
              local : Local t
              local i j with pairs i j
              ... | ⟨ r , (a , b) ⟩ rewrite sym a | sym b = stable r i j

          lifts : Lifts
          lifts t ok i j with complete t ok
          ... | ⟨ r , eq ⟩ = ⟨ r , (eq i , eq j) ⟩

      assemble : I → (is : List I) → (∀ k → k ∈ is) → Closed × Lifts → Complete
      assemble i is covers (closed , lift) t ok =
        sufficient i is covers closed t (lift t ok)

  -- An exclusive reading in Gregory requires at least one parallel.
  module Procession where
    data Passage : Set where john creed gregory : Passage
    data Reading : Set where
      unqualified : Bit → Bit → Reading
      withJohn withCreed : Bit → Reading

    read : Reading → Passage → Bit
    read (unqualified j c) john = j
    read (unqualified j c) creed = c
    read (unqualified j c) gregory = off
    read (withJohn c) creed = c
    read (withJohn c) _ = on
    read (withCreed j) john = j
    read (withCreed j) _ = on

    open Policy read

    target : Passage → Bit
    target = vote (unqualified off off) (withCreed off) (withJohn off)

    everyPair : ∀ i j → Pair target i j
    everyPair = pairVotes (unqualified off off) (withCreed off) (withJohn off)

    noJoint : Joint target → ⊥
    noJoint ⟨ unqualified _ _ , eq ⟩ with eq gregory
    ... | ()
    noJoint ⟨ withJohn _ , eq ⟩ with eq john
    ... | ()
    noJoint ⟨ withCreed _ , eq ⟩ with eq creed
    ... | ()

module MeaningResolution where
  open import Base using (_≢_; ⊥-elim)
  open import Councils
  open import Conversation using (Scope)
  import Separation
  open Separation.OneWill using (natural; personal; question)
  open import StatusLaws using (status-unique)
  import Sessions

  -- Both elaborations of "one will" use the very same emitted grants.
  councilSplit : Status Sessions.Scope-15.Grants (question natural) opposed ×
                 Status Sessions.Scope-15.Grants (question personal) unsettled ×
                 (opposed ≢ unsettled)
  councilSplit = Sessions.Scope-15.answer-61 , Sessions.Scope-15.answer-66 , λ ()

  -- The questions may differ. Compare each sign in both directions.
  invariant : ∀ {Γ p q} (v w : Verdict) →
              (Derive Γ p → Derive Γ q) → (Derive Γ q → Derive Γ p) →
              (Derive Γ (opposite p) → Derive Γ (opposite q)) →
              (Derive Γ (opposite q) → Derive Γ (opposite p)) →
              Status Γ p v → Status Γ q w → v ≡ w
  invariant {Γ} {p} {q} v w f g h k left right = status-unique v w moved right
    where
    moved : Status Γ q v
    moved rewrite agrees Γ q v | agrees Γ p v = carry f g h k v left

  Common : Scope → Verdict → Set
  Common Γ v = Status Γ (question natural) v × Status Γ (question personal) v

  NeitherBook : Scope → Set
  NeitherBook Γ = (Γ (book d-681) → ⊥) × (Γ (book d-2014) → ⊥)

  documentBoundary : ∀ {Γ : Scope} → (∀ {p} → Γ (local p) → ⊥) →
                     (∀ v → Common Γ v → NeitherBook Γ) ×
                     (NeitherBook Γ → Common Γ unsettled)
  documentBoundary {Γ} noLocal = necessary , sufficient
    where
    noNaturalOne : Derive Γ (question natural) → ⊥
    noNaturalOne (given g) = noLocal g

    noPersonalDenial : Derive Γ (opposite (question personal)) → ⊥
    noPersonalDenial (given g) = noLocal g
    noPersonalDenial (rule-personalwillsTwoExcludesOne (given g)) = noLocal g
    noPersonalDenial (rule-personalwillsThreeExcludesOne (given g)) = noLocal g

    necessary : ∀ v → Common Γ v → NeitherBook Γ
    necessary supported ((p , _) , _) = ⊥-elim (noNaturalOne p)
    necessary both ((p , _) , _) = ⊥-elim (noNaturalOne p)
    necessary opposed (_ , (_ , d)) = ⊥-elim (noPersonalDenial d)
    necessary unsettled ((_ , nd) , (np , _)) =
      (λ g → nd (rule-naturalwillsTwoExcludesOne (from-681-7 g))) ,
      (λ g → np (from-2014-8 g))

    sufficient : NeitherBook Γ → Common Γ unsettled
    sufficient (noCouncil , noCairo) =
      (noNaturalOne , noNaturalDenial) , (noPersonalOne , noPersonalDenial)
      where
      noNaturalDenial : Derive Γ (opposite (question natural)) → ⊥
      noNaturalDenial (given g) = noLocal g
      noNaturalDenial (rule-naturalwillsTwoExcludesOne (given g)) = noLocal g
      noNaturalDenial (rule-naturalwillsTwoExcludesOne (from-681-7 g)) = noCouncil g
      noNaturalDenial (rule-naturalwillsTwoExcludesOne (from-2014-6 g)) = noCairo g
      noNaturalDenial (rule-naturalwillsThreeExcludesOne (given g)) = noLocal g

      noPersonalOne : Derive Γ (question personal) → ⊥
      noPersonalOne (given g) = noLocal g
      noPersonalOne (from-2014-8 g) = noCairo g
