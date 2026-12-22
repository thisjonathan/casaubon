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

module Semantics where
  Valuation = Signed → Set

  -- One grant can supply several signs. Only a local grant is uniform
  -- in the sign. A book contributes exactly its declared clauses.
  data Fact : Grant → Signed → Set where
    fact-given : ∀ {p} → Fact (local p) p
    fact-from-325-1 : Fact (book d-325) (affirm (p-begotten t-word t-father))
    fact-from-325-2 : Fact (book d-325) (deny (p-created t-word))
    fact-from-325-3 : Fact (book d-325) (affirm (p-sameessence t-word t-father))
    fact-from-325-4 : Fact (book d-325) (affirm (p-god t-word))
    fact-from-325-5 : Fact (book d-325) (deny (p-priorabsence t-word))
    fact-from-Arius-1 : Fact (book d-Arius) (affirm (p-beforeages t-word))
    fact-from-Arius-2 : Fact (book d-Arius) (affirm (p-priorabsence t-word))
    fact-from-Arius-3 : Fact (book d-Arius) (affirm (p-begotten t-word t-father))
    fact-from-362-1 : Fact (book d-362) (affirm (p-count t-essences t-one))
    fact-from-362-2 : Fact (book d-362) (affirm (p-count t-hypostases t-three))
    fact-from-362-3 : Fact (book d-362) (affirm (p-sameessence t-word t-father))
    fact-from-Tert25-1 : Fact (book d-Tert25) (affirm (p-count t-essences t-one))
    fact-from-381-1 : Fact (book d-381) (affirm (p-begotten t-word t-father))
    fact-from-381-2 : Fact (book d-381) (deny (p-created t-word))
    fact-from-381-3 : Fact (book d-381) (affirm (p-sameessence t-word t-father))
    fact-from-381-4 : Fact (book d-381) (affirm (p-beforeages t-word))
    fact-from-381-5 : Fact (book d-381) (affirm (p-god t-word))
    fact-from-381-6 : Fact (book d-381) (affirm (p-proceeds t-spirit t-father))
    fact-from-381-7 : Fact (book d-381) (affirm (p-coworship t-spirit))
    fact-from-382-1 : Fact (book d-382) (affirm (p-count t-essences t-one))
    fact-from-382-2 : Fact (book d-382) (affirm (p-count t-hypostases t-three))
    fact-from-382-3 : Fact (book d-382) (deny (p-created t-spirit))
    fact-from-382-4 : Fact (book d-382) (affirm (p-sameessence t-word t-father))
    fact-from-382-5 : Fact (book d-382) (deny (p-sameperson t-word t-father))
    fact-from-382-6 : Fact (book d-382) (affirm (p-mind t-word))
    fact-from-431-1 : Fact (book d-431) (affirm (p-sameperson t-child t-word))
    fact-from-431-2 : Fact (book d-431) (affirm (p-god t-word))
    fact-from-431-3 : Fact (book d-431) (affirm (p-born t-child t-mary t-human))
    fact-from-431-4 : Fact (book d-431) (deny (p-born t-word t-mary t-divine))
    fact-from-431-5 : Fact (book d-431) (deny (p-originates t-mary t-divine))
    fact-from-431-6 : Fact (book d-431) (affirm p-union)
    fact-from-431-7 : Fact (book d-431) (affirm (p-suffered t-child t-human))
    fact-from-431-8 : Fact (book d-431) (deny (p-suffered t-word t-divine))
    fact-from-431-9 : Fact (book d-431) (affirm (p-count t-subjects t-one))
    fact-from-Nestorius-1 : Fact (book d-Nestorius) (affirm (p-god t-word))
    fact-from-Nestorius-2 : Fact (book d-Nestorius) (deny (p-suffered t-word t-divine))
    fact-from-Nestorius-3 : Fact (book d-Nestorius) (deny (p-born t-word t-mary t-divine))
    fact-from-Nestorius-4 : Fact (book d-Nestorius) (affirm (p-christotokos t-mary))
    fact-from-1994-1 : Fact (book d-1994) (affirm p-union)
    fact-from-1994-2 : Fact (book d-1994) (affirm (p-god t-word))
    fact-from-1994-3 : Fact (book d-1994) (affirm (p-count t-subjects t-one))
    fact-from-1994-4 : Fact (book d-1994) (affirm (p-born t-word t-mary t-human))
    fact-from-1994-5 : Fact (book d-1994) (affirm (p-theotokos t-mary))
    fact-from-1994-6 : Fact (book d-1994) (affirm (p-christotokos t-mary))
    fact-from-Cyril12-1 : Fact (book d-Cyril12) (affirm (p-suffered t-word t-human))
    fact-from-Cyril12-2 : Fact (book d-Cyril12) (affirm (p-crucified t-word t-human))
    fact-from-Leo28-1 : Fact (book d-Leo28) (affirm (p-crucified t-word t-human))
    fact-from-451-1 : Fact (book d-451) (deny (p-suffered t-word t-divine))
    fact-from-451-2 : Fact (book d-451) (affirm (p-god t-word))
    fact-from-451-3 : Fact (book d-451) (affirm (p-sameessence t-word t-father))
    fact-from-451-4 : Fact (book d-451) (affirm (p-sameperson t-child t-word))
    fact-from-451-5 : Fact (book d-451) (affirm (p-born t-child t-mary t-human))
    fact-from-451-6 : Fact (book d-451) (affirm (p-mind t-word))
    fact-from-451-7 : Fact (book d-451) (affirm (p-count t-subjects t-one))
    fact-from-451-8 : Fact (book d-451) (affirm (p-count t-natures t-two))
    fact-from-451-9 : Fact (book d-451) (affirm p-union)
    fact-from-451-10 : Fact (book d-451) (affirm (p-assumed t-word t-human))
    fact-from-451-11 : Fact (book d-451) (deny p-fusion)
    fact-from-451-12 : Fact (book d-451) (deny p-changed)
    fact-from-451-13 : Fact (book d-451) (deny p-divided)
    fact-from-451-14 : Fact (book d-451) (deny p-separated)
    fact-from-Vincent14-1 : Fact (book d-Vincent14) (affirm p-union)
    fact-from-Vincent14-2 : Fact (book d-Vincent14) (deny p-changed)
    fact-from-Vincent14-3 : Fact (book d-Vincent14) (deny p-fusion)
    fact-from-553-1 : Fact (book d-553) (affirm (p-count t-essences t-one))
    fact-from-553-2 : Fact (book d-553) (affirm (p-count t-hypostases t-three))
    fact-from-553-3 : Fact (book d-553) (affirm (p-born t-word t-mary t-human))
    fact-from-553-4 : Fact (book d-553) (affirm (p-sameperson t-child t-word))
    fact-from-553-5 : Fact (book d-553) (affirm (p-mind t-word))
    fact-from-553-6 : Fact (book d-553) (affirm (p-count t-subjects t-one))
    fact-from-553-7 : Fact (book d-553) (affirm p-union)
    fact-from-553-8 : Fact (book d-553) (deny p-divided)
    fact-from-553-9 : Fact (book d-553) (affirm (p-theotokos t-mary))
    fact-from-553-10 : Fact (book d-553) (affirm (p-count t-natures t-two))
    fact-from-553-11 : Fact (book d-553) (deny p-fusion)
    fact-from-553-12 : Fact (book d-553) (deny p-changed)
    fact-from-553-13 : Fact (book d-553) (deny p-separated)
    fact-from-553-14 : Fact (book d-553) (affirm (p-crucified t-word t-human))
    fact-from-553-15 : Fact (book d-553) (affirm (p-god t-word))
    fact-from-681-1 : Fact (book d-681) (affirm (p-count t-subjects t-one))
    fact-from-681-2 : Fact (book d-681) (affirm (p-count t-natures t-two))
    fact-from-681-3 : Fact (book d-681) (affirm (p-mind t-word))
    fact-from-681-4 : Fact (book d-681) (affirm p-union)
    fact-from-681-5 : Fact (book d-681) (affirm (p-god t-word))
    fact-from-681-6 : Fact (book d-681) (affirm (p-theotokos t-mary))
    fact-from-681-7 : Fact (book d-681) (affirm (p-count t-naturalwills t-two))
    fact-from-681-8 : Fact (book d-681) (affirm (p-count t-operations t-two))
    fact-from-681-9 : Fact (book d-681) (affirm p-concord)
    fact-from-681-10 : Fact (book d-681) (deny p-opposition)
    fact-from-2014-1 : Fact (book d-2014) (affirm p-union)
    fact-from-2014-2 : Fact (book d-2014) (deny p-fusion)
    fact-from-2014-3 : Fact (book d-2014) (deny p-separated)
    fact-from-2014-4 : Fact (book d-2014) (deny p-divided)
    fact-from-2014-5 : Fact (book d-2014) (affirm (p-count t-subjects t-one))
    fact-from-2014-6 : Fact (book d-2014) (affirm (p-count t-naturalwills t-two))
    fact-from-2014-7 : Fact (book d-2014) (affirm (p-count t-operations t-two))
    fact-from-2014-8 : Fact (book d-2014) (affirm (p-count t-personalwills t-one))
    fact-from-787-1 : Fact (book d-787) (affirm (p-represents t-icon t-word))
    fact-from-787-2 : Fact (book d-787) (affirm (p-permitted t-veneration t-icon))
    fact-from-787-3 : Fact (book d-787) (deny (p-permitted t-latria t-icon))
    fact-from-787-4 : Fact (book d-787) (affirm (p-depictable t-word t-human))
    fact-from-1439-1 : Fact (book d-1439) (affirm (p-jointorigin t-spirit t-father t-word))
    fact-from-1439-2 : Fact (book d-1439) (affirm (p-count t-principles t-one))
    fact-from-Gregory101-1 : Fact (book d-Gregory101) (affirm (p-mind t-word))
    fact-from-Gregory101-2 : Fact (book d-Gregory101) (affirm (p-requires t-intellect))
    fact-from-Gregory101-3 : Fact (book d-Gregory101) (affirm (p-suffered t-word t-human))
    fact-from-Gregory101-4 : Fact (book d-Gregory101) (deny (p-suffered t-word t-divine))
    fact-from-Gregory101-5 : Fact (book d-Gregory101) (affirm (p-theotokos t-mary))
    fact-from-John1526-1 : Fact (book d-John1526) (affirm (p-proceeds t-spirit t-father))
    fact-from-Quicumque-1 : Fact (book d-Quicumque) (affirm (p-proceeds t-spirit t-father))
    fact-from-Quicumque-2 : Fact (book d-Quicumque) (affirm (p-proceeds t-spirit t-word))
    fact-from-Quicumque-3 : Fact (book d-Quicumque) (deny (p-created t-spirit))
    fact-from-Augustine5-1 : Fact (book d-Augustine5) (affirm (p-count t-principles t-one))
    fact-from-Augustine5-2 : Fact (book d-Augustine5) (affirm (p-jointorigin t-spirit t-father t-word))

  -- Premises are looked up in V. No recursive closure is assumed.
  data Enabled (V : Valuation) : Signed → Set where
    enable-healing : V (affirm (p-requires t-intellect)) →
      V (deny (p-mind t-word)) →
      Enabled V (deny (p-healed t-intellect))
    enable-birth : V (affirm (p-sameperson t-child t-word)) →
      V (affirm (p-born t-child t-mary t-human)) →
      Enabled V (affirm (p-born t-word t-mary t-human))
    enable-passion : V (affirm (p-sameperson t-child t-word)) →
      V (affirm (p-suffered t-child t-human)) →
      Enabled V (affirm (p-suffered t-word t-human))
    enable-cross : V (affirm (p-crucified t-word t-human)) →
      Enabled V (affirm (p-suffered t-word t-human))
    enable-united : V (affirm p-union) →
      V (deny p-fusion) →
      V (deny p-divided) →
      Enabled V (affirm p-united)
    enable-title : V (affirm (p-born t-word t-mary t-human)) →
      V (affirm (p-god t-word)) →
      Enabled V (affirm (p-theotokos t-mary))
    enable-jointfather : V (affirm (p-jointorigin t-spirit t-father t-word)) →
      Enabled V (affirm (p-proceeds t-spirit t-father))
    enable-jointson : V (affirm (p-jointorigin t-spirit t-father t-word)) →
      Enabled V (affirm (p-proceeds t-spirit t-word))
    enable-jointnotsole : V (affirm (p-jointorigin t-spirit t-father t-word)) →
      Enabled V (deny (p-soleorigin t-spirit t-father))
    enable-solefather : V (affirm (p-soleorigin t-spirit t-father)) →
      Enabled V (affirm (p-proceeds t-spirit t-father))
    enable-solenotson : V (affirm (p-soleorigin t-spirit t-father)) →
      Enabled V (deny (p-proceeds t-spirit t-word))
    enable-solejoint : V (affirm (p-soleorigin t-spirit t-father)) →
      Enabled V (deny (p-jointorigin t-spirit t-father t-word))
    enable-honour : V (affirm (p-represents t-icon t-word)) →
      V (affirm (p-permitted t-veneration t-icon)) →
      Enabled V (affirm (p-honourreaches t-icon t-word))
    enable-essencesOneExcludesTwo : V (affirm (p-count t-essences t-one)) →
      Enabled V (deny (p-count t-essences t-two))
    enable-essencesOneExcludesThree : V (affirm (p-count t-essences t-one)) →
      Enabled V (deny (p-count t-essences t-three))
    enable-essencesTwoExcludesOne : V (affirm (p-count t-essences t-two)) →
      Enabled V (deny (p-count t-essences t-one))
    enable-essencesTwoExcludesThree : V (affirm (p-count t-essences t-two)) →
      Enabled V (deny (p-count t-essences t-three))
    enable-essencesThreeExcludesOne : V (affirm (p-count t-essences t-three)) →
      Enabled V (deny (p-count t-essences t-one))
    enable-essencesThreeExcludesTwo : V (affirm (p-count t-essences t-three)) →
      Enabled V (deny (p-count t-essences t-two))
    enable-hypostasesOneExcludesTwo : V (affirm (p-count t-hypostases t-one)) →
      Enabled V (deny (p-count t-hypostases t-two))
    enable-hypostasesOneExcludesThree : V (affirm (p-count t-hypostases t-one)) →
      Enabled V (deny (p-count t-hypostases t-three))
    enable-hypostasesTwoExcludesOne : V (affirm (p-count t-hypostases t-two)) →
      Enabled V (deny (p-count t-hypostases t-one))
    enable-hypostasesTwoExcludesThree : V (affirm (p-count t-hypostases t-two)) →
      Enabled V (deny (p-count t-hypostases t-three))
    enable-hypostasesThreeExcludesOne : V (affirm (p-count t-hypostases t-three)) →
      Enabled V (deny (p-count t-hypostases t-one))
    enable-hypostasesThreeExcludesTwo : V (affirm (p-count t-hypostases t-three)) →
      Enabled V (deny (p-count t-hypostases t-two))
    enable-subjectsOneExcludesTwo : V (affirm (p-count t-subjects t-one)) →
      Enabled V (deny (p-count t-subjects t-two))
    enable-subjectsOneExcludesThree : V (affirm (p-count t-subjects t-one)) →
      Enabled V (deny (p-count t-subjects t-three))
    enable-subjectsTwoExcludesOne : V (affirm (p-count t-subjects t-two)) →
      Enabled V (deny (p-count t-subjects t-one))
    enable-subjectsTwoExcludesThree : V (affirm (p-count t-subjects t-two)) →
      Enabled V (deny (p-count t-subjects t-three))
    enable-subjectsThreeExcludesOne : V (affirm (p-count t-subjects t-three)) →
      Enabled V (deny (p-count t-subjects t-one))
    enable-subjectsThreeExcludesTwo : V (affirm (p-count t-subjects t-three)) →
      Enabled V (deny (p-count t-subjects t-two))
    enable-naturesOneExcludesTwo : V (affirm (p-count t-natures t-one)) →
      Enabled V (deny (p-count t-natures t-two))
    enable-naturesOneExcludesThree : V (affirm (p-count t-natures t-one)) →
      Enabled V (deny (p-count t-natures t-three))
    enable-naturesTwoExcludesOne : V (affirm (p-count t-natures t-two)) →
      Enabled V (deny (p-count t-natures t-one))
    enable-naturesTwoExcludesThree : V (affirm (p-count t-natures t-two)) →
      Enabled V (deny (p-count t-natures t-three))
    enable-naturesThreeExcludesOne : V (affirm (p-count t-natures t-three)) →
      Enabled V (deny (p-count t-natures t-one))
    enable-naturesThreeExcludesTwo : V (affirm (p-count t-natures t-three)) →
      Enabled V (deny (p-count t-natures t-two))
    enable-naturalwillsOneExcludesTwo : V (affirm (p-count t-naturalwills t-one)) →
      Enabled V (deny (p-count t-naturalwills t-two))
    enable-naturalwillsOneExcludesThree : V (affirm (p-count t-naturalwills t-one)) →
      Enabled V (deny (p-count t-naturalwills t-three))
    enable-naturalwillsTwoExcludesOne : V (affirm (p-count t-naturalwills t-two)) →
      Enabled V (deny (p-count t-naturalwills t-one))
    enable-naturalwillsTwoExcludesThree : V (affirm (p-count t-naturalwills t-two)) →
      Enabled V (deny (p-count t-naturalwills t-three))
    enable-naturalwillsThreeExcludesOne : V (affirm (p-count t-naturalwills t-three)) →
      Enabled V (deny (p-count t-naturalwills t-one))
    enable-naturalwillsThreeExcludesTwo : V (affirm (p-count t-naturalwills t-three)) →
      Enabled V (deny (p-count t-naturalwills t-two))
    enable-personalwillsOneExcludesTwo : V (affirm (p-count t-personalwills t-one)) →
      Enabled V (deny (p-count t-personalwills t-two))
    enable-personalwillsOneExcludesThree : V (affirm (p-count t-personalwills t-one)) →
      Enabled V (deny (p-count t-personalwills t-three))
    enable-personalwillsTwoExcludesOne : V (affirm (p-count t-personalwills t-two)) →
      Enabled V (deny (p-count t-personalwills t-one))
    enable-personalwillsTwoExcludesThree : V (affirm (p-count t-personalwills t-two)) →
      Enabled V (deny (p-count t-personalwills t-three))
    enable-personalwillsThreeExcludesOne : V (affirm (p-count t-personalwills t-three)) →
      Enabled V (deny (p-count t-personalwills t-one))
    enable-personalwillsThreeExcludesTwo : V (affirm (p-count t-personalwills t-three)) →
      Enabled V (deny (p-count t-personalwills t-two))
    enable-operationsOneExcludesTwo : V (affirm (p-count t-operations t-one)) →
      Enabled V (deny (p-count t-operations t-two))
    enable-operationsOneExcludesThree : V (affirm (p-count t-operations t-one)) →
      Enabled V (deny (p-count t-operations t-three))
    enable-operationsTwoExcludesOne : V (affirm (p-count t-operations t-two)) →
      Enabled V (deny (p-count t-operations t-one))
    enable-operationsTwoExcludesThree : V (affirm (p-count t-operations t-two)) →
      Enabled V (deny (p-count t-operations t-three))
    enable-operationsThreeExcludesOne : V (affirm (p-count t-operations t-three)) →
      Enabled V (deny (p-count t-operations t-one))
    enable-operationsThreeExcludesTwo : V (affirm (p-count t-operations t-three)) →
      Enabled V (deny (p-count t-operations t-two))
    enable-principlesOneExcludesTwo : V (affirm (p-count t-principles t-one)) →
      Enabled V (deny (p-count t-principles t-two))
    enable-principlesOneExcludesThree : V (affirm (p-count t-principles t-one)) →
      Enabled V (deny (p-count t-principles t-three))
    enable-principlesTwoExcludesOne : V (affirm (p-count t-principles t-two)) →
      Enabled V (deny (p-count t-principles t-one))
    enable-principlesTwoExcludesThree : V (affirm (p-count t-principles t-two)) →
      Enabled V (deny (p-count t-principles t-three))
    enable-principlesThreeExcludesOne : V (affirm (p-count t-principles t-three)) →
      Enabled V (deny (p-count t-principles t-one))
    enable-principlesThreeExcludesTwo : V (affirm (p-count t-principles t-three)) →
      Enabled V (deny (p-count t-principles t-two))

  data Step (Γ : Grant → Set) (V : Valuation) : Signed → Set where
    grant : ∀ {g s} → Γ g → Fact g s → Step Γ V s
    fire  : ∀ {s} → Enabled V s → Step Γ V s

  Model : (Grant → Set) → Valuation → Set
  Model Γ V = ∀ {s} → Step Γ V s → V s

  Entails : (Grant → Set) → Signed → Set₁
  Entails Γ s = (V : Valuation) → Model Γ V → V s

  module _ {Γ V} (model : Model Γ V) where
    least : ∀ {s} → Derive Γ s → V s
    least (given g) = model (grant g fact-given)
    least (from-325-1 g) = model (grant g fact-from-325-1)
    least (from-325-2 g) = model (grant g fact-from-325-2)
    least (from-325-3 g) = model (grant g fact-from-325-3)
    least (from-325-4 g) = model (grant g fact-from-325-4)
    least (from-325-5 g) = model (grant g fact-from-325-5)
    least (from-Arius-1 g) = model (grant g fact-from-Arius-1)
    least (from-Arius-2 g) = model (grant g fact-from-Arius-2)
    least (from-Arius-3 g) = model (grant g fact-from-Arius-3)
    least (from-362-1 g) = model (grant g fact-from-362-1)
    least (from-362-2 g) = model (grant g fact-from-362-2)
    least (from-362-3 g) = model (grant g fact-from-362-3)
    least (from-Tert25-1 g) = model (grant g fact-from-Tert25-1)
    least (from-381-1 g) = model (grant g fact-from-381-1)
    least (from-381-2 g) = model (grant g fact-from-381-2)
    least (from-381-3 g) = model (grant g fact-from-381-3)
    least (from-381-4 g) = model (grant g fact-from-381-4)
    least (from-381-5 g) = model (grant g fact-from-381-5)
    least (from-381-6 g) = model (grant g fact-from-381-6)
    least (from-381-7 g) = model (grant g fact-from-381-7)
    least (from-382-1 g) = model (grant g fact-from-382-1)
    least (from-382-2 g) = model (grant g fact-from-382-2)
    least (from-382-3 g) = model (grant g fact-from-382-3)
    least (from-382-4 g) = model (grant g fact-from-382-4)
    least (from-382-5 g) = model (grant g fact-from-382-5)
    least (from-382-6 g) = model (grant g fact-from-382-6)
    least (from-431-1 g) = model (grant g fact-from-431-1)
    least (from-431-2 g) = model (grant g fact-from-431-2)
    least (from-431-3 g) = model (grant g fact-from-431-3)
    least (from-431-4 g) = model (grant g fact-from-431-4)
    least (from-431-5 g) = model (grant g fact-from-431-5)
    least (from-431-6 g) = model (grant g fact-from-431-6)
    least (from-431-7 g) = model (grant g fact-from-431-7)
    least (from-431-8 g) = model (grant g fact-from-431-8)
    least (from-431-9 g) = model (grant g fact-from-431-9)
    least (from-Nestorius-1 g) = model (grant g fact-from-Nestorius-1)
    least (from-Nestorius-2 g) = model (grant g fact-from-Nestorius-2)
    least (from-Nestorius-3 g) = model (grant g fact-from-Nestorius-3)
    least (from-Nestorius-4 g) = model (grant g fact-from-Nestorius-4)
    least (from-1994-1 g) = model (grant g fact-from-1994-1)
    least (from-1994-2 g) = model (grant g fact-from-1994-2)
    least (from-1994-3 g) = model (grant g fact-from-1994-3)
    least (from-1994-4 g) = model (grant g fact-from-1994-4)
    least (from-1994-5 g) = model (grant g fact-from-1994-5)
    least (from-1994-6 g) = model (grant g fact-from-1994-6)
    least (from-Cyril12-1 g) = model (grant g fact-from-Cyril12-1)
    least (from-Cyril12-2 g) = model (grant g fact-from-Cyril12-2)
    least (from-Leo28-1 g) = model (grant g fact-from-Leo28-1)
    least (from-451-1 g) = model (grant g fact-from-451-1)
    least (from-451-2 g) = model (grant g fact-from-451-2)
    least (from-451-3 g) = model (grant g fact-from-451-3)
    least (from-451-4 g) = model (grant g fact-from-451-4)
    least (from-451-5 g) = model (grant g fact-from-451-5)
    least (from-451-6 g) = model (grant g fact-from-451-6)
    least (from-451-7 g) = model (grant g fact-from-451-7)
    least (from-451-8 g) = model (grant g fact-from-451-8)
    least (from-451-9 g) = model (grant g fact-from-451-9)
    least (from-451-10 g) = model (grant g fact-from-451-10)
    least (from-451-11 g) = model (grant g fact-from-451-11)
    least (from-451-12 g) = model (grant g fact-from-451-12)
    least (from-451-13 g) = model (grant g fact-from-451-13)
    least (from-451-14 g) = model (grant g fact-from-451-14)
    least (from-Vincent14-1 g) = model (grant g fact-from-Vincent14-1)
    least (from-Vincent14-2 g) = model (grant g fact-from-Vincent14-2)
    least (from-Vincent14-3 g) = model (grant g fact-from-Vincent14-3)
    least (from-553-1 g) = model (grant g fact-from-553-1)
    least (from-553-2 g) = model (grant g fact-from-553-2)
    least (from-553-3 g) = model (grant g fact-from-553-3)
    least (from-553-4 g) = model (grant g fact-from-553-4)
    least (from-553-5 g) = model (grant g fact-from-553-5)
    least (from-553-6 g) = model (grant g fact-from-553-6)
    least (from-553-7 g) = model (grant g fact-from-553-7)
    least (from-553-8 g) = model (grant g fact-from-553-8)
    least (from-553-9 g) = model (grant g fact-from-553-9)
    least (from-553-10 g) = model (grant g fact-from-553-10)
    least (from-553-11 g) = model (grant g fact-from-553-11)
    least (from-553-12 g) = model (grant g fact-from-553-12)
    least (from-553-13 g) = model (grant g fact-from-553-13)
    least (from-553-14 g) = model (grant g fact-from-553-14)
    least (from-553-15 g) = model (grant g fact-from-553-15)
    least (from-681-1 g) = model (grant g fact-from-681-1)
    least (from-681-2 g) = model (grant g fact-from-681-2)
    least (from-681-3 g) = model (grant g fact-from-681-3)
    least (from-681-4 g) = model (grant g fact-from-681-4)
    least (from-681-5 g) = model (grant g fact-from-681-5)
    least (from-681-6 g) = model (grant g fact-from-681-6)
    least (from-681-7 g) = model (grant g fact-from-681-7)
    least (from-681-8 g) = model (grant g fact-from-681-8)
    least (from-681-9 g) = model (grant g fact-from-681-9)
    least (from-681-10 g) = model (grant g fact-from-681-10)
    least (from-2014-1 g) = model (grant g fact-from-2014-1)
    least (from-2014-2 g) = model (grant g fact-from-2014-2)
    least (from-2014-3 g) = model (grant g fact-from-2014-3)
    least (from-2014-4 g) = model (grant g fact-from-2014-4)
    least (from-2014-5 g) = model (grant g fact-from-2014-5)
    least (from-2014-6 g) = model (grant g fact-from-2014-6)
    least (from-2014-7 g) = model (grant g fact-from-2014-7)
    least (from-2014-8 g) = model (grant g fact-from-2014-8)
    least (from-787-1 g) = model (grant g fact-from-787-1)
    least (from-787-2 g) = model (grant g fact-from-787-2)
    least (from-787-3 g) = model (grant g fact-from-787-3)
    least (from-787-4 g) = model (grant g fact-from-787-4)
    least (from-1439-1 g) = model (grant g fact-from-1439-1)
    least (from-1439-2 g) = model (grant g fact-from-1439-2)
    least (from-Gregory101-1 g) = model (grant g fact-from-Gregory101-1)
    least (from-Gregory101-2 g) = model (grant g fact-from-Gregory101-2)
    least (from-Gregory101-3 g) = model (grant g fact-from-Gregory101-3)
    least (from-Gregory101-4 g) = model (grant g fact-from-Gregory101-4)
    least (from-Gregory101-5 g) = model (grant g fact-from-Gregory101-5)
    least (from-John1526-1 g) = model (grant g fact-from-John1526-1)
    least (from-Quicumque-1 g) = model (grant g fact-from-Quicumque-1)
    least (from-Quicumque-2 g) = model (grant g fact-from-Quicumque-2)
    least (from-Quicumque-3 g) = model (grant g fact-from-Quicumque-3)
    least (from-Augustine5-1 g) = model (grant g fact-from-Augustine5-1)
    least (from-Augustine5-2 g) = model (grant g fact-from-Augustine5-2)
    least (rule-healing p q) =
      model (fire (enable-healing (least p) (least q)))
    least (rule-birth p q) =
      model (fire (enable-birth (least p) (least q)))
    least (rule-passion p q) =
      model (fire (enable-passion (least p) (least q)))
    least (rule-cross p) =
      model (fire (enable-cross (least p)))
    least (rule-united p q r) =
      model (fire (enable-united (least p) (least q) (least r)))
    least (rule-title p q) =
      model (fire (enable-title (least p) (least q)))
    least (rule-jointfather p) =
      model (fire (enable-jointfather (least p)))
    least (rule-jointson p) =
      model (fire (enable-jointson (least p)))
    least (rule-jointnotsole p) =
      model (fire (enable-jointnotsole (least p)))
    least (rule-solefather p) =
      model (fire (enable-solefather (least p)))
    least (rule-solenotson p) =
      model (fire (enable-solenotson (least p)))
    least (rule-solejoint p) =
      model (fire (enable-solejoint (least p)))
    least (rule-honour p q) =
      model (fire (enable-honour (least p) (least q)))
    least (rule-essencesOneExcludesTwo p) =
      model (fire (enable-essencesOneExcludesTwo (least p)))
    least (rule-essencesOneExcludesThree p) =
      model (fire (enable-essencesOneExcludesThree (least p)))
    least (rule-essencesTwoExcludesOne p) =
      model (fire (enable-essencesTwoExcludesOne (least p)))
    least (rule-essencesTwoExcludesThree p) =
      model (fire (enable-essencesTwoExcludesThree (least p)))
    least (rule-essencesThreeExcludesOne p) =
      model (fire (enable-essencesThreeExcludesOne (least p)))
    least (rule-essencesThreeExcludesTwo p) =
      model (fire (enable-essencesThreeExcludesTwo (least p)))
    least (rule-hypostasesOneExcludesTwo p) =
      model (fire (enable-hypostasesOneExcludesTwo (least p)))
    least (rule-hypostasesOneExcludesThree p) =
      model (fire (enable-hypostasesOneExcludesThree (least p)))
    least (rule-hypostasesTwoExcludesOne p) =
      model (fire (enable-hypostasesTwoExcludesOne (least p)))
    least (rule-hypostasesTwoExcludesThree p) =
      model (fire (enable-hypostasesTwoExcludesThree (least p)))
    least (rule-hypostasesThreeExcludesOne p) =
      model (fire (enable-hypostasesThreeExcludesOne (least p)))
    least (rule-hypostasesThreeExcludesTwo p) =
      model (fire (enable-hypostasesThreeExcludesTwo (least p)))
    least (rule-subjectsOneExcludesTwo p) =
      model (fire (enable-subjectsOneExcludesTwo (least p)))
    least (rule-subjectsOneExcludesThree p) =
      model (fire (enable-subjectsOneExcludesThree (least p)))
    least (rule-subjectsTwoExcludesOne p) =
      model (fire (enable-subjectsTwoExcludesOne (least p)))
    least (rule-subjectsTwoExcludesThree p) =
      model (fire (enable-subjectsTwoExcludesThree (least p)))
    least (rule-subjectsThreeExcludesOne p) =
      model (fire (enable-subjectsThreeExcludesOne (least p)))
    least (rule-subjectsThreeExcludesTwo p) =
      model (fire (enable-subjectsThreeExcludesTwo (least p)))
    least (rule-naturesOneExcludesTwo p) =
      model (fire (enable-naturesOneExcludesTwo (least p)))
    least (rule-naturesOneExcludesThree p) =
      model (fire (enable-naturesOneExcludesThree (least p)))
    least (rule-naturesTwoExcludesOne p) =
      model (fire (enable-naturesTwoExcludesOne (least p)))
    least (rule-naturesTwoExcludesThree p) =
      model (fire (enable-naturesTwoExcludesThree (least p)))
    least (rule-naturesThreeExcludesOne p) =
      model (fire (enable-naturesThreeExcludesOne (least p)))
    least (rule-naturesThreeExcludesTwo p) =
      model (fire (enable-naturesThreeExcludesTwo (least p)))
    least (rule-naturalwillsOneExcludesTwo p) =
      model (fire (enable-naturalwillsOneExcludesTwo (least p)))
    least (rule-naturalwillsOneExcludesThree p) =
      model (fire (enable-naturalwillsOneExcludesThree (least p)))
    least (rule-naturalwillsTwoExcludesOne p) =
      model (fire (enable-naturalwillsTwoExcludesOne (least p)))
    least (rule-naturalwillsTwoExcludesThree p) =
      model (fire (enable-naturalwillsTwoExcludesThree (least p)))
    least (rule-naturalwillsThreeExcludesOne p) =
      model (fire (enable-naturalwillsThreeExcludesOne (least p)))
    least (rule-naturalwillsThreeExcludesTwo p) =
      model (fire (enable-naturalwillsThreeExcludesTwo (least p)))
    least (rule-personalwillsOneExcludesTwo p) =
      model (fire (enable-personalwillsOneExcludesTwo (least p)))
    least (rule-personalwillsOneExcludesThree p) =
      model (fire (enable-personalwillsOneExcludesThree (least p)))
    least (rule-personalwillsTwoExcludesOne p) =
      model (fire (enable-personalwillsTwoExcludesOne (least p)))
    least (rule-personalwillsTwoExcludesThree p) =
      model (fire (enable-personalwillsTwoExcludesThree (least p)))
    least (rule-personalwillsThreeExcludesOne p) =
      model (fire (enable-personalwillsThreeExcludesOne (least p)))
    least (rule-personalwillsThreeExcludesTwo p) =
      model (fire (enable-personalwillsThreeExcludesTwo (least p)))
    least (rule-operationsOneExcludesTwo p) =
      model (fire (enable-operationsOneExcludesTwo (least p)))
    least (rule-operationsOneExcludesThree p) =
      model (fire (enable-operationsOneExcludesThree (least p)))
    least (rule-operationsTwoExcludesOne p) =
      model (fire (enable-operationsTwoExcludesOne (least p)))
    least (rule-operationsTwoExcludesThree p) =
      model (fire (enable-operationsTwoExcludesThree (least p)))
    least (rule-operationsThreeExcludesOne p) =
      model (fire (enable-operationsThreeExcludesOne (least p)))
    least (rule-operationsThreeExcludesTwo p) =
      model (fire (enable-operationsThreeExcludesTwo (least p)))
    least (rule-principlesOneExcludesTwo p) =
      model (fire (enable-principlesOneExcludesTwo (least p)))
    least (rule-principlesOneExcludesThree p) =
      model (fire (enable-principlesOneExcludesThree (least p)))
    least (rule-principlesTwoExcludesOne p) =
      model (fire (enable-principlesTwoExcludesOne (least p)))
    least (rule-principlesTwoExcludesThree p) =
      model (fire (enable-principlesTwoExcludesThree (least p)))
    least (rule-principlesThreeExcludesOne p) =
      model (fire (enable-principlesThreeExcludesOne (least p)))
    least (rule-principlesThreeExcludesTwo p) =
      model (fire (enable-principlesThreeExcludesTwo (least p)))

  sound : ∀ {Γ s} → Derive Γ s → Entails Γ s
  sound p V model = least model p

  read-fact : ∀ {Γ : Grant → Set} {g s} → Γ g → Fact g s → Derive Γ s
  read-fact g fact-given = given g
  read-fact g fact-from-325-1 = from-325-1 g
  read-fact g fact-from-325-2 = from-325-2 g
  read-fact g fact-from-325-3 = from-325-3 g
  read-fact g fact-from-325-4 = from-325-4 g
  read-fact g fact-from-325-5 = from-325-5 g
  read-fact g fact-from-Arius-1 = from-Arius-1 g
  read-fact g fact-from-Arius-2 = from-Arius-2 g
  read-fact g fact-from-Arius-3 = from-Arius-3 g
  read-fact g fact-from-362-1 = from-362-1 g
  read-fact g fact-from-362-2 = from-362-2 g
  read-fact g fact-from-362-3 = from-362-3 g
  read-fact g fact-from-Tert25-1 = from-Tert25-1 g
  read-fact g fact-from-381-1 = from-381-1 g
  read-fact g fact-from-381-2 = from-381-2 g
  read-fact g fact-from-381-3 = from-381-3 g
  read-fact g fact-from-381-4 = from-381-4 g
  read-fact g fact-from-381-5 = from-381-5 g
  read-fact g fact-from-381-6 = from-381-6 g
  read-fact g fact-from-381-7 = from-381-7 g
  read-fact g fact-from-382-1 = from-382-1 g
  read-fact g fact-from-382-2 = from-382-2 g
  read-fact g fact-from-382-3 = from-382-3 g
  read-fact g fact-from-382-4 = from-382-4 g
  read-fact g fact-from-382-5 = from-382-5 g
  read-fact g fact-from-382-6 = from-382-6 g
  read-fact g fact-from-431-1 = from-431-1 g
  read-fact g fact-from-431-2 = from-431-2 g
  read-fact g fact-from-431-3 = from-431-3 g
  read-fact g fact-from-431-4 = from-431-4 g
  read-fact g fact-from-431-5 = from-431-5 g
  read-fact g fact-from-431-6 = from-431-6 g
  read-fact g fact-from-431-7 = from-431-7 g
  read-fact g fact-from-431-8 = from-431-8 g
  read-fact g fact-from-431-9 = from-431-9 g
  read-fact g fact-from-Nestorius-1 = from-Nestorius-1 g
  read-fact g fact-from-Nestorius-2 = from-Nestorius-2 g
  read-fact g fact-from-Nestorius-3 = from-Nestorius-3 g
  read-fact g fact-from-Nestorius-4 = from-Nestorius-4 g
  read-fact g fact-from-1994-1 = from-1994-1 g
  read-fact g fact-from-1994-2 = from-1994-2 g
  read-fact g fact-from-1994-3 = from-1994-3 g
  read-fact g fact-from-1994-4 = from-1994-4 g
  read-fact g fact-from-1994-5 = from-1994-5 g
  read-fact g fact-from-1994-6 = from-1994-6 g
  read-fact g fact-from-Cyril12-1 = from-Cyril12-1 g
  read-fact g fact-from-Cyril12-2 = from-Cyril12-2 g
  read-fact g fact-from-Leo28-1 = from-Leo28-1 g
  read-fact g fact-from-451-1 = from-451-1 g
  read-fact g fact-from-451-2 = from-451-2 g
  read-fact g fact-from-451-3 = from-451-3 g
  read-fact g fact-from-451-4 = from-451-4 g
  read-fact g fact-from-451-5 = from-451-5 g
  read-fact g fact-from-451-6 = from-451-6 g
  read-fact g fact-from-451-7 = from-451-7 g
  read-fact g fact-from-451-8 = from-451-8 g
  read-fact g fact-from-451-9 = from-451-9 g
  read-fact g fact-from-451-10 = from-451-10 g
  read-fact g fact-from-451-11 = from-451-11 g
  read-fact g fact-from-451-12 = from-451-12 g
  read-fact g fact-from-451-13 = from-451-13 g
  read-fact g fact-from-451-14 = from-451-14 g
  read-fact g fact-from-Vincent14-1 = from-Vincent14-1 g
  read-fact g fact-from-Vincent14-2 = from-Vincent14-2 g
  read-fact g fact-from-Vincent14-3 = from-Vincent14-3 g
  read-fact g fact-from-553-1 = from-553-1 g
  read-fact g fact-from-553-2 = from-553-2 g
  read-fact g fact-from-553-3 = from-553-3 g
  read-fact g fact-from-553-4 = from-553-4 g
  read-fact g fact-from-553-5 = from-553-5 g
  read-fact g fact-from-553-6 = from-553-6 g
  read-fact g fact-from-553-7 = from-553-7 g
  read-fact g fact-from-553-8 = from-553-8 g
  read-fact g fact-from-553-9 = from-553-9 g
  read-fact g fact-from-553-10 = from-553-10 g
  read-fact g fact-from-553-11 = from-553-11 g
  read-fact g fact-from-553-12 = from-553-12 g
  read-fact g fact-from-553-13 = from-553-13 g
  read-fact g fact-from-553-14 = from-553-14 g
  read-fact g fact-from-553-15 = from-553-15 g
  read-fact g fact-from-681-1 = from-681-1 g
  read-fact g fact-from-681-2 = from-681-2 g
  read-fact g fact-from-681-3 = from-681-3 g
  read-fact g fact-from-681-4 = from-681-4 g
  read-fact g fact-from-681-5 = from-681-5 g
  read-fact g fact-from-681-6 = from-681-6 g
  read-fact g fact-from-681-7 = from-681-7 g
  read-fact g fact-from-681-8 = from-681-8 g
  read-fact g fact-from-681-9 = from-681-9 g
  read-fact g fact-from-681-10 = from-681-10 g
  read-fact g fact-from-2014-1 = from-2014-1 g
  read-fact g fact-from-2014-2 = from-2014-2 g
  read-fact g fact-from-2014-3 = from-2014-3 g
  read-fact g fact-from-2014-4 = from-2014-4 g
  read-fact g fact-from-2014-5 = from-2014-5 g
  read-fact g fact-from-2014-6 = from-2014-6 g
  read-fact g fact-from-2014-7 = from-2014-7 g
  read-fact g fact-from-2014-8 = from-2014-8 g
  read-fact g fact-from-787-1 = from-787-1 g
  read-fact g fact-from-787-2 = from-787-2 g
  read-fact g fact-from-787-3 = from-787-3 g
  read-fact g fact-from-787-4 = from-787-4 g
  read-fact g fact-from-1439-1 = from-1439-1 g
  read-fact g fact-from-1439-2 = from-1439-2 g
  read-fact g fact-from-Gregory101-1 = from-Gregory101-1 g
  read-fact g fact-from-Gregory101-2 = from-Gregory101-2 g
  read-fact g fact-from-Gregory101-3 = from-Gregory101-3 g
  read-fact g fact-from-Gregory101-4 = from-Gregory101-4 g
  read-fact g fact-from-Gregory101-5 = from-Gregory101-5 g
  read-fact g fact-from-John1526-1 = from-John1526-1 g
  read-fact g fact-from-Quicumque-1 = from-Quicumque-1 g
  read-fact g fact-from-Quicumque-2 = from-Quicumque-2 g
  read-fact g fact-from-Quicumque-3 = from-Quicumque-3 g
  read-fact g fact-from-Augustine5-1 = from-Augustine5-1 g
  read-fact g fact-from-Augustine5-2 = from-Augustine5-2 g

  canonical : ∀ {Γ} → Model Γ (Derive Γ)
  canonical (grant g fact) = read-fact g fact
  canonical (fire (enable-healing p q)) = rule-healing p q
  canonical (fire (enable-birth p q)) = rule-birth p q
  canonical (fire (enable-passion p q)) = rule-passion p q
  canonical (fire (enable-cross p)) = rule-cross p
  canonical (fire (enable-united p q r)) = rule-united p q r
  canonical (fire (enable-title p q)) = rule-title p q
  canonical (fire (enable-jointfather p)) = rule-jointfather p
  canonical (fire (enable-jointson p)) = rule-jointson p
  canonical (fire (enable-jointnotsole p)) = rule-jointnotsole p
  canonical (fire (enable-solefather p)) = rule-solefather p
  canonical (fire (enable-solenotson p)) = rule-solenotson p
  canonical (fire (enable-solejoint p)) = rule-solejoint p
  canonical (fire (enable-honour p q)) = rule-honour p q
  canonical (fire (enable-essencesOneExcludesTwo p)) = rule-essencesOneExcludesTwo p
  canonical (fire (enable-essencesOneExcludesThree p)) = rule-essencesOneExcludesThree p
  canonical (fire (enable-essencesTwoExcludesOne p)) = rule-essencesTwoExcludesOne p
  canonical (fire (enable-essencesTwoExcludesThree p)) = rule-essencesTwoExcludesThree p
  canonical (fire (enable-essencesThreeExcludesOne p)) = rule-essencesThreeExcludesOne p
  canonical (fire (enable-essencesThreeExcludesTwo p)) = rule-essencesThreeExcludesTwo p
  canonical (fire (enable-hypostasesOneExcludesTwo p)) = rule-hypostasesOneExcludesTwo p
  canonical (fire (enable-hypostasesOneExcludesThree p)) = rule-hypostasesOneExcludesThree p
  canonical (fire (enable-hypostasesTwoExcludesOne p)) = rule-hypostasesTwoExcludesOne p
  canonical (fire (enable-hypostasesTwoExcludesThree p)) = rule-hypostasesTwoExcludesThree p
  canonical (fire (enable-hypostasesThreeExcludesOne p)) = rule-hypostasesThreeExcludesOne p
  canonical (fire (enable-hypostasesThreeExcludesTwo p)) = rule-hypostasesThreeExcludesTwo p
  canonical (fire (enable-subjectsOneExcludesTwo p)) = rule-subjectsOneExcludesTwo p
  canonical (fire (enable-subjectsOneExcludesThree p)) = rule-subjectsOneExcludesThree p
  canonical (fire (enable-subjectsTwoExcludesOne p)) = rule-subjectsTwoExcludesOne p
  canonical (fire (enable-subjectsTwoExcludesThree p)) = rule-subjectsTwoExcludesThree p
  canonical (fire (enable-subjectsThreeExcludesOne p)) = rule-subjectsThreeExcludesOne p
  canonical (fire (enable-subjectsThreeExcludesTwo p)) = rule-subjectsThreeExcludesTwo p
  canonical (fire (enable-naturesOneExcludesTwo p)) = rule-naturesOneExcludesTwo p
  canonical (fire (enable-naturesOneExcludesThree p)) = rule-naturesOneExcludesThree p
  canonical (fire (enable-naturesTwoExcludesOne p)) = rule-naturesTwoExcludesOne p
  canonical (fire (enable-naturesTwoExcludesThree p)) = rule-naturesTwoExcludesThree p
  canonical (fire (enable-naturesThreeExcludesOne p)) = rule-naturesThreeExcludesOne p
  canonical (fire (enable-naturesThreeExcludesTwo p)) = rule-naturesThreeExcludesTwo p
  canonical (fire (enable-naturalwillsOneExcludesTwo p)) = rule-naturalwillsOneExcludesTwo p
  canonical (fire (enable-naturalwillsOneExcludesThree p)) = rule-naturalwillsOneExcludesThree p
  canonical (fire (enable-naturalwillsTwoExcludesOne p)) = rule-naturalwillsTwoExcludesOne p
  canonical (fire (enable-naturalwillsTwoExcludesThree p)) = rule-naturalwillsTwoExcludesThree p
  canonical (fire (enable-naturalwillsThreeExcludesOne p)) = rule-naturalwillsThreeExcludesOne p
  canonical (fire (enable-naturalwillsThreeExcludesTwo p)) = rule-naturalwillsThreeExcludesTwo p
  canonical (fire (enable-personalwillsOneExcludesTwo p)) = rule-personalwillsOneExcludesTwo p
  canonical (fire (enable-personalwillsOneExcludesThree p)) = rule-personalwillsOneExcludesThree p
  canonical (fire (enable-personalwillsTwoExcludesOne p)) = rule-personalwillsTwoExcludesOne p
  canonical (fire (enable-personalwillsTwoExcludesThree p)) = rule-personalwillsTwoExcludesThree p
  canonical (fire (enable-personalwillsThreeExcludesOne p)) = rule-personalwillsThreeExcludesOne p
  canonical (fire (enable-personalwillsThreeExcludesTwo p)) = rule-personalwillsThreeExcludesTwo p
  canonical (fire (enable-operationsOneExcludesTwo p)) = rule-operationsOneExcludesTwo p
  canonical (fire (enable-operationsOneExcludesThree p)) = rule-operationsOneExcludesThree p
  canonical (fire (enable-operationsTwoExcludesOne p)) = rule-operationsTwoExcludesOne p
  canonical (fire (enable-operationsTwoExcludesThree p)) = rule-operationsTwoExcludesThree p
  canonical (fire (enable-operationsThreeExcludesOne p)) = rule-operationsThreeExcludesOne p
  canonical (fire (enable-operationsThreeExcludesTwo p)) = rule-operationsThreeExcludesTwo p
  canonical (fire (enable-principlesOneExcludesTwo p)) = rule-principlesOneExcludesTwo p
  canonical (fire (enable-principlesOneExcludesThree p)) = rule-principlesOneExcludesThree p
  canonical (fire (enable-principlesTwoExcludesOne p)) = rule-principlesTwoExcludesOne p
  canonical (fire (enable-principlesTwoExcludesThree p)) = rule-principlesTwoExcludesThree p
  canonical (fire (enable-principlesThreeExcludesOne p)) = rule-principlesThreeExcludesOne p
  canonical (fire (enable-principlesThreeExcludesTwo p)) = rule-principlesThreeExcludesTwo p

  complete : ∀ {Γ s} → Entails Γ s → Derive Γ s
  complete {Γ} holds = holds (Derive Γ) canonical

  -- A change of context affects only the grant branch of Step.
  Restriction : (Grant → Set) → (Grant → Set) → Set₁
  Restriction Γ Δ = ∀ {V} → Model Δ V → Model Γ V

  restrict : ∀ {Γ Δ} → Transport Γ Δ → Restriction Γ Δ
  restrict move model (grant g fact) = least model (move (read-fact g fact))
  restrict move model (fire r) = model (fire r)

  preserve : ∀ {Γ Δ} → Restriction Γ Δ → Transport Γ Δ
  preserve back = least (back canonical)

  weaken : ∀ {Γ Δ} → Inclusion Γ Δ → Restriction Γ Δ
  weaken lift model (grant g fact) = model (grant (lift g) fact)
  weaken lift model (fire r) = model (fire r)

