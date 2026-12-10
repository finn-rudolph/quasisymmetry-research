module

public import QS.Statements.PlaceCurve
import QS.Lib.CurveLaurentExpansion
import QS.Lib.MovingDerivation
import QS.Proofs.PlaceShift

open QS.TStar in
public theorem QS.PlaceCurve.proof : QS.PlaceCurve := by
  intro k I hI hst hm htr L _ _ _ _ _ D hD ν hp p hz
  have hdim : Algebra.trdeg ℂ L = 1 := by
    rw [← trdeg_add_eq ℂ (FunctionField I), trdeg_eq_zero_iff.mpr
      (inferInstance : Algebra.IsAlgebraic (FunctionField I) L), add_zero]
    exact htr
  obtain ⟨s,hs,_⟩ := (PlaceShift.proof k I hI hst L D hD ν hp).2.1
    (hm.exists_induced_ne_zero hD)
  have htrans := curve_transversal_of_exact hp hdim D hs
  exact ⟨exists_laurent_parameter hp hdim hz htrans, s, htrans⟩
