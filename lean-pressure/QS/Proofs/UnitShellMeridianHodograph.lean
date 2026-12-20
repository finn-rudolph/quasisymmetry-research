module

public import QS.Proofs.UnitShellMeridianCurve
public import QS.Lib.CauchyKovalevskayaUnique
public import QS.Lib.CauchyKovalevskayaTube
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.InverseFunctionTheorem.FDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

/-! Lane M327. M186's integrable solution near one point of the meridian (`swarm/M186/review/
shell.md`, "What must hold at the join"): with `f = ρ(K(ψ) - P(ψ)ρ²/2)` and
`c = ρ² - a(ψ) - f²`, the lifts `∂ρ + f ∂ψ`, `∂z + √c ∂ψ` commute when the normalized profile
system `K² - 1 - aK' + Ka'/2 = 0`, `K' - 2KP + aP'/2 - Pa'/4 = 0`, `3P²/4 - P'/2 = 0` holds
(`commutator`: `2 f_ψ c = c_ρ + f c_ψ`). A solution with `∇φ = (f, √c)` is the first component of
the inverse of the hodograph map `(ψ, t) ↦ (r(t), z(t) + Y(ψ, t))`, where `Y_ψ = 1/√c(r(t), ψ)`
and `Y(0, ·) = 0` (analytic parametric primitive, `QS.AnalyticODE`): the commutator gives
`Y_t = -r' f/√c - z'` (its `ψ`-derivative vanishes and it holds at `ψ = 0` by the curve
equation). Then unit strength is `f² + c + a = ρ²` and the Grad–Shafranov equation is
`Δφ = f_ρ - a'/2`. -/

@[expose] public section

namespace QS.UnitShell.Meridian

open Set Filter Topology Real QS.CK

noncomputable section

/-- M186's `f = ψ_ρ = ρ(K - Px/2)`. -/
def fF (K P : ℝ → ℝ) (ρ ψ : ℝ) : ℝ := ρ * (K ψ - P ψ * ρ ^ 2 / 2)

/-- M186's `c = x - a - f² = ψ_z²` (`Φ = 1`). -/
def cF (K P a : ℝ → ℝ) (ρ ψ : ℝ) : ℝ := ρ ^ 2 - a ψ - fF K P ρ ψ ^ 2

/-! ### The commutator identity -/

