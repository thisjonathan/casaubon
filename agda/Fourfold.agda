{-# OPTIONS --safe --without-K #-}
module Fourfold where

open import Base
import Comparisons
module N = Comparisons.Named

-- §7.3 with constructive witnesses. B is a boundary predicate, and E
-- specifies which arrows count as production in this particular reading.
record Exists {X : Set} (P : X → Set) : Set where
  constructor at
  field
    witness : X
    evidence : P witness

Rel : Set → Set₁
Rel X = X → X → Set

Outgoing Incoming : {X : Set} → Rel X → (X → Set) → X → Set
Outgoing E B x = Exists (λ y → B y × E x y)
Incoming E B x = Exists (λ y → B y × E y x)

rect : {X Y : Set} → (X → Set) → (Y → Set) → X × Y → Set
rect B C z = B (fst z) × C (snd z)

product : {X Y : Set} → Rel X → Rel Y → Rel (X × Y)
product E F z t = E (fst z) (fst t) × F (snd z) (snd t)

-- At a rectangular boundary each bit is a conjunction, independently
-- of the other bit. The witnesses can be projected and reassembled.
module Bits {X Y : Set} (E : Rel X) (F : Rel Y) (B : X → Set) (C : Y → Set)
            (x : X) (y : Y) where
  outgoing : Outgoing (product E F) (rect B C) (x , y) →
             Outgoing E B x × Outgoing F C y
  outgoing (at (u , v) ((p , q) , (e , f))) = at u (p , e) , at v (q , f)

  combineOut : Outgoing E B x × Outgoing F C y →
               Outgoing (product E F) (rect B C) (x , y)
  combineOut (at u (p , e) , at v (q , f)) = at (u , v) ((p , q) , (e , f))

  incoming : Incoming (product E F) (rect B C) (x , y) →
             Incoming E B x × Incoming F C y
  incoming (at (u , v) ((p , q) , (e , f))) = at u (p , e) , at v (q , f)

  combineIn : Incoming E B x × Incoming F C y →
              Incoming (product E F) (rect B C) (x , y)
  combineIn (at u (p , e) , at v (q , f)) = at (u , v) ((p , q) , (e , f))

-- A four-element core need not be a fourfold. No choice of boundary
-- can supply §7's created-and-creating role for these arrows.
noMiddle : ∀ {i j k} → N.E i j → N.E j k → ⊥
noMiddle N.first ()
noMiddle N.last ()

no11 : (B : N.Four → Set) (x : N.Four) →
       Incoming N.E B x → Outgoing N.E B x → ⊥
no11 B x (at _ (_ , e)) (at _ (_ , f)) = noMiddle e f

-- Stronger: any assignment to the fork already prohibits such a role.
obstruction : {X : Set} {E : Rel X} (f : X → Three) →
              (∀ {i j} → E i j → Fork (f i) (f j)) →
              ∀ {x y z} → E x y → E y z → ⊥
obstruction f h e g = blocked (h e) (h g)
  where
    blocked : ∀ {i j k} → Fork i j → Fork j k → ⊥
    blocked ab ()
    blocked ac ()
