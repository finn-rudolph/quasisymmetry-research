module

public import Mathlib.Analysis.Calculus.Deriv.Basic
public import Mathlib.Order.Interval.Set.Defs
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.LinearCombination

/-! Lane M250, companion 34 (`statements/ZeroPairingJoin.md`). The last step of the fixed-mode
argument, X155/continuation §3: "At any point with `k ≠ 0` the imaginary term `i n k` cannot
cancel a real coefficient of `u`. Such a point exists on a closed regular plane curve."

A closed regular `C²` plane curve `(x, y)` has a point where `x' y'' - y' x'' ≠ 0` (the
numerator of the signed curvature). If not, the velocity keeps the direction of `γ'(0)`: the
ratio `d² / (c² + d²)` of its components along and across `γ'(0)` is constant, so the
velocity's component along `γ'(0)` never vanishes and has positive integral over a period,
against `γ(P) = γ(0)`. General (no hypothesis of the problem); an input of the open
`zeroJoin_fixed_mode`. -/

public section

namespace QS

open Set

/-- **A closed regular plane curve is somewhere curved.** -/
theorem exists_curvature_ne_zero {x y u w u' w' : ℝ → ℝ} {P : ℝ} (hP : 0 < P)
    (hx : ∀ l, HasDerivAt x (u l) l) (hy : ∀ l, HasDerivAt y (w l) l)
    (hu : ∀ l, HasDerivAt u (u' l) l) (hw : ∀ l, HasDerivAt w (w' l) l)
    (hxP : x P = x 0) (hyP : y P = y 0) (hreg : ∀ l ∈ Icc 0 P, u l ≠ 0 ∨ w l ≠ 0) :
    ∃ l ∈ Icc 0 P, u l * w' l - w l * u' l ≠ 0 := by
  by_contra hcon
  have hcross : ∀ l ∈ Icc 0 P, u l * w' l - w l * u' l = 0 := fun l hl => by
    by_contra h; exact hcon ⟨l, hl, h⟩
  have hspeed : ∀ l ∈ Icc 0 P, 0 < u l ^ 2 + w l ^ 2 := by
    intro l hl
    rcases hreg l hl with h | h
    · have := pow_pos (abs_pos.2 h) 2; rw [sq_abs] at this; positivity
    · have := pow_pos (abs_pos.2 h) 2; rw [sq_abs] at this; positivity
  have h0 : (0 : ℝ) ∈ Icc 0 P := ⟨le_rfl, hP.le⟩
  set u0 := u 0 with hu0
  set w0 := w 0 with hw0
  have hn0 : 0 < u0 ^ 2 + w0 ^ 2 := hspeed 0 h0
  set c : ℝ → ℝ := fun l => u0 * w l - w0 * u l with hc
  set d : ℝ → ℝ := fun l => u0 * u l + w0 * w l with hd
  have hcd : ∀ l, c l ^ 2 + d l ^ 2 = (u0 ^ 2 + w0 ^ 2) * (u l ^ 2 + w l ^ 2) := by
    intro l; simp only [hc, hd]; ring
  have hc' : ∀ l, HasDerivAt c (u0 * w' l - w0 * u' l) l := fun l =>
    ((hw l).const_mul u0).sub ((hu l).const_mul w0)
  have hd' : ∀ l, HasDerivAt d (u0 * u' l + w0 * w' l) l := fun l =>
    ((hu l).const_mul u0).add ((hw l).const_mul w0)
  -- `φ = d² / (c² + d²)` is constant on `[0, P]`
  have hden : ∀ l ∈ Icc 0 P, c l * c l + d l * d l ≠ 0 := fun l hl => by
    have := hcd l; rw [sq, sq] at this; rw [this]; exact (mul_pos hn0 (hspeed l hl)).ne'
  have hφ : ∀ l ∈ Icc 0 P,
      HasDerivAt (fun t => d t * d t / (c t * c t + d t * d t)) 0 l := by
    intro l hl
    have h := ((hd' l).mul (hd' l)).div (((hc' l).mul (hc' l)).add ((hd' l).mul (hd' l)))
      (hden l hl)
    refine h.congr_deriv ?_
    rw [div_eq_zero_iff]
    left
    simp only [Pi.mul_apply, Pi.add_apply, hc, hd]
    linear_combination (-2 * (u0 * u l + w0 * w l) * (u0 * w l - w0 * u l) *
      (u0 ^ 2 + w0 ^ 2)) * hcross l hl
  have hconst := constant_of_has_deriv_right_zero
    (f := fun t => d t * d t / (c t * c t + d t * d t)) (a := 0) (b := P)
    (fun l hl => (hφ l hl).continuousAt.continuousWithinAt)
    (fun l hl => (hφ l (Ico_subset_Icc_self hl)).hasDerivWithinAt)
  have hc0 : c 0 = 0 := by simp only [hc]; ring
  -- so `d ≠ 0` on `[0, P]`
  have hdne : ∀ l ∈ Icc 0 P, d l ≠ 0 := by
    intro l hl hdl
    have h1 : d l * d l / (c l * c l + d l * d l) = d 0 * d 0 / (c 0 * c 0 + d 0 * d 0) :=
      hconst l hl
    have hd0 : d 0 ≠ 0 := by
      intro h; have := hden 0 h0; rw [hc0, h] at this; simp at this
    have h2 : d 0 * d 0 / (c 0 * c 0 + d 0 * d 0) = 1 := by
      rw [hc0, zero_mul, zero_add, div_self (mul_ne_zero hd0 hd0)]
    rw [h2, hdl, zero_mul, zero_div] at h1
    exact zero_ne_one h1
  have hdcont : Continuous d := continuous_iff_continuousAt.2 fun l => (hd' l).continuousAt
  have hdpos : ∀ l ∈ Icc 0 P, 0 < d l := by
    intro l hl
    by_contra hle
    push Not at hle
    have hd0 : 0 < d 0 := by
      have : d 0 = u0 ^ 2 + w0 ^ 2 := by simp only [hd]; ring
      rw [this]; exact hn0
    obtain ⟨z, hz, hdz⟩ := intermediate_value_Icc' hl.1 hdcont.continuousOn ⟨hle, hd0.le⟩
    exact hdne z ⟨hz.1, hz.2.trans hl.2⟩ hdz
  -- the integral of `d` over a period vanishes
  have hint : ∫ l in (0 : ℝ)..P, d l = u0 * (x P - x 0) + w0 * (y P - y 0) := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt
      (f := fun l => u0 * x l + w0 * y l)
      (fun l _ => ((hx l).const_mul u0).add ((hy l).const_mul w0))
      (hdcont.intervalIntegrable _ _)]
    ring
  rw [hxP, hyP, sub_self, sub_self, mul_zero, mul_zero, add_zero] at hint
  have hposI := intervalIntegral.intervalIntegral_pos_of_pos_on (hdcont.intervalIntegrable 0 P)
    (fun l hl => hdpos l (Ioo_subset_Icc_self hl)) hP
  linarith

end QS
