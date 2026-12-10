module

public import QS.Statements.QZero_witness
import QS.Proofs.QZeroHelicalAxis
import QS.Proofs.PairFlowBox
import QS.Proofs.PairEllipticity
import QS.Proofs.VacuumGradient
import QS.Proofs.VacuumArcCalculus
import QS.Proofs.AxisData_lemmas
import QS.Lib.BishopFrame
import QS.Proofs.Endgame_of_inputs
import Mathlib.Tactic.NormNum

/-! An explicit harmonic helical potential with zero transverse Hessian. The
pointwise profile theorem supplies a profile on a short open arc around time zero. -/

namespace QS.QZeroHelix

open NWitness Set Real
open scoped ContDiff Topology

private theorem chart_open : IsOpen chart :=
  isOpen_Ioo.preimage (continuous_const.mul continuous_id)

private theorem chart_zero : (0 : ℝ) ∈ chart := by
  change p*0 ∈ Ioo (-(π/2)) (π/2)
  simpa using (show -(π/2) < 0 ∧ 0 < π/2 by constructor <;> linarith [Real.pi_pos])

private theorem quadrupole_zero {s : ℝ} (hs : s ∈ chart) {e₁ e₂ : ℝ → E3}
    (frame : IsBishopFrameOn axis e₁ e₂ univ) : quadrupole field axis e₁ e₂ s = 0 := by
  have normal {v w : E3} (hv : inner ℝ (tangent s) v = 0) (hw : inner ℝ (tangent s) w = 0) :
      inner ℝ (fderiv ℝ field (axis s) v) w = 0 := by
    rw [field_deriv_axis hs, inner_add_left, real_inner_smul_left, real_inner_smul_left,hv,hw]
    ring
  have h₁ := frame.inner_T_e₁ s trivial
  have h₂ : inner ℝ (deriv axis s) (e₂ s) = 0 := by
    rw [frame.e₂_eq s trivial]
    exact inner_cross_self_left _ _
  rw [(axis_deriv s).deriv] at h₁ h₂
  apply Complex.ext <;>
    simp [quadrupole, normal h₁ h₁, normal h₂ h₂, normal h₁ h₂, normal h₂ h₁]

private theorem W_at_zero : fieldW field (axis 0) = 4*p^5*q := by
  have hp : axis 0 = curve 0 := by simp [curve,time]
  have hx := axis_mem chart_zero
  have hf := pair.differentiableAt_B hx
  have hu := pair.differentiableAt_u hx
  have h := pair.W_eq_neg_beta 0
  rw [← hp] at h
  rw [h, beta_eq hf hu, gradient_fieldF_eq hf (curl_field hx)]
  simp only [field_deriv_axis chart_zero, screw_deriv, field_axis chart_zero, screw_axis]
  simp only [inner_eq]
  norm_num [inner_eq,cross_eq,tangent,outward,axis,p,q]

end QS.QZeroHelix

namespace QS

open QZeroHelix Set
open scoped ContDiff Topology

public theorem QZero_witness.proof : QZero_witness := by
  obtain ⟨e₁,e₂,frame⟩ := exists_bishopFrame_of_acceleration_ne_zero smooth_axis
    (fun s => (axis_deriv s).deriv ▸ norm_tangent s) acceleration_ne_zero
  have hv := pair.isVacuumArc arc
  have hw : fieldW field (axis 0) ≠ 0 := by rw [W_at_zero]; norm_num [p,q]
  obtain ⟨U,h,w,hu,prof⟩ := pair.exists_profile_at (axis_mem chart_zero)
    (hv.fieldF_axis chart_zero) (hv.fieldG_axis chart_open chart_zero) hw
  obtain ⟨a,b,hab,inside⟩ := mem_nhds_iff_exists_Ioo_subset.mp
    (Filter.inter_mem (chart_open.mem_nhds chart_zero)
      (smooth_axis.continuous.continuousAt.preimage_mem_nhds (prof.isOpen.mem_nhds hu)))
  have hc : Ioo a b ⊆ chart := fun s hs => (inside hs).1
  exact ⟨curve,domain,field,screw,axis,a,b,e₁,e₂,U,h,w,pair,hab.1.trans hab.2,arc.mono hc,
    frame.mono (subset_univ _),prof,image_subset_iff.mpr (fun s hs => (inside hs).2),
    fun s hs => quadrupole_zero (hc hs) frame⟩

end QS
