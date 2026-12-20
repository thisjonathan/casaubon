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
