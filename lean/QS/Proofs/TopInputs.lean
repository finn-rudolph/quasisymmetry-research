module

public import QS.Statements.TopInputs

import QS.Proofs.PairNormalization
import QS.Proofs.PairAxisRegularity
import QS.Proofs.PairFlowBox
import QS.Lib.PeriodicReparametrization
import QS.Lib.BishopFrame

/-! The top-layer witnesses from M156 §§2–3. -/

namespace QS

open Set
open scoped ContDiff Topology

public theorem TopInputs.proof : TopInputs := by
  intro γ L hc N B u hp t₀ he
  let B' := normalizedB γ B
  let u' := normalizedU γ B u
  obtain ⟨hp', hunit⟩ := hp.normalized hc
  have hell : IsEllipticAt γ B' u' t₀ :=
    (isEllipticAt_rescale (norm_ne_zero_iff.mpr (hp.B_ne_zero 0)) t₀).mpr he
  have hcont : Continuous (B' ∘ γ) := continuous_iff_continuousAt.mpr fun t =>
    ((hp'.differentiableAt_B (hp'.curve_subset ⟨t,rfl⟩)).continuousAt.comp hc.contDiff.continuous.continuousAt)
  obtain ⟨σ, hrange, harc⟩ := hc.exists_axisArc hcont hp'.B_tangent hunit
  obtain ⟨hsm, hacc⟩ := hp'.acceleration_ne_zero hc harc
  obtain ⟨e₁, e₂, hframe⟩ := exists_bishopFrame_of_acceleration_ne_zero hsm
    (fun s => by rw [(harc.hasDerivAt s trivial).deriv, harc.norm_B s trivial]) hacc
  have hv := hp'.isVacuumArc harc
  have hcover (s : ℝ) : ∃ (a b : ℝ) (U : Set E3) (h w : ℝ × ℝ → ℝ),
      s ∈ Ioo a b ∧ IsProfile B' U h w ∧ σ '' Ioo a b ⊆ U := by
    obtain ⟨t, ht⟩ := harc.mem_range s trivial
    have hw : fieldW B' (σ s) ≠ 0 := ht ▸ hp'.W_ne_zero_on_axis hc harc hrange hell t
    obtain ⟨U, h, w, hs, hprof⟩ := hp'.exists_profile_at (hp'.curve_subset (harc.mem_range s trivial))
      (hv.fieldF_axis (s := s) trivial) (hv.fieldG_axis isOpen_univ (s := s) trivial) hw
    obtain ⟨a,b,hab,hsub⟩ := mem_nhds_iff_exists_Ioo_subset.mp
      (hsm.continuous.continuousAt.preimage_mem_nhds (hprof.isOpen.mem_nhds hs))
    exact ⟨a,b,U,h,w,hab,hprof,image_subset_iff.mpr hsub⟩
  refine ⟨N,B',u',σ,e₁,e₂,hp',harc,hframe,hcover,?_⟩
  obtain ⟨s₀, hs₀⟩ : γ t₀ ∈ range σ := hrange ▸ mem_range_self _
  obtain ⟨a,b,U,h,w,hs,hprof,hsub⟩ := hcover s₀
  refine ⟨a,b,U,h,w,⟨s₀,hs⟩,hprof,hsub,?_⟩
  apply hp'.profile_hF_neg hell hprof
  · exact hs₀ ▸ hsub (mem_image_of_mem σ hs)
  · exact hs₀ ▸ hv.fieldF_axis (s := s₀) trivial
  · exact hs₀ ▸ hv.fieldG_axis isOpen_univ (s := s₀) trivial

end QS
