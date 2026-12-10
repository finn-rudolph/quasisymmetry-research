module

public import QS.Statements.Level2OfLevels
import QS.Proofs.VacuumArcCalculus
import QS.Proofs.GenuineRows_witness_levels

public section

namespace QS

theorem Level2OfLevels.proof : Level2OfLevels := by
  intro hD hL γ N B u hp σ a b ha e₁ e₂ he U h w hprof hU s hs
  have hv := hp.isVacuumArc ha
  have hform := hD N B σ a b hv (lt_trans hs.1 hs.2) U h w hprof hU
  obtain ⟨hK, hg, hW, hh⟩ := (hL N B σ a b hv e₁ e₂ he h w hform).mp
    (isLevel_of_isProfile hprof hU 2) s hs
  refine ⟨hK, hg, ?_, hh⟩
  rw [hprof.W_eq _ (hU ⟨s, hs, rfl⟩), hv.fieldF_axis hs, hv.fieldG_axis isOpen_Ioo hs]
  exact hW

end QS
