module

public import QS.Proofs.CircularVacuumField
public import QS.Defs.AngularAction
import QS.Lib.Vector3
import QS.Proofs.FillingExampleAngles
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Calculus.FDeriv.Prod
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus

/-! Lane M313. The join `t = 0` of the circular vacuum collar and the thin collar.

* `P_initial`: on the circle `∂_θY = (-sin θ, cos θ)`, so `|B| = 1` there.
* `strength_deriv_join`: `d|B|² = -2/ρ · d lab` on the join. With `|B|² ∘ G = 1/|∂_θY|²`,
  `∂ₜ∂_θY = ∂_θ∂ₜY` and `∂ₜY = ρ⁻¹ (cos θ, sin θ)` on the circle give
  `∂ₜ|∂_θY|² = 2/ρ`.
* `exists_collar`: a thin collar on which `|∂_θY| > 0` and `Y` is injective modulo `2π`. -/

@[expose] public section

namespace QS.CircularVacuum

open Real FillingExample Filter Topology
open scoped ContDiff

noncomputable section

variable {Y : ℝ × ℝ → ℝ × ℝ} {δ ε : ℝ}

theorem hasDerivAt_Y_slice (h : IsCircularVacuumSolution δ Y) {t θ : ℝ}
    (ht : t ∈ Set.Ioo (-δ) δ) :
    HasDerivAt (fun θ' => Y (t, θ')) (fderiv ℝ Y (t, θ) (0, 1)) θ := by
  have hd : DifferentiableAt ℝ Y (t, θ) :=
    (h.smooth.contDiffAt ((isOpen_Ioo.prod isOpen_univ).mem_nhds ⟨ht, trivial⟩)).differentiableAt
      (by simp)
  have hl : HasDerivAt (fun r : ℝ => (t, r)) ((0 : ℝ), (1 : ℝ)) θ :=
    (hasDerivAt_const θ t).prodMk (hasDerivAt_id θ)
  exact hd.hasFDerivAt.comp_hasDerivAt θ hl

/-- `∂_θY = (-sin θ, cos θ)` on the circle. -/
theorem P_initial (h : IsCircularVacuumSolution δ Y) (u : ℝ × ℝ) :
    P Y (0, u) = (-sin u.1, cos u.1) := by
  have h1 := hasDerivAt_Y_slice h (t := 0) (θ := u.1) ⟨neg_lt_zero.2 h.pos, h.pos⟩
  have e : (fun θ' => Y (0, θ')) = fun θ' => (2 + cos θ', sin θ') := funext h.initial
  rw [e] at h1
  have h2 : HasDerivAt (fun θ' : ℝ => (2 + cos θ', sin θ')) (-sin u.1, cos u.1) u.1 :=
    ((hasDerivAt_cos u.1).const_add 2).prodMk (hasDerivAt_sin u.1)
  exact h1.unique h2

/-- A thin collar. -/
theorem exists_collar (h : IsCircularVacuumSolution δ Y) : ∃ ε, IsCollar δ ε Y := sorry

/-- The first label derivative of the strength on the join. -/
theorem strength_deriv_join (h : IsCircularVacuumSolution δ Y) (C : IsCollar δ ε Y)
    (u : ℝ × ℝ) :
    fderiv ℝ (strengthSq (field Y ε)) (G Y (0, u)) =
      (-2 / (2 + cos u.1)) • fderiv ℝ (lab Y ε) (G Y (0, u)) := sorry

end

end QS.CircularVacuum
