module

public import QS.Defs.Frames
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.Normed.Group.Bounded
import Mathlib.Tactic.Linarith

/-! Regularity of trajectories and a consequence of global boundedness at unit speed. -/

public section

namespace QS

open scoped ContDiff

theorem contDiff_of_smooth_velocity {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {σ : ℝ → E} {B : E → E} {N : Set E} (ho : IsOpen N) (hb : ContDiffOn ℝ ∞ B N)
    (hN : ∀ t, σ t ∈ N) (hσ : ∀ t, HasDerivAt σ (B (σ t)) t) : ContDiff ℝ ∞ σ := by
  have hd : Differentiable ℝ σ := fun t => (hσ t).differentiableAt
  have he : deriv σ = B ∘ σ := funext fun t => (hσ t).deriv
  apply contDiff_infty.mpr
  intro n
  induction n with
  | zero => exact contDiff_zero.mpr hd.continuous
  | succ n ih =>
    rw [Nat.cast_succ, contDiff_succ_iff_deriv, he]
    refine ⟨hd, by simp, contDiff_iff_contDiffAt.mpr fun t => ?_⟩
    exact ((hb.contDiffAt (ho.mem_nhds (hN t))).of_le (by simp)).comp t ih.contDiffAt

theorem exists_acceleration_ne_zero_of_bounded {σ : ℝ → E3} (hσ : Differentiable ℝ σ)
    (hT : Differentiable ℝ (deriv σ)) (hunit : ∀ t, ‖deriv σ t‖ = 1)
    (hb : Bornology.IsBounded (Set.range σ)) : ∃ t, deriv (deriv σ) t ≠ 0 := by
  by_contra! hz
  let T := deriv σ 0
  have hconst (t : ℝ) : deriv σ t = T := is_const_of_deriv_eq_zero hT hz t 0
  have hinner (t : ℝ) : inner ℝ (deriv σ t) T = 1 := by
    rw [hconst, real_inner_self_eq_norm_sq]
    simp [T, hunit]
  have hd (t : ℝ) : HasDerivAt (fun s => inner ℝ (σ s) T - s) 0 t := by
    simpa [hinner, Pi.sub_def, id_def] using (((hσ t).hasDerivAt.inner ℝ (hasDerivAt_const t T)).sub (hasDerivAt_id t))
  have eqn (t : ℝ) : inner ℝ (σ t) T - t = inner ℝ (σ 0) T := by
    simpa using is_const_of_deriv_eq_zero (fun s => (hd s).differentiableAt) (fun s => (hd s).deriv) t 0
  obtain ⟨C, hC⟩ := hb.exists_norm_le
  have hbd (t : ℝ) : |inner ℝ (σ t) T| ≤ C := by
    simpa [T, hunit] using (abs_real_inner_le_norm (σ t) T).trans
      (mul_le_mul_of_nonneg_right (hC (σ t) ⟨t, rfl⟩) (norm_nonneg T))
  have h := eqn (2 * C + 1)
  linarith [(abs_le.mp (hbd 0)).1, (abs_le.mp (hbd (2*C+1))).2]

end QS
