module

import QS.Lib.SmoothFlowProps
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.Prod

/-! Lane M198. Concrete tests of the hypotheses of the smooth flow library
(`QS/Lib/SmoothFlow*.lean`): the hypotheses of `QS.SmoothFlow.flow_smooth` hold for explicit
trajectories, so the theorem is not vacuous. -/

open Set Real
open scoped ContDiff Topology

/-- Growth field `W x = x` on `ℝ`, trajectory `t ↦ exp t` over `[0, 1]`. -/
example : ∃ N ∈ 𝓝 (1 : ℝ), ∃ δ > 0, ∃ φ : ℝ × ℝ → ℝ,
    ContDiffOn ℝ ∞ φ (Ioo (-δ) (1 + δ) ×ˢ N) ∧
    ∀ x ∈ N, φ (0, x) = x ∧ ∀ τ ∈ Ioo (-δ) (1 + δ),
      φ (τ, x) ∈ (univ : Set ℝ) ∧ HasDerivAt (fun τ => φ (τ, x)) (φ (τ, x)) τ :=
  QS.SmoothFlow.flow_smooth (Ω := univ) (W := id) isOpen_univ contDiffOn_id zero_le_one
    (γ := Real.exp) (fun τ _ => ⟨(Real.hasDerivAt_exp τ).hasDerivWithinAt, trivial⟩)
    Real.exp_zero

/-- Rotation field `W (x, y) = (-y, x)` on `ℝ × ℝ`, one full turn `t ↦ (cos t, sin t)` over
`[0, 2π]` (a long trajectory: the continuation steps are needed). -/
example : ∃ N ∈ 𝓝 ((1, 0) : ℝ × ℝ), ∃ δ > 0, ∃ φ : ℝ × (ℝ × ℝ) → ℝ × ℝ,
    ContDiffOn ℝ ∞ φ (Ioo (-δ) (2 * π + δ) ×ˢ N) ∧
    ∀ x ∈ N, φ (0, x) = x ∧ ∀ τ ∈ Ioo (-δ) (2 * π + δ),
      φ (τ, x) ∈ (univ : Set (ℝ × ℝ)) ∧
        HasDerivAt (fun τ => φ (τ, x)) (-(φ (τ, x)).2, (φ (τ, x)).1) τ := by
  refine QS.SmoothFlow.flow_smooth (Ω := univ) (W := fun p : ℝ × ℝ => (-p.2, p.1)) isOpen_univ
    (contDiff_snd.neg.prodMk contDiff_fst).contDiffOn (by positivity)
    (γ := fun t => (Real.cos t, Real.sin t)) (fun τ _ => ⟨?_, trivial⟩) (by simp)
  exact HasDerivAt.hasDerivWithinAt
    (HasDerivAt.prodMk (Real.hasDerivAt_cos τ) (Real.hasDerivAt_sin τ))

/-- A field smooth only on `Ω = (0, ∞)`: `W x = x⁻¹`, trajectory `t ↦ √(1 + 2t)` over `[0, 1]`. -/
example : ∃ N ∈ 𝓝 (1 : ℝ), ∃ δ > 0, ∃ φ : ℝ × ℝ → ℝ,
    ContDiffOn ℝ ∞ φ (Ioo (-δ) (1 + δ) ×ˢ N) ∧
    ∀ x ∈ N, φ (0, x) = x ∧ ∀ τ ∈ Ioo (-δ) (1 + δ),
      φ (τ, x) ∈ Ioi (0 : ℝ) ∧ HasDerivAt (fun τ => φ (τ, x)) (φ (τ, x))⁻¹ τ := by
  refine QS.SmoothFlow.flow_smooth (Ω := Ioi 0) (W := fun x : ℝ => x⁻¹) isOpen_Ioi
    (contDiffOn_inv ℝ |>.mono fun x hx => ne_of_gt hx) zero_le_one
    (γ := fun t => Real.sqrt (1 + 2 * t)) (fun τ hτ => ?_) (by simp)
  have hpos : 0 < 1 + 2 * τ := by linarith [hτ.1]
  refine ⟨?_, Real.sqrt_pos.mpr hpos⟩
  have h1 : HasDerivAt (fun t : ℝ => 1 + 2 * t) 2 τ := by
    simpa using ((hasDerivAt_id τ).const_mul (2 : ℝ)).const_add (1 : ℝ)
  have h := HasDerivAt.sqrt h1 hpos.ne'
  convert HasDerivAt.hasDerivWithinAt h using 1
  have hs : Real.sqrt (1 + 2 * τ) ≠ 0 := (Real.sqrt_pos.mpr hpos).ne'
  field_simp