/-- **The lifts commute**: `2 f_ψ c = c_ρ + f c_ψ` from the normalized profile system, with
`f_ψ = ρ(K' - P'ρ²/2)`, `c_ρ = 2ρ - 2 f f_ρ`, `f_ρ = K - 3Pρ²/2`, `c_ψ = -a' - 2 f f_ψ`. -/
theorem commutator {ρ K a P K' a' P' : ℝ} (e0 : K ^ 2 - 1 - a * K' + K * a' / 2 = 0)
    (e1 : K' - 2 * K * P + a * P' / 2 - P * a' / 4 = 0) (e2 : 3 * P ^ 2 / 4 - P' / 2 = 0) :
    2 * (ρ * (K' - P' * ρ ^ 2 / 2)) * (ρ ^ 2 - a - (ρ * (K - P * ρ ^ 2 / 2)) ^ 2) =
      (2 * ρ - 2 * (ρ * (K - P * ρ ^ 2 / 2)) * (K - 3 * P * ρ ^ 2 / 2)) +
      ρ * (K - P * ρ ^ 2 / 2) *
        (-a' - 2 * (ρ * (K - P * ρ ^ 2 / 2)) * (ρ * (K' - P' * ρ ^ 2 / 2))) := by
  linear_combination (2 * ρ) * e0 + (2 * ρ ^ 3) * e1 + (2 * ρ ^ 5) * e2

/-! ### Derivatives along lines -/

theorem hasDerivAt_row' {f : ℝ × ℝ → ℝ} {y : ℝ × ℝ} (hf : DifferentiableAt ℝ f y) :
    HasDerivAt (fun s => f (s, y.2)) (d₁ f y) y.1 :=
  hasDerivAt_row (f := f) (t := y.1) (r := y.2) hf

theorem hasDerivAt_col' {f : ℝ × ℝ → ℝ} {y : ℝ × ℝ} (hf : DifferentiableAt ℝ f y) :
    HasDerivAt (fun s => f (y.1, s)) (d₂ f y) y.2 :=
  hasDerivAt_col (f := f) (t := y.1) (r := y.2) hf

theorem d₁_eq_of_row {f : ℝ × ℝ → ℝ} {y : ℝ × ℝ} {v : ℝ} (hf : DifferentiableAt ℝ f y)
    (h : HasDerivAt (fun s => f (s, y.2)) v y.1) : d₁ f y = v :=
  Tube.fderiv_apply_e₁ hf h

theorem d₂_eq_of_col {f : ℝ × ℝ → ℝ} {y : ℝ × ℝ} {v : ℝ} (hf : DifferentiableAt ℝ f y)
    (h : HasDerivAt (fun s => f (y.1, s)) v y.2) : d₂ f y = v :=
  Tube.fderiv_apply_e₂ hf h

/-- `f` along a row, the flux moving with the radius. -/
theorem hasDerivAt_fF_row {K P u : ℝ → ℝ} {k p u' s₀ : ℝ} (hK : HasDerivAt K k (u s₀))
    (hP : HasDerivAt P p (u s₀)) (hu : HasDerivAt u u' s₀) :
    HasDerivAt (fun s => fF K P s (u s))
      (K (u s₀) - 3 * P (u s₀) * s₀ ^ 2 / 2 + s₀ * (k - p * s₀ ^ 2 / 2) * u') s₀ := by
  have h1 := hK.comp s₀ hu
  have h2 := hP.comp s₀ hu
  have h3 := (hasDerivAt_id' s₀).mul
    (h1.sub ((h2.mul ((hasDerivAt_id' s₀).mul (hasDerivAt_id' s₀))).div_const 2))
  have e : (fun s => fF K P s (u s)) = fun s => s * ((K ∘ u) s - (P ∘ u) s * (s * s) / 2) := by
    funext s; simp only [fF, Function.comp_apply]; ring
  rw [e]
  convert h3 using 1
  simp only [Function.comp_apply, Pi.mul_apply, Pi.sub_apply]
  ring

/-- `c` along a column at fixed radius. -/
theorem hasDerivAt_cF_col {K P a u : ℝ → ℝ} {k p α u' ρ s₀ : ℝ} (hK : HasDerivAt K k (u s₀))
    (hP : HasDerivAt P p (u s₀)) (ha : HasDerivAt a α (u s₀)) (hu : HasDerivAt u u' s₀) :
    HasDerivAt (fun s => cF K P a ρ (u s))
      ((-α - 2 * fF K P ρ (u s₀) * (ρ * (k - p * ρ ^ 2 / 2))) * u') s₀ := by
  have h1 := hK.comp s₀ hu
  have h2 := hP.comp s₀ hu
  have h4 := ha.comp s₀ hu
  have hf : HasDerivAt (fun s => ρ * ((K ∘ u) s - (P ∘ u) s * (ρ * ρ) / 2))
      (ρ * (k * u' - p * u' * (ρ * ρ) / 2)) s₀ :=
    ((h1.sub ((h2.mul_const (ρ * ρ)).div_const 2)).const_mul ρ)
  have h3 := ((hasDerivAt_const s₀ (ρ * ρ)).sub h4).sub (hf.mul hf)
  have e : (fun s => cF K P a ρ (u s)) = fun s => ρ * ρ - (a ∘ u) s -
      (ρ * ((K ∘ u) s - (P ∘ u) s * (ρ * ρ) / 2)) * (ρ * ((K ∘ u) s - (P ∘ u) s * (ρ * ρ) / 2)) := by
    funext s; simp only [cF, fF, Function.comp_apply]; ring
  rw [e]
  convert h3 using 1
  simp only [fF, Function.comp_apply]
  ring

/-- `c` along a moving radius at fixed flux. -/
theorem hasDerivAt_cF_rad {K P a r : ℝ → ℝ} {ψ r' t : ℝ} (hr : HasDerivAt r r' t) :
    HasDerivAt (fun t => cF K P a (r t) ψ)
      ((2 * r t - 2 * fF K P (r t) ψ * (K ψ - 3 * P ψ * r t ^ 2 / 2)) * r') t := by
  have hf : HasDerivAt (fun t => r t * (K ψ - P ψ * (r t * r t) / 2))
      (r' * (K ψ - P ψ * (r t * r t) / 2) + r t * -(P ψ * (r' * r t + r t * r') / 2)) t :=
    hr.mul ((((hr.mul hr).const_mul (P ψ)).div_const 2).const_sub (K ψ))
  have h3 := ((hr.mul hr).sub (hasDerivAt_const t (a ψ))).sub (hf.mul hf)
  have e : (fun t => cF K P a (r t) ψ) = fun t => r t * r t - a ψ -
      (r t * (K ψ - P ψ * (r t * r t) / 2)) * (r t * (K ψ - P ψ * (r t * r t) / 2)) := by
    funext s; simp only [cF, fF]; ring
  rw [e]
  convert h3 using 1
  simp only [fF]
  ring

/-- `f` along a column at fixed radius. -/
theorem hasDerivAt_fF_col {K P : ℝ → ℝ} {k p ρ ψ : ℝ} (hK : HasDerivAt K k ψ)
    (hP : HasDerivAt P p ψ) :
    HasDerivAt (fun ψ => fF K P ρ ψ) (ρ * (k - p * ρ ^ 2 / 2)) ψ := by
  have := (hK.sub ((hP.mul_const (ρ ^ 2)).div_const 2)).const_mul ρ
  exact this


/-! ### The hodograph map -/

theorem analyticAt_cF_comp {K P a r : ℝ → ℝ} {q : ℝ × ℝ} (hK : AnalyticAt ℝ K q.1)
    (hP : AnalyticAt ℝ P q.1) (ha : AnalyticAt ℝ a q.1) (hr : AnalyticAt ℝ r q.2) :
    AnalyticAt ℝ (fun q : ℝ × ℝ => cF K P a (r q.2) q.1) q := by
  have hR : AnalyticAt ℝ (fun q : ℝ × ℝ => r q.2) q := hr.comp_of_eq analyticAt_snd rfl
  have hK' : AnalyticAt ℝ (fun q : ℝ × ℝ => K q.1) q := hK.comp_of_eq analyticAt_fst rfl
  have hP' : AnalyticAt ℝ (fun q : ℝ × ℝ => P q.1) q := hP.comp_of_eq analyticAt_fst rfl
  have ha' : AnalyticAt ℝ (fun q : ℝ × ℝ => a q.1) q := ha.comp_of_eq analyticAt_fst rfl
  simp only [cF, fF]
  exact ((hR.fun_pow 2).fun_sub ha').fun_sub
    ((hR.fun_mul (hK'.fun_sub ((hP'.fun_mul (hR.fun_pow 2)).div_const))).fun_pow 2)

theorem analyticAt_invSqrt {C : ℝ × ℝ → ℝ} {q : ℝ × ℝ} (hC : AnalyticAt ℝ C q) (hpos : 0 < C q) :
    AnalyticAt ℝ (fun q => (Real.sqrt (C q))⁻¹) q :=
  ((hC.contDiffAt.sqrt hpos.ne').analyticAt).inv (Real.sqrt_pos.mpr hpos).ne'

/-- **The lifts commute along the flux**: the `ψ`-derivative of the defect
`Y_t + r' f/√c + z'` vanishes when `Y_ψ = 1/√c(r(t), ψ)`. -/
theorem lift_defect_deriv {K a P K' a' P' : ℝ → ℝ} {ε : ℝ}
    (dK : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt K (K' ψ) ψ)
    (da : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt a (a' ψ) ψ)
    (dP : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt P (P' ψ) ψ)
    (e0 : ∀ ψ ∈ Ioo (-ε) ε, K ψ ^ 2 - 1 - a ψ * K' ψ + K ψ * a' ψ / 2 = 0)
    (e1 : ∀ ψ ∈ Ioo (-ε) ε, K' ψ - 2 * K ψ * P ψ + a ψ * P' ψ / 2 - P ψ * a' ψ / 4 = 0)
    (e2 : ∀ ψ ∈ Ioo (-ε) ε, 3 * P ψ ^ 2 / 4 - P' ψ / 2 = 0)
    {r r' : ℝ → ℝ} {w : ℝ} {Y : ℝ × ℝ → ℝ} {q : ℝ × ℝ} (hq : q.1 ∈ Ioo (-ε) ε)
    (hcq : 0 < cF K P a (r q.2) q.1) (hrq : HasDerivAt r (r' q.2) q.2) (hY : AnalyticAt ℝ Y q)
    (hYh : d₁ Y =ᶠ[𝓝 q] fun q => (Real.sqrt (cF K P a (r q.2) q.1))⁻¹)
    (hh : DifferentiableAt ℝ (fun q : ℝ × ℝ => (Real.sqrt (cF K P a (r q.2) q.1))⁻¹) q) :
    HasDerivAt (fun ψ => d₂ Y (ψ, q.2) +
      r' q.2 * fF K P (r q.2) ψ / Real.sqrt (cF K P a (r q.2) ψ) + w) 0 q.1 := by
  have hS : 0 < Real.sqrt (cF K P a (r q.2) q.1) := Real.sqrt_pos.mpr hcq
  have hS2 : Real.sqrt (cF K P a (r q.2) q.1) ^ 2 = cF K P a (r q.2) q.1 := Real.sq_sqrt hcq.le
  have hcolh := ((hasDerivAt_cF_rad (K := K) (P := P) (a := a) (ψ := q.1) hrq).sqrt
    hcq.ne').inv hS.ne'
  have hd2h := d₂_eq_of_col hh hcolh
  have hmix : d₁ (d₂ Y) q =
      d₂ (fun q : ℝ × ℝ => (Real.sqrt (cF K P a (r q.2) q.1))⁻¹) q := by
    rw [← d₂_d₁ hY]
    exact (d₂_eventuallyEq hYh).self_of_nhds
  have hrow := hasDerivAt_row' (analyticAt_d₂ hY).differentiableAt
  rw [hmix, hd2h] at hrow
  have hf := hasDerivAt_fF_col (ρ := r q.2) (dK _ hq) (dP _ hq)
  have hc := hasDerivAt_cF_col (K := K) (P := P) (a := a) (u := fun s => s) (ρ := r q.2)
    (dK _ hq) (dP _ hq) (da _ hq) (hasDerivAt_id' q.1)
  have hq2 := (hf.const_mul (r' q.2)).div (hc.sqrt hcq.ne') hS.ne'
  have htot := (hrow.add hq2).add (hasDerivAt_const q.1 w)
  refine htot.congr_deriv ?_
  have comm := commutator (ρ := r q.2) (e0 _ hq) (e1 _ hq) (e2 _ hq)
  have key : -(2 * r q.2 - 2 * fF K P (r q.2) q.1 * (K q.1 - 3 * P q.1 * r q.2 ^ 2 / 2)) +
      2 * (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2)) * Real.sqrt (cF K P a (r q.2) q.1) ^ 2 -
      fF K P (r q.2) q.1 * (-a' q.1 - 2 * fF K P (r q.2) q.1 *
        (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2))) = 0 := by
    rw [hS2]
    simp only [cF, fF]
    linear_combination comm
  have e : -((2 * r q.2 - 2 * fF K P (r q.2) q.1 * (K q.1 - 3 * P q.1 * r q.2 ^ 2 / 2)) *
        r' q.2 / (2 * Real.sqrt (cF K P a (r q.2) q.1))) /
        Real.sqrt (cF K P a (r q.2) q.1) ^ 2 +
      ((r' q.2 * (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2))) *
          Real.sqrt (cF K P a (r q.2) q.1) -
        r' q.2 * fF K P (r q.2) q.1 *
          ((-a' q.1 - 2 * fF K P (r q.2) q.1 * (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2))) * 1 /
            (2 * Real.sqrt (cF K P a (r q.2) q.1)))) /
        Real.sqrt (cF K P a (r q.2) q.1) ^ 2 + 0 =
      r' q.2 / (2 * Real.sqrt (cF K P a (r q.2) q.1) ^ 3) *
        (-(2 * r q.2 - 2 * fF K P (r q.2) q.1 * (K q.1 - 3 * P q.1 * r q.2 ^ 2 / 2)) +
          2 * (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2)) * Real.sqrt (cF K P a (r q.2) q.1) ^ 2 -
          fF K P (r q.2) q.1 * (-a' q.1 - 2 * fF K P (r q.2) q.1 *
            (r q.2 * (K' q.1 - P' q.1 * r q.2 ^ 2 / 2)))) := by
    field_simp
    ring
  exact e.trans (by rw [key, mul_zero])

/-! ### From the gradient to the equations -/

/-- **Unit strength and Grad–Shafranov from `∇φ = (f, √c)`**: `f² + c + a = ρ²`, and
`Δφ = f_ρ + f_ψ f + (√c)_ψ √c = f_ρ - a'/2 = f/ρ - ρ²P - a'/2`. -/
theorem from_grad {K a P K' a' P' : ℝ → ℝ} {ε : ℝ} (hε : 0 < ε)
    (dK : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt K (K' ψ) ψ)
    (da : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt a (a' ψ) ψ)
    (dP : ∀ ψ ∈ Ioo (-ε) ε, HasDerivAt P (P' ψ) ψ)
    {φ : ℝ × ℝ → ℝ} {y₀ : ℝ × ℝ} (hφ : AnalyticAt ℝ φ y₀) (hφ0 : φ y₀ = 0) (hy₀ : 0 < y₀.1)
    (hc : 0 < cF K P a y₀.1 0)
    (hgrad : ∀ᶠ y in 𝓝 y₀,
      d₁ φ y = fF K P y.1 (φ y) ∧ d₂ φ y = Real.sqrt (cF K P a y.1 (φ y))) :
    (∀ᶠ y in 𝓝 y₀, d₁ (d₁ φ) y + d₂ (d₂ φ) y =
        d₁ φ y / y.1 - y.1 ^ 2 * P (φ y) - deriv a (φ y) / 2) ∧
      ∀ᶠ y in 𝓝 y₀, d₁ φ y ^ 2 + d₂ φ y ^ 2 + a (φ y) = y.1 ^ 2 := by
  have hmem0 : (0 : ℝ) ∈ Ioo (-ε) ε := ⟨neg_lt_zero.mpr hε, hε⟩
  have hφc : ContinuousAt φ y₀ := hφ.continuousAt
  have hev_mem : ∀ᶠ y in 𝓝 y₀, φ y ∈ Ioo (-ε) ε :=
    hφc.preimage_mem_nhds (by rw [hφ0]; exact Ioo_mem_nhds hmem0.1 hmem0.2)
  have hK' : ContinuousAt (fun y => K (φ y)) y₀ :=
    ContinuousAt.comp_of_eq (dK 0 hmem0).continuousAt hφc hφ0
  have hP' : ContinuousAt (fun y => P (φ y)) y₀ :=
    ContinuousAt.comp_of_eq (dP 0 hmem0).continuousAt hφc hφ0
  have ha' : ContinuousAt (fun y => a (φ y)) y₀ :=
    ContinuousAt.comp_of_eq (da 0 hmem0).continuousAt hφc hφ0
  have hfst : ContinuousAt (fun y : ℝ × ℝ => y.1) y₀ := continuous_fst.continuousAt
  have hcc : ContinuousAt (fun y : ℝ × ℝ => cF K P a y.1 (φ y)) y₀ := by
    simp only [cF, fF]
    exact ((hfst.pow 2).sub ha').sub
      ((hfst.mul (hK'.sub ((hP'.mul (hfst.pow 2)).div_const 2))).pow 2)
  have hc0 : 0 < cF K P a y₀.1 (φ y₀) := by rw [hφ0]; exact hc
  have hev_c : ∀ᶠ y in 𝓝 y₀, 0 < cF K P a y.1 (φ y) := hcc.eventually (lt_mem_nhds hc0)
  have hev_pos : ∀ᶠ y in 𝓝 y₀, 0 < y.1 := hfst.eventually (lt_mem_nhds hy₀)
  have hev_an : ∀ᶠ y in 𝓝 y₀, AnalyticAt ℝ φ y := hφ.eventually_analyticAt
  refine ⟨?_, ?_⟩
  · filter_upwards [hgrad.eventually_nhds, hev_mem, hev_c, hev_an, hev_pos, hgrad] with
      y hg hm hcy han hpos hgy
    have e1 : d₁ φ =ᶠ[𝓝 y] fun y => fF K P y.1 (φ y) := hg.mono fun _ h => h.1
    have e2 : d₂ φ =ᶠ[𝓝 y] fun y => Real.sqrt (cF K P a y.1 (φ y)) := hg.mono fun _ h => h.2
    rw [(d₁_eventuallyEq e1).self_of_nhds, (d₂_eventuallyEq e2).self_of_nhds]
    have hd := han.differentiableAt
    have hKd := (dK _ hm).differentiableAt.comp y hd
    have hPd := (dP _ hm).differentiableAt.comp y hd
    have had := (da _ hm).differentiableAt.comp y hd
    have hF1 : DifferentiableAt ℝ (fun y : ℝ × ℝ => fF K P y.1 (φ y)) y := by
      have e : (fun y : ℝ × ℝ => fF K P y.1 (φ y)) =
          fun y => y.1 * (K (φ y) - P (φ y) * y.1 ^ 2 * (1 / 2)) := by
        funext y; simp only [fF]; ring
      rw [e]
      exact differentiableAt_fst.mul (hKd.sub ((hPd.mul (differentiableAt_fst.pow 2)).mul_const _))
    have hC : DifferentiableAt ℝ (fun y : ℝ × ℝ => cF K P a y.1 (φ y)) y := by
      have e : (fun y : ℝ × ℝ => cF K P a y.1 (φ y)) =
          fun y => y.1 ^ 2 - a (φ y) - (y.1 * (K (φ y) - P (φ y) * y.1 ^ 2 * (1 / 2))) ^ 2 := by
        funext y; simp only [cF, fF]; ring
      rw [e]
      exact ((differentiableAt_fst.pow 2).sub had).sub ((differentiableAt_fst.mul
        (hKd.sub ((hPd.mul (differentiableAt_fst.pow 2)).mul_const _))).pow 2)
    have hF2 : DifferentiableAt ℝ (fun y : ℝ × ℝ => Real.sqrt (cF K P a y.1 (φ y))) y :=
      hC.sqrt hcy.ne'
    have hrow := hasDerivAt_row' hd
    have hcol := hasDerivAt_col' hd
    have r1 := hasDerivAt_fF_row (K := K) (P := P) (dK _ hm) (dP _ hm) hrow
    have c1 := hasDerivAt_cF_col (K := K) (P := P) (a := a) (ρ := y.1) (dK _ hm) (dP _ hm)
      (da _ hm) hcol
    have c2 := c1.sqrt hcy.ne'
    rw [d₁_eq_of_row hF1 r1, d₂_eq_of_col hF2 c2, hgy.1, hgy.2, (da _ hm).deriv]
    have hS := Real.sqrt_pos.mpr hcy
    have hy1 := hpos.ne'
    simp only [fF]
    field_simp
    ring
  · filter_upwards [hgrad, hev_c] with y hgy hcy
    rw [hgy.1, hgy.2, Real.sq_sqrt hcy.le]
    simp only [cF]
    ring

end

end QS.UnitShell.Meridian
