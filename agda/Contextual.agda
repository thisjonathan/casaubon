{-# OPTIONS --safe --without-K #-}
module Contextual where

open import Base using (_≡_; refl; cong; trans; sym)

-- A state may itself be a set of grants. Equality of states need not
-- be propositional equality of functions. We only use observational laws.
module Pool {State Answer : Set}
            (_+_ : State → State → State) (unit : State) (v : State → Answer)
            (assoc : ∀ a b x → v ((a + b) + x) ≡ v (a + (b + x)))
            (swap : ∀ a b x → v ((a + b) + x) ≡ v ((b + a) + x))
            (empty : ∀ a → v (a + unit) ≡ v a) where
  infix 4 _≈_
  _≈_ : State → State → Set
  a ≈ b = ∀ x → v (a + x) ≡ v (b + x)

  same : ∀ {a} → a ≈ a
  same x = refl

  reverse : ∀ {a b} → a ≈ b → b ≈ a
  reverse eq x = sym (eq x)

  chain : ∀ {a b c} → a ≈ b → b ≈ c → a ≈ c
  chain f g x = trans (f x) (g x)

  answer : ∀ {a b} → a ≈ b → v a ≡ v b
  answer {a} {b} eq = trans (sym (empty a)) (trans (eq unit) (empty b))

  extend : ∀ {a b} → a ≈ b → ∀ c → (a + c) ≈ (b + c)
  extend {a} {b} eq c x =
    trans (assoc a c x) (trans (eq (c + x)) (sym (assoc b c x)))

  pool : ∀ {a b c d} → a ≈ b → c ≈ d → (a + c) ≈ (b + d)
  pool {a} {b} {c} {d} left right x =
    trans (extend left c x)
      (trans (swap b c x) (trans (extend right b x) (swap d b x)))

  -- Even asymmetric deterministic encoders cannot merge distinct rows.
  lower : ∀ {A B : Set} (send : State → A) (other : State → B)
          (decode : A → B → Answer)
          → (∀ a b → decode (send a) (other b) ≡ v (a + b))
          → ∀ {a b} → send a ≡ send b → a ≈ b
  lower send other decode correct {a} {b} eq x =
    trans (sym (correct a x))
      (trans (cong (λ msg → decode msg (other x)) eq) (correct b x))

-- Contexts act on direct grants. The observation may close them at the end.
open import Base using (⊤; tt; ⊥; _,_; fst; snd)
import Presentations

module Mixed {Atom Answer : Set} where
  open Presentations.Sets Atom public

  All None : Pred
  All _ = ⊤
  None _ = ⊥

  data Context : Set₁ where
    hole : Context
    keep add : Context → Pred → Context

  run : Context → Pred → Pred
  run hole A = A
  run (keep k X) A = run k A ∩ X
  run (add k Y) A = Join (run k A) Y

  module Observe (v : Pred → Answer)
                 (respect : ∀ {A B} → A ≈ B → v A ≡ v B) where
    Row : Pred → Pred → Set₁
    Row A B = ∀ X Y → v (Join (A ∩ X) Y) ≡ v (Join (B ∩ X) Y)

    identical : ∀ {A B} → A ≈ B → Row A B
    identical (ab , ba) X Y = respect
      ((λ { (first (a , x)) → first (ab a , x) ; (other y) → other y }) ,
       (λ { (first (b , x)) → first (ba b , x) ; (other y) → other y }))

    restrict : ∀ {A B} → Row A B → ∀ Z → Row (A ∩ Z) (B ∩ Z)
    restrict {A} {B} eq Z X Y =
      trans (regroup A) (trans (eq (Z ∩ X) Y) (sym (regroup B)))
      where
      regroup : ∀ S → v (Join ((S ∩ Z) ∩ X) Y) ≡ v (Join (S ∩ (Z ∩ X)) Y)
      regroup S = respect
        ((λ { (first ((s , z) , x)) → first (s , z , x) ; (other y) → other y }) ,
         (λ { (first (s , z , x)) → first ((s , z) , x) ; (other y) → other y }))

    pool : ∀ {A B} → Row A B → ∀ Z → Row (Join A Z) (Join B Z)
    pool {A} {B} eq Z X Y =
      trans (distribute A) (trans (eq X (Join (Z ∩ X) Y)) (sym (distribute B)))
      where
      distribute : ∀ S → v (Join (Join S Z ∩ X) Y) ≡ v (Join (S ∩ X) (Join (Z ∩ X) Y))
      distribute S = respect
        ((λ { (first (first s , x)) → first (s , x)
            ; (first (other z , x)) → other (first (z , x))
            ; (other y) → other (other y) }) ,
         (λ { (first (s , x)) → first (first s , x)
            ; (other (first (z , x))) → first (other z , x)
            ; (other (other y)) → other y }))

    continue : ∀ {A B} → Row A B → ∀ k → Row (run k A) (run k B)
    continue eq hole = eq
    continue eq (keep k X) = restrict (continue eq k) X
    continue eq (add k Y) = pool (continue eq k) Y

    Safe : (Pred → Pred → Set) → Set₁
    Safe same = ∀ {A B} → same A B → ∀ k → v (run k A) ≡ v (run k B)

    Test : (Pred → Pred → Set) → Set₁
    Test same = ∀ {A B} → same A B → Row A B

    necessary : ∀ {same} → Safe same → Test same
    necessary safe eq X Y = safe eq (add (keep hole X) Y)

    sufficient : ∀ {same} → Test same → Safe same
    sufficient test {A} {B} eq k =
      trans (sym (unit (run k A)))
        (trans (continue (test eq) k All None) (unit (run k B)))
      where
      unit : ∀ S → v (Join (S ∩ All) None) ≡ v S
      unit S = respect ((λ { (first (s , _)) → s ; (other ()) }) ,
                        (λ s → first (s , tt)))

    -- Index a legal sequence by its accumulated masks. Neither mask
    -- need itself be a passage. Only individual moves require a witness.
    module Permitted (allows : Pred → Set) where
      data Reachable : Pred → Pred → Set₁ where
        start : Reachable All None
        retain : ∀ {X Y Z} → Reachable X Y → allows Z → Reachable (X ∩ Z) (Y ∩ Z)
        supply : ∀ {X Y Z} → Reachable X Y → allows Z → Reachable X (Join Y Z)

      moves : ∀ {X Y} → Reachable X Y → Context
      moves start = hole
      moves (retain {Z = Z} s _) = keep (moves s) Z
      moves (supply {Z = Z} s _) = add (moves s) Z

      normal : ∀ {X Y} (s : Reachable X Y) A → run (moves s) A ≈ Join (A ∩ X) Y
      normal start A = (λ a → first (a , tt)) ,
                         (λ { (first (a , _)) → a ; (other ()) })
      normal (retain s _) A with normal s A
      ... | f , g = (λ { (p , z) → split (f p) z }) ,
                    (λ { (first (a , x , z)) → g (first (a , x)) , z
                       ; (other (y , z)) → g (other y) , z })
        where
        split : ∀ {B X Y Z : Pred} {p} → Join (B ∩ X) Y p → Z p →
                Join (B ∩ (X ∩ Z)) (Y ∩ Z) p
        split (first (b , x)) z = first (b , x , z)
        split (other y) z = other (y , z)
      normal (supply s _) A with normal s A
      ... | f , g = (λ { (first p) → inject (f p) ; (other z) → other (other z) }) ,
                    (λ { (first ax) → first (g (first ax))
                       ; (other (first y)) → first (g (other y))
                       ; (other (other z)) → other z })
        where
        inject : ∀ {B Y Z : Pred} → Join B Y ⊆ Join B (Join Y Z)
        inject (first b) = first b
        inject (other y) = other (first y)

      Recovery Criterion : (Pred → Pred → Set) → Set₁
      Recovery same = ∀ {A B X Y} → same A B → (s : Reachable X Y) →
                      v (run (moves s) A) ≡ v (run (moves s) B)
      Criterion same = ∀ {A B X Y} → same A B → Reachable X Y →
                       v (Join (A ∩ X) Y) ≡ v (Join (B ∩ X) Y)

      to-criterion : ∀ {same} → Recovery same → Criterion same
      to-criterion recover {A} {B} eq s =
        trans (sym (respect (normal s A))) (trans (recover eq s) (respect (normal s B)))

      to-recovery : ∀ {same} → Criterion same → Recovery same
      to-recovery test {A} {B} eq s =
        trans (respect (normal s A)) (trans (test eq s) (sym (respect (normal s B))))

    -- Finite presentations built by adjoining one direct sign at a time.
    data Finite : Pred → Set₁ where
      empty : Finite None
      singleton : (g : Atom) → Finite (g ≡_)
      union : ∀ {A B} → Finite A → Finite B → Finite (Join A B)

    module Redundant (C : Pred → Pred)
                     (unit : ∀ {A} → A ⊆ C A)
                     (extend : ∀ {A B} → A ⊆ C B → C A ⊆ C B) where
      Stable : Set₁
      Stable = ∀ {A B} → Finite A → Finite B → C A ≈ C B → Row A B

      Single : Set₁
      Single = ∀ {A g} → Finite A → C A g → Row A (Join A (g ≡_))

      necessary-step : Stable → Single
      necessary-step stable {A} {g} a proof =
        stable a (union a (singleton g))
          (extend (λ p → unit (first p)) ,
           extend (λ { (first p) → unit p ; (other refl) → proof }))

      -- Accumulate a second presentation while retaining the first.
      enlarge : Single → ∀ {A B} → Finite A → Finite B → B ⊆ C A → Row A (Join A B)
      enlarge step a empty _ = identical (first , λ { (first p) → p ; (other ()) })
      enlarge step a (singleton g) sub = step a (sub refl)
      enlarge step {A} a (union {B} {D} b d) sub X Y =
        trans (enlarge step a b (λ p → sub (first p)) X Y)
          (trans (enlarge step (union a b) d
                   (λ p → extend (λ q → unit (first q)) (sub (other p))) X Y)
                 (identical reassoc X Y))
        where
        reassoc : Join (Join A B) D ≈ Join A (Join B D)
        reassoc =
          (λ { (first (first p)) → first p ; (first (other q)) → other (first q)
             ; (other r) → other (other r) }) ,
          (λ { (first p) → first (first p) ; (other (first q)) → first (other q)
             ; (other (other r)) → other r })

      sufficient-steps : Single → Stable
      sufficient-steps step {A} {B} a b (ab , ba) X Y =
        trans (enlarge step a b (λ p → ba (unit p)) X Y)
          (trans (identical (swap , swap) X Y)
                 (sym (enlarge step b a (λ p → ab (unit p)) X Y)))
        where
        swap : ∀ {S T} → Join S T ⊆ Join T S
        swap (first p) = other p
        swap (other p) = first p
