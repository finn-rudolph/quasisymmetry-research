module

public import QS.Lib.AnalyticODE
public import QS.Lib.CauchyKovalevskayaCurve
public import Mathlib.Analysis.SpecialFunctions.Sqrt
public import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
public import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Inverse
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.ContDiff
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.MeasureTheory.Integral.DominatedConvergence
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-! Lane M327. M186's closed meridian (fact [0eb11dc3], `swarm/M186/review/shell.md`, "Closure
and shear") at `e = 1/2`, `m = 1`: the roots of the cubic `c(x)` in `x = ρ²` are `-v, 1/2, 3/2`.
The curve is parametrized by the angle `t` of `x = 1 + cos t / 2`, which builds in the signed
square root across the two turning points:
`ρ(t) = √(1 + cos t / 2)`, `z(t) = -(1/4) ∫₀ᵗ (v + cos τ)/√(1 + v + cos τ / 2) dτ`.
It closes when `∫₀^π (v + cos)/√(1 + v + cos / 2) = 0`, which has a root `v ∈ (0, 1)` by the
intermediate value theorem. The arclength reparametrization is analytic by Mathlib's analytic
inverse function theorem. -/

@[expose] public section

namespace QS.UnitShell.Meridian

open Set Filter Topology Real QS.CK
open scoped ContDiff

noncomputable section

/-- The integrand of the height. -/
def w (v t : ℝ) : ℝ := (v + Real.cos t) / Real.sqrt (1 + v + Real.cos t / 2)

/-- The closing integral, `v + 2e⟨cos⟩` of M186 up to a positive factor. -/
def closing (v : ℝ) : ℝ := ∫ t in (0 : ℝ)..π, w v t

/-- The radius `ρ = √x`, `x = 1 + cos t / 2`. -/
def rad (t : ℝ) : ℝ := Real.sqrt (1 + Real.cos t / 2)

/-- The height. -/
def height (v t : ℝ) : ℝ := -(1 / 4) * ∫ τ in (0 : ℝ)..t, w v τ

/-- The meridian by the angle. -/
def curve (v t : ℝ) : ℝ × ℝ := (rad t, height v t)

/-- The derivative of the radius. -/
def rad' (t : ℝ) : ℝ := -Real.sin t / (4 * rad t)

/-- M186's `L = (e² + v + v²/4)^(-1/2)` at `e = 1/2`. -/
def scale (v : ℝ) : ℝ := 1 / Real.sqrt (1 / 4 + v + v ^ 2 / 4)

/-- `P(0) = Pm/2·2`, `K(0) = L(1 - v/2)`, `a(0) = mL²v(1 - e²)` at `m = 1`, `e = 1/2`. -/
def P0 (v : ℝ) : ℝ := 2 * scale v
def K0 (v : ℝ) : ℝ := scale v * (1 - v / 2)
def a0 (v : ℝ) : ℝ := 3 * scale v ^ 2 * v / 4

/-! ### Elementary facts -/

theorem one_add_cos_half_pos (t : ℝ) : 0 < 1 + Real.cos t / 2 := by
  have := Real.neg_one_le_cos t
  linarith

theorem rad_pos (t : ℝ) : 0 < rad t := Real.sqrt_pos.mpr (one_add_cos_half_pos t)

theorem rad_sq (t : ℝ) : rad t ^ 2 = 1 + Real.cos t / 2 :=
  Real.sq_sqrt (one_add_cos_half_pos t).le

theorem w_den_pos {v : ℝ} (hv : 0 ≤ v) (t : ℝ) : 0 < 1 + v + Real.cos t / 2 := by
  have := one_add_cos_half_pos t
  linarith

theorem scale_sq {v : ℝ} (hv : 0 ≤ v) : scale v ^ 2 * (1 / 4 + v + v ^ 2 / 4) = 1 := by
  have hp : 0 < 1 / 4 + v + v ^ 2 / 4 := by positivity
  simp only [scale, div_pow, one_pow, Real.sq_sqrt hp.le]
  field_simp

theorem scale_pos (v : ℝ) (hv : 0 ≤ v) : 0 < scale v := by
  have hp : 0 < 1 / 4 + v + v ^ 2 / 4 := by positivity
  simp only [scale]
  positivity

theorem a0_pos {v : ℝ} (hv : v ∈ Ioo (0 : ℝ) 1) : 0 < a0 v := by
  have := scale_pos v hv.1.le
  simp only [a0]
  have := hv.1
  positivity

/-- `a(0) < x₋ = 1/2 ≤ ρ²`. -/
theorem a0_lt {v : ℝ} (hv : v ∈ Ioo (0 : ℝ) 1) (t : ℝ) : a0 v < rad t ^ 2 := by
  have hs := scale_sq hv.1.le
  have hl : a0 v < 1 / 2 := by
    have hp : 0 < 1 / 4 + v + v ^ 2 / 4 := by nlinarith [hv.1]
    have key : 3 * v / 4 < (1 / 2) * (1 / 4 + v + v ^ 2 / 4) := by nlinarith [hv.1, hv.2]
    have h2 : a0 v * (1 / 4 + v + v ^ 2 / 4) = 3 * v / 4 := by
      simp only [a0]; linear_combination (3 * v / 4) * hs
    nlinarith
  rw [rad_sq]
  have := Real.neg_one_le_cos t
  linarith

