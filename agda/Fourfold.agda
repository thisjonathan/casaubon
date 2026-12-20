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

-- A projection remembers a partner, but the two partners may differ.
module Boundary {X Y : Set} (D : X × Y → Set) where
  L : X → Set
  L u = Exists (λ v → D (u , v))

  R : Y → Set
  R v = Exists (λ u → D (u , v))

  Rectangle : Set
  Rectangle = ∀ {u v} → L u → R v → D (u , v)

  projectOut : ∀ {E F x y} → Outgoing (product E F) D (x , y) →
               Outgoing E L x × Outgoing F R y
  projectOut (at (u , v) (d , e , f)) = at u (at v d , e) , at v (at u d , f)

  projectIn : ∀ {E F x y} → Incoming (product E F) D (x , y) →
              Incoming E L x × Incoming F R y
  projectIn (at (u , v) (d , e , f)) = at u (at v d , e) , at v (at u d , f)

  RebuildOut RebuildIn : Set₁
  RebuildOut = (E : Rel X) (F : Rel Y) (x : X) (y : Y) →
               Outgoing E L x × Outgoing F R y → Outgoing (product E F) D (x , y)
  RebuildIn = (E : Rel X) (F : Rel Y) (x : X) (y : Y) →
              Incoming E L x × Incoming F R y → Incoming (product E F) D (x , y)

  rebuildOut : Rectangle → RebuildOut
  rebuildOut join E F x y (at u (p , e) , at v (q , f)) = at (u , v) (join p q , e , f)

  rebuildIn : Rectangle → RebuildIn
  rebuildIn join E F x y (at u (p , e) , at v (q , f)) = at (u , v) (join p q , e , f)

  -- Equality forces any reconstructed witness to be the queried pair.
  outForcesRectangle : RebuildOut → Rectangle
  outForcesRectangle h {u} {v} p q with h _≡_ _≡_ u v (at u (p , refl) , at v (q , refl))
  ... | at _ (d , refl , refl) = d

  inForcesRectangle : RebuildIn → Rectangle
  inForcesRectangle h {u} {v} p q with h _≡_ _≡_ u v (at u (p , refl) , at v (q , refl))
  ... | at _ (d , refl , refl) = d

module Diagonal where
  D : Three × Three → Set
  D (u , v) = u ≡ v
  open Boundary D

  -- The same product edge (a,b) → (b,c) fails at opposite ends.
  separateOut : Outgoing Chain L a × Outgoing Chain R b
  separateOut = at b (at b refl , step₁) , at c (at c refl , step₂)

  noOut : Outgoing (product Chain Chain) D (a , b) → ⊥
  noOut (at _ (() , step₁ , step₂))

  separateIn : Incoming Chain L b × Incoming Chain R c
  separateIn = at a (at a refl , step₁) , at b (at b refl , step₂)

  noIn : Incoming (product Chain Chain) D (b , c) → ⊥
  noIn (at _ (() , step₁ , step₂))

-- The missing pair is isolated for these particular product arrows.
module WithoutAC where
  D : Three × Three → Set
  D z = z ≢ (a , c)
  open Boundary D

  fullLeft : ∀ u → L u
  fullLeft u = at b (λ ())

  fullRight : ∀ v → R v
  fullRight v = at b (λ ())

  notRectangle : Rectangle → ⊥
  notRectangle join = join (fullLeft a) (fullRight c) refl

  -- No arrow ends at a in the first coordinate or starts at c in the second.
  target : ∀ {x u v} → Chain x u → D (u , v)
  target () refl

  source : ∀ {y u v} → Chain v y → D (u , v)
  source () refl

  chainOut : ∀ {x y} → Outgoing Chain L x × Outgoing Chain R y →
             Outgoing (product Chain Chain) D (x , y)
  chainOut (at u (_ , e) , at v (_ , f)) = at (u , v) (target e , e , f)

  chainIn : ∀ {x y} → Incoming Chain L x × Incoming Chain R y →
            Incoming (product Chain Chain) D (x , y)
  chainIn (at u (_ , e) , at v (_ , f)) = at (u , v) (source f , e , f)

  exampleOut : Outgoing (product Chain Chain) D (a , b)
  exampleOut = chainOut (at b (fullLeft b , step₁) , at c (fullRight c , step₂))

  exampleIn : Incoming (product Chain Chain) D (b , c)
  exampleIn = chainIn (at a (fullLeft a , step₁) , at b (fullRight b , step₂))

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

-- Only the far endpoint needs new membership evidence.
module BoundaryGrowth {X : Set} (E : Rel X) where
  Includes : (X → Set) → (X → Set) → Set
  Includes C B = ∀ {u} → B u → C u

  incoming : ∀ {B C x} → Includes C B → Incoming E B x → Incoming E C x
  incoming grow (at u (p , e)) = at u (grow p , e)

  outgoing : ∀ {B C x} → Includes C B → Outgoing E B x → Outgoing E C x
  outgoing grow (at v (q , f)) = at v (grow q , f)

  Middle : (X → Set) → X → Set
  Middle B x = Incoming E B x × Outgoing E B x

  -- Absence at every extension of B is equivalent to a local obstruction.
  AbsentAbove : (X → Set) → X → Set₁
  AbsentAbove B x = (C : X → Set) → Includes C B → Middle C x → ⊥

  NoWalkThrough : X → Set
  NoWalkThrough x = ∀ {u v} → E u x → E x v → ⊥

  stable : ∀ {B x} → NoWalkThrough x → AbsentAbove B x
  stable block C grow (at u (_ , e) , at v (_ , f)) = block e f

  forcesNoWalk : ∀ {B x} → AbsentAbove B x → NoWalkThrough x
  forcesNoWalk absent {u} {v} e f =
    absent (λ _ → ⊤) (λ _ → tt) (at u (tt , e) , at v (tt , f))

module ChainGrowth where
  open BoundaryGrowth Chain

  Small Full : Three → Set
  Small u = u ≡ b
  Full _ = ⊤

  expand : Includes Full Small
  expand _ = tt

  noSmallIn : Incoming Chain Small b → ⊥
  noSmallIn (at _ (() , step₁))

  noSmallOut : Outgoing Chain Small b → ⊥
  noSmallOut (at _ (() , step₂))

  noSmallMiddle : ∀ x → Middle Small x → ⊥
  noSmallMiddle a (at _ (_ , ()) , _)
  noSmallMiddle b (i , _) = noSmallIn i
  noSmallMiddle c (_ , at _ (_ , ()))

  fullMiddle : Middle Full b
  fullMiddle = at a (tt , step₁) , at c (tt , step₂)

  notStable : AbsentAbove Small b → ⊥
  notStable absent = absent Full expand fullMiddle

  -- A separate change keeps Full fixed and adds the second arrow.
  data Single : Rel Three where
    only : Single a b

  addStep : ∀ {u v} → Single u v → Chain u v
  addStep only = step₁

  noSingleMiddle : ∀ x → BoundaryGrowth.Middle Single Full x → ⊥
  noSingleMiddle _ (at _ (_ , only) , at _ (_ , ()))
