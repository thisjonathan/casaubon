{-# OPTIONS --safe --without-K #-}
module Origins where

open import Base
open import Patterns
open import Trinity

-- The most basic obstruction appears before any theology enters.
-- Mapping the people in a source preserves its constructor.
split : {P Q : Set} → Source (P × Q) → Source P × Source Q
split s = lift fst s , lift snd s

noMixedTerm : {P Q : Set} (x : P) (y z : Q) (s : Source (P × Q)) →
              split s ≢ (single x , joint y z)
noMixedTerm x y z (single p) ()
noMixedTerm x y z (joint p q) ()

-- A two-sort relational view. In each input every source has a shape.
-- We retain the constructor graphs. We do not demand exhaustiveness of
-- these graphs in the COMPARISON model.
data Sorts : Set where person principle : Sorts
data Symbols : Set where isSingle isJoint begets proceedsTo : Symbols
data Two : Set where left right : Two

ports : Symbols → Set
ports isJoint = Three
ports _ = Two

at : (r : Symbols) → ports r → Sorts
at isSingle left = person
at isSingle right = principle
at isJoint a = person
at isJoint b = person
at isJoint c = principle
at begets left = principle
at begets right = person
at proceedsTo left = principle
at proceedsTo right = person

Σ₀ : Signature
Σ₀ = record { Sort = Sorts ; Name = Three ; kind = λ _ → person
            ; Rel = Symbols ; Port = ports ; sortAt = at }

view : Reading → Model Σ₀
D (view d) person = Three
D (view d) principle = Source Three
val (view d) n = n
Fact (view d) isSingle t = single (t left) ≡ t right
Fact (view d) isJoint t = joint (t a) (t b) ≡ t c
Fact (view d) begets t = Table d generation (t left) (t right)
Fact (view d) proceedsTo t = Table d procession (t left) (t right)

both : Model Σ₀
both = view sole ⊗ view jointPrinciple

input : (M : Model Σ₀) → D M principle → (i : Two) → D M (at proceedsTo i)
input M s left = s
input M s right = val M c

ToSpirit : (M : Model Σ₀) → D M principle → Set
ToSpirit M s = Fact M proceedsTo (input M s)

mixed : D both principle
mixed = single a , joint a b

common : ToSpirit both mixed
common = proceeds , together

-- The only common witness cannot be uniformly constructed from persons.
onlyMixed : (s : D both principle) → ToSpirit both s → s ≡ mixed
onlyMixed _ (proceeds , together) = refl

noUniform : (s : Source (D both person)) → ToSpirit both (split s) → ⊥
noUniform s h = noMixedTerm a a b s (onlyMixed (split s) h)

-- The obstruction persists for any candidate common system, even
-- one with many more people. It needs a procession witness, and each
-- projection is required to act on sources by mapping the people in them.
noCommonSource : {P : Set} (f g : P → Three) (s : Source P) →
                 Table sole procession (lift f s) c →
                 Table jointPrinciple procession (lift g s) c → ⊥
noCommonSource f g (single x) _ ()
noCommonSource f g (joint x y) () _

-- Exact image of split, including sources with repeated participants.
data Shape : Set where unary binary : Shape

shape : {P : Set} → Source P → Shape
shape (single _) = unary
shape (joint _ _) = binary

splitShape : {P Q : Set} (s : Source (P × Q)) →
             shape (fst (split s)) ≡ shape (snd (split s))
splitShape (single p) = refl
splitShape (joint p q) = refl

record Preimage {P Q : Set} (x : Source P) (y : Source Q) : Set where
  constructor preimage
  field
    term : Source (P × Q)
    projects : split term ≡ (x , y)

rebuild : {P Q : Set} (x : Source P) (y : Source Q) →
          shape x ≡ shape y → Preimage x y
rebuild (single x) (single y) _ = preimage (single (x , y)) refl
rebuild (joint x x′) (joint y y′) _ = preimage (joint (x , y) (x′ , y′)) refl
rebuild (single _) (joint _ _) ()
rebuild (joint _ _) (single _) ()

-- Expose both coordinates of each slot before eliminating the equality.
splitInjective : {P Q : Set} (s t : Source (P × Q)) →
                 split s ≡ split t → s ≡ t
splitInjective (single (x , y)) (single (u , v)) refl = refl
splitInjective (single _) (joint _ _) ()
splitInjective (joint _ _) (single _) ()
splitInjective (joint (x , y) (x′ , y′)) (joint (u , v) (u′ , v′)) refl = refl

preimageTermUnique : {P Q : Set} {x : Source P} {y : Source Q}
                     (u v : Preimage x y) → Preimage.term u ≡ Preimage.term v
preimageTermUnique u v =
  splitInjective (Preimage.term u) (Preimage.term v)
    (trans (Preimage.projects u) (sym (Preimage.projects v)))

-- Each projection recovers its own constructor and ordered participants.
mixedLeft : run (π₁ {A = view sole} {B = view jointPrinciple}) principle mixed ≡ single a
mixedLeft = refl

mixedRight : run (π₂ {A = view sole} {B = view jointPrinciple}) principle mixed ≡ joint a b
mixedRight = refl

-- Either constructor graph would give a single term over paired people.
noSingleRow : (t : (i : Two) → D both (at isSingle i)) →
              Fact both isSingle t → t right ≢ mixed
noSingleRow t (p , q) eq =
  noMixedTerm a a b (single (t left)) (trans (pair≡ p q) eq)

noJointRow : (t : (i : Three) → D both (at isJoint i)) →
             Fact both isJoint t → t c ≢ mixed
noJointRow t (p , q) eq =
  noMixedTerm a a b (joint (t a) (t b)) (trans (pair≡ p q) eq)

module ThreeViews where
  private
    variable
      P Q R : Set

  split₃ : Source (P × Q × R) → Source P × Source Q × Source R
  split₃ s = lift fst s , lift (λ p → fst (snd p)) s , lift (λ p → snd (snd p)) s

  record Preimage₃ {P Q R : Set} (x : Source P) (y : Source Q) (z : Source R) : Set where
    constructor witness
    field
      term : Source (P × Q × R)
      projects : split₃ term ≡ (x , y , z)

  SameShape : Source P → Source Q → Source R → Set
  SameShape x y z = (shape x ≡ shape y) × (shape y ≡ shape z)

  necessary : {x : Source P} {y : Source Q} {z : Source R} →
              Preimage₃ x y z → SameShape x y z
  necessary (witness (single p) refl) = refl , refl
  necessary (witness (joint p q) refl) = refl , refl

  rebuild₃ : (x : Source P) (y : Source Q) (z : Source R) →
             SameShape x y z → Preimage₃ x y z
  rebuild₃ (single x) (single y) (single z) _ = witness (single (x , y , z)) refl
  rebuild₃ (joint x u) (joint y v) (joint z w) _ =
    witness (joint (x , y , z) (u , v , w)) refl
  rebuild₃ (single _) (joint _ _) _ (() , _)
  rebuild₃ (joint _ _) (single _) _ (() , _)
  rebuild₃ (single _) (single _) (joint _ _) (_ , ())
  rebuild₃ (joint _ _) (joint _ _) (single _) (_ , ())

  split₃Injective : (s t : Source (P × Q × R)) → split₃ s ≡ split₃ t → s ≡ t
  split₃Injective (single (x , y , z)) (single (u , v , w)) refl = refl
  split₃Injective (single _) (joint _ _) ()
  split₃Injective (joint _ _) (single _) ()
  split₃Injective (joint (x , y , z) (x′ , y′ , z′))
                  (joint (u , v , w) (u′ , v′ , w′)) refl = refl

  preimage₃TermUnique : {x : Source P} {y : Source Q} {z : Source R}
                        (u v : Preimage₃ x y z) → Preimage₃.term u ≡ Preimage₃.term v
  preimage₃TermUnique u v =
    split₃Injective (Preimage₃.term u) (Preimage₃.term v)
      (trans (Preimage₃.projects u) (sym (Preimage₃.projects v)))

  -- Repeat sole to keep the first pair compatible.
  firstPair : Preimage (single a) (single a)
  firstPair = preimage (single (a , a)) refl

  comparison : Model Σ₀
  comparison = view sole ⊗ view sole ⊗ view jointPrinciple

  processionWitness : ToSpirit comparison (single a , single a , joint a b)
  processionWitness = proceeds , proceeds , together

  thirdObstruction : Preimage₃ (single a) (single a) (joint a b) → ⊥
  thirdObstruction u with snd (necessary u)
  ... | ()

  noUniform₃ : (s : Source (D comparison person)) → ToSpirit comparison (split₃ s) → ⊥
  noUniform₃ s h = thirdObstruction (witness s (forced _ h))
    where
      forced : (t : D comparison principle) → ToSpirit comparison t →
               t ≡ (single a , single a , joint a b)
      forced _ (proceeds , proceeds , together) = refl

-- Only the comparison forgets order. Source and the tables stay ordered.
module UnorderedJoints where
  import Comparisons
  open Comparisons.Disjunction using (Either; inL; inR)

  reverse : {P : Set} → Source P → Source P
  reverse (single x) = single x
  reverse (joint x u) = joint u x

  Matches : {P : Set} → Source P → Source P → Set
  Matches s t = Either (s ≡ t) (reverse s ≡ t)

  module Fibre {P Q : Set} (x u : P) (y v : Q) where
    aligned crossed : Source (P × Q)
    aligned = joint (x , y) (u , v)
    crossed = joint (x , v) (u , y)

    Fits : Source (P × Q) → Set
    Fits t = Matches (joint x u) (fst (split t)) × Matches (joint y v) (snd (split t))

    alignedFits : Fits aligned
    alignedFits = inL refl , inL refl

    crossedFits : Fits crossed
    crossedFits = inL refl , inR refl

    Unique : Set
    Unique = (t : Source (P × Q)) → Fits t → Matches aligned t

    Repetition : Set
    Repetition = Either (x ≡ u) (y ≡ v)

    private
      first : {A : Set} → Source A → A
      first (single p) = p
      first (joint p _) = p

    necessary : Unique → Repetition
    necessary uniqueFit with uniqueFit crossed crossedFits
    ... | inL eq = inR (cong (λ s → snd (first s)) eq)
    ... | inR eq = inL (sym (cong (λ s → fst (first s)) eq))

    -- A repeated coordinate can take the orientation of the other one.
    sufficient : Repetition → Unique
    sufficient _ t (inL p , inL q) = inL (splitInjective aligned t (pair≡ p q))
    sufficient _ t (inR p , inR q) = inR (splitInjective (reverse aligned) t (pair≡ p q))
    sufficient (inL e) t (inR p , inL q) rewrite e = inL (splitInjective _ t (pair≡ p q))
    sufficient (inR e) t (inR p , inL q) rewrite e = inR (splitInjective _ t (pair≡ p q))
    sufficient (inL e) t (inL p , inR q) rewrite e = inR (splitInjective _ t (pair≡ p q))
    sufficient (inR e) t (inL p , inR q) rewrite e = inL (splitInjective _ t (pair≡ p q))

  module Minimal where
    open Fibre left right left right

    obstruction : Fits aligned × Fits crossed × (Matches aligned crossed → ⊥)
    obstruction = alignedFits , crossedFits , λ { (inL ()) ; (inR ()) }

-- A report consists of two columns, read together in either row order.
module UnorderedTriangle where
  import Comparisons
  open Comparisons.Disjunction using (Either; inL; inR)
  open UnorderedJoints using (Matches; reverse)

  Col : Set → Set
  Col A = A × A

  private
    variable
      A P Q R : Set
      x x′ : Col P
      y y′ : Col Q
      z z′ : Col R

  swap : Col A → Col A
  swap (u , v) = v , u

  report : Col P → Col Q → Source (P × Q)
  report (u , v) (s , t) = joint (u , s) (v , t)

  -- In report order XY, XZ, YZ, the columns are (x,y), (x′,z), (y′,z′).
  record Reconstruction {P Q R : Set} (x : Col P) (y : Col Q) (z : Col R)
                        (x′ : Col P) (y′ : Col Q) (z′ : Col R) : Set where
    constructor build
    field
      term : Source (P × Q × R)
      xy : Matches (report x y) (lift (λ p → fst p , fst (snd p)) term)
      xz : Matches (report x′ z) (lift (λ p → fst p , snd (snd p)) term)
      yz : Matches (report y′ z′) (lift snd term)
  open Reconstruction

  -- Even parity on the three overlaps. Each swap is witnessed by equality,
  -- so a constant column supports either choice.
  data Compatible {P Q R : Set} (x : Col P) (y : Col Q) (z : Col R) :
                  Col P → Col Q → Col R → Set where
    none : Compatible x y z x y z
    flipXZ : Compatible x y z (swap x) y (swap z)
    flipYZ : Compatible x y z x (swap y) (swap z)
    flipBoth : Compatible x y z (swap x) (swap y) z

  necessary : Reconstruction x y z x′ y′ z′ → Compatible x y z x′ y′ z′
  necessary (build (single _) (inL ()) _ _)
  necessary (build (single _) (inR ()) _ _)
  necessary (build (joint _ _) (inL refl) (inL refl) (inL refl)) = none
  necessary (build (joint _ _) (inL refl) (inR refl) (inL refl)) = flipXZ
  necessary (build (joint _ _) (inL refl) (inL refl) (inR refl)) = flipYZ
  necessary (build (joint _ _) (inL refl) (inR refl) (inR refl)) = flipBoth
  necessary (build (joint _ _) (inR refl) (inR refl) (inR refl)) = none
  necessary (build (joint _ _) (inR refl) (inL refl) (inR refl)) = flipXZ
  necessary (build (joint _ _) (inR refl) (inR refl) (inL refl)) = flipYZ
  necessary (build (joint _ _) (inR refl) (inL refl) (inL refl)) = flipBoth

  rows : Col P → Col Q → Col R → Source (P × Q × R)
  rows (i , j) (k , l) (m , n) = joint (i , k , m) (j , l , n)

  sufficient : Compatible x y z x′ y′ z′ → Reconstruction x y z x′ y′ z′
  sufficient none = build (rows _ _ _) (inL refl) (inL refl) (inL refl)
  sufficient flipXZ = build (rows _ _ _) (inL refl) (inR refl) (inL refl)
  sufficient flipYZ = build (rows _ _ _) (inL refl) (inL refl) (inR refl)
  sufficient flipBoth = build (rows _ _ _) (inL refl) (inR refl) (inR refl)

  private
    commonOrder : {d s t : Source A} → Matches d s → Matches d t → Matches s t
    commonOrder (inL refl) q = q
    commonOrder (inR refl) (inR refl) = inL refl
    commonOrder {d = single _} (inR refl) (inL refl) = inR refl
    commonOrder {d = joint _ _} (inR refl) (inL refl) = inR refl

    -- Two reports agree on a direction. Keep just one copy of their overlap.
    open ThreeViews using (split₃Injective)

    module Majority {P Q R : Set} (a₁ a₂ b₁ b₂ : P × Q × R) where
      s t : Source (P × Q × R)
      s = joint a₁ a₂
      t = joint b₁ b₂

      choose : Matches (lift (λ p → fst p , fst (snd p)) s) (lift (λ p → fst p , fst (snd p)) t) →
               Matches (lift (λ p → fst p , snd (snd p)) s) (lift (λ p → fst p , snd (snd p)) t) →
               Matches (lift snd s) (lift snd t) → Matches s t
      choose (inL i) (inL j) _ = inL (split₃Injective s t
        (pair≡ (cong (lift fst) i) (pair≡ (cong (lift snd) i) (cong (lift snd) j))))
      choose (inR i) (inR j) _ = inR (split₃Injective (reverse s) t
        (pair≡ (cong (lift fst) i) (pair≡ (cong (lift snd) i) (cong (lift snd) j))))
      choose (inL i) _ (inL k) = inL (split₃Injective s t
        (pair≡ (cong (lift fst) i) (pair≡ (cong (lift fst) k) (cong (lift snd) k))))
      choose (inR i) _ (inR k) = inR (split₃Injective (reverse s) t
        (pair≡ (cong (lift fst) i) (pair≡ (cong (lift fst) k) (cong (lift snd) k))))
      choose _ (inL j) (inL k) = inL (split₃Injective s t
        (pair≡ (cong (lift fst) j) (pair≡ (cong (lift fst) k) (cong (lift snd) k))))
      choose _ (inR j) (inR k) = inR (split₃Injective (reverse s) t
        (pair≡ (cong (lift fst) j) (pair≡ (cong (lift fst) k) (cong (lift snd) k))))

  uniqueRows : (s t : Reconstruction x y z x′ y′ z′) → Matches (term s) (term t)
  uniqueRows (build (single _) (inL ()) _ _) _
  uniqueRows (build (single _) (inR ()) _ _) _
  uniqueRows _ (build (single _) (inL ()) _ _)
  uniqueRows _ (build (single _) (inR ()) _ _)
  uniqueRows (build (joint i j) p q r) (build (joint k l) u v w) =
    Majority.choose i j k l (commonOrder p u) (commonOrder q v) (commonOrder r w)

  Orient : Col A → Col A → Set
  Orient u v = Either (u ≡ v) (swap u ≡ v)

  Local : Col P → Col Q → Col R → Col P → Col Q → Col R → Set
  Local x y z x′ y′ z′ = Orient x x′ × Orient y y′ × Orient z z′

  Repeated : Col P → Col Q → Col R → Set
  Repeated x y z = Either (swap x ≡ x) (Either (swap y ≡ y) (swap z ≡ z))

  private
    -- At a repeated column either orientation can complete the other two.
    bothWays : {u v : Col A} → swap u ≡ u → Orient u v → (u ≡ v) × (swap u ≡ v)
    bothWays e (inL p) = p , trans e p
    bothWays e (inR p) = trans (sym e) p , p

    move : {i : Col P} {j : Col Q} {k : Col R} →
           Compatible x y z i j k → i ≡ x′ → j ≡ y′ → k ≡ z′ → Compatible x y z x′ y′ z′
    move h refl refl refl = h

  repeated : Local x y z x′ y′ z′ → Repeated x y z → Compatible x y z x′ y′ z′
  repeated (p , q , r) (inL e) with bothWays e p | q | r
  ... | i , _ | inL j | inL k = move none i j k
  ... | _ , i | inL j | inR k = move flipXZ i j k
  ... | _ , i | inR j | inL k = move flipBoth i j k
  ... | i , _ | inR j | inR k = move flipYZ i j k
  repeated (p , q , r) (inR (inL e)) with p | bothWays e q | r
  ... | inL i | j , _ | inL k = move none i j k
  ... | inL i | _ , j | inR k = move flipYZ i j k
  ... | inR i | _ , j | inL k = move flipBoth i j k
  ... | inR i | j , _ | inR k = move flipXZ i j k
  repeated (p , q , r) (inR (inR e)) with p | q | bothWays e r
  ... | inL i | inL j | k , _ = move none i j k
  ... | inL i | inR j | _ , k = move flipYZ i j k
  ... | inR i | inL j | _ , k = move flipXZ i j k
  ... | inR i | inR j | k , _ = move flipBoth i j k

  labels : Col Two
  labels = left , right

  obstruction : Local labels labels labels labels labels (swap labels) ×
                (Reconstruction labels labels labels labels labels (swap labels) → ⊥)
  obstruction = (inL refl , inL refl , inR refl) , λ h → impossible (necessary h)
    where
      impossible : Compatible labels labels labels labels labels (swap labels) → ⊥
      impossible ()

  control : Reconstruction labels labels labels labels labels labels
  control = sufficient none

module IndexedSources where
  import Fourfold
  import Comparisons
  open Comparisons.Disjunction using (Either; inL; inR)
  open Fourfold using (Exists) renaming (at to pack)
  open Fourfold.ProductEmpty using (WeakExcludedMiddle; ¬_)

  module _ {I : Set} {P : I → Set} (xs : (i : I) → Source (P i)) where
    Uniform : Set
    Uniform = Exists (λ k → (i : I) → shape (xs i) ≡ k)

    Pairwise : Set
    Pairwise = (i j : I) → shape (xs i) ≡ shape (xs j)

    Reconstruction : Set
    Reconstruction = Exists (λ (s : Source ((i : I) → P i)) →
                              (i : I) → lift (λ f → f i) s ≡ xs i)

    necessary : Reconstruction → Uniform
    necessary (pack (single _) eq) = pack unary (λ i → cong shape (sym (eq i)))
    necessary (pack (joint _ _) eq) = pack binary (λ i → cong shape (sym (eq i)))

    private
      slots : {A : Set} → Source A → A × A
      slots (single x) = x , x
      slots (joint x y) = x , y

      recoverSingle : {A : Set} (s : Source A) → shape s ≡ unary → single (fst (slots s)) ≡ s
      recoverSingle (single _) _ = refl
      recoverSingle (joint _ _) ()

      recoverJoint : {A : Set} (s : Source A) → shape s ≡ binary →
                     joint (fst (slots s)) (snd (slots s)) ≡ s
      recoverJoint (single _) ()
      recoverJoint (joint _ _) _ = refl

    reconstruct : Uniform → Reconstruction
    reconstruct (pack unary eq) =
      pack (single (λ i → fst (slots (xs i)))) (λ i → recoverSingle (xs i) (eq i))
    reconstruct (pack binary eq) =
      pack (joint (λ i → fst (slots (xs i))) (λ i → snd (slots (xs i))))
           (λ i → recoverJoint (xs i) (eq i))

    pairwise : Reconstruction → Pairwise
    pairwise r with necessary r
    ... | pack _ eq = λ i j → trans (eq i) (sym (eq j))

    fromIndex : I → Pairwise → Reconstruction
    fromIndex j agree = reconstruct (pack (shape (xs j)) (λ i → agree i j))

    emptyChoices : ¬ I → (k : Shape) →
                   Exists (λ (r : Reconstruction) → shape (Exists.witness r) ≡ k)
    emptyChoices empty unary = pack (reconstruct (pack unary (λ i → ⊥-elim (empty i)))) refl
    emptyChoices empty binary = pack (reconstruct (pack binary (λ i → ⊥-elim (empty i)))) refl

  -- With no information about I, what would a general procedure cost?
  FromPairs : Set₁
  FromPairs = {I : Set} {P : I → Set} (xs : (i : I) → Source (P i)) →
              Pairwise xs → Reconstruction xs

  private
    distinct : binary ≢ unary
    distinct ()

    mustBeBinary : (k : Shape) → k ≢ unary → k ≡ binary
    mustBeBinary unary n = ⊥-elim (n refl)
    mustBeBinary binary _ = refl

    mustBeUnary : (k : Shape) → k ≢ binary → k ≡ unary
    mustBeUnary binary n = ⊥-elim (n refl)
    mustBeUnary unary _ = refl

  fromWeakEM : WeakExcludedMiddle → FromPairs
  fromWeakEM wem xs agree with wem (Exists (λ i → shape (xs i) ≡ unary))
  ... | inL none = reconstruct xs (pack binary λ i →
      mustBeBinary (shape (xs i)) (λ eq → none (pack i eq)))
  ... | inR nn = reconstruct xs (pack unary λ i →
      mustBeUnary (shape (xs i)) λ eq →
        nn (λ { (pack j u) → distinct (trans (sym eq) (trans (agree i j) u)) }))

  private
    module OppositeReports (A : Set) where
      report : Either A (¬ A) → Source ⊤
      report (inL _) = single tt
      report (inR _) = joint tt tt

      agree : Pairwise report
      agree (inL _) (inL _) = refl
      agree (inR _) (inR _) = refl
      agree (inL p) (inR n) = ⊥-elim (n p)
      agree (inR n) (inL p) = ⊥-elim (n p)

  toWeakEM : FromPairs → WeakExcludedMiddle
  toWeakEM choose A with necessary (OppositeReports.report A)
                          (choose (OppositeReports.report A) (OppositeReports.agree A))
  ... | pack unary eq = inR (λ n → distinct (eq (inR n)))
  ... | pack binary eq = inL (λ p → distinct (sym (eq (inL p))))
