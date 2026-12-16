{-# OPTIONS --safe --without-K #-}
module Base where

open import Agda.Builtin.Equality public using (_≡_; refl)
open import Agda.Builtin.Unit public using (⊤; tt)

data ⊥ : Set where

⊥-elim : {A : Set} → ⊥ → A
⊥-elim ()

infix 4 _≢_
_≢_ : {A : Set} → A → A → Set
x ≢ y = x ≡ y → ⊥

sym : {A : Set} {x y : A} → x ≡ y → y ≡ x
sym refl = refl

trans : {A : Set} {x y z : A} → x ≡ y → y ≡ z → x ≡ z
trans refl q = q

cong : {A B : Set} (f : A → B) {x y : A} → x ≡ y → f x ≡ f y
cong f refl = refl

infixr 3 _×_
infixr 2 _,_
record _×_ (A B : Set) : Set where
  constructor _,_
  field
    fst : A
    snd : B
open _×_ public

-- Positions in the comparison, with no theological meaning built in.
data Three : Set where a b c : Three

data Fork : Three → Three → Set where
  ab : Fork a b
  ac : Fork a c

data Chain : Three → Three → Set where
  step₁ : Chain a b
  step₂ : Chain b c