/-! ### The closing parameter -/

/-- `∫₀^π cos t / √(1 + cos t / 2) dt < 0`, by pairing `t` with `π - t`. -/
theorem closing_zero : closing 0 < 0 := sorry

/-- At `v = 1` the integrand `(1 + cos)/√(…)` is positive inside. -/
theorem closing_one : 0 < closing 1 := sorry

theorem continuousOn_closing : ContinuousOn closing (Icc 0 1) := sorry

/-- **The closing parameter** `v ∈ (0, 1)` (M186: unique, by monotonicity; only existence is used). -/
theorem exists_closing : ∃ v ∈ Ioo (0 : ℝ) 1, closing v = 0 := by
  have := intermediate_value_Ioo (zero_le_one' ℝ) continuousOn_closing
  exact this ⟨closing_zero, closing_one⟩

/-! ### The curve by the angle -/

theorem w_analytic {v : ℝ} (hv : 0 ≤ v) (t : ℝ) : AnalyticAt ℝ (w v) t := sorry

theorem rad_analytic (t : ℝ) : AnalyticAt ℝ rad t := sorry

theorem height_analytic {v : ℝ} (hv : 0 ≤ v) (t : ℝ) : AnalyticAt ℝ (height v) t := sorry

theorem hasDerivAt_rad (t : ℝ) : HasDerivAt rad (rad' t) t := sorry

theorem hasDerivAt_height {v : ℝ} (hv : 0 ≤ v) (t : ℝ) :
    HasDerivAt (height v) (-(1 / 4) * w v t) t := sorry

theorem hasDerivAt_curve {v : ℝ} (hv : 0 ≤ v) (t : ℝ) :
    HasDerivAt (curve v) (rad' t, -(1 / 4) * w v t) t :=
  (hasDerivAt_rad t).prodMk (hasDerivAt_height hv t)

theorem curve_analytic {v : ℝ} (hv : 0 ≤ v) (t : ℝ) : AnalyticAt ℝ (curve v) t :=
  (rad_analytic t).prod (height_analytic hv t)

/-- The angle parametrization is regular: `ρ' = 0` only where `cos t = ±1`, and there
`w = (v ± 1)/√(…) ≠ 0`. -/
theorem speed_pos {v : ℝ} (hv : v ∈ Ioo (0 : ℝ) 1) (t : ℝ) :
    0 < lengthSq (rad' t, -(1 / 4) * w v t) := sorry

theorem curve_periodic {v : ℝ} (hv : 0 ≤ v) (hc : closing v = 0) :
    Function.Periodic (curve v) (2 * π) := sorry

/-- Embedding modulo `2π`: `ρ` fixes `cos t`, and the odd height is nonzero on `(0, π)`. -/
theorem curve_injective {v : ℝ} (hv : v ∈ Ioo (0 : ℝ) 1) (hc : closing v = 0) (t t' : ℝ)
    (h : curve v t = curve v t') : ∃ k : ℤ, t - t' = (k : ℝ) * (2 * π) := sorry

/-! ### Arclength -/

/-- **Analytic arclength reparametrization** of a regular, periodic, analytic plane curve that is
embedded modulo its period. -/
theorem exists_arclength {c c' : ℝ → ℝ × ℝ} {p : ℝ} (hp : 0 < p) (hper : Function.Periodic c p)
    (han : ∀ t, AnalyticAt ℝ c t) (hd : ∀ t, HasDerivAt c (c' t) t)
    (hreg : ∀ t, 0 < lengthSq (c' t))
    (hinj : ∀ t t', c t = c t' → ∃ k : ℤ, t - t' = (k : ℝ) * p) :
    ∃ (L : ℝ) (γ : ℝ → ℝ × ℝ) (T : ℝ → ℝ), 0 < L ∧ Function.Periodic γ L ∧
      (∀ s, AnalyticAt ℝ γ s) ∧ (∀ s r, γ s = γ r → ∃ k : ℤ, s - r = (k : ℝ) * L) ∧
      (∀ s, lengthSq (deriv γ s) = 1) ∧ Continuous T ∧ (∀ s, γ s = c (T s)) ∧
      Function.Surjective T := sorry

/-- M186's closed meridian by arclength. -/
theorem arclength {v : ℝ} (hv : v ∈ Ioo (0 : ℝ) 1) (hc : closing v = 0) :
    ∃ (L : ℝ) (γ : ℝ → ℝ × ℝ) (T : ℝ → ℝ), 0 < L ∧ Function.Periodic γ L ∧
      (∀ s, AnalyticAt ℝ γ s) ∧ (∀ s r, γ s = γ r → ∃ k : ℤ, s - r = (k : ℝ) * L) ∧
      (∀ s, lengthSq (deriv γ s) = 1) ∧ Continuous T ∧ (∀ s, γ s = curve v (T s)) ∧
      Function.Surjective T :=
  exists_arclength (by positivity) (curve_periodic hv.1.le hc) (curve_analytic hv.1.le)
    (hasDerivAt_curve hv.1.le) (speed_pos hv) (curve_injective hv hc)

end

end QS.UnitShell.Meridian
