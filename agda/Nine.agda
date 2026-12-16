{-# OPTIONS --safe --without-K #-}
module Nine where

open import Base

Cell : Set
Cell = Three × Three

Edge Apart : Cell → Cell → Set
Edge  x y = Fork (fst x) (fst y) × Chain (snd x) (snd y)
Apart x y = (fst x ≢ fst y) × (snd x ≢ snd y)

private
  flip : ∀ {x y : Three} → x ≢ y → y ≢ x
  flip d eq = d (sym eq)

  -- Give the six cases names so the coverage checker can discard
  -- impossible combinations in the three-colour argument.
  data Diff : Three → Three → Set where
    a-b : Diff a b
    b-a : Diff b a
    a-c : Diff a c
    c-a : Diff c a
    b-c : Diff b c
    c-b : Diff c b

  data Comparison (x y : Three) : Set where
    same : x ≡ y → Comparison x y
    different : Diff x y → x ≢ y → Comparison x y

  compare : (x y : Three) → Comparison x y
  compare a a = same refl
  compare a b = different a-b (λ ())
  compare a c = different a-c (λ ())
  compare b a = different b-a (λ ())
  compare b b = same refl
  compare b c = different b-c (λ ())
  compare c a = different c-a (λ ())
  compare c b = different c-b (λ ())
  compare c c = same refl

  cases : ∀ {x y : Three} → x ≢ y → Diff x y
  cases {x} {y} d with compare x y
  ... | same e = ⊥-elim (d e)
  ... | different p _ = p

  -- Two cells avoiding the same two distinct colours must agree.
  third : ∀ {i j p q} → Diff i j → Diff i p → Diff j p →
                        Diff i q → Diff j q → p ≡ q
  third a-b a-c b-c a-c b-c = refl
  third b-a b-c a-c b-c a-c = refl
  third a-c a-b c-b a-b c-b = refl
  third c-a c-b a-b c-b a-b = refl
  third b-c b-a c-a b-a c-a = refl
  third c-b c-a b-a c-a b-a = refl

  unique : ∀ {i j p q : Three} → i ≢ j → i ≢ p → j ≢ p →
                                 i ≢ q → j ≢ q → p ≡ q
  unique d e g h k = third (cases d) (cases e) (cases g) (cases h) (cases k)

  -- A colouring separates cells in different rows and columns.
  -- If row r varies at a and b, the colour determines the column.
  module Board (h : Three → Three → Three)
               (safe : ∀ {x y i j} → x ≢ y → i ≢ j → h x i ≢ h y j)
               (r s t : Three) (rs : r ≢ s) (rt : r ≢ t) (st : s ≢ t)
               (varies : h r a ≢ h r b) where

    -- If row r has equal colours at u and w but a different one at v,
    -- cells (s,w) and (t,u) are both forced to take the third colour.
    extend : ∀ {u v w} → u ≢ v → u ≢ w → v ≢ w →
                        h r u ≢ h r v → h r u ≢ h r w
    extend uv uw vw d e =
      safe st (flip uw)
        (unique d (safe rs uw) (safe rs vw)
                  (λ p → safe rt (flip uw) (trans (sym e) p)) (safe rt (flip uv)))

    ac' : h r a ≢ h r c
    ac' = extend (λ ()) (λ ()) (λ ()) varies

    bc' : h r b ≢ h r c
    bc' = extend (λ ()) (λ ()) (λ ()) (flip varies)

    separates : ∀ {i j} → Diff i j → h r i ≢ h r j
    separates a-b = varies
    separates b-a = flip varies
    separates a-c = ac'
    separates c-a = flip ac'
    separates b-c = bc'
    separates c-b = flip bc'

    -- Every other row is now forced, column by column.
    forced : ∀ {x} → r ≢ x → (i : Three) → h r i ≡ h x i
    forced d a = unique bc' (flip varies) (flip ac') (safe d (λ ())) (safe d (λ ()))
    forced d b = unique ac' varies (flip bc') (safe d (λ ())) (safe d (λ ()))
    forced d c = unique varies ac' bc' (safe d (λ ())) (safe d (λ ()))

    column : (x i : Three) → h r i ≡ h x i
    column x i with compare r x
    ... | same e = cong (λ y → h y i) e
    ... | different _ d = forced d i

    recover : ∀ {x y i j} → h x i ≡ h y j → i ≡ j
    recover {x} {y} {i} {j} eq with compare i j
    ... | same e = e
    ... | different d _ =
      ⊥-elim (separates d (trans (column x i) (trans eq (sym (column y j)))))

  -- Every fork source differs from every fork target.
  source-target : ∀ {i j k l} → Fork i j → Fork k l → i ≢ l
  source-target ab ab = λ ()
  source-target ab ac = λ ()
  source-target ac ab = λ ()
  source-target ac ac = λ ()

  -- A chain source determines its successor.
  next : ∀ {i j k l} → Chain i j → Chain k l → i ≡ k → j ≡ l
  next step₁ step₁ refl = refl
  next step₂ step₂ refl = refl

  pair : ∀ {x y : Cell} → fst x ≡ fst y → snd x ≡ snd y → x ≡ y
  pair {x , i} {y , j} refl refl = refl

-- Every endomorphism of the nine-cell product is injective.
injective : (f : Cell → Cell) →
        (∀ {x y} → Edge x y → Edge (f x) (f y)) →
        (∀ {x y} → Apart x y → Apart (f x) (f y)) →
        ∀ {x y} → f x ≡ f y → x ≡ y
injective f edges apart {x} {y} eq =
  pair {x} {y}
       (Row.recover {snd x} {snd y} {fst x} {fst y} (cong fst eq))
       (Col.recover {fst x} {fst y} {snd x} {snd y} (cong snd eq))
  where
    e₁ : Edge (f (a , a)) (f (b , b))
    e₁ = edges {a , a} {b , b} (ab , step₁)

    e₂ : Edge (f (a , b)) (f (c , c))
    e₂ = edges {a , b} {c , c} (ac , step₂)

    -- The first coordinate varies down column b. Apply Board transposed.
    module Row = Board (λ i u → fst (f (u , i)))
      (λ {i j u v} ij uv → fst (apart {u , i} {v , j} (uv , ij)))
      b a c (λ ()) (λ ()) (λ ()) (source-target (fst e₂) (fst e₁))

    -- The second coordinate varies along row a, since equality would
    -- identify the successors at the apart cells (b,b) and (c,c).
    module Col = Board (λ u i → snd (f (u , i)))
      (λ {u v i j} uv ij → snd (apart {u , i} {v , j} (uv , ij)))
      a b c (λ ()) (λ ()) (λ ())
      (λ e → snd (apart {b , b} {c , c} ((λ ()) , (λ ())))
                 (next (snd e₁) (snd e₂) e))
