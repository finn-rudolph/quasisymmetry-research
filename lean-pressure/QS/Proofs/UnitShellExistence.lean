module

public import QS.Proofs.UnitShell
import QS.Lib.CauchyKovalevskayaCurve
import Mathlib.Analysis.Analytic.ChangeOrigin
import Mathlib.Analysis.Analytic.Constructions
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Calculus.FDeriv.Analytic
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Lane M314 (formerly M315's part). Existence of a valid `UnitShell`: M186's closed meridian
and profiles (fact [0eb11dc3], M186 `review/shell.md` lines 22–30 and §"Closure and shear"), the
Grad–Shafranov Cauchy problem along it solved by X320's `QS.CauchyKovalevskaya` through
`QS.CK.normalCoordinates` (application `unitStrength`, from `swarm/X320/fit.lean`), unit strength
extended from M186's integrable arc solution by analytic continuation, and the normal-flow flux
coordinates of the solution. -/

namespace QS.UnitShell.Existence

open Filter Topology QS.CK
open scoped ContDiff

noncomputable section

/-! ### X320's application (`swarm/X320/fit.lean`, `solve` and `unitStrength`) -/

private theorem solve {L : ℝ} {γ ν : ℝ → ℝ × ℝ} {H : PlaneArgs → ℝ} {h : ℝ → ℝ}
    (radius : ∀ s, 0 < (γ s).1) {S : Set ℝ} (hS : IsOpen S) (zero : 0 ∈ S)
    (D : CurveData L γ ν H (fun _ => 0) h) :
    ∃ U ψ, CurveSolution γ ν H (fun _ => 0) h U ψ ∧ (∀ y ∈ U, 0 < y.1 ∧ ψ y ∈ S) ∧
      ∀ s φ, CurveSolutionAt γ ν H (fun _ => 0) h s φ → ψ =ᶠ[𝓝 (γ s)] φ := by
  obtain ⟨data, descend, pull, localMap⟩ := normalCoordinates D
  obtain ⟨δ, u, sol, per, unique, _⟩ := CauchyKovalevskaya data
  obtain ⟨ε, he, _, ψ, c, eq⟩ := descend δ u sol per
  have ho := c.analytic.continuousOn.isOpen_inter_preimage c.isOpen hS
  refine ⟨((tube γ ν '' CK.strip ε) ∩ ψ ⁻¹' S) ∩ {y | 0 < y.1}, ψ, ?_,
    fun _ hy => ⟨hy.2, hy.1.2⟩, ?_⟩
  · refine ⟨ho.inter (isOpen_lt continuous_const continuous_fst), ?_,
      fun y hy => c.analytic y hy.1.1, fun y hy => c.equation y hy.1.1, c.value, c.normal⟩
    rintro _ ⟨s, rfl⟩
    exact ⟨⟨c.contains ⟨s, rfl⟩, show ψ (γ s) ∈ S by rw [c.value]; exact zero⟩, radius s⟩
  · intro s φ hφ
    have nh : CK.strip ε ∈ 𝓝 ((0, s) : ℝ × ℝ) :=
      (isOpen_Ioo.prod isOpen_univ).mem_nhds ⟨⟨neg_lt_zero.mpr he.1, he.1⟩, trivial⟩
    rw [← localMap s]
    exact (eq.eventuallyEq_of_mem nh).trans (unique s _ (pull s φ hφ))

private theorem quotient (b : PlaneArgs) (r : b.1.1 ≠ 0) :
    AnalyticAt ℝ (fun a : PlaneArgs => a.2.2.1 / a.1.1) b :=
  (analyticAt_fst.comp (analyticAt_snd.comp analyticAt_snd)).fun_div
    (analyticAt_fst.comp analyticAt_fst) r

/-- The Grad–Shafranov right side of M186 at unit strength: `Δψ = ψ_ρ/ρ - ρ² P(ψ) - a'(ψ)/2`,
`P = p'`, `a = A²`. -/
def shellRHS (P a : ℝ → ℝ) : PlaneArgs → ℝ := fun b =>
  b.2.2.1 / b.1.1 - b.1.1 ^ 2 * P b.2.1 - deriv a b.2.1 / 2

/-- The normal derivative `√(ρ² - a(0))` on the meridian. -/
def shellNormal (γ : ℝ → ℝ × ℝ) (a : ℝ → ℝ) : ℝ → ℝ := fun s => Real.sqrt ((γ s).1 ^ 2 - a 0)

/-- X320 `fit.lean`, `unitStrength` (M186 review/shell.md, lines 22–30). -/
theorem unitStrength {L : ℝ} {γ ν : ℝ → ℝ × ℝ} (C : NormalCurve L γ ν)
    (P a : ℝ → ℝ) (hp : AnalyticAt ℝ P 0) (ha : AnalyticAt ℝ a 0)
    (r : ∀ s, 0 < (γ s).1) (gap : ∀ s, a 0 < (γ s).1 ^ 2) :
    ∃ U ψ, CurveSolution γ ν (shellRHS P a) (fun _ => 0) (shellNormal γ a) U ψ ∧
      (∀ y ∈ U, 0 < y.1 ∧ AnalyticAt ℝ P (ψ y) ∧ AnalyticAt ℝ a (ψ y)) ∧
      ∀ s φ, CurveSolutionAt γ ν (shellRHS P a) (fun _ => 0) (shellNormal γ a) s φ →
        ψ =ᶠ[𝓝 (γ s)] φ := by
  have op : IsOpen ({x | AnalyticAt ℝ P x} ∩ {x | AnalyticAt ℝ a x}) :=
    (isOpen_analyticAt ℝ P).inter (isOpen_analyticAt ℝ a)
  apply solve r op ⟨hp, ha⟩
  refine ⟨C, fun _ => rfl, fun s => by simp only [shellNormal]; rw [C.periodic s],
    fun _ => analyticAt_const, ?_, ?_⟩
  · intro s
    have h : AnalyticAt ℝ (fun x => (γ x).1 ^ 2 - a 0) s :=
      ((analyticAt_fst.comp (C.analytic s)).fun_pow 2).fun_sub analyticAt_const
    exact (h.contDiffAt.sqrt (sub_pos.mpr (gap s)).ne').analyticAt
  · intro s
    have rhs (b : PlaneArgs) (hr : b.1.1 ≠ 0) (hz : b.2.1 = 0) :
        AnalyticAt ℝ (fun b : PlaneArgs =>
          b.2.2.1 / b.1.1 - b.1.1 ^ 2 * P b.2.1 - deriv a b.2.1 / 2) b := by
      have R : AnalyticAt ℝ (fun x : PlaneArgs => x.1.1) b := analyticAt_fst.comp analyticAt_fst
      have z : AnalyticAt ℝ (fun x : PlaneArgs => x.2.1) b := analyticAt_fst.comp analyticAt_snd
      exact ((quotient b hr).fun_sub ((R.fun_pow 2).fun_mul (hp.comp_of_eq z hz))).fun_sub
        (ha.deriv.comp_of_eq z hz).div_const
    exact rhs _ (r s).ne' rfl

/-! ### The remaining analytic and geometric inputs -/

/-- **M186's meridian and profiles** (fact [0eb11dc3]; M186 review/shell.md §§"What must hold at
the join", "Closure and shear"). For `0 < e < 1` and the unique closing `v(e) ∈ (0, 2e)`, the
normalized profiles `P, a` (`3P²/4 - P'/2 = 0`, ...) are analytic at flux `0`, the closed
meridian `γ` is analytic, embedded and parametrized by arc length in `ρ > 0` with
`a(0) < ρ²`, and on an open moving arc the integrable solution `∇ψ = (f, ±√c)` solves the same
Cauchy problem with unit strength `ψ_ρ² + ψ_z² + a(ψ) = ρ²`. The normal `ν` is oriented along
its gradient. -/
theorem meridian : ∃ (L : ℝ) (γ ν : ℝ → ℝ × ℝ) (P a : ℝ → ℝ), NormalCurve L γ ν ∧
    AnalyticAt ℝ P 0 ∧ AnalyticAt ℝ a 0 ∧ 0 < a 0 ∧ (∀ s, 0 < (γ s).1) ∧
    (∀ s, a 0 < (γ s).1 ^ 2) ∧ (∀ s, lengthSq (deriv γ s) = 1) ∧
    ∃ (s₀ : ℝ) (φ : ℝ × ℝ → ℝ),
      CurveSolutionAt γ ν (shellRHS P a) (fun _ => 0) (shellNormal γ a) s₀ φ ∧
      ∀ᶠ y in 𝓝 (γ s₀), d₁ φ y ^ 2 + d₂ φ y ^ 2 + a (φ y) = y.1 ^ 2 := sorry

/-- **Normal-flow flux coordinates** around a closed regular level curve of an analytic function:
the flow of `∇ψ/|∇ψ|²` from the curve, for flux times in a small interval. -/
theorem normalFlow {L : ℝ} {γ : ℝ → ℝ × ℝ} {U : Set (ℝ × ℝ)} {ψ : ℝ × ℝ → ℝ}
    (hL : 0 < L) (per : Function.Periodic γ L) (hγ : ∀ s, AnalyticAt ℝ γ s)
    (emb : ∀ s r, γ s = γ r → ∃ k : ℤ, s - r = (k : ℝ) * L) (imm : ∀ s, deriv γ s ≠ 0)
    (hU : IsOpen U) (sub : Set.range γ ⊆ U) (hψ : AnalyticOnNhd ℝ ψ U)
    (val : ∀ s, ψ (γ s) = 0) (reg : ∀ y ∈ U, d₁ ψ y ^ 2 + d₂ ψ y ^ 2 ≠ 0) :
    ∃ δ > 0, ∃ Y : ℝ × ℝ → ℝ × ℝ,
      ContDiffOn ℝ ∞ Y (Set.Ioo (-δ) δ ×ˢ Set.univ) ∧
      Y '' (Set.Ioo (-δ) δ ×ˢ Set.univ) ⊆ U ∧ IsOpen (Y '' (Set.Ioo (-δ) δ ×ˢ Set.univ)) ∧
      (∀ m, fderiv ℝ Y (0, m) (0, 1) = deriv γ m) ∧
      (∀ r ∈ Set.Ioo (-δ) δ, ∀ m, ψ (Y (r, m)) = r) ∧ (∀ r m, Y (r, m + L) = Y (r, m)) ∧
      (∀ r ∈ Set.Ioo (-δ) δ, ∀ m m', Y (r, m) = Y (r, m') → ∃ i : ℤ, m - m' = (i : ℝ) * L) ∧
      (∀ r ∈ Set.Ioo (-δ) δ, ∀ m, fderiv ℝ Y (r, m) (0, 1) ≠ 0) ∧
      ∀ r ∈ Set.Ioo (-δ) δ, ∀ m, fderiv ℝ Y (r, m) (1, 0) =
        (d₁ ψ (Y (r, m)) ^ 2 + d₂ ψ (Y (r, m)) ^ 2)⁻¹ • (d₁ ψ (Y (r, m)), d₂ ψ (Y (r, m))) :=
  sorry

/-- Unit strength holds near one point of the curve, hence on the component of the curve by the
identity theorem. -/
theorem unit_extend {γ : ℝ → ℝ × ℝ} {U : Set (ℝ × ℝ)} {ψ : ℝ × ℝ → ℝ} {a : ℝ → ℝ}
    (hU : IsOpen U) (hγ : Set.range γ ⊆ U) (hc : Continuous γ) (hψ : AnalyticOnNhd ℝ ψ U)
    (ha : ∀ y ∈ U, AnalyticAt ℝ a (ψ y)) (s₀ : ℝ)
    (h : ∀ᶠ y in 𝓝 (γ s₀), d₁ ψ y ^ 2 + d₂ ψ y ^ 2 + a (ψ y) = y.1 ^ 2) :
    ∃ U' ⊆ U, IsOpen U' ∧ Set.range γ ⊆ U' ∧
      ∀ y ∈ U', d₁ ψ y ^ 2 + d₂ ψ y ^ 2 + a (ψ y) = y.1 ^ 2 := sorry

/-- The profiles near flux `0`. -/
theorem profile_interval {P a : ℝ → ℝ} (hP : AnalyticAt ℝ P 0) (ha : AnalyticAt ℝ a 0)
    (ha0 : 0 < a 0) : ∃ δ₀ > 0, ∀ r ∈ Set.Ioo (-δ₀) δ₀,
      AnalyticAt ℝ P r ∧ AnalyticAt ℝ a r ∧ 0 < a r := sorry

/-- The pressure primitive and the pairing `A = √a`. -/
theorem profiles {P a : ℝ → ℝ} {δ₀ : ℝ}
    (h : ∀ r ∈ Set.Ioo (-δ₀) δ₀, AnalyticAt ℝ P r ∧ AnalyticAt ℝ a r ∧ 0 < a r) :
    ContDiffOn ℝ ∞ (fun r => ∫ t in (0 : ℝ)..r, P t) (Set.Ioo (-δ₀) δ₀) ∧
      ContDiffOn ℝ ∞ (fun r => Real.sqrt (a r)) (Set.Ioo (-δ₀) δ₀) ∧
      ∀ r ∈ Set.Ioo (-δ₀) δ₀, deriv (fun r => ∫ t in (0 : ℝ)..r, P t) r = P r ∧
        Real.sqrt (a r) * deriv (fun r => Real.sqrt (a r)) r = deriv a r / 2 := sorry

/-- Assembly of a valid shell from the curve solution, its unit strength and flux coordinates. -/
theorem assemble {L : ℝ} {γ ν : ℝ → ℝ × ℝ} {P a : ℝ → ℝ} {U : Set (ℝ × ℝ)} {ψ : ℝ × ℝ → ℝ}
    {δ₀ : ℝ} (C : NormalCurve L γ ν) (speed : ∀ s, lengthSq (deriv γ s) = 1)
    (sol : CurveSolution γ ν (shellRHS P a) (fun _ => 0) (shellNormal γ a) U ψ)
    (hU : ∀ y ∈ U, 0 < y.1)
    (prof : ∀ r ∈ Set.Ioo (-δ₀) δ₀, AnalyticAt ℝ P r ∧ AnalyticAt ℝ a r ∧ 0 < a r)
    (unit : ∀ y ∈ U, d₁ ψ y ^ 2 + d₂ ψ y ^ 2 + a (ψ y) = y.1 ^ 2)
    (band : ∀ y ∈ U, ψ y ∈ Set.Ioo (-δ₀) δ₀) (reg : ∀ y ∈ U, d₁ ψ y ^ 2 + d₂ ψ y ^ 2 ≠ 0) :
    ∃ S : UnitShell, S.Valid := sorry

end

end QS.UnitShell.Existence

namespace QS

open Filter Topology QS.CK UnitShell.Existence

/-- An analytic unit-strength rotational shell exists (M186 [0eb11dc3], via X320's
Cauchy–Kovalevskaya theorem along the closed meridian). -/
public theorem UnitShell.exists_valid : ∃ S : UnitShell, S.Valid := by
  obtain ⟨L, γ, ν, P, a, C, hP, ha, ha0, hr, gap, speed, s₀, φ, hφ, hunit⟩ := meridian
  obtain ⟨U, ψ, sol, hU, uniq⟩ := unitStrength C P a hP ha hr gap
  -- unit strength near `γ s₀`, from the arc solution
  have near : ∀ᶠ y in 𝓝 (γ s₀), d₁ ψ y ^ 2 + d₂ ψ y ^ 2 + a (ψ y) = y.1 ^ 2 := by
    have e := uniq s₀ φ hφ
    filter_upwards [e.eventuallyEq_nhds, hunit] with y hy hu
    simp only [d₁, d₂, hy.fderiv_eq, hy.eq_of_nhds]
    exact hu
  obtain ⟨U', hsub, hU'o, hγU', hunit'⟩ :=
    unit_extend sol.isOpen sol.contains (continuous_iff_continuousAt.mpr fun s => (C.analytic s).continuousAt) sol.analytic
      (fun y hy => (hU y hy).2.2) s₀ near
  obtain ⟨δ₀, hδ₀, prof⟩ := profile_interval hP ha ha0
  -- the regular part of the band
  set W := U' ∩ ψ ⁻¹' Set.Ioo (-δ₀) δ₀ ∩ {y | d₁ ψ y ^ 2 + d₂ ψ y ^ 2 ≠ 0} with hW
  have hWo : IsOpen W := sorry
  have hγW : Set.range γ ⊆ W := sorry
  have solW : CurveSolution γ ν (shellRHS P a) (fun _ => 0) (shellNormal γ a) W ψ :=
    ⟨hWo, hγW, fun y hy => sol.analytic y (hsub hy.1.1), fun y hy => sol.equation y (hsub hy.1.1),
      sol.value, sol.normal⟩
  exact assemble C speed solW (fun y hy => (hU y (hsub hy.1.1)).1) prof
    (fun y hy => hunit' y hy.1.1) (fun y hy => hy.1.2) (fun y hy => hy.2)

end QS