transport : ∀ {Γ Δ} → Inclusion Γ Δ → Transport Γ Δ
transport lift = Semantics.preserve (Semantics.weaken lift)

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

-- Different books, the same models, even for signs outside the example.
module Letters where
  open Semantics
  open VerdictMeet.Passion using (Leo; Cyril; letter28; anathema12)

  leo-model : Restriction Leo Cyril
  leo-model m (grant letter28 fact-from-Leo28-1) =
    m (grant anathema12 fact-from-Cyril12-2)
  leo-model m (fire r) = m (fire r)

  cyril-model : Restriction Cyril Leo
  cyril-model m (grant anathema12 fact-from-Cyril12-1) =
    m (fire (enable-cross (m (grant letter28 fact-from-Leo28-1))))
  cyril-model m (grant anathema12 fact-from-Cyril12-2) =
    m (grant letter28 fact-from-Leo28-1)
  cyril-model m (fire r) = m (fire r)

  replace-book : Transport Cyril Leo
  replace-book = preserve cyril-model

  different-keys : Inclusion Cyril Leo → ⊥
  different-keys lift with lift anathema12
  ... | ()

  changed-proof : replace-book (from-Cyril12-1 anathema12) ≡
                  rule-cross (from-Leo28-1 letter28)
  changed-proof = refl

