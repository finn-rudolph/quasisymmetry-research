module

public import Mathlib.Analysis.Calculus.Deriv.Comp
public import Mathlib.Analysis.Calculus.ContDiff.Defs
import Mathlib.Analysis.ODE.ExistUnique
import Mathlib.Analysis.Calculus.FDeriv.CompCLM
import Mathlib.Analysis.Calculus.FDeriv.Symmetric
import Mathlib.Analysis.Normed.Group.Bounded
import Mathlib.Analysis.Normed.Operator.NNNorm
import Mathlib.Tactic.Linarith

/-! A first integral whose differential vanishes once along an integral curve has
vanishing differential along the entire curve, even when the vector field is only C¹. -/

public section

namespace QS

open Set Filter
open scoped Topology ContDiff

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem eq_zero_of_linear_ode {A : ℝ → E →L[ℝ] E} (hc : Continuous A) {f : ℝ → E}
    (hf : ∀ s, HasDerivAt f (A s (f s)) s) {s₀ : ℝ} (hz : f s₀ = 0) (s : ℝ) : f s = 0 := by
  let a := min s s₀ - 1
  let b := max s s₀ + 1
  have hs : s ∈ Ioo a b := ⟨by dsimp [a]; linarith [min_le_left s s₀],
    by dsimp [b]; linarith [le_max_left s s₀]⟩
  have hs₀ : s₀ ∈ Ioo a b := ⟨by dsimp [a]; linarith [min_le_right s s₀],
    by dsimp [b]; linarith [le_max_right s s₀]⟩
  obtain ⟨C, hC⟩ := ((isCompact_Icc (a := a) (b := b)).image hc).isBounded.exists_norm_le
  let K := C.toNNReal
  have hLip (t : ℝ) (ht : t ∈ Ioo a b) : LipschitzOnWith K (A t) univ := by
    apply LipschitzWith.lipschitzOnWith
    apply ContinuousLinearMap.lipschitzWith_of_opNorm_le
    exact (hC _ ⟨t, Ioo_subset_Icc_self ht, rfl⟩).trans (Real.le_coe_toNNReal _)
  apply ODE_solution_unique_of_mem_Ioo (v := fun t => A t) (s := fun _ => univ) hLip hs₀
    (fun t _ => ⟨hf t, trivial⟩) (g := fun _ => (0 : E)) _ hz hs
  intro t _
  exact ⟨by simpa using hasDerivAt_const t (0 : E), trivial⟩

theorem firstIntegral_fderiv_eq_zero_along {U : Set E} (ho : IsOpen U) {V : E → E} {f : E → ℝ}
    (hV : ContDiffOn ℝ 1 V U) (hf : ContDiffOn ℝ ∞ f U)
    (hinv : ∀ x ∈ U, fderiv ℝ f x (V x) = 0) {σ : ℝ → E}
    (hσ : ∀ s, HasDerivAt σ (V (σ s)) s) (hU : ∀ s, σ s ∈ U)
    {s₀ : ℝ} (hz : fderiv ℝ f (σ s₀) = 0) (s : ℝ) : fderiv ℝ f (σ s) = 0 := by
  let P := fun t => fderiv ℝ f (σ t)
  let A := fun t => -(ContinuousLinearMap.compL ℝ E E ℝ).flip (fderiv ℝ V (σ t))
  have hc : Continuous A := by
    apply continuous_iff_continuousAt.mpr
    intro t
    exact (((ContinuousLinearMap.compL ℝ E E ℝ).flip.continuous.continuousAt).comp
      (((hV.contDiffAt (ho.mem_nhds (hU t))).continuousAt_fderiv one_ne_zero).comp
        (hσ t).continuousAt)).neg
  apply eq_zero_of_linear_ode (A := A) (f := P) hc _ hz s
  intro t
  have hn := ho.mem_nhds (hU t)
  have h := hf.contDiffAt hn
  have hd := (h.fderiv_right (m := 1) (by simp)).differentiableAt one_ne_zero
  have e : (fun x => fderiv ℝ f x (V x)) =ᶠ[𝓝 (σ t)] fun _ => (0 : ℝ) := eventuallyEq_of_mem hn hinv
  have hv := (hV.contDiffAt hn).differentiableAt one_ne_zero
  have he : fderiv ℝ (fderiv ℝ f) (σ t) (V (σ t)) = A t (P t) := by
    ext v
    have h₀ := DFunLike.congr_fun (e.fderiv_eq (𝕜 := ℝ)) v
    rw [fderiv_clm_apply hd hv, fderiv_const_apply] at h₀
    simp only [add_apply, ContinuousLinearMap.comp_apply,
      ContinuousLinearMap.flip_apply, zero_apply] at h₀
    change _ = -(fderiv ℝ f (σ t) (fderiv ℝ V (σ t) v))
    rw [h.isSymmSndFDerivAt (by simp) (V (σ t)) v]
    linarith
  exact he ▸ hd.hasFDerivAt.comp_hasDerivAt t (hσ t)

end QS
