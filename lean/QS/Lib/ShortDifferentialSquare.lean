module

public import Mathlib.Algebra.Polynomial.Degree.SmallDegree
public import Mathlib.RingTheory.Derivation.Basic
public import Mathlib.Analysis.Complex.Polynomial.Basic
import Mathlib.RingTheory.UniqueFactorizationDomain.Multiplicity
import Mathlib.Tactic.ComputeDegree
import Mathlib.Tactic.LinearCombination

/-! A square of degree at most three constrained by a Riccati derivation.
Clearing the linear differential identity first avoids extending any place. -/

@[expose] public section
namespace QS.ShortSquare
open Polynomial

noncomputable def poly4 (b₀ b₁ b₂ b₃ b₄ : ℂ) : ℂ[X] :=
  C b₀ + C b₁*X + C b₂*X^2 + C b₃*X^3 + C b₄*X^4

theorem coeffs {b₀ b₁ b₂ b₃ b₄ : ℂ} (hp : poly4 b₀ b₁ b₂ b₃ b₄ = 0) :
    b₀ = 0 ∧ b₁ = 0 ∧ b₂ = 0 ∧ b₃ = 0 ∧ b₄ = 0 := by
  have h (i : ℕ) := congrArg (fun p : ℂ[X] => p.coeff i) hp
  refine ⟨?_,?_,?_,?_,?_⟩
  all_goals first
    | simpa [poly4,coeff_add,coeff_C_mul,coeff_C,coeff_X,coeff_X_pow] using h 0
    | simpa [poly4,coeff_add,coeff_C_mul,coeff_C,coeff_X,coeff_X_pow] using h 1
    | simpa [poly4,coeff_add,coeff_C_mul,coeff_C,coeff_X,coeff_X_pow] using h 2
    | simpa [poly4,coeff_add,coeff_C_mul,coeff_C,coeff_X,coeff_X_pow] using h 3
    | simpa [poly4,coeff_add,coeff_C_mul,coeff_C,coeff_X,coeff_X_pow] using h 4

variable {R : Type} [Field R] (ι : ℂ →+* R) (x : R)

noncomputable abbrev ev := eval₂RingHom ι x

theorem ev_C (c : ℂ) : ev ι x (C c) = ι c := eval₂_C ..
theorem ev_X : ev ι x X = x := eval₂_X ..

theorem ev4 (b₀ b₁ b₂ b₃ b₄ : ℂ) : ev ι x (poly4 b₀ b₁ b₂ b₃ b₄) =
    ι b₀ + ι b₁*x + ι b₂*x^2 + ι b₃*x^3 + ι b₄*x^4 := by
  simp only [poly4,map_add,map_mul,map_pow,ev_C,ev_X]

theorem compare_coeffs (hi : Function.Injective (ev ι x)) (b₀ b₁ b₂ b₃ b₄ : ℂ)
    (h : ι b₀ + ι b₁*x + ι b₂*x^2 + ι b₃*x^3 + ι b₄*x^4 = 0) :
    b₀ = 0 ∧ b₁ = 0 ∧ b₂ = 0 ∧ b₃ = 0 ∧ b₄ = 0 := by
  apply coeffs
  apply hi
  rwa [ev4,map_zero]

private theorem square_root (hi : Function.Injective (ev ι x))
    {w : R} {A N V : ℂ[X]} (hA : A ≠ 0) (hd : ev ι x A*w = ev ι x N)
    (hs : w^2 = ev ι x V) (hv : V.natDegree ≤ 3) :
    ∃ a b : ℂ, w = ι a*x+ι b := by
  have ht : N^2 = A^2*V := by
    apply hi
    rw [map_mul,map_pow,map_pow,← hd,← hs,mul_pow]
  obtain ⟨P,hP⟩ := (UniqueFactorizationMonoid.pow_dvd_pow_iff_dvd (by decide : 2 ≠ 0)).mp
    (show A^2 ∣ N^2 from ⟨V,ht⟩)
  have ha : ev ι x A ≠ 0 := fun h => hA (hi (h.trans (map_zero _).symm))
  rw [hP,map_mul] at hd
  have hw := mul_left_cancel₀ ha hd
  have hp : P^2 = V := hi (by rw [map_pow,← hw,hs])
  rw [← hp,natDegree_pow] at hv
  obtain ⟨a,b,hab⟩ := exists_eq_X_add_C_of_natDegree_le_one (show P.natDegree ≤ 1 by omega)
  refine ⟨a,b,?_⟩
  rw [hw,hab,map_add,map_mul,ev_C,ev_X,ev_C]

theorem affine (hi : Function.Injective (ev ι x)) (D : Derivation ℤ R R)
    (dc : ∀ c, D (ι c) = 0) {h : ℂ} (dx : D x = ι h-x^2)
    (w : R) (U : ℂ[X]) (dw : D w = -3*x*w + ev ι x U)
    (b₀ b₁ b₂ b₃ : ℂ) (hs : w^2 = ι b₀ + ι b₁*x + ι b₂*x^2 + ι b₃*x^3) :
    ∃ a b : ℂ, w = ι a*x+ι b := by
  let N := poly4 (b₁*h) (2*b₂*h+6*b₀) (3*b₃*h+5*b₁) (4*b₂) (3*b₃)
  have hd := congrArg D hs
  simp only [map_add,D.leibniz,D.leibniz_pow,smul_eq_mul,nsmul_eq_mul,Nat.cast_ofNat,
    Nat.reduceSub,pow_one,dc,dx,dw,mul_zero,zero_mul,add_zero,zero_add] at hd
  have H : ev ι x (2*U)*w = ev ι x N := by
    simp only [N,ev4,map_add,map_mul,map_ofNat]
    linear_combination hd + 6*x*hs
  by_cases hu : 2*U = 0
  · rw [hu,map_zero,zero_mul] at H
    have hn : N = 0 := hi (H.symm.trans (map_zero _).symm)
    obtain ⟨_,h₁,h₂,h₃,h₄⟩ := coeffs hn
    have h3 : b₃ = 0 := by linear_combination h₄/3
    have h2 : b₂ = 0 := by linear_combination h₃/4
    rw [h2] at h₁
    rw [h3] at h₂
    have h1 : b₁ = 0 := by linear_combination h₂/5
    have h0 : b₀ = 0 := by linear_combination h₁/6
    simp [h0,h1,h2,h3] at hs
    exact ⟨0,0,by simpa using hs⟩
  · let V := poly4 b₀ b₁ b₂ b₃ 0
    apply square_root ι x hi hu H (V := V)
    · simpa only [V,ev4,map_zero,zero_mul,add_zero] using hs
    · simp only [V,poly4,map_zero,zero_mul,add_zero]
      compute_degree

end QS.ShortSquare