module ChallengedLeo where
  open Semantics
  open VerdictMeet.Passion using (Leo; Challenged; question; challenge; inferred; retain)
  open import Base using (fst; snd)

  Γ = Challenged Leo
  divine = affirm (p-suffered t-word t-divine)

  Consistent : Valuation → Set
  Consistent V = ∀ {p} → V (affirm p) → V (deny p) → ⊥

  conflict : Status Γ question both
  conflict = challenge inferred

  no-consistent-model : ∀ {V} → Model Γ V → Consistent V → ⊥
  no-consistent-model model consistent =
    consistent (least model (fst conflict)) (least model (snd conflict))

  vacuous : ∀ {s} (V : Valuation) → Model Γ V → Consistent V → V s
  vacuous V model consistent = ⊥-elim (no-consistent-model model consistent)

  -- The least model still leaves both divine signs out.
  unrelated : Status Γ divine unsettled
  unrelated = (λ { (given (retain ())) }) , absent
    where
    absent : Derive Γ (opposite divine) → ⊥
    absent (given (retain ()))
    absent (from-431-8 (retain ()))
    absent (from-Nestorius-2 (retain ()))
    absent (from-451-1 (retain ()))
    absent (from-Gregory101-4 (retain ()))

  not-entailed : Entails Γ divine → ⊥
  not-entailed holds = fst unrelated (complete holds)

