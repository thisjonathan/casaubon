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

module Transpose where
  open import Agda.Builtin.Bool using (Bool; true; false)

  reverse : {X : Set} → Rel X → Rel X
  reverse E x y = E y x

  -- A bit is supplied with its evidence. We need no decision procedure.
  data Test (P : Set) : Bool → Set where
    found : P → Test P true
    absent : (P → ⊥) → Test P false

  Profile : {X : Set} → Rel X → (X → Set) → X → Bool → Bool → Set
  Profile E B x o i = Test (Outgoing E B x) o × Test (Incoming E B x) i

  swap : ∀ {X} {E : Rel X} {B x o i} →
         Profile E B x o i → Profile (reverse E) B x i o
  swap (out , inn) = inn , out

  -- swap already gives the converse when the two indices agree.
  fixed : ∀ {X} {E : Rel X} {B x o i} →
          Profile E B x o i → Profile (reverse E) B x o i → o ≡ i
  fixed (found _ , _) (_ , found _) = refl
  fixed (absent _ , _) (_ , absent _) = refl
  fixed (found p , _) (_ , absent n) = ⊥-elim (n p)
  fixed (absent n , _) (_ , found p) = ⊥-elim (n p)

  -- Reversing the product reverses both coordinates, even for correlated D.
  productSwap : ∀ {X Y} {E : Rel X} {F : Rel Y} {D z o i} →
                Profile (product E F) D z o i →
                Profile (product (reverse E) (reverse F)) D z i o
  productSwap {E = E} {F} {z = z} = swap {E = product E F} {x = z}

  -- Compare witness types in both directions even without certified bits.
  Invariant : {X : Set} → Rel X → Set₁
  Invariant {X} E = (B : X → Set) (x : X) →
                    (Outgoing E B x → Incoming E B x) ×
                    (Incoming E B x → Outgoing E B x)

  sufficient : ∀ {X} {E : Rel X} → (∀ {x y} → E x y → E y x) → Invariant E
  sufficient turn B x = (λ { (at u (p , e)) → at u (p , turn e) }) ,
                        (λ { (at u (p , e)) → at u (p , turn e) })

  necessary : ∀ {X} {E : Rel X} → Invariant E → ∀ {x y} → E x y → E y x
  necessary inv {x} {y} e with fst (inv (λ u → u ≡ y) x) (at y (refl , e))
  ... | at _ (refl , f) = f

  open ChainGrowth using (Single; only; Small)

  edge : Outgoing Single Small a
  edge = at b (refl , only)

  asymmetric : Profile Single Small a true false
  asymmetric = found edge , absent (λ { (at _ (_ , ())) })

  square : Profile (product Single Single) (rect Small Small) (a , a) true false
  square = found (Bits.combineOut Single Single Small Small a a (edge , edge)) ,
           absent (λ { (at _ (_ , () , _)) })

  oneFactor : Profile (product (reverse Single) Single) (rect Small Small)
                      (a , a) false false
  oneFactor = absent (λ { (at _ (_ , () , _)) }) ,
              absent (λ { (at _ (_ , _ , ())) })

