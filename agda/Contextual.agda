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

      -- Work backwards. A list covers the coordinates still visible to
      -- the final observation. A retain passes Z, a supply passes its
      -- complement. Membership in allowed masks alone must be decidable.
      open import Agda.Builtin.Nat using (Nat; zero; suc)
      open import Agda.Builtin.List using (List; []; _∷_)
      open import Base using (_×_; _≢_; ⊥-elim)
      open import Separation using (Decide; yes; no; _∈_; here; there)
      open import Recovery using (_≤_; base; up; same; more; chain≤)

      module Guarded where
        data Hit (P : Pred) : Set where
          hit : ∀ {p} → P p → Hit P

        Both : Set → Set → Set
        Both P Q = (P → Q) × (Q → P)

        module Protocol (Admit : Pred → Set) where
          -- The ordinary run exists even past a failed comparison.
          Legal : ∀ {X Y} → Reachable X Y → Pred → Set
          Legal start A = ⊤
          Legal (supply s _) A = Legal s A
          Legal (retain {Z = Z} s _) A = Legal s A × Admit (run (moves s) A ∩ Z)

          GuardedRecovery : (Pred → Pred → Set) → Set₁
          GuardedRecovery R = ∀ {A B X Y} → R A B → (s : Reachable X Y) →
            Both (Legal s A) (Legal s B) ×
            (Legal s A → v (run (moves s) A) ≡ v (run (moves s) B))

          domains : ∀ {A B X Y} →
            (∀ {U V Z} (t : Reachable U V) → allows Z →
              Both (Admit (run (moves t) A ∩ Z)) (Admit (run (moves t) B ∩ Z))) →
            (s : Reachable X Y) → Both (Legal s A) (Legal s B)
          domains check start = (λ x → x) , (λ x → x)
          domains check (supply t _) = domains check t
          domains check (retain t z) with domains check t | check t z
          ... | f , g | h , i = (λ { (a , x) → f a , h x }) , (λ { (b , y) → g b , i y })

        open Protocol Hit public using (Legal; GuardedRecovery)

        record Tests (A B : Pred) : Set₁ where
          constructor tests
          field
            verdict : v A ≡ v B
            available : ∀ {Z} → allows Z → Both (Hit (A ∩ Z)) (Hit (B ∩ Z))
        open Tests

        GuardedCriterion : (Pred → Pred → Set) → Set₁
        GuardedCriterion R = ∀ {A B X Y} → R A B → (s : Reachable X Y) →
          Tests (run (moves s) A) (run (moves s) B)

        guarded-sufficient : ∀ {R} → GuardedCriterion R → GuardedRecovery R
        guarded-sufficient test eq s =
          Protocol.domains Hit (λ t → available (test eq t)) s , λ _ → verdict (test eq s)

        -- Once both attempts stop, their ordinary records coincide.
        data Progress (A B : Pred) {X Y} (s : Reachable X Y) : Set where
          live : Legal s A → Progress A B s
          equal : run (moves s) A ≈ run (moves s) B → Progress A B s

        guarded-necessary : ∀ {R} →
          (∀ {A B X Y Z} → R A B → (s : Reachable X Y) → Legal s A → allows Z →
            Decide (Hit (run (moves s) A ∩ Z))) →
          GuardedRecovery R → GuardedCriterion R
        guarded-necessary {R} decide recover {A} {B} eq s = conclude (progress s)
          where
          shared : ∀ {X Y Z} (t : Reachable X Y) → Legal t A → allows Z →
            Both (Hit (run (moves t) A ∩ Z)) (Hit (run (moves t) B ∩ Z))
          shared t a z with fst (recover eq t) | fst (recover eq (retain t z))
          ... | f , _ | h , i = (λ x → snd (h (a , x))) , (λ y → snd (i (f a , y)))

          progress : ∀ {X Y} (t : Reachable X Y) → Progress A B t
          progress start = live tt
          progress (supply t _) with progress t
          ... | live a = live a
          ... | equal (f , g) = equal
            ((λ { (first a) → first (f a) ; (other z) → other z }) ,
             (λ { (first b) → first (g b) ; (other z) → other z }))
          progress (retain t z) with progress t
          ... | equal (f , g) = equal
            ((λ { (a , x) → f a , x }) , (λ { (b , x) → g b , x }))
          ... | live a with decide eq t a z
          ...   | yes x = live (a , x)
          ...   | no n = equal
            ((λ x → ⊥-elim (n (hit x))) , (λ y → ⊥-elim (n (snd (shared t a z) (hit y)))))

          conclude : Progress A B s → Tests (run (moves s) A) (run (moves s) B)
          conclude (equal (f , g)) = tests (respect (f , g)) λ _ →
            (λ { (hit (a , x)) → hit (f a , x) }) , (λ { (hit (b , x)) → hit (g b , x) })
          conclude (live a) = tests (snd (recover eq s) a) (shared s a)

        -- X remembers only the retentions. The last comparison Z below
        -- ensures that we never ask whether the initial record is inhabited.
        data Retentions : Pred → Set₁ where
          nil : Retentions All
          snoc : ∀ {X Z} → Retentions X → allows Z → Retentions (X ∩ Z)

        forget-supplies : ∀ {X Y} → Reachable X Y → Retentions X
        forget-supplies start = nil
        forget-supplies (retain s z) = snoc (forget-supplies s) z
        forget-supplies (supply s _) = forget-supplies s

        record Separated (R : Pred → Pred → Set) : Set₁ where
          constructor separated
          field
            ordinary : Recovery R
            overlaps : ∀ {A B X Z} → R A B → Retentions X → allows Z →
              Both (Hit ((A ∩ X) ∩ Z)) (Hit ((B ∩ X) ∩ Z))

        -- A surviving supply works for every input. In its absence the
        -- next test is exactly the one on the retained initial grants.
        surviving-supply : ∀ {X Y Z} (s : Reachable X Y) →
          Hit (Y ∩ Z) → ∀ A → Hit (run (moves s) A ∩ Z)
        surviving-supply s (hit (y , z)) A = hit (snd (normal s A) (other y) , z)

        from-initial : ∀ {A X Y Z} (s : Reachable X Y) →
          Hit ((A ∩ X) ∩ Z) → Hit (run (moves s) A ∩ Z)
        from-initial {A} s (hit (ax , z)) = hit (snd (normal s A) (first ax) , z)

        without-supply : ∀ {A X Y Z} (s : Reachable X Y) → (Hit (Y ∩ Z) → ⊥) →
          Both (Hit (run (moves s) A ∩ Z)) (Hit ((A ∩ X) ∩ Z))
        without-supply {A} {X} {Z = Z} s absent = extract , from-initial s
          where
          extract : Hit (run (moves s) A ∩ Z) → Hit ((A ∩ X) ∩ Z)
          extract (hit (a , z)) with fst (normal s A) a
          ... | first ax = hit (ax , z)
          ... | other y = ⊥-elim (absent (hit (y , z)))

        -- Split the given witness, without deciding whether Y meets Z.
        transfer : ∀ {A B X Y Z} (s : Reachable X Y) →
          (Hit ((A ∩ X) ∩ Z) → Hit ((B ∩ X) ∩ Z)) →
          Hit (run (moves s) A ∩ Z) → Hit (run (moves s) B ∩ Z)
        transfer {A} {B} s agree (hit (a , z)) with fst (normal s A) a
        ... | other y = surviving-supply s (hit (y , z)) B
        ... | first ax = from-initial s (agree (hit (ax , z)))

        separated-sufficient : ∀ {R} → Separated R → GuardedRecovery R
        separated-sufficient (separated recover check) = guarded-sufficient λ eq s →
          tests (recover eq s) λ z →
            let f , g = check eq (forget-supplies s) z
            in transfer s f , transfer s g

        -- Replay a retention prefix without supplies. Its second mask
        -- is an iterated intersection starting at None, hence empty.
        data Replay (X : Pred) : Set₁ where
          replay : ∀ {Y} → Reachable X Y → Y ⊆ None → Replay X

        replay-keeps : ∀ {X} → Retentions X → Replay X
        replay-keeps nil = replay start (λ x → x)
        replay-keeps (snoc t z) with replay-keeps t
        ... | replay s empty = replay (retain s z) (λ y → empty (fst y))

        initial-hit : ∀ {A B X Y Z} (s : Reachable X Y) → Y ⊆ None →
          (Hit (run (moves s) A ∩ Z) → Hit (run (moves s) B ∩ Z)) →
          Hit ((A ∩ X) ∩ Z) → Hit ((B ∩ X) ∩ Z)
        initial-hit {B = B} s empty agree h =
          fst (without-supply {A = B} s (λ { (hit (y , _)) → empty y }))
              (agree (from-initial s h))

        separated-necessary : ∀ {R} →
          (∀ {A B X Y Z} → R A B → (s : Reachable X Y) → Legal s A → allows Z →
            Decide (Hit (run (moves s) A ∩ Z))) →
          GuardedRecovery R → Separated R
        separated-necessary {R} decide recover =
          separated (λ eq s → verdict (test eq s)) check
          where
          test : GuardedCriterion R
          test = guarded-necessary decide recover

          check : ∀ {A B X Z} → R A B → Retentions X → allows Z →
            Both (Hit ((A ∩ X) ∩ Z)) (Hit ((B ∩ X) ∩ Z))
          check eq t z with replay-keeps t
          ... | replay s empty with available (test eq s) z
          ...   | f , g = initial-hit s empty f , initial-hit s empty g

        data Either (P Q : Set) : Set where
          left : P → Either P Q
          right : Q → Either P Q

        module Admission (Admit : Pred → Set)
                         (mono : ∀ {P Q} → P ⊆ Q → Admit P → Admit Q) where
          open Protocol Admit public using () renaming (Legal to Live; GuardedRecovery to Responses)

          Splits : Set₁
          Splits = ∀ {P Q} → Admit (Join P Q) → Either (Admit P) (Admit Q)

          RetentionEq : Pred → Pred → Set₁
          RetentionEq A B = ∀ {X Z} → Retentions X → allows Z →
            Both (Admit ((A ∩ X) ∩ Z)) (Admit ((B ∩ X) ∩ Z))

          Checks : (Pred → Pred → Set) → Set₁
          Checks R = ∀ {A B X Z} → R A B → Retentions X → allows Z →
            Both (Admit ((A ∩ X) ∩ Z)) (Admit ((B ∩ X) ∩ Z))

          split-transfer : Splits → ∀ {A B X Y Z} (s : Reachable X Y) →
            (Admit ((A ∩ X) ∩ Z) → Admit ((B ∩ X) ∩ Z)) →
            Admit (run (moves s) A ∩ Z) → Admit (run (moves s) B ∩ Z)
          split-transfer split {A} {B} {X} {Y} {Z} s agree h with
            split (mono distribute h)
            where
            distribute : run (moves s) A ∩ Z ⊆ Join ((A ∩ X) ∩ Z) (Y ∩ Z)
            distribute (a , z) with fst (normal s A) a
            ... | first ax = first (ax , z)
            ... | other y = other (y , z)
          ... | left ax = mono (λ { (bx , z) → snd (normal s B) (first bx) , z }) (agree ax)
          ... | right y = mono (λ { (u , z) → snd (normal s B) (other u) , z }) y

          split-sufficient : Splits → ∀ {R} → Recovery R → Checks R → Responses R
          split-sufficient split ordinary check eq s =
            Protocol.domains Admit (λ t z →
              let f , g = check eq (forget-supplies t) z
              in split-transfer split t f , split-transfer split t g) s ,
            λ _ → ordinary eq s

          -- If enough initial grants survive, every earlier retention succeeds.
          survives : ∀ {A X Y} (s : Reachable X Y) → Admit (A ∩ X) → Live s A
          survives start h = tt
          survives (supply t _) h = survives t h
          survives {A} (retain t _) h =
            survives t (mono (λ { (a , x , _) → a , x }) h) ,
            mono (λ { (a , x , z) → snd (normal t A) (first (a , x)) , z }) h

          Availability : Pred → Pred → Set₁
          Availability A B = ∀ {X Y} (s : Reachable X Y) → Both (Live s A) (Live s B)

          -- Append retentions to a prefix. Admission of the final intersection
          -- suffices for the whole suffix, provided the prefix was live.
          data Suffix {U V} (s : Reachable U V) (X : Pred) : Set₁ where
            suffix : ∀ {P Q} (t : Reachable P Q) →
              (∀ A → run (moves t) A ≈ (run (moves s) A ∩ X)) →
              (∀ {A} → Live s A → Admit (run (moves s) A ∩ X) → Live t A) →
              Suffix s X

          append-keeps : ∀ {U V X} (s : Reachable U V) → Retentions X → Suffix s X
          append-keeps s nil = suffix s (λ _ → (λ a → a , tt) , fst) (λ a _ → a)
          append-keeps s (snoc r z) with append-keeps s r
          ... | suffix t eq enter = suffix (retain t z)
            (λ A → (λ { (p , u) → let a , x = fst (eq A) p in a , x , u }) ,
                   (λ { (a , x , u) → snd (eq A) (a , x) , u }))
            (λ {A} a h → enter a (mono (λ { (p , x , _) → p , x }) h) ,
              mono (λ { (p , x , u) → snd (eq A) (p , x) , u }) h)

          live-retentions : ∀ {A B U V} → Availability A B → (s : Reachable U V) →
            Live s A → Live s B → RetentionEq (run (moves s) A) (run (moves s) B)
          live-retentions agree s a b {X} {Z} r z with append-keeps s r
          ... | suffix t eq enter with agree (retain t z)
          ...   | f , g = (λ h → extract (snd (f (begin a h)))) ,
                          (λ h → extract (snd (g (begin b h))))
            where
            begin : ∀ {P} → Live s P → Admit ((run (moves s) P ∩ X) ∩ Z) → Live (retain t z) P
            begin {P} p h = enter p (mono fst h) ,
              mono (λ { (x , u) → snd (eq P) x , u }) h
            extract : ∀ {P} → Admit (run (moves t) P ∩ Z) → Admit ((run (moves s) P ∩ X) ∩ Z)
            extract {P} = mono λ { (x , u) → fst (eq P) x , u }

          recover-retentions : ∀ {R} → Responses R → Checks R
          recover-retentions recover eq = live-retentions (λ s → fst (recover eq s)) start tt tt

          SupplyStable : Set₁
          SupplyStable = ∀ {A B Z} → RetentionEq A B → allows Z →
            RetentionEq (Join A Z) (Join B Z)

          RetentionsSuffice : Set₁
          RetentionsSuffice = ∀ {A B} → RetentionEq A B → Availability A B

          stable-necessary : RetentionsSuffice → SupplyStable
          stable-necessary enough eq z = live-retentions (enough eq) (supply start z) tt tt

          -- Insert the extra retention in the accumulated intersection.
          retain-equivalent : ∀ {A B P} → RetentionEq A B → allows P →
            RetentionEq (A ∩ P) (B ∩ P)
          retain-equivalent {P = P} eq p {X} {Z} r z with eq (snoc r p) z
          ... | f , g = (λ h → out (f (into h))) , (λ h → out (g (into h)))
            where
            into : ∀ {A} → Admit (((A ∩ P) ∩ X) ∩ Z) → Admit ((A ∩ (X ∩ P)) ∩ Z)
            into = mono λ { (((a , u) , x) , v) → (a , x , u) , v }
            out : ∀ {A} → Admit ((A ∩ (X ∩ P)) ∩ Z) → Admit (((A ∩ P) ∩ X) ∩ Z)
            out = mono λ { ((a , x , u) , v) → ((a , u) , x) , v }

          stable-sufficient : SupplyStable → RetentionsSuffice
          stable-sufficient stable {A} {B} eq = Protocol.domains Admit check
            where
            along : ∀ {X Y} (s : Reachable X Y) → RetentionEq (run (moves s) A) (run (moves s) B)
            along start = eq
            along (retain s z) = retain-equivalent (along s) z
            along (supply s z) = stable (along s) z

            check : ∀ {X Y Z} (s : Reachable X Y) → allows Z →
              Both (Admit (run (moves s) A ∩ Z)) (Admit (run (moves s) B ∩ Z))
            check s z with along s nil z
            ... | f , g = (λ h → strip (f (insert h))) , (λ h → strip (g (insert h)))
              where
              insert : ∀ {P Z} → Admit (P ∩ Z) → Admit ((P ∩ All) ∩ Z)
              insert = mono λ { (a , u) → (a , tt) , u }
              strip : ∀ {P Z} → Admit ((P ∩ All) ∩ Z) → Admit (P ∩ Z)
              strip = mono λ { ((a , _) , u) → a , u }

          stable-responses : SupplyStable → ∀ {R} → Recovery R → Checks R → Responses R
          stable-responses stable ordinary check eq s =
            stable-sufficient stable (λ r z → check eq r z) s , λ _ → ordinary eq s

          -- Only ordinary verdicts at and beyond a first common refusal
          -- need an extra hypothesis. Rejected records may differ.
          data Refused (A B : Pred) : ∀ {X Y} → Reachable X Y → Set₁ where
            stop : ∀ {X Y Z} {t : Reachable X Y} {z : allows Z} →
              Live t A → Live t B → (Admit (run (moves t) A ∩ Z) → ⊥) →
              (Admit (run (moves t) B ∩ Z) → ⊥) → Refused A B (retain t z)
            keep-after : ∀ {X Y Z} {t : Reachable X Y} {z : allows Z} →
              Refused A B t → Refused A B (retain t z)
            add-after : ∀ {X Y Z} {t : Reachable X Y} {z : allows Z} →
              Refused A B t → Refused A B (supply t z)

          AfterRefusal : (Pred → Pred → Set) → Set₁
          AfterRefusal R = ∀ {A B X Y} → R A B → (s : Reachable X Y) →
            Refused A B s → v (run (moves s) A) ≡ v (run (moves s) B)

          recover-ordinary : ∀ {R} →
            (∀ {A B X Y Z} → R A B → (t : Reachable X Y) → Live t A → allows Z →
              Decide (Admit (run (moves t) A ∩ Z))) →
            AfterRefusal R → Responses R → Recovery R
          recover-ordinary decide after recover {A} {B} eq s =
            classify s (snd (recover eq s)) (after eq s)
            where
            classify : ∀ {X Y} {P : Set} (t : Reachable X Y) →
              (Live t A → P) → (Refused A B t → P) → P
            classify start yesP noP = yesP tt
            classify (supply t _) yesP noP = classify t yesP (λ r → noP (add-after r))
            classify {P = P} (retain t z) yesP noP = classify t next (λ r → noP (keep-after r))
              where
              next : Live t A → P
              next a with decide eq t a z
              ... | yes h = yesP (a , h)
              ... | no n = noP (stop a b n (λ y → n (snd (back (b , y)))))
                where
                b = fst (fst (recover eq t)) a
                back = snd (fst (recover eq (retain t z)))

      size : List Atom → Nat
      size [] = zero
      size (_ ∷ xs) = suc (size xs)

      length : Context → Nat
      length hole = zero
      length (keep k _) = suc (length k)
      length (add k _) = suc (length k)

      On : List Atom → Pred → Set
      On xs P = ∀ {p} → p ∈ xs → P p

      Neg : Pred → Pred
      Neg P p = P p → ⊥

      record Cut (xs ys : List Atom) (P : Pred) : Set where
        constructor cut
        field
          inside : ∀ {p} → p ∈ ys → p ∈ xs
          passes : On ys P
          covers : ∀ {p} → p ∈ xs → P p → p ∈ ys
          drops : On xs P → ⊥
          fewer : suc (size ys) ≤ size xs
      open Cut

      data Filter (xs : List Atom) (P : Pred) : Set where
        unchanged : On xs P → Filter xs P
        smaller : ∀ {ys} → Cut xs ys P → Filter xs P

      filter : ∀ xs {P} → (∀ p → Decide (P p)) → Filter xs P
      filter [] dec = unchanged λ ()
      filter (x ∷ xs) dec with dec x | filter xs dec
      ... | yes a | unchanged f = unchanged λ { here → a ; (there i) → f i }
      ... | no a | unchanged f = smaller (cut there f
        (λ { here b → ⊥-elim (a b) ; (there i) _ → i })
        (λ g → a (g here)) (up (same _)))
      ... | no a | smaller c = smaller (cut (λ i → there (inside c i)) (passes c)
        (λ { here b → ⊥-elim (a b) ; (there i) b → covers c i b })
        (λ g → a (g here)) (more (fewer c)))
      ... | yes a | smaller {ys} c = smaller {ys = x ∷ ys} (cut
        (λ { here → here ; (there i) → there (inside c i) })
        (λ { here → a ; (there i) → passes c i })
        (λ { here _ → here ; (there i) b → there (covers c i b) })
        (λ g → drops c (λ i → g (there i))) (up (fewer c)))

      -- A reduced prefix must leave some input visible. Every retained
      -- step strictly shrinks the list passed to its own prefix.
      data Thin : List Atom → Context → Set₁ where
        done : ∀ {p xs} → Thin (p ∷ xs) hole
        kept : ∀ {xs ys k Z} → Cut xs ys Z → Thin ys k → Thin xs (keep k Z)
        added : ∀ {xs ys k Z} → Cut xs ys (Neg Z) → Thin ys k → Thin xs (add k Z)

      bound : ∀ {xs k} → Thin xs k → suc (length k) ≤ size xs
      bound done = up base
      bound (kept c t) = chain≤ (up (bound t)) (fewer c)
      bound (added c t) = chain≤ (up (bound t)) (fewer c)

      -- Exclude even extensionally equal passages in either operation.
      Fresh : Pred → Context → Set
      Fresh Z hole = ⊤
      Fresh Z (keep k W) = (Z ≈ W → ⊥) × Fresh Z k
      Fresh Z (add k W) = (Z ≈ W → ⊥) × Fresh Z k

      Distinct : Context → Set
      Distinct hole = ⊤
      Distinct (keep k Z) = Fresh Z k × Distinct k
      Distinct (add k Z) = Fresh Z k × Distinct k

      Uniform : List Atom → Pred → Set
      Uniform xs Z = ∀ {p q} → p ∈ xs → q ∈ xs → Z p → Z q

      varies : ∀ {xs ys k P} → Cut xs ys P → Thin ys k → Uniform xs P → ⊥
      varies {ys = []} c t u with bound t
      ... | ()
      varies {ys = _ ∷ _} c t u = drops c (λ i → u (inside c here) i (passes c here))

      fresh : ∀ {xs k Z} → Thin xs k → Uniform xs Z → Fresh Z k
      fresh done u = tt
      fresh (kept c t) u =
        (λ { (f , g) → varies c t (λ i j a → f (u i j (g a))) }) ,
        fresh t (λ i j → u (inside c i) (inside c j))
      fresh (added c t) u =
        (λ { (f , g) → varies c t (λ i j a b → a (f (u j i (g b)))) }) ,
        fresh t (λ i j → u (inside c i) (inside c j))

      distinct : ∀ {xs k} → Thin xs k → Distinct k
      distinct done = tt
      distinct (kept c t) = fresh t (λ _ j _ → passes c j) , distinct t
      distinct (added c t) = fresh t (λ i _ a → ⊥-elim (passes c i a)) , distinct t

      Agree : List Atom → Pred → Pred → Set
      Agree xs A B = (∀ {p} → p ∈ xs → A p → B p) × (∀ {p} → p ∈ xs → B p → A p)

      Depends : List Atom → (Pred → Answer) → Set₁
      Depends xs f = ∀ {A B} → Agree xs A B → f A ≡ f B

      data Separator (xs : List Atom) (f : Pred → Answer) (A B : Pred) : Set₁ where
        witness : ∀ {X Y} (s : Reachable X Y) → Thin xs (moves s) →
                  f (run (moves s) A) ≢ f (run (moves s) B) → Separator xs f A B

      module Inventory (dec : ∀ {Z} → allows Z → ∀ p → Decide (Z p)) where
        outside : ∀ {Z} → allows Z → ∀ p → Decide (Neg Z p)
        outside z p with dec z p
        ... | yes a = no (λ n → n a)
        ... | no n = yes n

        -- f includes the suffix already inspected. Deleting an identity
        -- on xs preserves both answers. Otherwise absorb the last move
        -- into f and restrict its dependence to the passing coordinates.
        shorten : ∀ {X Y A B} (s : Reachable X Y) xs (f : Pred → Answer) →
                  Depends xs f → f (run (moves s) A) ≢ f (run (moves s) B) →
                  Separator xs f A B
        shorten start [] f dep diff with diff (dep ((λ ()) , (λ ())))
        ... | ()
        shorten start (_ ∷ _) f dep diff = witness start done diff
        shorten {A = A} {B} (retain {Z = Z} s z) xs f dep diff with filter xs (dec z)
        ... | unchanged h = shorten s xs f dep
          (λ eq → diff (trans (unit (run (moves s) A)) (trans eq (sym (unit (run (moves s) B))))))
          where
          unit : ∀ S → f (S ∩ Z) ≡ f S
          unit S = dep ((λ i a → fst a) , (λ i a → a , h i))
        ... | smaller {ys} c with shorten {A = A} {B} s ys (λ S → f (S ∩ Z))
          (λ { (ab , ba) → dep ((λ i a → ab (covers c i (snd a)) (fst a) , snd a) ,
                                  (λ i b → ba (covers c i (snd b)) (fst b) , snd b)) }) diff
        ...   | witness r t d = witness (retain r z) (kept c t) d
        shorten {A = A} {B} (supply {Z = Z} s z) xs f dep diff with filter xs (outside z)
        ... | unchanged h = shorten s xs f dep
          (λ eq → diff (trans (unit (run (moves s) A)) (trans eq (sym (unit (run (moves s) B))))))
          where
          unit : ∀ S → f (Join S Z) ≡ f S
          unit S = dep ((λ { i (first a) → a ; i (other b) → ⊥-elim (h i b) }) , (λ i → first))
        ... | smaller {ys} c = extend (shorten {A = A} {B} s ys (λ S → f (Join S Z))
          (λ { (ab , ba) → dep (lift ab , lift ba) }) diff)
          where
          lift : ∀ {S T : Pred} → (∀ {p} → p ∈ ys → S p → T p) →
                 ∀ {p} → p ∈ xs → Join S Z p → Join T Z p
          lift g i (other b) = other b
          lift g {p} i (first a) with dec z p
          ... | yes b = other b
          ... | no n = first (g (covers c i n) a)

          extend : Separator ys (λ S → f (Join S Z)) A B → Separator xs f A B
          extend (witness r t d) = witness (supply r z) (added c t) d

        short-separator : ∀ {X Y A B} xs → (∀ p → p ∈ xs) → (s : Reachable X Y) →
                          v (run (moves s) A) ≢ v (run (moves s) B) → Separator xs v A B
        short-separator xs cover s = shorten s xs v
          (λ { (ab , ba) → respect ((λ {p} → ab (cover p)) , (λ {p} → ba (cover p))) })

      empty-inventory : (∀ (p : Atom) → p ∈ []) → ∀ (k : Context) A B → v (run k A) ≡ v (run k B)
      empty-inventory cover k A B = respect ((λ {p} _ → impossible (cover p)) ,
                                              (λ {p} _ → impossible (cover p)))
        where
        impossible : ∀ {p : Atom} {P : Set} → p ∈ [] → P
        impossible ()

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
