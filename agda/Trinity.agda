{-# OPTIONS --safe --without-K #-}
module Trinity where

open import Base

-- In this module a, b and c name Father, Son and Spirit, respectively.
-- Source first throughout. A joint source is one argument, not two facts.
data Source (P : Set) : Set where
  single : P → Source P
  joint  : P → P → Source P

lift : {P Q : Set} → (P → Q) → Source P → Source Q
lift f (single p)  = single (f p)
lift f (joint p q) = joint (f p) (f q)

data Kind : Set where generation procession making : Kind

-- The weak signature permits names to coincide and essences to differ.
record Tri : Set₁ where
  field
    Ousia Person : Set
    essence      : Person → Ousia
    who          : Three → Person
    Origin       : Kind → Source Person → Person → Set
    Eternal      : Person → Set
open Tri public

-- The total space and the family of its fibres carry the same information.
record Over (T : Tri) (o : Ousia T) : Set where
  constructor over
  field
    person : Person T
    liesOver : essence T person ≡ o

-- Two possible closed tables, for a deliberately small formal experiment.
-- Neither table is a claim that a creed excludes all further predicates.
data Reading : Set where sole jointPrinciple : Reading

data Table : Reading → Kind → Source Three → Three → Set where
  begotten  : ∀ {d} → Table d generation (single a) b
  proceeds  : Table sole procession (single a) c
  together  : Table jointPrinciple procession (joint a b) c

record Profile (d : Reading) (T : Tri) : Set where
  field
    one       : (o : Ousia T) → o ≡ essence T (who T a)
    index     : Person T → Three
    covers    : (p : Person T) → who T (index p) ≡ p
    separates : (i : Three) → index (who T i) ≡ i
    eternal   : (p : Person T) → Eternal T p
    admits    : ∀ {k s i} → Table d k s i →
                Origin T k (lift (who T) s) (who T i)
    only      : ∀ {k s i} → Origin T k (lift (who T) s) (who T i) →
                Table d k s i

  inOneFibre : Three → Over T (essence T (who T a))
  inOneFibre i = over (who T i) (one _)

  distinct : ∀ {i j} → who T i ≡ who T j → i ≡ j
  distinct {i} {j} eq = trans (sym (separates i))
                               (trans (cong index eq) (separates j))

  sonNotMade : (s : Source Three) → Origin T making (lift (who T) s) (who T b) → ⊥
  sonNotMade s h with only {making} {s} {b} h
  ... | ()

module SourceFunctor where
  private
    variable
      P Q R : Set

  identity : (s : Source P) → lift (λ p → p) s ≡ s
  identity (single p) = refl
  identity (joint p q) = refl

  composition : (f : P → Q) (g : Q → R) (s : Source P) →
                lift (λ p → g (f p)) s ≡ lift g (lift f s)
  composition f g (single p) = refl
  composition f g (joint p q) = refl

  Injective : (P → Q) → Set
  Injective f = ∀ {x y} → f x ≡ f y → x ≡ y

  private
    first last : Source P → P
    first (single p) = p
    first (joint p q) = p
    last (single p) = p
    last (joint p q) = q

  preserves : (f : P → Q) → Injective f → Injective (lift f)
  preserves f inj {single p} {single q} eq = cong single (inj (cong first eq))
  preserves f inj {single _} {joint _ _} ()
  preserves f inj {joint _ _} {single _} ()
  preserves f inj {joint p q} {joint u v} eq =
    trans (cong (λ x → joint x q) (inj (cong first eq)))
          (cong (joint u) (inj (cong last eq)))

  -- Even the restriction to repeated joints detects every identification.
  repeated : (f : P → Q) → Injective (λ p → lift f (joint p p)) → Injective f
  repeated f inj eq = inj (cong (λ x → joint x x) eq)

  reflects : (f : P → Q) → Injective (lift f) → Injective f
  reflects f inj = repeated f (λ {x} {y} eq →
    cong first (inj {joint x x} {joint y y} eq))

  profileSources : ∀ {d T} → Profile d T → Injective (lift (who T))
  profileSources {T = T} t = preserves (who T) (Profile.distinct t)

-- Models witnessing consistency of the two small profiles.
standard : Reading → Tri
standard d = record
  { Ousia = ⊤ ; Person = Three ; essence = λ _ → tt ; who = λ i → i
  ; Origin = Table d ; Eternal = λ _ → ⊤ }

checked : (d : Reading) → Profile d (standard d)
checked d = record
  { one = λ _ → refl ; index = λ i → i ; covers = λ _ → refl
  ; separates = λ _ → refl ; eternal = λ _ → tt
  ; admits = λ { begotten → begotten ; proceeds → proceeds ; together → together }
  ; only = λ { {s = single _} h → h ; {s = joint _ _} h → h } }

-- A weak countermodel for §5.2. Any homomorphism considered here must
-- preserve the names. That condition alone rules out a reflection unit.
collapsed : Tri
collapsed = record
  { Ousia = ⊤ ; Person = ⊤ ; essence = λ _ → tt ; who = λ _ → tt
  ; Origin = λ _ _ _ → ⊤ ; Eternal = λ _ → ⊤ }

noUnit : ∀ {d T} → Profile d T →
         (f : Person collapsed → Person T) →
         ((i : Three) → f (who collapsed i) ≡ who T i) → ⊥
noUnit t f fixed = impossible (Profile.distinct t {a} {b}
                                  (trans (sym (fixed a)) (fixed b)))
  where
    impossible : a ≢ b
    impossible ()

-- The exact cost of turning the single-source table into a fork.
-- Hide the kind of a unary origin. A joint event does not pass this test.
data Unary (d : Reading) (i j : Three) : Set where
  hide : {k : Kind} → Table d k (single i) j → Unary d i j

erase : ∀ {i j} → Unary sole i j → Fork i j
erase (hide begotten) = ab
erase (hide proceeds) = ac

recover : ∀ {i j} → Fork i j → Unary sole i j
recover ab = hide begotten
recover ac = hide proceeds

jointIsNotUnary : Unary jointPrinciple a c → ⊥
jointIsNotUnary (hide ())

module ProfileConflict where
  -- Even one-way inclusion on procession to the Spirit fixes the reading.
  determines : ∀ {d e} →
               (∀ {s} → Table d procession s c → Table e procession s c) →
               d ≡ e
  determines {sole} {sole} _ = refl
  determines {jointPrinciple} {jointPrinciple} _ = refl
  determines {sole} {jointPrinciple} send =
    ⊥-elim (jointIsNotUnary (hide (send proceeds)))
  determines {jointPrinciple} {sole} send with send together
  ... | ()

  different : sole ≢ jointPrinciple
  different ()

  incompatible : ∀ {T} → Profile sole T → Profile jointPrinciple T → ⊥
  incompatible p q = different (determines λ {s} row →
    Profile.only q {procession} {s} {c} (Profile.admits p row))

  -- Retain the standard persons, essence and eternity. Allow a row
  -- whenever either reading supplies it, without reflecting it into both.
  data Combined (k : Kind) (s : Source Three) (i : Three) : Set where
    include : ∀ {d} → Table d k s i → Combined k s i

  unionModel : Tri
  unionModel = record (standard sole) { Origin = Combined }

  admitsBoth : ∀ {d k s i} → Table d k s i →
               Origin unionModel k (lift (who unionModel) s) (who unionModel i)
  admitsBoth {d} row = include (Profile.admits (checked d) row)

-- §6. One subject, with operations and wills indexed by nature.
record Incarnation (T : Tri) (p : Person T) : Set₁ where
  field
    Nature : Set
    subject : Nature → Person T
    union : (n : Nature) → subject n ≡ p
    Will Operation : Nature → Set
open Incarnation public

Chr : Tri → Set₁
Chr T = Incarnation T (who T b)

data Nature₂ : Set where divine human : Nature₂

twoSlots : (T : Tri) → Chr T
twoSlots T = record
  { Nature = Nature₂ ; subject = λ _ → who T b ; union = λ _ → refl
  ; Will = λ _ → ⊤ ; Operation = λ _ → ⊤ }

-- The two *tagged* occurrences are always distinct, even with identical
-- underlying types. To share a bearer one needs a separate assignment.
record Slot {T : Tri} (C : Chr T) : Set where
  constructor slot
  field
    nature : Nature C
    witness : Will C nature

separateSlots : ∀ {T} {C : Chr T} {m n : Nature C} →
                m ≢ n → (u : Will C m) (v : Will C n) →
                slot {C = C} m u ≢ slot {C = C} n v
separateSlots neq u v eq = neq (cong Slot.nature eq)

record Assignment {T : Tri} (C : Chr T) : Set₁ where
  field
    Bearer : Set
    assign : Slot C → Bearer

shared : ∀ {T} (C : Chr T) → Assignment C
shared C = record { Bearer = ⊤ ; assign = λ _ → tt }

separate : ∀ {T} (C : Chr T) → Assignment C
separate C = record { Bearer = Slot C ; assign = λ x → x }
