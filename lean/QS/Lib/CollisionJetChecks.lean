module

public import QS.Lib.CollisionJetShapes
import Mathlib.Tactic.FinCases

public section
namespace QS.TStar.Grading
open JetExpr

theorem axisCoordinate_checked (j : Fin 3) :
    ((tab (collisionSeriesCandidate (![0,2,4] j))).sub (axisCoordinate j)).vanishes 0 := by
  fin_cases j <;> as_aux_lemma => decide +kernel

-- Each comparison multiplies six explicit Laurent polynomials and reduces the three inverse pairs.
set_option maxHeartbeats 2400000 in
theorem axisImag_checked (i : Fin 24) :
    ((candidateLayer i true).sub (axisImagShape i)).vanishes 0 := by
  fin_cases i <;> as_aux_lemma => decide +kernel

-- The centered row is compared to five prescribed homogeneous pieces modulo g*z^10.
set_option maxHeartbeats 2400000 in
theorem centered_checked (i : Fin 24) :
    ((centeredValue i).sub (centeredShape i)).vanishes 10 := by
  fin_cases i <;> as_aux_lemma => decide +kernel

-- Both components at each of the three pivot rows vanish through depth nine.
set_option maxHeartbeats 2000000 in
theorem pivotCandidate_checked (j : Fin 3) (imag : Bool) :
    (candidateLayer (⟨3*j.val,by omega⟩ : Fin 24) imag).vanishes 10 := by
  fin_cases j <;> cases imag <;> as_aux_lemma => decide +kernel

end QS.TStar.Grading
