module

public import QS.Proofs.AlgFastBranchStar
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/-! Secondary series. The middle system only requires orders three
and four, with the modified residual D rather than N. The two
outer systems end on the angular lines A0. -/

@[expose] public section

namespace QS.ParticularAlg.Fast.Branch.Signed.Path

open Pressure

noncomputable section

variable {K : Type} [Field K] [Algebra ℂ K]

theorem incompatible {x d : K} (hx : x ≠ 0)
    (h₃ : x^3*(6784*d+5809) = 0)
    (h₄ : x^4*(25346048*d^2+67412224*d+44820351) = 0) : False := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have h := (mul_eq_zero.mp h₃).resolve_left (pow_ne_zero _ hx)
  have e := (mul_eq_zero.mp h₄).resolve_left (pow_ne_zero _ hx)
  have hd : d = -5809/6784 := by linear_combination h/6784
  rw [hd] at e
  norm_num at e

variable {w : Polar} {u : Signed w} {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular} {N : Germ}

structure Outer (p : Path f χ N K) (γ : ℂ) : Prop where
  x : p.φ u.x₀ = 0
  y : p.φ u.y₀ = -4
  a : p.φ u.a₀ = 1
  b : p.φ u.b₀ = algebraMap ℂ _ γ * p.φ u.t₀
  moves : ∃ n, 0 < n ∧ p.coeff n u.t₀ ≠ 0

theorem Outer.land {p : Path f χ N K} {γ : ℂ} (l : p.Outer γ) (hc : γ = 1 ∨ γ = 3) :
    u.Landing f.δ p.P := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  have hi : u.b₀-algebraMap ℂ _ γ*u.t₀ ∈ p.P := by
    rw [p.kernel,sub_image,map_mul,p.φ.commutes,l.b,sub_self]
  have he := (p.kernel _).mp (p.curve.stable _ hi)
  rw [sub_diff,f.δ.leibniz,f.δ.map_algebraMap,smul_zero,add_zero,smul_eq_mul,
    f.dt,f.db,rate₀,sub_image,sub_image,map_mul,map_mul,sub_image,map_mul,map_mul,sub_image,map_pow,
    map_one,p.φ.commutes,l.a,l.b] at he
  obtain ⟨n,hn,ht⟩ := l.moves
  apply p.landing _ _ hn ht
  · refine ⟨l.x,?_,?_,?_⟩
    · rw [p.kernel,map_add,map_mul,map_ofNat,l.a,l.y]; ring
    · simp only [p.kernel,sub_image,map_mul,map_add,map_pow,map_ofNat,l.y,l.b]
      rcases hc with rfl|rfl <;> simp only [map_one,map_ofNat] at he ⊢ <;> linear_combination 16*he
    simp only [p.kernel,sub_image,map_mul,map_add,map_pow,map_ofNat,l.y,l.b]
    rcases hc with rfl|rfl <;> simp only [map_one,map_ofNat] <;> ring
  rw [p.kernel,l.y]
  intro hh
  apply pos (K := K) 4 (by decide)
  push_cast
  linear_combination -hh

section Recurrence

variable {d : PressureData} {J : Set ℝ} {s : ℝ} {h : Chart d J s}
  {u : Signed (polar h)} {χ : u.horizon →ₐ[ℂ] ℂ} {f : u.Regular}
  (p : Path f χ (residual d s) K)

theorem rim_series (g : u.Rim χ) :
    AngularRows u p.P ∧ p.coeff 2 u.t₀ ≠ 0 ∧ p.coeff 2 u.y₀ ≠ 0 := sorry

theorem left_series (g : u.Side χ 1) : p.Outer 1 := sorry

theorem middle_series (g : u.Side χ 2) :
    p.coeff 1 u.x₀ ≠ 0 ∧ ∃ D : K,
      p.coeff 1 u.x₀^3*(6784*D+5809) = 0 ∧
      p.coeff 1 u.x₀^4*(25346048*D^2+67412224*D+44820351) = 0 := sorry

theorem right_coefficients (g : u.Side χ 3) :
    p.coeff 2 u.x₀ = 0 ∧ 51*p.coeff 2 u.y₀^3 = 0 := sorry

theorem right_series (g : u.Side χ 3) (hx : p.coeff 2 u.x₀ = 0)
    (hy : p.coeff 2 u.y₀ = 0) : p.Outer 3 := sorry

theorem second (g : u.Secondary χ) : u.Landing f.δ p.P := by
  let _ := charZero_of_injective_algebraMap (algebraMap ℂ K).injective
  rcases g with g|g|g|g
  · obtain ⟨a,ht,hy⟩ := p.rim_series g
    exact p.landing a (p.nonzero hy) (by decide : 0 < 2) ht
  · exact (p.left_series g).land (.inl rfl)
  · obtain ⟨hx,D,h₃,h₄⟩ := p.middle_series g
    exact (incompatible hx h₃ h₄).elim
  obtain ⟨hx,hy⟩ := p.right_coefficients g
  have he := eq_zero_of_pow_eq_zero ((mul_eq_zero.mp hy).resolve_left (by norm_num))
  exact (p.right_series g hx he).land (.inr rfl)

end Recurrence

end

end QS.ParticularAlg.Fast.Branch.Signed.Path
