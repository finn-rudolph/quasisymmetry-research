module

public import QS.Defs.DiskTransport
public import QS.Proofs.DiskRadialGauge
public import QS.Proofs.DiskRadialChart
import QS.Proofs.DiskRadialBasic
import Mathlib.Analysis.Calculus.ContDiff.Operations

/-! Lane M254. The second conclusion of companion 18: the gauge `c03 = 0`, `⟨β⟩ = 0` is reached
by the translated disk `shiftDisk d (-c03) V δ'` of `QS.Proofs.DiskRadialGauge`. -/

namespace QS
namespace DiskRadial

open BoozerDisk Real Set Filter Topology
open scoped ContDiff

variable {U : Set E3} {B : E3 → E3} {p : E3 → ℝ} {d : BoozerDisk}

/-- **Open.** The cubic coefficient of strength moves by `c`, since the old linear strength
contributes `+ c q v` at degree three. -/
public theorem shift_c03 (hd : IsBoozerDisk U B p d) {c δ' : ℝ} {V : ℝ → ℝ} (hδ' : 0 < δ') :
    (shiftDisk d c V δ').c03 = d.c03 + c := sorry

/-- The second conclusion of companion 18. -/
public theorem gauge_step (hd : IsBoozerDisk U B p d) (hF : d.HasRadialForce) :
    ∃ (e : BoozerDisk) (V : ℝ → ℝ), IsBoozerDisk U B p e ∧ d.IsGaugeChange e V ∧ e.InGauge := by
  obtain ⟨f, hf, hfeq⟩ := hF.mean_profile
  set c := -d.c03 with hc
  -- shrink so that `G > 1/2`
  have hGc : ContinuousWithinAt d.G (Ico 0 d.δ) 0 :=
    hd.smooth_G.continuousOn.continuousWithinAt ⟨le_rfl, hd.flux_pos⟩
  have hev : ∀ᶠ h in 𝓝[Ico 0 d.δ] (0 : ℝ), 1 / 2 < d.G h :=
    hGc.eventually (lt_mem_nhds (by rw [hd.longitudinal_unit]; norm_num))
  obtain ⟨ε, hε, hball⟩ := Metric.mem_nhdsWithin_iff.1 hev
  set δ' := min d.δ ε with hδ'
  have hδ'pos : 0 < δ' := lt_min hd.flux_pos hε
  have hδδ : δ' ≤ d.δ := min_le_left _ _
  have hGpos : ∀ h ∈ Ico 0 δ', 1 / 2 < d.G h := by
    intro h hh
    apply hball
    refine ⟨?_, hh.1, lt_of_lt_of_le hh.2 hδδ⟩
    rw [Metric.mem_ball, Real.dist_eq, sub_zero, abs_of_nonneg hh.1]
    exact lt_of_lt_of_le hh.2 (min_le_right _ _)
  have hsub : Ico 0 δ' ⊆ Ico 0 d.δ := Ico_subset_Ico_right hδδ
  -- the translation profile
  set g : ℝ → ℝ := fun h => (f h - 2 * c * d.I h) / d.G h with hgdef
  have hg : ContDiffOn ℝ ∞ g (Ico 0 δ') :=
    ((hf.mono hsub).sub (contDiffOn_const.mul (hd.smooth_I.mono hsub))).div
      (hd.smooth_G.mono hsub) (fun h hh => by linarith [hGpos h hh])
  obtain ⟨V, hV0, hV, hVd⟩ := exists_primitive hδ'pos hg
  refine ⟨shiftDisk d c V δ', V,
    shift_isBoozerDisk hd hδ'pos hδδ hV0 hV (fun h hh => (hVd h hh).differentiableAt),
    shift_isGaugeChange hδδ hV0 hV, ?_, ?_⟩
  · rw [shift_c03 hd hδ'pos, hc]; ring
  · intro y hy
    have hy' : ψ y.2 < δ' := mem_domain.1 hy
    have hh : ψ y.2 ∈ Ico 0 δ' := ⟨ψ_nonneg _, hy'⟩
    have hud : unshift c V y ∈ d.domain := by
      rw [mem_domain, ψ_unshift]; exact lt_of_lt_of_le hy' hδδ
    rw [shift_mean hd hδδ hy', hfeq _ hud, ψ_unshift, slope_of_hasDerivAt (ψ_nonneg _) (hVd _ hh),
      hgdef]
    have := hGpos _ hh
    field_simp
    ring

end DiskRadial
end QS
