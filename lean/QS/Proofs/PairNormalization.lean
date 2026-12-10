module

public import QS.Proofs.PairInvariants
import QS.Proofs.N_witness_lemmas
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.Ring

/-! Constant reciprocal rescaling of a pair and of the form defining ellipticity. -/

public section

namespace QS

open scoped ContDiff
open NWitness

private theorem curl_smul {V : E3 → E3} {x : E3} (hd : DifferentiableAt ℝ V x) (a : ℝ) :
    curl (a • V) x = a • curl V x := by
  ext i
  fin_cases i <;> simp [curl, partialDeriv, fderiv_const_smul hd, mul_sub]

private theorem divergence_smul {V : E3 → E3} {x : E3} (hd : DifferentiableAt ℝ V x) (a : ℝ) :
    divergence (a • V) x = a * divergence V x := by
  simp [divergence, partialDeriv, fderiv_const_smul hd, Finset.mul_sum]

variable {γ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.rescale (hp : IsPair ∞ γ N B u) {b : ℝ} (hb : b ≠ 0) :
    IsPair ∞ γ N (b⁻¹ • B) (b • u) where
  one_le := hp.one_le
  isOpen := hp.isOpen
  curve_subset := hp.curve_subset
  contDiffOn_B := hp.contDiffOn_B.const_smul b⁻¹
  contDiffOn_u := hp.contDiffOn_u.const_smul b
  curl_B x hx := by rw [curl_smul (hp.differentiableAt_B hx), hp.curl_B x hx, smul_zero]
  div_B x hx := by rw [divergence_smul (hp.differentiableAt_B hx), hp.div_B x hx, mul_zero]
  div_u x hx := by rw [divergence_smul (hp.differentiableAt_u hx), hp.div_u x hx, mul_zero]
  bracket x hx := by
    rw [VectorField.lieBracket_const_smul_left (hp.differentiableAt_u hx),
      VectorField.lieBracket_const_smul_right (hp.differentiableAt_B hx), hp.bracket x hx, smul_zero, smul_zero]
  inner_eq_one x hx := by simp [real_inner_smul_left, real_inner_smul_right, hp.inner_eq_one x hx, hb]
  B_ne_zero t := by simpa [hb] using hp.B_ne_zero t
  B_tangent t := Submodule.smul_mem _ _ (hp.B_tangent t)
  u_parallel t := by
    obtain ⟨c, hc⟩ := Submodule.mem_span_singleton.mp (hp.u_parallel t)
    apply Submodule.mem_span_singleton.mpr
    refine ⟨b * (b * c), ?_⟩
    simp only [Pi.smul_apply, ← hc, smul_smul]
    congr 1
    field_simp

theorem isEllipticAt_rescale {b : ℝ} (hb : b ≠ 0) (t : ℝ) :
    IsEllipticAt γ (b⁻¹ • B) (b • u) t ↔ IsEllipticAt γ B u t := by
  have he : (fun x => cross ((b⁻¹ • B) x) ((b • u) x)) = fun x => cross (B x) (u x) := by
    funext x
    ext i
    fin_cases i <;> simp [cross_eq, mul_mul_mul_comm, hb]
  simp only [IsEllipticAt, beta, he]

theorem IsPair.normalized (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L) :
    IsPair ∞ γ N (normalizedB γ B) (normalizedU γ B u) ∧ IsNormalizedAlong γ (normalizedB γ B) := by
  have hb : 0 < ‖B (γ 0)‖ := norm_pos_iff.mpr (hp.B_ne_zero 0)
  refine ⟨hp.rescale hb.ne', fun t => ?_⟩
  simp [normalizedB, norm_smul, hp.norm_axis_eq hc t, hb.ne']

end QS
