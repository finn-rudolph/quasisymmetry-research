module

public import QS.Proofs.PairEllipticity
public import QS.Proofs.BishopTransport
import QS.Lib.BoundedCurve
import QS.Lib.InvariantDifferential
import Mathlib.Analysis.Calculus.ContDiff.Deriv
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Topology.Instances.Real.Lemmas

/-! Nonvanishing of the acceleration on a closed normalized orbit, obtained by uniqueness
of covector transport along the symmetry field. -/

public section

namespace QS

open scoped ContDiff

variable {γ σ : ℝ → E3} {N : Set E3} {B u : E3 → E3}

theorem IsPair.acceleration_ne_zero (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L)
    (harc : IsAxisArc γ B σ Set.univ) :
    ContDiff ℝ ∞ σ ∧ ∀ s, deriv (deriv σ) s ≠ 0 := by
  have hN (s : ℝ) := hp.curve_subset (harc.mem_range s trivial)
  have hv := hp.isVacuumArc harc
  have hsm := contDiff_of_smooth_velocity hp.isOpen hp.contDiffOn_B hN (fun s => harc.hasDerivAt s trivial)
  have hT := (contDiff_infty_iff_deriv.mp hsm).2
  have hunit (s : ℝ) : ‖deriv σ s‖ = 1 := by rw [(harc.hasDerivAt s trivial).deriv, harc.norm_B s trivial]
  have hb : Bornology.IsBounded (Set.range σ) :=
    (hc.periodic.isBounded_of_continuous hc.period_pos.ne' hc.contDiff.continuous).subset
      (by rintro _ ⟨s, rfl⟩; exact harc.mem_range s trivial)
  have hueq (s : ℝ) : B (σ s) = u (σ s) := by
    obtain ⟨t, ht⟩ := harc.mem_range s trivial
    have h := hp.B_eq_F_smul_u t
    rw [ht, hv.fieldF_axis (s := s) trivial, one_smul] at h
    exact h
  have hgrad (s : ℝ) : gradient (fieldF B) (σ s) = (2 : ℝ) • deriv (deriv σ) s := by
    rw [gradient_fieldF_eq (hp.differentiableAt_B (hN s)) (hp.curl_B _ (hN s)),
      (hv.hasDerivAt_tangent isOpen_univ (s := s) trivial).deriv]
  refine ⟨hsm, fun s₀ hzero => ?_⟩
  have hz : fderiv ℝ (fieldF B) (σ s₀) = 0 := by
    ext v
    rw [← inner_gradient_left, hgrad, hzero, smul_zero, inner_zero_left, zero_apply]
  obtain ⟨s, hs⟩ := exists_acceleration_ne_zero_of_bounded (hsm.differentiable (by simp))
    (hT.differentiable (by simp)) hunit hb
  have hd := firstIntegral_fderiv_eq_zero_along hp.isOpen hp.contDiffOn_u hp.contDiffOn_F
    (fun _ => hp.u_F) (fun t => hueq t ▸ harc.hasDerivAt t trivial) hN hz s
  have hg : gradient (fieldF B) (σ s) = 0 := by
    apply ext_inner_right ℝ
    intro v
    rw [inner_gradient_left, hd, zero_apply, inner_zero_left]
  rw [hgrad, smul_eq_zero] at hg
  exact hs (hg.resolve_left (by norm_num))

theorem IsPair.W_ne_zero_on_axis (hp : IsPair ∞ γ N B u) {L : ℝ} (hc : IsClosedCurve γ L)
    (harc : IsAxisArc γ B σ Set.univ) (hrange : Set.range σ = Set.range γ)
    {t₀ : ℝ} (hell : IsEllipticAt γ B u t₀) (t : ℝ) : fieldW B (γ t) ≠ 0 := by
  rw [hp.W_axis_eq hc t t₀]
  apply hp.W_ne_zero_of_elliptic hell
  obtain ⟨s, hs⟩ : γ t₀ ∈ Set.range σ := hrange ▸ Set.mem_range_self _
  rw [← hs, gradient_fieldF_eq (hp.differentiableAt_B (hp.curve_subset (harc.mem_range s trivial)))
    (hp.curl_B _ (hp.curve_subset (harc.mem_range s trivial))),
    ← ((hp.isVacuumArc harc).hasDerivAt_tangent isOpen_univ (s := s) trivial).deriv]
  exact smul_ne_zero (by norm_num) ((hp.acceleration_ne_zero hc harc).2 s)

end QS
