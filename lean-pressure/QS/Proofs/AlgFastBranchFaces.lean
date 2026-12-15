module

public import QS.Proofs.AlgFastBranchDirection
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Principal faces at unit generic curvature. Small means strict
positive order, including zero. The residue field of a place need
not be the complex numbers. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch

open LaurentSeries MomentField

noncomputable section

namespace Place

variable {k G x y : Germ} {v : Place k G}

theorem Small.prime (h : v.Small (x*y)) : v.Small x ∨ v.Small y := by
  by_cases hx : x = 0
  · exact .inl (.inl hx)
  by_cases hy : y = 0
  · exact .inr (.inl hy)
  have he := h.resolve_left (mul_ne_zero hx hy)
  rw [v.order.mul _ _ hx hy] at he
  by_cases h₁ : 0 < v.o x
  · exact .inl (.inr h₁)
  exact .inr (.inr (lt_of_lt_of_le he (add_le_of_nonpos_left (le_of_not_gt h₁))))

theorem Small.times (h : v.Small x) (c : Germ) (hc : c ∈ base k) : v.Small (c*x) :=
  h.scale (v.bounded hc)

theorem Small.two (h : v.Small x) : v.Small (2*x) := h.times _ (ofNat_mem _ _)

theorem Small.square (h : v.Small (x^2)) : v.Small x := by
  rw [sq] at h
  exact h.prime.elim id id

theorem root (h : v.Small (1+x^2)) : ∃ j : ℂ, j^2 = -1 ∧ v.At x (-j) := by
  let i := algebraMap ℂ Germ Complex.I
  have hi : i^2 = -1 := by unfold i; rw [← map_pow,Complex.I_sq,map_neg,map_one]
  rw [show 1+x^2 = (x- -i)*(x-i) by linear_combination hi] at h
  rcases h.prime with h|h
  · exact ⟨Complex.I,Complex.I_sq,by rw [At,map_neg]; exact h⟩
  exact ⟨-Complex.I,by rw [neg_sq,Complex.I_sq],by rw [neg_neg]; exact h⟩

end Place

variable {w : Polar}

structure FiniteFace (w : Polar) (v : Place w.k w.G) : Prop where
  hp : w.p ≠ 0
  pole : v.Small w.c
  x : OrdGe v.o w.x 0
  t : OrdGe v.o w.v 0
  a : OrdGe v.o w.a 0
  b : OrdGe v.o w.B 0
  s : OrdGe v.o w.S 0

structure Angle (w : Polar) (v : Place w.k w.G) : Prop where
  x : v.Small w.x
  a : v.Small w.a
  s : v.Small (w.S+2*w.B)
  eq : v.Small ((w.B+2*w.v)^2-2*(1+w.v^2))

structure Isotropic (v : Place w.k w.G) (u : Signed w) : Prop where
  t : v.At w.v (-u.j)
  b : v.Small (w.B-u.J*(w.a+2))
  s : v.Small (w.S-u.J*(w.x*(1+w.a)/2+2*w.a-2*w.a^2-4))
  conic : v.Small (4*w.a+w.a*w.x+w.x)

structure Station (w : Polar) (v : Place w.k w.G) (x a t : ℂ) : Prop where
  xval : v.At w.x x
  aval : v.At w.a a
  tval : v.At (w.v^2) t
  b : v.Small w.B
  s : v.Small w.S

structure Isolated (w : Polar) (v : Place w.k w.G) : Prop where
  hT : w.T ≠ 0
  pole : v.Small w.T⁻¹
  x : v.Small (w.X/w.T)
  p : v.Small (w.p/w.T)
  a : v.Small (w.α/w.T)
  b : v.Small (w.β/w.T)
  s : v.Small (derivative ℂ w.β/w.T^2)

structure LargeTilt (w : Polar) (v : Place w.k w.G) : Prop where
  hX : w.X ≠ 0
  pole : v.Small w.X⁻¹
  t : v.Small (w.T/w.X)
  p : v.Small (w.p/w.X)
  a : v.Small (w.α/w.X)
  b : v.Small (w.β/w.X)
  s : v.Small (derivative ℂ w.β/w.X^2)

structure Vertical (w : Polar) (v : Place w.k w.G) (ρ : Germ) : Prop where
  nonzero : ρ ≠ 0
  pole : v.Small ρ⁻¹
  x : v.Small (w.X/ρ)
  t : v.Small (w.T/ρ)
  p : v.Small (w.p/ρ)
  a : OrdGe v.o (w.α/ρ) 0
  b : OrdGe v.o (w.β/ρ) 0
  s : OrdGe v.o (derivative ℂ w.β/ρ^2) 0
  eq : v.Small ((derivative ℂ w.β/ρ^2)^2+4*(w.α/ρ)^4)

inductive Face (w : Polar) (v : Place w.k w.G) : Prop
  | angle : FiniteFace w v → Angle w v → Face w v
  | iso (u : Signed w) : FiniteFace w v → Isotropic v u → Face w v
  | stationary : FiniteFace w v →
      (Station w v 0 (2/3) (-145/117) ∨ Station w v 1 1 0) → Face w v
  | isolated : Isolated w v → Face w v
  | tilt : LargeTilt w v → Face w v
  | alpha : Vertical w v w.α → Face w v
  | beta : Vertical w v w.β → v.Small (w.α/w.β) → Face w v

end

end QS.ParticularAlg.Fast.Branch
