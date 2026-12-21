module

public import QS.Proofs.ClockCurveExclusionLocal
public import QS.Lib.ClockEndBalanceBounded
import Mathlib.Tactic.NormNum

/-! Local classification with the forced quartics from the fifth-order tests. -/

public section

namespace QS.ClockCurve.Curve.EndPlace

open Pressure

variable {u : Curve} (v : EndPlace u)

/-- B1, I §4 and the bounded side of C. Includes the two forced quartics. -/
theorem bounded_parameters (h6 : u.lvl = 4) (hk : v.o u.k < 0) (ht : u.T ∈ v.reg)
    (hs : v.small (u.x-c (-Complex.I*u.n)) ∨ v.small (u.x-c (Complex.I*u.n))) :
    v.small (u.x-c (-Complex.I*u.n)) ∧
      ((u.Half ∧ v.index u.k = 1/2) ∨ (u.Matched ∧ v.index u.k = 1)) :=
  v.stationary_parameters h6 Rates.Stationary.third_growth Rates.Stationary.third_leading
    Rates.Stationary.Reverse.verified Full.leadingN hk ht

theorem bounded_pole (h6 : u.lvl = 4) (hk : v.o u.k < 0) (ht : u.T ∈ v.reg) :
    (u.Half ∧ BoundedAt v (1/2)) ∨ (u.Matched ∧ BoundedAt v 0) := by
  have hy : v.small (u.Y/u.K) := by
    rw [div_eq_inv_mul]
    exact (v.inv_K hk).mul (v.Y_mem hk ht)
  obtain ⟨hx,h⟩ := v.bounded_parameters h6 hk ht (v.signed hk hy)
  rcases h with ⟨hh,he⟩ | ⟨hm,he⟩
  · refine Or.inl ⟨hh,?_⟩
    simpa only [he, Rat.cast_div,Rat.cast_one,Rat.cast_ofNat,
      show (1:ℂ)-1/2 = 1/2 by norm_num] using
        v.bounded_at hk ht (by rw [he]; norm_num) hx
  · refine Or.inr ⟨hm,?_⟩
    simpa only [he,Rat.cast_one,sub_self] using v.bounded_at hk ht he.le hx

theorem local_type (h6 : u.lvl = 4) (hi : HasIncrementsOn u.d u.J) : LocalType v := by
  have hk := v.k_pole hi
  by_cases ht : u.T ∈ v.reg
  · exact (v.bounded_pole h6 hk ht).imp id Or.inl
  right
  right
  rcases v.divergent_pole hk ht with h | ⟨t,r,L,h₁,h₂⟩
  · exact Or.inl h
  exact Or.inr ⟨r,L,h₁.full h₂⟩

end QS.ClockCurve.Curve.EndPlace
