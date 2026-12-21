{-# OPTIONS --safe --without-K #-}
module EvidenceLattice where

open import Base using (fst; snd)
open import Councils
open import KnowledgeOrder using (Inclusion; transport; module Semantics)
open import GrantSupports

infixr 6 _∩_
_∩_ : Scope → Scope → Scope
(Γ ∩ Δ) g = Γ g × Δ g

Shared : Scope → Scope → Signed → Set
Shared Γ Δ s = Derive Γ s × Derive Δ s

intersection-sound : ∀ {Γ Δ s} → Derive (Γ ∩ Δ) s → Shared Γ Δ s
intersection-sound d = transport fst d , transport snd d

-- For a particular pair, the missing direction amounts to finding one
-- finite support available on both sides. It can differ from either proof.
Recover : Scope → Scope → Signed → Set
Recover Γ Δ s = Shared Γ Δ s → Derive (Γ ∩ Δ) s

common-support : ∀ {Γ Δ s} →
  (Recover Γ Δ s → Shared Γ Δ s → Trace (Γ ∩ Δ) s) ×
  ((Shared Γ Δ s → Trace (Γ ∩ Δ) s) → Recover Γ Δ s)
common-support = (λ recover pq → Semantics.least collect (recover pq)) ,
                 (λ find pq → transport (origin (find pq)) (replay (find pq)))

-- With a minimal left side, recovery forces every one of its grants
-- to occur on the right.
minimal-inclusion : ∀ {M Δ s} → Minimal M s → Derive (M ∩ Δ) s → Inclusion M Δ
minimal-inclusion m d x = snd (needed m fst d x)

-- Fix a universe of available grants and allow arbitrary subcontexts.
ExactBelow : Scope → Signed → Set₁
ExactBelow Ω s = ∀ {Γ Δ} → Inclusion Γ Ω → Inclusion Δ Ω → Recover Γ Δ s

record LeastBelow (Ω M : Scope) (s : Signed) : Set₁ where
  constructor least-support
  field
    available : Inclusion M Ω
    sufficient : Derive M s
    required : ∀ {Γ} → Inclusion Γ Ω → Derive Γ s → Inclusion M Γ

exact-implies-least : ∀ {Ω M s} → Inclusion M Ω → Minimal M s →
                      ExactBelow Ω s → LeastBelow Ω M s
exact-implies-least i m exact = least-support i (proof m)
  (λ j d → minimal-inclusion m (exact i j (proof m , d)))

least-implies-exact : ∀ {Ω M s} → LeastBelow Ω M s → ExactBelow Ω s
least-implies-exact (least-support _ d required) i j (p , q) =
  transport (λ x → required i p x , required j q x) d

module PassionGap where
  open Passion using (Separate; event; identity; suffering; twoGrants)

  Other = Member (fork (leaf (local identity))
                       (leaf (local (affirm (p-crucified t-word t-human)))))

  shared-identity : (Separate ∩ Other) (local identity)
  shared-identity = left here , left here

  missing : Other (local suffering) → ⊥
  missing (left ())
  missing (right ())

  passion-gap : Shared Separate Other event × (Derive (Separate ∩ Other) event → ⊥)
  passion-gap = (proof m , rule-cross (given (right here))) ,
                (λ d → missing (minimal-inclusion m d (right here)))
    where
    m = toPremises twoGrants
