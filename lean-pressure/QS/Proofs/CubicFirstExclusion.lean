module

public import QS.Statements.CubicFirstExclusion
public import QS.Statements.ParticularAlgebraicity
public import QS.Statements.ClockCurveExclusion
import QS.Proofs.CubicFirstExclusionArc
import QS.Proofs.CubicFirstExclusionTaylor
import QS.Proofs.PressureRows
import QS.Proofs.ParticularAlgebraicity
import QS.Proofs.ClockCurveExclusion

/-! Companion 26, X152 V §5. The trigonometric residual is used on the
smooth arc. Clock recovery and exclusion are applied at one center only. -/

namespace QS

open Pressure

/-- The same argument excludes any tested pair through degree four.
No activity or nonconstancy of the residual is required to invoke 20. -/
public theorem CubicFirstExclusion.through_four (h20 : ParticularAlgebraicity)
    (h25 : ClockCurveExclusion) {d : PressureData} {J : Set ℝ} (hne : J.Nonempty)
    (hj : IsPreconnected J) (hr : d.RegularOn J) (hc : d.CompatibleOn J)
    (hp : d.ParticularThrough J 2) (h6 : P6 d J) (hi : HasIncrementsOn d J) :
    d.ParticularThrough J 4 := by
  suffices ∃ s ∈ J, ¬d.ActiveThroughAt s 4 by
    obtain ⟨s, hs, h⟩ := this
    exact PressureData.particularThrough_of_inactive hr hj hs h
  by_cases hm : d.MovesOn J
  · have hf := h6.1.cubic_trig hi hr hne hj
    obtain ⟨U, hUJ, ⟨s, hs⟩, _, _, _, _, _, halg⟩ :=
      (h20 d J hj hr hm hp h6.1.1 hf).2
    have ht := h6.taylorRowsThrough hr (hUJ hs)
    refine ⟨s, hUJ hs, fun act => h25 d J hr hc s (hUJ hs) ht act ?_⟩
    exact (halg s hs).curvature_algebraic hr hc (hUJ hs) hi ht act (by decide) le_rfl
  · obtain ⟨s, hs⟩ := hne
    refine ⟨s, hs, fun act => h25 d J hr hc s hs (h6.taylorRowsThrough hr hs) act ?_⟩
    exact PressureData.curvature_algebraic_of_not_moves hr hs hm

public theorem CubicFirstExclusion.of_companions
    (h19 : ∀ (d : PressureData) (J : Set ℝ), d.RegularOn J → HasIncrementsOn d J)
    (h20 : ParticularAlgebraicity) (h25 : ClockCurveExclusion) : CubicFirstExclusion := by
  intro d J hne hj hr hc hp h6 j m hj3 hm
  exact CubicFirstExclusion.through_four h20 h25 hne hj hr hc hp h6 (h19 d J hr)
    j m (hj3.trans (by decide)) hm

public theorem CubicFirstExclusion.proof : CubicFirstExclusion :=
  CubicFirstExclusion.of_companions PressureRows.proof.2 ParticularAlgebraicity.proof
    ClockCurveExclusion.proof

end QS
