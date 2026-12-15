module

public import QS.Statements.ActiveClockField
import QS.Proofs.PressureRows
import QS.Proofs.ActiveClockFieldProjection
import QS.Lib.ActiveClockFieldFinite

open QS.ActiveClock IntermediateField

public theorem QS.ActiveClockField.proof : QS.ActiveClockField := by
  intro d J hr hc s hs r hr2 hr4 h ha
  have hp := pilot_of_active hc hs hr4 ha
  have he := pilot_equations hr hs hp hr2 h
  have hi := PressureRows.proof.2 d J hr
  have hy := torsion_projection hr hc hs hi hp hr2 hr4 h ha he
  have ht := tilt_projection hr hc hs hi hr2 hr4 h ha he hy
  have hu := clock_projection hr hc hs hi hr2 hr4 h ha he ht
  refine ⟨nonconstant hc.1 hu, hu, clock_four hr hs h hu ?_, fun h₀ => clock_three hr hs h hu ?_,
    ht, tau_algebraic hr hs h ht, finite_clock_state hr hc hs hr4 h ht⟩
  · exact rate_projection hr hs hp h he ((Set.subset_insert _ _).trans (subset_adjoin ℂ _))
      (early_clock hr hc hs (Set.mem_insert _ _))
  · exact rate_projection hr hs hp h he (subset_adjoin ℂ _) (early_zero hr hs h₀ _)