module ProductEmpty where
  open Comparisons.Disjunction using (Either; inL; inR)

  ¬_ : Set → Set
  ¬ P = P → ⊥

  module _ {X Y : Set} (E : Rel X) (F : Rel Y) (B : X → Set) (C : Y → Set)
           (x : X) (y : Y) where
    private
      P = Outgoing E B x
      Q = Outgoing F C y
      J = Outgoing (product E F) (rect B C) (x , y)

    excludePair : ¬ J → ¬ (P × Q)
    excludePair n pq = n (Bits.combineOut E F B C x y pq)

    excludeJoint : ¬ (P × Q) → ¬ J
    excludeJoint n j = n (Bits.outgoing E F B C x y j)

    -- Deciding absence alone suffices, even without extracting a P.
    split : Either (¬ P) (¬ (¬ P)) → ¬ J → Either (¬ P) (¬ Q)
    split (inL np) n = inL np
    split (inR nnp) n = inR (λ q → nnp (λ p → excludePair n (p , q)))

    decideLeft : Either P (¬ P) → ¬ J → Either (¬ P) (¬ Q)
    decideLeft (inL p) = split (inR (λ np → np p))
    decideLeft (inR np) = split (inL np)

  Uniform : Set₁
  Uniform = {X Y : Set} (E : Rel X) (F : Rel Y) (B : X → Set) (C : Y → Set)
            (x : X) (y : Y) → ¬ (Outgoing (product E F) (rect B C) (x , y)) →
            Either (¬ (Outgoing E B x)) (¬ (Outgoing F C y))

  WeakExcludedMiddle : Set₁
  WeakExcludedMiddle = (A : Set) → Either (¬ A) (¬ (¬ A))

  sufficient : WeakExcludedMiddle → Uniform
  sufficient wem E F B C x y = split E F B C x y (wem (Outgoing E B x))

  -- One loop per factor. Only the two boundary predicates vary.
  necessary : Uniform → WeakExcludedMiddle
  necessary choose A with choose _≡_ _≡_ (λ _ → A) (λ _ → ¬ A) tt tt
                           (λ { (at _ ((p , np) , _)) → np p })
  ... | inL n = inL (λ p → n (at tt (p , refl)))
  ... | inR n = inR (λ np → n (at tt (np , refl)))

  open ChainGrowth using (Small)

  chainExample : Either (¬ (Outgoing Chain Small a)) (¬ (Outgoing Chain Small b))
  chainExample = decideLeft Chain Chain Small Small a b (inL (at b (refl , step₁)))
                   (λ { (at _ ((_ , ()) , step₁ , step₂)) })

module RelationUnion where
  open Comparisons.Disjunction using (Either; inL; inR)
  open Transpose using (reverse)

  union : {X : Set} → Rel X → Rel X → Rel X
  union E F x y = Either (E x y) (F x y)

  outgoing : ∀ {X} (E F : Rel X) {B x} → Outgoing (union E F) B x →
             Either (Outgoing E B x) (Outgoing F B x)
  outgoing E F (at y (p , inL e)) = inL (at y (p , e))
  outgoing E F (at y (p , inR f)) = inR (at y (p , f))

  combineOut : ∀ {X} (E F : Rel X) {B x} →
               Either (Outgoing E B x) (Outgoing F B x) → Outgoing (union E F) B x
  combineOut E F (inL (at y (p , e))) = at y (p , inL e)
  combineOut E F (inR (at y (p , f))) = at y (p , inR f)

  incoming : ∀ {X} (E F : Rel X) {B x} → Incoming (union E F) B x →
             Either (Incoming E B x) (Incoming F B x)
  incoming E F = outgoing (reverse E) (reverse F)

  combineIn : ∀ {X} (E F : Rel X) {B x} →
              Either (Incoming E B x) (Incoming F B x) → Incoming (union E F) B x
  combineIn E F = combineOut (reverse E) (reverse F)

module MiddleOrigin {X : Set} (E F : Rel X) (B : X → Set) (x : X) where
  open Comparisons.Disjunction using (Either; inL; inR)
  open BoundaryGrowth using (Middle)
  open RelationUnion

  Same Mixed : Set
  Same = Either (Middle E B x) (Middle F B x)
  Mixed = Either (Incoming E B x × Outgoing F B x)
                 (Incoming F B x × Outgoing E B x)

  -- Only the two mixed cases require a replacement pair.
  sufficient : (Mixed → Same) → Middle (union E F) B x → Same
  sufficient replace (i , o) with incoming E F i | outgoing E F o
  ... | inL p | inL q = inL (p , q)
  ... | inR p | inR q = inR (p , q)
  ... | inL p | inR q = replace (inL (p , q))
  ... | inR p | inL q = replace (inR (p , q))

  necessary : (Middle (union E F) B x → Same) → Mixed → Same
  necessary recover (inL (i , o)) = recover (combineIn E F (inL i) , combineOut E F (inR o))
  necessary recover (inR (i , o)) = recover (combineIn E F (inR i) , combineOut E F (inL o))

module SplitChain where
  open Comparisons.Disjunction using (inL; inR)
  open ChainGrowth using (Single; only; Full; noSingleMiddle)
  open BoundaryGrowth using (Middle)
  open RelationUnion

  data Last : Rel Three where
    last : Last b c

  pooled : Middle (union Single Last) Full b
  pooled = at a (tt , inL only) , at c (tt , inR last)

  neither : ∀ x → MiddleOrigin.Same Single Last Full x → ⊥
  neither x (inL m) = noSingleMiddle x m
  neither _ (inR (at _ (_ , last) , at _ (_ , ())))
