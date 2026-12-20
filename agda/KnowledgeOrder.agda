{-# OPTIONS --safe --without-K #-}
module KnowledgeOrder where

open import Base using (⊤; tt; ⊥-elim; _≡_; refl)
open import Councils
open import StatusLaws using (swap; status-opposite)

-- The two coordinates of v are Positive v and Positive (swap v).
Positive : Verdict → Set
Positive supported = ⊤
Positive opposed   = ⊥
Positive unsettled = ⊥
Positive both      = ⊤

infix 4 _⊑_
record _⊑_ (v w : Verdict) : Set where
  constructor include
  field
    positive : Positive v → Positive w
    negative : Positive (swap v) → Positive (swap w)

⊑-refl : ∀ {v} → v ⊑ v
⊑-refl = include (λ p → p) (λ q → q)

⊑-trans : ∀ {u v w} → u ⊑ v → v ⊑ w → u ⊑ w
⊑-trans (include f g) (include h k) = include (λ p → h (f p)) (λ q → k (g q))

⊑-antisym : ∀ {v w} → v ⊑ w → w ⊑ v → v ≡ w
⊑-antisym {supported} {supported} _ _ = refl
⊑-antisym {supported} {opposed} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {supported} {unsettled} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {supported} {both} _ (include _ g) = ⊥-elim (g tt)
⊑-antisym {opposed} {supported} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {opposed} {opposed} _ _ = refl
⊑-antisym {opposed} {unsettled} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {opposed} {both} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {unsettled} {supported} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {unsettled} {opposed} _ (include _ g) = ⊥-elim (g tt)
⊑-antisym {unsettled} {unsettled} _ _ = refl
⊑-antisym {unsettled} {both} _ (include f _) = ⊥-elim (f tt)
⊑-antisym {both} {supported} (include _ g) _ = ⊥-elim (g tt)
⊑-antisym {both} {opposed} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {both} {unsettled} (include f _) _ = ⊥-elim (f tt)
⊑-antisym {both} {both} _ _ = refl

swap-involutive : ∀ v → swap (swap v) ≡ v
swap-involutive supported = refl
swap-involutive opposed = refl
swap-involutive unsettled = refl
swap-involutive both = refl

⊑-opposite : ∀ {v w} → v ⊑ w → swap v ⊑ swap w
⊑-opposite {v} {w} (include f g) = include g back
  where
  back : Positive (swap (swap v)) → Positive (swap (swap w))
  back rewrite swap-involutive v | swap-involutive w = f

private
  witness : ∀ {Γ s} (v : Verdict) → Status Γ s v → Positive v → Derive Γ s
  witness supported (p , _) _ = p
  witness opposed _ ()
  witness unsettled _ ()
  witness both (p , _) _ = p

  classify : ∀ {Γ s} (v : Verdict) → Status Γ s v → Derive Γ s → Positive v
  classify supported _ _ = tt
  classify opposed (noP , _) p = noP p
  classify unsettled (noP , _) p = noP p
  classify both _ _ = tt

Transport : (Grant → Set) → (Grant → Set) → Set
Transport Γ Δ = ∀ {s} → Derive Γ s → Derive Δ s

-- Pointwise inclusion acts on local and book grants. Rebuild each
-- inference with the same rule and the transported premise proofs.
Inclusion : (Grant → Set) → (Grant → Set) → Set
Inclusion Γ Δ = ∀ {g} → Γ g → Δ g

module _ {Γ Δ : Grant → Set} (lift : Inclusion Γ Δ) where
  transport : Transport Γ Δ
  transport (given g) = given (lift g)
  transport (from-325-1 g) = from-325-1 (lift g)
  transport (from-325-2 g) = from-325-2 (lift g)
  transport (from-325-3 g) = from-325-3 (lift g)
  transport (from-325-4 g) = from-325-4 (lift g)
  transport (from-325-5 g) = from-325-5 (lift g)
  transport (from-Arius-1 g) = from-Arius-1 (lift g)
  transport (from-Arius-2 g) = from-Arius-2 (lift g)
  transport (from-Arius-3 g) = from-Arius-3 (lift g)
  transport (from-362-1 g) = from-362-1 (lift g)
  transport (from-362-2 g) = from-362-2 (lift g)
  transport (from-362-3 g) = from-362-3 (lift g)
  transport (from-Tert25-1 g) = from-Tert25-1 (lift g)
  transport (from-381-1 g) = from-381-1 (lift g)
  transport (from-381-2 g) = from-381-2 (lift g)
  transport (from-381-3 g) = from-381-3 (lift g)
  transport (from-381-4 g) = from-381-4 (lift g)
  transport (from-381-5 g) = from-381-5 (lift g)
  transport (from-381-6 g) = from-381-6 (lift g)
  transport (from-381-7 g) = from-381-7 (lift g)
  transport (from-382-1 g) = from-382-1 (lift g)
  transport (from-382-2 g) = from-382-2 (lift g)
  transport (from-382-3 g) = from-382-3 (lift g)
  transport (from-382-4 g) = from-382-4 (lift g)
  transport (from-382-5 g) = from-382-5 (lift g)
  transport (from-382-6 g) = from-382-6 (lift g)
  transport (from-431-1 g) = from-431-1 (lift g)
  transport (from-431-2 g) = from-431-2 (lift g)
  transport (from-431-3 g) = from-431-3 (lift g)
  transport (from-431-4 g) = from-431-4 (lift g)
  transport (from-431-5 g) = from-431-5 (lift g)
  transport (from-431-6 g) = from-431-6 (lift g)
  transport (from-431-7 g) = from-431-7 (lift g)
  transport (from-431-8 g) = from-431-8 (lift g)
  transport (from-431-9 g) = from-431-9 (lift g)
  transport (from-Nestorius-1 g) = from-Nestorius-1 (lift g)
  transport (from-Nestorius-2 g) = from-Nestorius-2 (lift g)
  transport (from-Nestorius-3 g) = from-Nestorius-3 (lift g)
  transport (from-Nestorius-4 g) = from-Nestorius-4 (lift g)
  transport (from-1994-1 g) = from-1994-1 (lift g)
  transport (from-1994-2 g) = from-1994-2 (lift g)
  transport (from-1994-3 g) = from-1994-3 (lift g)
  transport (from-1994-4 g) = from-1994-4 (lift g)
  transport (from-1994-5 g) = from-1994-5 (lift g)
  transport (from-1994-6 g) = from-1994-6 (lift g)
  transport (from-Cyril12-1 g) = from-Cyril12-1 (lift g)
  transport (from-Cyril12-2 g) = from-Cyril12-2 (lift g)
  transport (from-Leo28-1 g) = from-Leo28-1 (lift g)
  transport (from-451-1 g) = from-451-1 (lift g)
  transport (from-451-2 g) = from-451-2 (lift g)
  transport (from-451-3 g) = from-451-3 (lift g)
  transport (from-451-4 g) = from-451-4 (lift g)
  transport (from-451-5 g) = from-451-5 (lift g)
  transport (from-451-6 g) = from-451-6 (lift g)
  transport (from-451-7 g) = from-451-7 (lift g)
  transport (from-451-8 g) = from-451-8 (lift g)
  transport (from-451-9 g) = from-451-9 (lift g)
  transport (from-451-10 g) = from-451-10 (lift g)
  transport (from-451-11 g) = from-451-11 (lift g)
  transport (from-451-12 g) = from-451-12 (lift g)
  transport (from-451-13 g) = from-451-13 (lift g)
  transport (from-451-14 g) = from-451-14 (lift g)
  transport (from-Vincent14-1 g) = from-Vincent14-1 (lift g)
  transport (from-Vincent14-2 g) = from-Vincent14-2 (lift g)
  transport (from-Vincent14-3 g) = from-Vincent14-3 (lift g)
  transport (from-553-1 g) = from-553-1 (lift g)
  transport (from-553-2 g) = from-553-2 (lift g)
  transport (from-553-3 g) = from-553-3 (lift g)
  transport (from-553-4 g) = from-553-4 (lift g)
  transport (from-553-5 g) = from-553-5 (lift g)
  transport (from-553-6 g) = from-553-6 (lift g)
  transport (from-553-7 g) = from-553-7 (lift g)
  transport (from-553-8 g) = from-553-8 (lift g)
  transport (from-553-9 g) = from-553-9 (lift g)
  transport (from-553-10 g) = from-553-10 (lift g)
  transport (from-553-11 g) = from-553-11 (lift g)
  transport (from-553-12 g) = from-553-12 (lift g)
  transport (from-553-13 g) = from-553-13 (lift g)
  transport (from-553-14 g) = from-553-14 (lift g)
  transport (from-553-15 g) = from-553-15 (lift g)
  transport (from-681-1 g) = from-681-1 (lift g)
  transport (from-681-2 g) = from-681-2 (lift g)
  transport (from-681-3 g) = from-681-3 (lift g)
  transport (from-681-4 g) = from-681-4 (lift g)
  transport (from-681-5 g) = from-681-5 (lift g)
  transport (from-681-6 g) = from-681-6 (lift g)
  transport (from-681-7 g) = from-681-7 (lift g)
  transport (from-681-8 g) = from-681-8 (lift g)
  transport (from-681-9 g) = from-681-9 (lift g)
  transport (from-681-10 g) = from-681-10 (lift g)
  transport (from-2014-1 g) = from-2014-1 (lift g)
  transport (from-2014-2 g) = from-2014-2 (lift g)
  transport (from-2014-3 g) = from-2014-3 (lift g)
  transport (from-2014-4 g) = from-2014-4 (lift g)
  transport (from-2014-5 g) = from-2014-5 (lift g)
  transport (from-2014-6 g) = from-2014-6 (lift g)
  transport (from-2014-7 g) = from-2014-7 (lift g)
  transport (from-2014-8 g) = from-2014-8 (lift g)
  transport (from-787-1 g) = from-787-1 (lift g)
  transport (from-787-2 g) = from-787-2 (lift g)
  transport (from-787-3 g) = from-787-3 (lift g)
  transport (from-787-4 g) = from-787-4 (lift g)
  transport (from-1439-1 g) = from-1439-1 (lift g)
  transport (from-1439-2 g) = from-1439-2 (lift g)
  transport (from-Gregory101-1 g) = from-Gregory101-1 (lift g)
  transport (from-Gregory101-2 g) = from-Gregory101-2 (lift g)
  transport (from-Gregory101-3 g) = from-Gregory101-3 (lift g)
  transport (from-Gregory101-4 g) = from-Gregory101-4 (lift g)
  transport (from-Gregory101-5 g) = from-Gregory101-5 (lift g)
  transport (from-John1526-1 g) = from-John1526-1 (lift g)
  transport (from-Quicumque-1 g) = from-Quicumque-1 (lift g)
  transport (from-Quicumque-2 g) = from-Quicumque-2 (lift g)
  transport (from-Quicumque-3 g) = from-Quicumque-3 (lift g)
  transport (from-Augustine5-1 g) = from-Augustine5-1 (lift g)
  transport (from-Augustine5-2 g) = from-Augustine5-2 (lift g)

  transport (rule-healing p q) =
    rule-healing (transport p) (transport q)
  transport (rule-birth p q) =
    rule-birth (transport p) (transport q)
  transport (rule-passion p q) =
    rule-passion (transport p) (transport q)
  transport (rule-cross p) =
    rule-cross (transport p)
  transport (rule-united p q r) =
    rule-united (transport p) (transport q) (transport r)
  transport (rule-title p q) =
    rule-title (transport p) (transport q)
  transport (rule-jointfather p) =
    rule-jointfather (transport p)
  transport (rule-jointson p) =
    rule-jointson (transport p)
  transport (rule-jointnotsole p) =
    rule-jointnotsole (transport p)
  transport (rule-solefather p) =
    rule-solefather (transport p)
  transport (rule-solenotson p) =
    rule-solenotson (transport p)
  transport (rule-solejoint p) =
    rule-solejoint (transport p)
  transport (rule-honour p q) =
    rule-honour (transport p) (transport q)

  transport (rule-essencesOneExcludesTwo p) =
    rule-essencesOneExcludesTwo (transport p)
  transport (rule-essencesOneExcludesThree p) =
    rule-essencesOneExcludesThree (transport p)
  transport (rule-essencesTwoExcludesOne p) =
    rule-essencesTwoExcludesOne (transport p)
  transport (rule-essencesTwoExcludesThree p) =
    rule-essencesTwoExcludesThree (transport p)
  transport (rule-essencesThreeExcludesOne p) =
    rule-essencesThreeExcludesOne (transport p)
  transport (rule-essencesThreeExcludesTwo p) =
    rule-essencesThreeExcludesTwo (transport p)
  transport (rule-hypostasesOneExcludesTwo p) =
    rule-hypostasesOneExcludesTwo (transport p)
  transport (rule-hypostasesOneExcludesThree p) =
    rule-hypostasesOneExcludesThree (transport p)
  transport (rule-hypostasesTwoExcludesOne p) =
    rule-hypostasesTwoExcludesOne (transport p)
  transport (rule-hypostasesTwoExcludesThree p) =
    rule-hypostasesTwoExcludesThree (transport p)
  transport (rule-hypostasesThreeExcludesOne p) =
    rule-hypostasesThreeExcludesOne (transport p)
  transport (rule-hypostasesThreeExcludesTwo p) =
    rule-hypostasesThreeExcludesTwo (transport p)
  transport (rule-subjectsOneExcludesTwo p) =
    rule-subjectsOneExcludesTwo (transport p)
  transport (rule-subjectsOneExcludesThree p) =
    rule-subjectsOneExcludesThree (transport p)
  transport (rule-subjectsTwoExcludesOne p) =
    rule-subjectsTwoExcludesOne (transport p)
  transport (rule-subjectsTwoExcludesThree p) =
    rule-subjectsTwoExcludesThree (transport p)
  transport (rule-subjectsThreeExcludesOne p) =
    rule-subjectsThreeExcludesOne (transport p)
  transport (rule-subjectsThreeExcludesTwo p) =
    rule-subjectsThreeExcludesTwo (transport p)
  transport (rule-naturesOneExcludesTwo p) =
    rule-naturesOneExcludesTwo (transport p)
  transport (rule-naturesOneExcludesThree p) =
    rule-naturesOneExcludesThree (transport p)
  transport (rule-naturesTwoExcludesOne p) =
    rule-naturesTwoExcludesOne (transport p)
  transport (rule-naturesTwoExcludesThree p) =
    rule-naturesTwoExcludesThree (transport p)
  transport (rule-naturesThreeExcludesOne p) =
    rule-naturesThreeExcludesOne (transport p)
  transport (rule-naturesThreeExcludesTwo p) =
    rule-naturesThreeExcludesTwo (transport p)
  transport (rule-naturalwillsOneExcludesTwo p) =
    rule-naturalwillsOneExcludesTwo (transport p)
  transport (rule-naturalwillsOneExcludesThree p) =
    rule-naturalwillsOneExcludesThree (transport p)
  transport (rule-naturalwillsTwoExcludesOne p) =
    rule-naturalwillsTwoExcludesOne (transport p)
  transport (rule-naturalwillsTwoExcludesThree p) =
    rule-naturalwillsTwoExcludesThree (transport p)
  transport (rule-naturalwillsThreeExcludesOne p) =
    rule-naturalwillsThreeExcludesOne (transport p)
  transport (rule-naturalwillsThreeExcludesTwo p) =
    rule-naturalwillsThreeExcludesTwo (transport p)
  transport (rule-personalwillsOneExcludesTwo p) =
    rule-personalwillsOneExcludesTwo (transport p)
  transport (rule-personalwillsOneExcludesThree p) =
    rule-personalwillsOneExcludesThree (transport p)
  transport (rule-personalwillsTwoExcludesOne p) =
    rule-personalwillsTwoExcludesOne (transport p)
  transport (rule-personalwillsTwoExcludesThree p) =
    rule-personalwillsTwoExcludesThree (transport p)
  transport (rule-personalwillsThreeExcludesOne p) =
    rule-personalwillsThreeExcludesOne (transport p)
  transport (rule-personalwillsThreeExcludesTwo p) =
    rule-personalwillsThreeExcludesTwo (transport p)
  transport (rule-operationsOneExcludesTwo p) =
    rule-operationsOneExcludesTwo (transport p)
  transport (rule-operationsOneExcludesThree p) =
    rule-operationsOneExcludesThree (transport p)
  transport (rule-operationsTwoExcludesOne p) =
    rule-operationsTwoExcludesOne (transport p)
  transport (rule-operationsTwoExcludesThree p) =
    rule-operationsTwoExcludesThree (transport p)
  transport (rule-operationsThreeExcludesOne p) =
    rule-operationsThreeExcludesOne (transport p)
  transport (rule-operationsThreeExcludesTwo p) =
    rule-operationsThreeExcludesTwo (transport p)
  transport (rule-principlesOneExcludesTwo p) =
    rule-principlesOneExcludesTwo (transport p)
  transport (rule-principlesOneExcludesThree p) =
    rule-principlesOneExcludesThree (transport p)
  transport (rule-principlesTwoExcludesOne p) =
    rule-principlesTwoExcludesOne (transport p)
  transport (rule-principlesTwoExcludesThree p) =
    rule-principlesTwoExcludesThree (transport p)
  transport (rule-principlesThreeExcludesOne p) =
    rule-principlesThreeExcludesOne (transport p)
  transport (rule-principlesThreeExcludesTwo p) =
    rule-principlesThreeExcludesTwo (transport p)

status-monotone : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                  Transport Γ Δ → Status Γ s v → Status Δ s w → v ⊑ w
status-monotone {Γ} {Δ} s v w move old new =
  include (preserve s v w old new)
          (preserve (opposite s) (swap v) (swap w)
                    (status-opposite s v old) (status-opposite s w new))
  where
  preserve : ∀ t x y → Status Γ t x → Status Δ t y → Positive x → Positive y
  preserve t x y before after p =
    classify {Δ} {t} y after (move (witness {Γ} {t} x before p))

status-monotone-inclusion : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                            Inclusion Γ Δ → Status Γ s v → Status Δ s w → v ⊑ w
status-monotone-inclusion s v w lift =
  status-monotone s v w (transport lift)

module Example where
  question = affirm (p-suffered t-word t-human)

  data Initial : Grant → Set where
    yes : Initial (local question)

  data Extended : Grant → Set where
    keep : ∀ {g} → Initial g → Extended g
    objection : Extended (local (opposite question))

  before : Status Initial question supported
  before = given yes , λ { (given ()) }

  after : Status Extended question both
  after = transport keep (given yes) , given objection

  supported-to-both : supported ⊑ both
  supported-to-both = status-monotone-inclusion question supported both keep before after

  -- Transport computes through both rules down to the three book leaves.
  title : ∀ {Γ} → Γ (book d-431) → Derive Γ (affirm (p-theotokos t-mary))
  title g = rule-title (rule-birth (from-431-1 g) (from-431-3 g)) (from-431-2 g)

  transport-title : ∀ {Γ Δ} (lift : Inclusion Γ Δ) (g : Γ (book d-431)) →
                    transport {Γ} {Δ} lift (title g) ≡ title (lift {book d-431} g)
  transport-title lift g = refl

module VerdictJoin where
  private
    record Bound (v w : Verdict) : Set where
      constructor lub
      field
        value : Verdict
        first : v ⊑ value
        second : w ⊑ value
        minimal : ∀ {u} → v ⊑ u → w ⊑ u → value ⊑ u

    bottom : ∀ {v} → unsettled ⊑ v
    bottom = include (λ ()) (λ ())

    top : ∀ {v} → v ⊑ both
    top = include (λ _ → tt) (λ _ → tt)

    reverse : ∀ {v w} → Bound v w → Bound w v
    reverse (lub x p q least′) = lub x q p (λ a b → least′ b a)

    -- The incomparable pair contributes one coordinate from each side.
    clash : Bound supported opposed
    clash = lub both top top (λ { (include f _) (include _ g) → include f g })

    larger : ∀ {v w} → v ⊑ w → Bound v w
    larger p = lub _ p ⊑-refl (λ _ q → q)

    bound : ∀ v w → Bound v w
    bound unsettled w = larger bottom
    bound both w = reverse (larger top)
    bound supported unsettled = reverse (larger bottom)
    bound supported supported = larger ⊑-refl
    bound supported opposed = clash
    bound supported both = larger top
    bound opposed unsettled = reverse (larger bottom)
    bound opposed supported = reverse clash
    bound opposed opposed = larger ⊑-refl
    bound opposed both = larger top

  join : Verdict → Verdict → Verdict
  join v w = Bound.value (bound v w)

  left : ∀ v w → v ⊑ join v w
  left v w = Bound.first (bound v w)

  right : ∀ v w → w ⊑ join v w
  right v w = Bound.second (bound v w)

  least : ∀ {v w u} → v ⊑ u → w ⊑ u → join v w ⊑ u
  least {v} {w} = Bound.minimal (bound v w)

  private
    swapped-bound : ∀ v w → join (swap v) (swap w) ⊑ swap (join v w)
    swapped-bound v w = least (⊑-opposite (left v w)) (⊑-opposite (right v w))

    swap-back : ∀ v w → swap (join v w) ⊑ join (swap v) (swap w)
    swap-back v w with ⊑-opposite (swapped-bound (swap v) (swap w))
    ... | p rewrite swap-involutive v | swap-involutive w
                  | swap-involutive (join (swap v) (swap w)) = p

  swap-join : ∀ v w → swap (join v w) ≡ join (swap v) (swap w)
  swap-join v w = ⊑-antisym (swap-back v w) (swapped-bound v w)

  joint-bound : ∀ {Γ Δ Ω} (s : Signed) (v w u : Verdict) →
                Inclusion Γ Ω → Inclusion Δ Ω →
                Status Γ s v → Status Δ s w → Status Ω s u → join v w ⊑ u
  joint-bound s v w u f g a b c =
    least (status-monotone-inclusion s v u f a c)
          (status-monotone-inclusion s w u g b c)

  module SplitHonour where
    question = affirm (p-honourreaches t-icon t-word)

    data Image : Grant → Set where
      depicts : Image (local (affirm (p-represents t-icon t-word)))

    data Permission : Grant → Set where
      permits : Permission (local (affirm (p-permitted t-veneration t-icon)))

    data Together : Grant → Set where
      image : ∀ {g} → Image g → Together g
      permission : ∀ {g} → Permission g → Together g

    alone₁ : Status Image question unsettled
    alone₁ = (λ { (given ()) ; (rule-honour _ (given ())) ;
                  (rule-honour _ (from-787-2 ())) }) , λ { (given ()) }

    alone₂ : Status Permission question unsettled
    alone₂ = (λ { (given ()) ; (rule-honour (given ()) _) ;
                  (rule-honour (from-787-1 ()) _) }) , λ { (given ()) }

    pooled : Status Together question supported
    pooled = rule-honour (given (image depicts)) (given (permission permits)) ,
             λ { (given (image ())) ; (given (permission ())) }

    lower : join unsettled unsettled ⊑ supported
    lower = joint-bound question unsettled unsettled supported
                        image permission alone₁ alone₂ pooled

    strict : supported ⊑ join unsettled unsettled → ⊥
    strict (include f _) = f tt

module VerdictMeet where
  private
    record Bound (v w : Verdict) : Set where
      constructor glb
      field
        value : Verdict
        first : value ⊑ v
        second : value ⊑ w
        maximal : ∀ {u} → u ⊑ v → u ⊑ w → u ⊑ value

    bottom : ∀ {v} → unsettled ⊑ v
    bottom = include (λ ()) (λ ())

    top : ∀ {v} → v ⊑ both
    top = include (λ _ → tt) (λ _ → tt)

    reverse : ∀ {v w} → Bound v w → Bound w v
    reverse (glb x p q greatest′) = glb x q p (λ a b → greatest′ b a)

    -- A common lower bound has no affirmation by the second inclusion
    -- and no denial by the first.
    clash : Bound supported opposed
    clash = glb unsettled bottom bottom (λ { (include _ g) (include f _) → include f g })

    smaller : ∀ {v w} → v ⊑ w → Bound v w
    smaller p = glb _ ⊑-refl p (λ q _ → q)

    bound : ∀ v w → Bound v w
    bound unsettled w = smaller bottom
    bound both w = reverse (smaller top)
    bound supported unsettled = reverse (smaller bottom)
    bound supported supported = smaller ⊑-refl
    bound supported opposed = clash
    bound supported both = smaller top
    bound opposed unsettled = reverse (smaller bottom)
    bound opposed supported = reverse clash
    bound opposed opposed = smaller ⊑-refl
    bound opposed both = smaller top

  meet : Verdict → Verdict → Verdict
  meet v w = Bound.value (bound v w)

  left : ∀ v w → meet v w ⊑ v
  left v w = Bound.first (bound v w)

  right : ∀ v w → meet v w ⊑ w
  right v w = Bound.second (bound v w)

  greatest : ∀ {u v w} → u ⊑ v → u ⊑ w → u ⊑ meet v w
  greatest {v = v} {w} = Bound.maximal (bound v w)

  private
    swapped-bound : ∀ v w → swap (meet v w) ⊑ meet (swap v) (swap w)
    swapped-bound v w = greatest (⊑-opposite (left v w)) (⊑-opposite (right v w))

    swap-back : ∀ v w → meet (swap v) (swap w) ⊑ swap (meet v w)
    swap-back v w with ⊑-opposite (swapped-bound (swap v) (swap w))
    ... | p rewrite swap-involutive v | swap-involutive w
                  | swap-involutive (meet (swap v) (swap w)) = p

  swap-meet : ∀ v w → swap (meet v w) ≡ meet (swap v) (swap w)
  swap-meet v w = ⊑-antisym (swapped-bound v w) (swap-back v w)

  infix 2 _↔_
  _↔_ : Set → Set → Set
  P ↔ Q = (P → Q) × (Q → P)

  shared-sign :
    ∀ {Γ Δ} (s : Signed) (v w : Verdict) → Status Γ s v → Status Δ s w →
    Positive (meet v w) ↔ (Derive Γ s × Derive Δ s)
  shared-sign {Γ} {Δ} s v w a b = split , combine
    where
    split : Positive (meet v w) → Derive Γ s × Derive Δ s
    split p = witness v a (_⊑_.positive (left v w) p) ,
              witness w b (_⊑_.positive (right v w) p)

    -- A single sign already gives a lower bound.
    single : ∀ {u} → Positive u → supported ⊑ u
    single p = include (λ _ → p) (λ ())

    combine : Derive Γ s × Derive Δ s → Positive (meet v w)
    combine (p , q) = _⊑_.positive
      (greatest (single (classify v a p)) (single (classify w b q))) tt

  shared-opposite :
    ∀ {Γ Δ} (s : Signed) (v w : Verdict) → Status Γ s v → Status Δ s w →
    Positive (swap (meet v w)) ↔ (Derive Γ (opposite s) × Derive Δ (opposite s))
  shared-opposite s v w a b rewrite swap-meet v w =
    shared-sign (opposite s) (swap v) (swap w)
                (status-opposite s v a) (status-opposite s w b)

  common-bound : ∀ {Γ Δ Ω} (s : Signed) (v w u : Verdict) →
                 Inclusion Ω Γ → Inclusion Ω Δ →
                 Status Γ s v → Status Δ s w → Status Ω s u → u ⊑ meet v w
  common-bound s v w u f g a b c =
    greatest (status-monotone-inclusion s u v f c a)
             (status-monotone-inclusion s u w g c b)

  module Passion where
    open import Base using (fst; snd)
    question = affirm (p-suffered t-word t-human)

    data Gregory : Grant → Set where
      letter101 : Gregory (book d-Gregory101)

    data Leo : Grant → Set where
      letter28 : Leo (book d-Leo28)

    Common : Grant → Set
    Common g = Gregory g × Leo g

    disjoint : ∀ {g} → Common g → ⊥
    disjoint (letter101 , ())

    direct : Status Gregory question supported
    direct = from-Gregory101-3 letter101 , λ { (given ()) }

    inferred : Status Leo question supported
    inferred = rule-cross (from-Leo28-1 letter28) , λ { (given ()) }

    private
      -- No route to the event survives without books or local affirmations.
      no-event : ∀ {Γ : Grant → Set} →
                 (∀ {d} → Γ (book d) → ⊥) →
                 (∀ {p} → Γ (local (affirm p)) → ⊥) →
                 Derive Γ question → ⊥
      no-event books locals (given g) = locals g
      no-event books locals (from-Cyril12-1 g) = books g
      no-event books locals (from-Gregory101-3 g) = books g
      no-event books locals (rule-passion _ (given g)) = locals g
      no-event books locals (rule-passion _ (from-431-7 g)) = books g
      no-event books locals (rule-cross (given g)) = locals g
      no-event books locals (rule-cross (from-Cyril12-2 g)) = books g
      no-event books locals (rule-cross (from-Leo28-1 g)) = books g
      no-event books locals (rule-cross (from-553-14 g)) = books g

    empty : Status Common question unsettled
    empty = no-event disjoint disjoint , λ { (given g) → disjoint g }

    lower : unsettled ⊑ meet supported supported
    lower = common-bound question supported supported unsettled
                         fst snd direct inferred empty

    strict : meet supported supported ⊑ unsettled → ⊥
    strict (include f _) = f tt

    -- The objection belongs to each reader, independently of the letters.
    data Challenged (Γ : Grant → Set) : Grant → Set where
      retain : ∀ {g} → Γ g → Challenged Γ g
      object : Challenged Γ (local (opposite question))

    challenge : ∀ {Γ} → Status Γ question supported → Status (Challenged Γ) question both
    challenge (p , _) = transport retain p , given object

    shared-objection : Positive (swap (meet both both))
    shared-objection =
      snd (shared-opposite question both both (challenge direct) (challenge inferred))
          (given object , given object)

    shared-event : Derive (Challenged Gregory) question × Derive (Challenged Leo) question
    shared-event =
      fst (shared-sign question both both (challenge direct) (challenge inferred)) tt

    CommonChallenge : Grant → Set
    CommonChallenge g = Challenged Gregory g × Challenged Leo g

    only-objection : ∀ {g} → CommonChallenge g → g ≡ local (opposite question)
    only-objection (retain letter101 , retain ())
    only-objection (object , _) = refl

    private
      objection-alone : ∀ {Γ : Grant → Set} →
                        (∀ {g} → Γ g → g ≡ local (opposite question)) →
                        Γ (local (opposite question)) → Status Γ question opposed
      objection-alone {Γ} unique objection = no-event no-book no-affirmation , given objection
        where
        no-book : ∀ {d} → Γ (book d) → ⊥
        no-book g with unique g
        ... | ()

        no-affirmation : ∀ {p} → Γ (local (affirm p)) → ⊥
        no-affirmation g with unique g
        ... | ()

    common-opposed : Status CommonChallenge question opposed
    common-opposed = objection-alone only-objection (object , object)

    challenged-lower : opposed ⊑ meet both both
    challenged-lower = common-bound question both both opposed fst snd
                         (challenge direct) (challenge inferred) common-opposed

    challenged-strict : meet both both ⊑ opposed → ⊥
    challenged-strict (include f _) = f tt

    -- Cyril and Gregory grant the event directly under different book keys.
    data Cyril : Grant → Set where
      anathema12 : Cyril (book d-Cyril12)

    gregory-both : Status (Challenged Gregory) question both
    gregory-both = challenge direct

    cyril-both : Status (Challenged Cyril) question both
    cyril-both = from-Cyril12-1 (retain anathema12) , given object

    CyrilChallenge : Grant → Set
    CyrilChallenge g = Challenged Gregory g × Challenged Cyril g

    cyril-only-objection : ∀ {g} → CyrilChallenge g → g ≡ local (opposite question)
    cyril-only-objection (retain letter101 , retain ())
    cyril-only-objection (object , _) = refl

    cyril-opposed : Status CyrilChallenge question opposed
    cyril-opposed = objection-alone cyril-only-objection (object , object)

    -- Replace each book by its direct signed premises before adding objections.
    data GregoryClaims : Grant → Set where
      gregory-mind : GregoryClaims (local (affirm (p-mind t-word)))
      gregory-maxim : GregoryClaims (local (affirm (p-requires t-intellect)))
      gregory-event : GregoryClaims (local (affirm (p-suffered t-word t-human)))
      gregory-denial : GregoryClaims (local (deny (p-suffered t-word t-divine)))
      gregory-title : GregoryClaims (local (affirm (p-theotokos t-mary)))

    data CyrilClaims : Grant → Set where
      cyril-event : CyrilClaims (local (affirm (p-suffered t-word t-human)))
      crucifixion : CyrilClaims (local (affirm (p-crucified t-word t-human)))

    Expanded : Grant → Set
    Expanded g = Challenged GregoryClaims g × Challenged CyrilClaims g

    -- Example.Extended contains just the local event and its opposite.
    only-signs : Inclusion Expanded Example.Extended
    only-signs (_ , retain cyril-event) = Example.keep Example.yes
    only-signs (retain () , retain crucifixion)
    only-signs (_ , object) = Example.objection

    both-signs : Inclusion Example.Extended Expanded
    both-signs (Example.keep Example.yes) = retain gregory-event , retain cyril-event
    both-signs Example.objection = object , object

    expanded-both : Status Expanded question both
    expanded-both = given (both-signs (Example.keep Example.yes)) ,
                    given (both-signs Example.objection)

    -- Keep Gregory101 clauses 1, 2, 4 and 5 locally. A book grant
    -- would also restore clause 3, the human event under examination.
    data Capacity : Grant → Set where
      mind : Capacity (local (affirm (p-mind t-word)))
      maxim : Capacity (local (affirm (p-requires t-intellect)))
      impassible : Capacity (local (deny (p-suffered t-word t-divine)))
      title : Capacity (local (affirm (p-theotokos t-mary)))

    capacity-human : Status Capacity question unsettled
    capacity-human = absent , λ { (given ()) }
      where
      absent : Derive Capacity question → ⊥
      absent (given ())
      absent (from-Cyril12-1 ())
      absent (from-Gregory101-3 ())
      absent (rule-passion _ (given ()))
      absent (rule-passion _ (from-431-7 ()))
      absent (rule-cross (given ()))
      absent (rule-cross (from-Cyril12-2 ()))
      absent (rule-cross (from-Leo28-1 ()))
      absent (rule-cross (from-553-14 ()))

    capacity-divine : Status Capacity (affirm (p-suffered t-word t-divine)) opposed
    capacity-divine = (λ { (given ()) }) , given impassible

    capacity-meet : meet unsettled supported ≡ unsettled
    capacity-meet = refl

    -- Withhold clause 4 as well. Only Gregory101 clauses 1, 2 and 5 remain.
    data WithoutPassion : Grant → Set where
      keep-mind : WithoutPassion (local (affirm (p-mind t-word)))
      keep-maxim : WithoutPassion (local (affirm (p-requires t-intellect)))
      keep-title : WithoutPassion (local (affirm (p-theotokos t-mary)))

    into-capacity : Inclusion WithoutPassion Capacity
    into-capacity keep-mind = mind
    into-capacity keep-maxim = maxim
    into-capacity keep-title = title

    without-human : Status WithoutPassion question unsettled
    without-human = (λ p → fst capacity-human (transport into-capacity p)) ,
                    (λ n → snd capacity-human (transport into-capacity n))

    without-divine : Status WithoutPassion (affirm (p-suffered t-word t-divine)) unsettled
    without-divine = (λ p → fst capacity-divine (transport into-capacity p)) , absent
      where
      absent : Derive WithoutPassion (deny (p-suffered t-word t-divine)) → ⊥
      absent (given ())
      absent (from-431-8 ())
      absent (from-Nestorius-2 ())
      absent (from-451-1 ())
      absent (from-Gregory101-4 ())