module VisibleExtension where
  open import Base using (fst; snd)
  open StatusLaws.GrantEquivalence using (Maps; recoverMaps; sameVerdict)
  open VerdictMeet using (_↔_)

  -- The order only needs to hold at the observed question.
  forward : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
            Status Γ s v → Status Δ s w → v ⊑ w → Maps Γ Δ s
  forward {Γ} {Δ} s v w a b (include pos neg) =
    send s v w a b pos ,
    send (opposite s) (swap v) (swap w)
         (status-opposite s v a) (status-opposite s w b) neg
    where
    send : ∀ t x y → Status Γ t x → Status Δ t y →
           (Positive x → Positive y) → Derive Γ t → Derive Δ t
    send t x y old new f p = witness y new (f (classify x old p))

  equal-iff-reflected : ∀ {Γ Δ} (s : Signed) (v w : Verdict) →
                        Status Γ s v → Status Δ s w → v ⊑ w →
                        (v ≡ w) ↔ Maps Δ Γ s
  equal-iff-reflected s v w a b le =
    (λ { refl → recoverMaps v b a }) ,
    (λ back → sameVerdict v w (forward s v w a b le) back a b)

  open StatusLaws.GrantEquivalence.Event

  data WithLeo : Grant → Set where
    retain : ∀ {g} → Concession g → WithLeo g
    letter : WithLeo (book d-Leo28)

  strict : Inclusion WithLeo Concession → ⊥
  strict back = different (back letter)

  still : Status WithLeo suffering supported
  still = rule-cross (from-Leo28-1 letter) , λ { (given (retain ())) }

  now : Status WithLeo crucifixion supported
  now = from-Leo28-1 letter , λ { (given (retain ())) }

  unchanged : ∀ w → Status WithLeo suffering w → supported ≡ w
  unchanged w answer =
    snd (equal-iff-reflected suffering supported w direct answer
      (status-monotone-inclusion suffering supported w retain direct answer))
      ((λ _ → given event) , λ q → ⊥-elim (snd still q))

  changed : Maps WithLeo Concession crucifixion → ⊥
  changed back = fst missing (fst back (fst now))
